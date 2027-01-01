"""Traduce un dossier HTML por segmentos de texto, sin tocar el diseño.

  python3 traducir_html.py extraer fuente.html lista.es.txt
      Escribe los textos traducibles numerados («N<TAB>texto», uno por línea; el marcado en
      línea —<b>, <em>, <br>…— va dentro del texto). Incluye alt/title/aria-label y los
      content: "…" del CSS.
  python3 traducir_html.py aplicar fuente.html lista.es.txt lista.<lang>.txt salida.html <lang> [--es-it]
      Sustituye cada texto por su traducción (las líneas que faltan se quedan como en el
      original) y pone <html lang>. --es-it añade la clase es-it a <body> (Archivo, Llamadas).
  python3 traducir_html.py pdf salida.html destino.pdf [chrome|playwright] [contacto]
      Imprime el PDF igual que el build del proyecto: Chrome sin cabecera (banca) o Playwright
      (resto, sustituyendo {{CONTACTO}}).
  python3 traducir_html.py dossier <Herramienta> [en de fr it]
      Todo seguido para una herramienta de DOSSIERS. Si su carpeta tiene img-intl/, las
      traducciones usan esas capturas en lugar de las de img/ (Formación: sin FUNDAE); antes que
      ninguna, la del idioma en img-intl/<lang>/ (capturas de la app real en ese idioma).
"""
import html as H, os, re, subprocess, sys, tempfile

INLINE = {'a', 'abbr', 'b', 'br', 'code', 'em', 'i', 'mark', 's', 'small', 'span', 'strong', 'sub', 'sup', 'u', 'wbr', 'nobr', 'del', 'ins'}
ICONO = re.compile(r'class="[^"]*\b(mi|material-icons[\w-]*|material-symbols[\w-]*)\b')
TOKEN = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)
ATTR = re.compile(r'\b(alt|title|aria-label|placeholder)="([^"]*)"')
CSSCONTENT = re.compile(r'(content:\s*")([^"]*)(")')
LETRA = re.compile(r'[A-Za-zÀ-ÿ€%]')


PRE = re.compile(r'<pre\b.*?</pre>|<div class="code">.*?</div>', re.S)


def enmascarar(src):
    """Los bloques con espacios significativos (<pre>, .code) no se normalizan: se apartan y se
    traducen solo con sustituciones literales (líneas «P<TAB>original||traducción»)."""
    bloques = []
    def guarda(m):
        bloques.append(m.group(0))
        return f'<x-pre n="{len(bloques) - 1}">'
    return PRE.sub(guarda, src), bloques


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def recorrer(src, traducir):
    """Devuelve el HTML con cada segmento pasado por traducir(texto_normalizado)."""
    toks = TOKEN.split(src)
    out, run = [], []
    crudo = None          # dentro de <style>/<script>
    salto = None          # [etiqueta, profundidad] dentro de un icono

    def flush():
        if not run:
            return
        s = ''.join(run)
        run.clear()
        t = norm(s)
        if LETRA.search(re.sub(r'<[^>]+>', '', t)):
            lead = s[:len(s) - len(s.lstrip())]
            trail = s[len(s.rstrip()):]
            out.append(lead + traducir(t) + trail)
        else:
            out.append(s)

    for tok in toks:
        if not tok:
            continue
        es_tag = tok.startswith('<')
        if crudo:
            if es_tag and re.match(rf'</{crudo}\b', tok, re.I):
                crudo = None
                out.append(tok)
            else:
                out.append(CSSCONTENT.sub(lambda m: m.group(1) + (traducir(m.group(2)) if LETRA.search(m.group(2)) else m.group(2)) + m.group(3), tok) if not es_tag else tok)
            continue
        if salto:
            out.append(tok)
            if es_tag:
                m = re.match(r'<(/?)([a-zA-Z0-9]+)', tok)
                if m and m.group(2).lower() == salto[0]:
                    if m.group(1):
                        salto[1] -= 1
                        if salto[1] == 0:
                            salto = None
                    elif not tok.endswith('/>'):
                        salto[1] += 1
            continue
        if not es_tag:
            run.append(tok)
            continue
        if tok.startswith('<!--'):
            flush(); out.append(tok); continue
        m = re.match(r'<(/?)([a-zA-Z0-9]+)', tok)
        nombre = m.group(2).lower() if m else ''
        tok2 = ATTR.sub(lambda a: f'{a.group(1)}="{traducir(H.unescape(a.group(2))) if LETRA.search(a.group(2)) else a.group(2)}"', tok) if m and not m.group(1) else tok
        if m and not m.group(1) and ICONO.search(tok):
            flush(); out.append(tok2)
            salto = [nombre, 1]
            continue
        if nombre in INLINE:
            run.append(tok2)
            continue
        flush()
        out.append(tok2)
        if m and not m.group(1) and nombre in ('style', 'script'):
            crudo = nombre
    flush()
    return ''.join(out)


def leer_lista(ruta):
    d = {}
    with open(ruta, encoding='utf-8') as f:
        for linea in f:
            linea = linea.rstrip('\n')
            if not linea.strip() or linea.startswith('#'):
                continue
            n, _, t = linea.partition('\t')
            if n == 'P':
                d.setdefault('P', []).append(t.split('||', 1))
                continue
            d[n if n == 'C' else int(n)] = t
    return d


def extraer(fuente, lista):
    vistos = []
    def coger(t):
        if t not in vistos:
            vistos.append(t)
        return t
    src, bloques = enmascarar(open(fuente, encoding='utf-8').read())
    recorrer(src, coger)
    with open(lista, 'w', encoding='utf-8') as f:
        for i, t in enumerate(vistos, 1):
            f.write(f'{i}\t{t}\n')
        for b in bloques:  # referencia para escribir las líneas P de la traducción
            f.write('# PRE ' + b.replace('\n', '\\n') + '\n')
    print(f'{len(vistos)} segmentos → {lista}')


def tipografia(t, lang):
    """Francés: espacio irrompible antes de : ; ? ! », después de « y fino en los miles (solo fuera de etiquetas)."""
    if lang != 'fr':
        return t
    def fix(x):
        x = re.sub(r' ([:;?!»])', '\u00a0\\1', x)
        x = x.replace('« ', '«\u00a0')
        return re.sub(r'(\d) (\d{3})\b', '\\1\u202f\\2', x)
    return ''.join(fix(p) if not p.startswith('<') else p for p in re.split(r'(<[^>]+>)', t))


def aplicar(fuente, lista_es, lista_tr, salida, lang, es_it=False):
    es, tr = leer_lista(lista_es), leer_lista(lista_tr)
    mapa = {t: tipografia(tr[n], lang) for n, t in es.items() if n in tr and n not in ('C', 'P')}
    usados, faltan = set(), []
    def trad(t):
        if t in mapa:
            usados.add(t)
            return mapa[t]
        faltan.append(t)
        return t
    src, bloques = enmascarar(open(fuente, encoding='utf-8').read())
    res = recorrer(src, trad)
    for i, b in enumerate(bloques):
        for a, z in tr.get('P', []):
            b = b.replace(a, z)
        res = res.replace(f'<x-pre n="{i}">', b)
    res = re.sub(r'<html([^>]*)\blang="[^"]*"', rf'<html\1lang="{lang}"', res, count=1)
    if es_it:
        res = re.sub(r'<body([^>]*)class="', r'<body\1class="es-it ', res, count=1) if re.search(r'<body[^>]*class="', res) else res.replace('<body', '<body class="es-it"', 1)
    with open(salida, 'w', encoding='utf-8') as f:
        f.write(res)
    sin = [t for t in dict.fromkeys(faltan) if not t.startswith('{{')]
    print(f'{salida}: {len(usados)} traducidos, {len(sin)} sin traducción (se quedan igual)')
    for t in sin:
        print('   =', t[:90])


PLAYWRIGHT = r"""
import { createRequire } from 'node:module';
const [,, src, out] = process.argv;
let chromium;
for (const d of ['/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/inspecheck/videos/guiones', '/home/rafa/projects/codeintime/sectores/salud-clinicas/sentia/videos/guiones', '/home/rafa/projects/codeintime/sectores/transversal/cerebro/videos/guiones']) {
  try { chromium = createRequire(d + '/x.js')('playwright').chromium; break; } catch {}
}
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto('file://' + src, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);
await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
await browser.close();
"""


def pdf(fuente, destino, modo='playwright', contacto=None):
    fuente, destino = os.path.abspath(fuente), os.path.abspath(destino)
    if modo == 'chrome':
        chrome = next(c for c in ('google-chrome', 'google-chrome-stable', 'chromium') if subprocess.run(['which', c], capture_output=True).returncode == 0)
        with tempfile.TemporaryDirectory() as perfil:
            subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--user-data-dir={perfil}',
                            '--virtual-time-budget=8000', f'--print-to-pdf={destino}', 'file://' + fuente], check=True, capture_output=True)
    else:
        src = open(fuente, encoding='utf-8').read()
        tmp = os.path.join(os.path.dirname(fuente), '.dossier.tmp.html')
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(src.replace('{{CONTACTO}}', contacto or ''))
        with tempfile.NamedTemporaryFile('w', suffix='.mjs', delete=False) as js:
            js.write(PLAYWRIGHT)
        try:
            subprocess.run(['node', js.name, tmp, destino], check=True)
        finally:
            os.remove(tmp); os.remove(js.name)
    pags = re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', destino], capture_output=True, text=True).stdout).group(1)
    print(f'{destino} ({pags} págs)')


def revisar(lista_es, lista_tr):
    """Avisa de las líneas cuyo marcado no coincide con el original (número cambiado o etiqueta perdida)."""
    es, tr = leer_lista(lista_es), leer_lista(lista_tr)
    tags = lambda t: re.findall(r'<[^>]+>|\{\{\w+\}\}', t)
    malas = [n for n in tr if n not in ('C', 'P') and (n not in es or tags(es[n]) != tags(tr[n]))]
    for n in malas:
        print(f'   ! {n}: {es.get(n, "(no existe)")[:70]}  ->  {tr[n][:70]}')
    return not malas


# herramienta: (carpeta, html base, html para it o None, '--es-it' si it usa la clase, pdf base, modo)
K = os.path.expanduser('~/projects/codeintime')
A = os.path.expanduser('~/projects/aktrion/comercial')
BP = f'{K}/sectores/banca-seguros/banca/comercial/productos'
DOSSIERS = {
    'Inspecheck': (f'{K}/sectores/construccion-inmobiliaria/inspecheck/comercial', 'dossier.html', 'dossier-es-it.html', 'Inspecheck-dossier-comercial', 'playwright'),
    'Inspecheck-Auto': (f'{A}/inspecheck-auto', 'dossier.html', 'dossier-es-it.html', 'Inspecheck-Auto-dossier-comercial', 'playwright'),
    'Synchronex': (f'{A}/synchronex', 'dossier.html', 'dossier-es-it.html', 'Synchronex-dossier-comercial', 'playwright'),
    'Contalia': (f'{K}/sectores/asesorias-contabilidad/aqo/comercial', 'dossier.html', 'dossier-es-it.html', 'Contalia-dossier-comercial', 'playwright'),
    'Sensobox': (f'{K}/sectores/industria-manufactura/sensobox/comercial', 'dossier.html', 'dossier-es-it.html', 'Sensobox-dossier-comercial', 'playwright'),
    'Formacion': (f'{K}/sectores/educacion-formacion/conectian-formacion/comercial', 'dossier.html', None, 'Formacion-dossier-comercial', 'playwright'),
    'Cesto': (f'{K}/sectores/retail-comercio/cesto-ai/comercial/fuente', 'cesto.html', '--es-it', '../Cesto - Dossier comercial', 'playwright'),
    'Portal-Doc': (f'{K}/sectores/salud-clinicas/portal-doc/comercial/fuente', 'dossier.html', None, '../Portal-Doc-dossier-comercial', 'playwright'),
    'Sentia': (f'{K}/sectores/salud-clinicas/sentia/comercial', 'dossier.html', None, 'Sentia-dossier-comercial', 'playwright'),
    'Llamadas': (f'{K}/sectores/salud-clinicas/llamadas/comercial', 'dossier.html', '--es-it', 'Llamadas-dossier-comercial', 'playwright'),
    'Archivo': (f'{K}/sectores/transversal/cerebro/comercial', 'dossier.html', '--es-it', 'Archivo-dossier-comercial', 'playwright'),
    'Advisa': (BP, 'advisa.html', None, 'dist/Advisa - Dossier comercial', 'chrome'),
    'Test-MiFID': (BP, 'mifid.html', None, 'dist/Test MiFID - Dossier comercial', 'chrome'),
    'Informe-de-costes': (BP, 'costes.html', None, 'dist/Informe ex-post de costes - Dossier comercial', 'chrome'),
    'Compilo': (BP, 'compilo.html', None, 'dist/Compilo - Dossier comercial', 'chrome'),
    'Fondia': (BP, 'fondia.html', None, 'dist/Fondia - Dossier comercial', 'chrome'),
}


def dossier(herr, langs):
    """Extrae (si hace falta), aplica las traducciones de i18n/ y genera <pdf base>-<lang>.pdf."""
    carpeta, base, it, salida, modo = DOSSIERS[herr]
    os.makedirs(os.path.join(carpeta, 'i18n'), exist_ok=True)
    for lang in langs:
        src = it if (lang == 'it' and it and it != '--es-it') else base
        raiz = src[:-5]
        lista_es = os.path.join(carpeta, 'i18n', f'{raiz}.es.txt')
        lista_tr = os.path.join(carpeta, 'i18n', f'{raiz}.{lang}.txt')
        if not os.path.exists(lista_es):
            extraer(os.path.join(carpeta, src), lista_es)
        if not os.path.exists(lista_tr):
            print(f'{herr} {lang}: falta {lista_tr}')
            continue
        revisar(lista_es, lista_tr)
        html_out = os.path.join(carpeta, f'{base[:-5]}-{lang}.html')
        aplicar(os.path.join(carpeta, src), lista_es, lista_tr, html_out, lang, lang == 'it' and it == '--es-it')
        intl = os.path.join(carpeta, 'img-intl')
        if os.path.isdir(intl):   # capturas sin conceptos solo españoles (Formación: sin FUNDAE)
            # primero la captura de la app en ese idioma (img-intl/<lang>/), si no la retocada (img-intl/)
            def captura(m):
                for rel in (f'img-intl/{lang}/{m.group(2)}', f'img-intl/{m.group(2)}'):
                    if os.path.exists(os.path.join(carpeta, rel)):
                        return f'{m.group(1)}="{rel}"'
                return m.group(0)
            h = open(html_out, encoding='utf-8').read()
            h = re.sub(r'(src|href)="img/([^"]+)"', captura, h)
            open(html_out, 'w', encoding='utf-8').write(h)
        pdf(html_out, os.path.join(carpeta, f'{salida}-{lang}.pdf'), modo, leer_lista(lista_tr).get('C'))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'extraer':
        extraer(a[1], a[2])
    elif a[0] == 'aplicar':
        aplicar(a[1], a[2], a[3], a[4], a[5], '--es-it' in a)
    elif a[0] == 'revisar':
        revisar(a[1], a[2])
    elif a[0] == 'dossier':
        dossier(a[1], a[2:] or ['en', 'de', 'fr', 'it'])
    elif a[0] == 'pdf':
        pdf(a[1], a[2], a[3] if len(a) > 3 else 'playwright', a[4] if len(a) > 4 else None)
