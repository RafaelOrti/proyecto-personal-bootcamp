"""Manda a Aleix Aracil su material por correo desde info@codeintime.com, en siete
envíos (los vídeos pesan; cada correo queda por debajo de 20 MB). Hecho el
15-oct-2026 por petición de Rafa: «en el propio correo, vídeos sin voz y PDF».

    python3 enviar_aleix_material.py            # envía los siete
    python3 enviar_aleix_material.py --probar   # solo lista lo que mandaría

No repite: deja una marca por envío en enviados-aleix/.
"""
import sys, pathlib, smtplib, imaplib, time, datetime, mimetypes
from email.message import EmailMessage
from email.utils import make_msgid, formatdate

USUARIO = 'info@codeintime.com'
REMITENTE = 'Codeintime <info@codeintime.com>'
CLAVE = pathlib.Path.home() / '.secrets' / 'zoho_smtp_info'
AQUI = pathlib.Path(__file__).resolve().parent
REGISTRO = AQUI / 'envios.log'
MARCAS = AQUI / 'enviados-aleix'
BASE = AQUI.parent.parent / 'Agentes' / 'Aleix-Aracil'
H = BASE / 'Herramientas'

PARA = 'aleixaracil.llo@gmail.com'
TOTAL = 7

TEXTO_1 = """Hola Aleix:

Bienvenido. Te mandamos el material por correo, en siete envíos, porque los vídeos pesan. En este van los documentos y en los seis siguientes los vídeos de demostración, sin voz, para que los enseñes tú mientras explicas.

Lo que llevas en este correo:

- Cómo vender: la guía para presentar las herramientas a concesionarios y talleres.
- Descripción y Resumen de Codeintime.
- Dossier comercial y Puntos de dolor de Inspecheck, Inspecheck Auto y Synchronex.

El contrato lo estamos terminando con nuestra parte legal y te lo enviaremos en cuanto esté. Mientras tanto, si hablas con alguna empresa, avísanos por correo con el nombre para que quede registrada como tuya. El correo de empresa y la tarjeta te los mandamos aparte.

Un saludo,
El equipo de Codeintime
"""

def texto_video(n, herramienta, cuales):
    return f"""Hola Aleix:

Envío {n} de {TOTAL}: vídeos de {herramienta}, sin voz ({cuales}).

Un saludo,
El equipo de Codeintime
"""

ENVIOS = [
    ('Tu material de Codeintime (1/7): documentos', TEXTO_1, [
        BASE / 'Como-vender-Aleix-Aracil.pdf',
        BASE / 'Descripcion-Aleix-Aracil.pdf',
        BASE / 'Resumen-Aleix-Aracil.pdf',
        H / 'Inspecheck-mod/Documentación/Inspecheck-mod - Dossier comercial.pdf',
        H / 'Inspecheck-mod/Documentación/Inspecheck-mod - Puntos de dolor.pdf',
        H / 'Inspecheck-Auto-mod/Documentación/Inspecheck-Auto-mod - Dossier comercial.pdf',
        H / 'Inspecheck-Auto-mod/Documentación/Inspecheck-Auto-mod - Puntos de dolor.pdf',
        H / 'Synchronex-mod/Documentación/Synchronex-mod - Dossier comercial.pdf',
        H / 'Synchronex-mod/Documentación/Synchronex-mod - Puntos de dolor.pdf',
    ]),
    ('Tu material de Codeintime (2/7): vídeos de Inspecheck', texto_video(2, 'Inspecheck', 'ordenador y móvil'), [
        H / 'Inspecheck-mod/Vídeos sin voz/Inspecheck-mod - PC.mp4',
        H / 'Inspecheck-mod/Vídeos sin voz/Inspecheck-mod - Movil.mp4',
    ]),
    ('Tu material de Codeintime (3/7): vídeos de Synchronex', texto_video(3, 'Synchronex', 'ordenador y móvil'), [
        H / 'Synchronex-mod/Vídeos sin voz/Synchronex-mod - PC.mp4',
        H / 'Synchronex-mod/Vídeos sin voz/Synchronex-mod - Movil.mp4',
    ]),
    ('Tu material de Codeintime (4/7): vídeos de Inspecheck Auto, 1 de 4', texto_video(4, 'Inspecheck Auto', 'ordenador y técnico en móvil'), [
        H / 'Inspecheck-Auto-mod/Vídeos sin voz/Inspecheck-Auto-mod - PC.mp4',
        H / 'Inspecheck-Auto-mod/Vídeos sin voz/Inspecheck-Auto-mod - Tecnico Movil.mp4',
    ]),
    ('Tu material de Codeintime (5/7): vídeos de Inspecheck Auto, 2 de 4', texto_video(5, 'Inspecheck Auto', 'técnico en ordenador'), [
        H / 'Inspecheck-Auto-mod/Vídeos sin voz/Inspecheck-Auto-mod - Tecnico PC.mp4',
    ]),
    ('Tu material de Codeintime (6/7): vídeos de Inspecheck Auto, 3 de 4', texto_video(6, 'Inspecheck Auto', 'móvil'), [
        H / 'Inspecheck-Auto-mod/Vídeos sin voz/Inspecheck-Auto-mod - Movil.mp4',
    ]),
    ('Tu material de Codeintime (7/7): vídeos de Inspecheck Auto, 4 de 4', texto_video(7, 'Inspecheck Auto', 'cliente en ordenador'), [
        H / 'Inspecheck-Auto-mod/Vídeos sin voz/Inspecheck-Auto-mod - Cliente PC.mp4',
    ]),
]

def log(texto):
    linea = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {texto}"
    print(linea, flush=True)
    with REGISTRO.open('a', encoding='utf-8') as f:
        f.write(linea + '\n')

def construir(asunto, cuerpo, ficheros):
    msg = EmailMessage()
    msg['From'] = REMITENTE
    msg['To'] = PARA
    msg['Subject'] = asunto
    msg['Date'] = formatdate(localtime=True)
    msg['Message-ID'] = make_msgid(domain='codeintime.com')
    msg.set_content(cuerpo, charset='utf-8')
    for f in ficheros:
        tipo, _ = mimetypes.guess_type(f.name)
        maintype, subtype = (tipo or 'application/octet-stream').split('/', 1)
        msg.add_attachment(f.read_bytes(), maintype=maintype, subtype=subtype, filename=f.name)
    return msg

def guardar_en_enviados(clave, msg):
    try:
        time.sleep(15)
        m = imaplib.IMAP4_SSL('imappro.zoho.eu', 993)
        m.login(USUARIO, clave)
        m.select('"Sent"', readonly=True)
        typ, datos = m.search(None, 'HEADER', 'Message-ID', msg['Message-ID'])
        if not datos[0].split():
            m.select('"Sent"')
            m.append('"Sent"', '\\Seen', imaplib.Time2Internaldate(time.time()), msg.as_bytes())
            log(f'  copia añadida a Enviados por IMAP.')
        else:
            log(f'  la copia ya estaba en Enviados.')
        m.logout()
    except Exception as e:
        log(f'  no se pudo comprobar Enviados ({type(e).__name__}: {e}).')

def main():
    probar = '--probar' in sys.argv
    MARCAS.mkdir(exist_ok=True)
    faltan = [f for _, _, fs in ENVIOS for f in fs if not f.exists()]
    if faltan:
        sys.exit('Faltan ficheros:\n' + '\n'.join(str(f) for f in faltan))
    clave = CLAVE.read_text().strip()
    for n, (asunto, cuerpo, ficheros) in enumerate(ENVIOS, 1):
        marca = MARCAS / f'{n}.enviado'
        peso = sum(f.stat().st_size for f in ficheros) / 1e6
        if probar:
            print(f'{n}/{TOTAL} «{asunto}» {peso:.1f} MB')
            for f in ficheros:
                print(f'    {f.name}')
            continue
        if marca.exists():
            log(f'aleix {n}/{TOTAL}: ya enviado ({marca.read_text().strip()}). No se repite.')
            continue
        msg = construir(asunto, cuerpo, ficheros)
        with smtplib.SMTP_SSL('smtp.zoho.eu', 465, timeout=300) as s:
            s.login(USUARIO, clave)
            s.send_message(msg)
        log(f'aleix {n}/{TOTAL}: enviado a {PARA} «{asunto}» ({peso:.1f} MB) {msg["Message-ID"]}')
        marca.write_text(f'{datetime.datetime.now():%Y-%m-%d %H:%M} {msg["Message-ID"]}\n')
        guardar_en_enviados(clave, msg)

if __name__ == '__main__':
    main()
