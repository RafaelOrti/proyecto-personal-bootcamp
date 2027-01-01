#!/usr/bin/env python3
"""Pone la firma de empresa a todo correo que sale de un buzon con firma.

Stalwart llama a este servicio (MTA Hook, fase DATA) con cada mensaje. Si el
remitente tiene firma en /firmas/<buzon>.html y el mensaje no la lleva ya, se
anade. Ante cualquier duda o error se responde "accept" sin tocar nada: un
fallo aqui nunca debe impedir que salga un correo.
MODO=observa -> solo registra, no modifica.
"""
import base64, email, email.policy, html, json, os, quopri, re, sys, traceback, unicodedata
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import parseaddr
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DIR = os.environ.get('FIRMAS', '/firmas')
MODO = os.environ.get('MODO', 'firma')
# Nunca sale correo hacia estos destinos (cualquier dominio que contenga la palabra).
VETADOS = [x for x in os.environ.get('VETADOS', 'aktrion').lower().split(',') if x]
CITAS_HTML = [r'<div[^>]+class="[^"]*moz-cite-prefix', r'<blockquote', r'<div[^>]+class="[^"]*gmail_quote',
              r'<div[^>]+id="appendonsend"', r'<div[^>]+id="divRplyFwdMsg"', r'<p[^>]+id="reply-intro"',
              r'<div[^>]+class="[^"]*gmail_attr', r'<hr[^>]+id="stopSpelling"']

def log(*a):
    print(*a, file=sys.stderr, flush=True)

def texto_de(h):
    t = re.sub(r'<img[^>]*>', '', h)
    t = re.sub(r'(?i)<br\s*/?>|</tr>|</div>|</p>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' ')
    return [re.sub(r'\s+', ' ', l).strip() for l in t.split('\n') if l.strip()]

class Firma:
    def __init__(self, buzon, ruta):
        crudo = open(ruta, encoding='utf-8').read()
        self.buzon, self.imagenes = buzon, []
        def cid(m):
            n = len(self.imagenes) + 1
            ident = 'firma%d.%s' % (n, buzon)
            self.imagenes.append((ident, m.group(1), base64.b64decode(m.group(2))))
            return 'src="cid:%s"' % ident
        self.html = re.sub(r'src="data:image/(\w+);base64,([^"]+)"', cid, crudo).encode('ascii', 'xmlcharrefreplace').decode()
        lineas = texto_de(crudo)
        self.plano = '\r\n'.join(lineas)
        self.marca = [norm(buzon), norm(lineas[-2] if len(lineas) > 1 else lineas[-1])]

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(s).replace('\xa0', ' ')).strip().lower()

def cargar():
    f = {}
    for n in os.listdir(DIR):
        if n.endswith('.html'):
            try: f[n[:-5].lower()] = Firma(n[:-5].lower(), os.path.join(DIR, n))
            except Exception: log('firma mala', n, traceback.format_exc())
    return f
FIRMAS = cargar()

def ya_firmado(trozo, firma, es_html):
    t = norm(re.sub(r'<[^>]+>', ' ', trozo) if es_html else trozo)
    return all(m in t for m in firma.marca)

def corte_html(h):
    p = [m.start() for m in (re.search(r, h, re.I) for r in CITAS_HTML) if m]
    if p: return min(p)
    m = re.search(r'</body\s*>', h, re.I)
    return m.start() if m else len(h)

def corte_plano(t):
    lineas = t.split('\n'); pos = 0
    for i, l in enumerate(lineas):
        if l.startswith('>'):
            j = i
            while j > 0 and not lineas[j - 1].strip(): j -= 1
            if j > 0 and lineas[j - 1].rstrip().endswith(':'): j -= 1
            return sum(len(x) + 1 for x in lineas[:j])
        pos += len(l) + 1
    return len(t)

def firmar_html(h, firma):
    c = corte_html(h)
    if ya_firmado(h[:c], firma, True): return None
    return h[:c] + '<br><div class="firma-empresa">' + firma.html + '</div><br>' + h[c:]

def firmar_plano(t, firma, charset, solo_ascii=False):
    c = corte_plano(t)
    if ya_firmado(t[:c], firma, False): return None
    f = firma.plano
    try:
        f.encode('ascii' if solo_ascii else charset)
    except Exception:
        f = unicodedata.normalize('NFKD', f.replace('·', '|')).encode('ascii', 'ignore').decode()
    nl = '\r\n' if '\r\n' in t else '\n'
    return t[:c].rstrip() + nl + nl + '-- ' + nl + f.replace('\r\n', nl) + nl + (nl + t[c:] if t[c:].strip() else '')

def codif(parte):
    return (parte.get('Content-Transfer-Encoding') or '7bit').strip().lower()

def leer(parte):
    cs = parte.get_content_charset() or 'utf-8'
    crudo = parte.get_payload()
    if codif(parte) not in ('base64', 'quoted-printable') and isinstance(crudo, str):
        return crudo, cs  # 7bit/8bit: el texto ya viene tal cual
    return parte.get_payload(decode=True).decode(cs, 'replace'), cs

def escribir(parte, texto, cs):
    """Sustituye el texto de una parte conservando su Content-Type y su codificacion."""
    cte = codif(parte)
    if cte == 'base64':
        parte.set_payload(base64.encodebytes(texto.encode(cs, 'replace')).decode('ascii'))
    elif cte == 'quoted-printable':
        parte.set_payload(quopri.encodestring(texto.encode(cs, 'replace'), quotetabs=False).decode('ascii'))
    else:
        if not texto.isascii() and (cte == '7bit' or cs.lower().replace('-', '') != 'utf8'): return False
        parte.set_payload(texto)
    return True

def html_con_imagenes(parte_html, firma):
    """Devuelve multipart/related (html + imagenes de la firma) para poner en su sitio."""
    rel = MIMEMultipart('related', type='text/html')
    rel.attach(parte_html)
    for ident, tipo, datos in firma.imagenes:
        img = MIMEImage(datos, _subtype=tipo)
        img.add_header('Content-ID', '<%s>' % ident)
        img.add_header('Content-Disposition', 'inline', filename='%s.%s' % (ident.split('.')[0], tipo))
        rel.attach(img)
    return rel

def procesar(msg, firma):
    """Modifica msg. Devuelve True si ha cambiado algo."""
    if msg.get_content_type() in ('multipart/signed', 'multipart/encrypted'): return False
    for p in msg.walk():
        if p.get_content_type() in ('text/calendar', 'multipart/signed', 'multipart/encrypted', 'application/pkcs7-mime'):
            return False
    cambiado = [False]
    def cuerpo(p):  # parte de texto que es cuerpo y no adjunto
        return p.get_content_maintype() == 'text' and p.get_content_disposition() != 'attachment' and not p.get_filename()
    def tratar(cont, raiz):
        tipo = cont.get_content_type()
        if not cont.is_multipart():
            if not cuerpo(cont): return
            if tipo == 'text/plain':
                t, cs = leer(cont); n = firmar_plano(t, firma, cs, codif(cont) == '7bit')
                if n is not None and escribir(cont, n, cs): cambiado[0] = True
            elif tipo == 'text/html' and raiz:
                # raiz text/html: no se pueden colgar imagenes sin tocar cabeceras; firma sin ellas
                t, cs = leer(cont)
                sinimg = Firma.__new__(Firma); sinimg.__dict__.update(firma.__dict__)
                sinimg.html = re.sub(r'<img[^>]*>', '', firma.html)
                n = firmar_html(t, sinimg)
                if n is not None and escribir(cont, n, cs): cambiado[0] = True
            return
        hijos = cont.get_payload()
        if tipo == 'multipart/alternative':
            for i, h in enumerate(list(hijos)):
                if h.get_content_type() == 'text/html' and cuerpo(h):
                    t, cs = leer(h); n = firmar_html(t, firma)
                    if n is not None and escribir(h, n, cs):
                        hijos[i] = html_con_imagenes(h, firma) if firma.imagenes else h
                        cambiado[0] = True
                else:
                    tratar(h, False)
        elif tipo == 'multipart/related':
            h = hijos[0] if hijos else None
            if h is not None and h.get_content_type() == 'text/html':
                t, cs = leer(h); n = firmar_html(t, firma)
                if n is not None and escribir(h, n, cs):
                    for ident, tp, datos in firma.imagenes:
                        img = MIMEImage(datos, _subtype=tp)
                        img.add_header('Content-ID', '<%s>' % ident)
                        img.add_header('Content-Disposition', 'inline', filename='%s.%s' % (ident.split('.')[0], tp))
                        cont.attach(img)
                    cambiado[0] = True
            elif h is not None:
                tratar(h, False)
        else:  # mixed y demas: solo el primer hijo es el cuerpo
            if hijos:
                h = hijos[0]
                if h.get_content_type() == 'text/html' and cuerpo(h):
                    t, cs = leer(h); n = firmar_html(t, firma)
                    if n is not None and escribir(h, n, cs):
                        hijos[0] = html_con_imagenes(h, firma) if firma.imagenes else h
                        cambiado[0] = True
                else:
                    tratar(h, False)
    tratar(msg, True)
    return cambiado[0]

def nuevo_cuerpo(cabeceras, contenido):
    """cabeceras: lista [nombre, valor]. Devuelve el cuerpo nuevo o None si no hay que tocar."""
    cab = {}
    for n, v in cabeceras: cab.setdefault(n.lower(), v)
    de = parseaddr(cab.get('from', ''))[1].lower()
    firma = FIRMAS.get(de)
    if not firma or '(via ' in cab.get('from', ''): return None
    if cab.get('auto-submitted', 'no').strip().lower() != 'no' or 'list-id' in cab or 'x-sin-firma' in cab: return None
    mime = ''.join('%s:%s%s' % (n, v if v.startswith((' ', '\t')) else ' ' + v, '' if v.endswith('\n') else '\r\n')
                   for n, v in cabeceras if n.lower() in ('content-type', 'content-transfer-encoding', 'mime-version'))
    msg = email.message_from_string(mime + '\r\n' + contenido, policy=email.policy.compat32)
    tipo0, cte0 = msg.get('Content-Type'), msg.get('Content-Transfer-Encoding')
    if not procesar(msg, firma): return None
    if msg.get('Content-Type') != tipo0 or msg.get('Content-Transfer-Encoding') != cte0: return None
    if msg.is_multipart():
        from email.generator import Generator
        import io
        s = io.StringIO(); Generator(s, mangle_from_=False, maxheaderlen=0).flatten(msg, linesep='\r\n')
        entero = s.getvalue()
        return entero.split('\r\n\r\n', 1)[1]
    cuerpo = msg.get_payload()
    return cuerpo if isinstance(cuerpo, str) else None

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b'ok %d firmas\n' % len(FIRMAS))
    def do_POST(self):
        resp = {'action': 'accept'}
        try:
            d = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            ctx, m = d.get('context', {}), d.get('message') or {}
            login = (ctx.get('sasl') or {}).get('login')
            destinos = [(x.get('address') or '').lower() for x in (d.get('envelope') or {}).get('to') or []]
            malos = [x for x in destinos if any(v in x.rsplit('@', 1)[-1] for v in VETADOS)]
            if login and malos:
                log('VETADO', login, malos)
                resp = {'action': 'reject', 'response': {'status': 550, 'enhancedStatus': '5.7.1',
                        'message': 'Destino no permitido desde este servidor: ' + ', '.join(malos), 'disconnect': False}}
                b = json.dumps(resp).encode()
                self.send_response(200); self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
                return
            if MODO == 'observa':
                log('PETICION', json.dumps({'claves': list(d), 'context': ctx, 'envelope': d.get('envelope'),
                    'message_claves': list(m), 'headers': m.get('headers'), 'contents': (m.get('contents') or '')[:600]}, ensure_ascii=False)[:6000])
            elif login and m.get('contents') is not None:
                n = nuevo_cuerpo(m.get('headers') or [], m['contents'])
                if n is not None:
                    resp['modifications'] = [{'type': 'replaceContents', 'value': n}]
                    log('firmado', login)
        except Exception:
            log('ERROR', traceback.format_exc())
            resp = {'action': 'accept'}
        b = json.dumps(resp).encode()
        self.send_response(200); self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

if __name__ == '__main__':
    log('firmas cargadas:', sorted(FIRMAS), 'modo', MODO)
    ThreadingHTTPServer(('0.0.0.0', 8099), H).serve_forever()
