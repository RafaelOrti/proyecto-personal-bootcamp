#!/usr/bin/env python3
"""Envía un correo desde info@codeintime.com por SMTP de Zoho a partir de un
fichero de texto con cabeceras «Para:» y «Asunto:» (y, opcionalmente, «Cc:»,
«En-respuesta-a:» con el Message-ID del correo que se contesta, para que quede en
el mismo hilo, y «Adjunto:» con rutas separadas por «;», relativas al fichero)
y, tras una línea en blanco, el cuerpo. Se usa con un temporizador de systemd para envíos programados.

    python3 enviar_programado.py fichero.txt          # envía
    python3 enviar_programado.py fichero.txt --probar # solo comprueba acceso y muestra el correo

No envía dos veces: al terminar deja fichero.txt.enviado con fecha y Message-ID.
Si Zoho no guarda la copia en «Sent», la añade por IMAP.
"""
import sys, pathlib, smtplib, imaplib, time, datetime, mimetypes
from email.message import EmailMessage
from email.utils import make_msgid, formatdate

USUARIO = 'info@codeintime.com'
REMITENTE = 'Codeintime <info@codeintime.com>'
CLAVE = pathlib.Path.home() / '.secrets' / 'zoho_smtp_info'
REGISTRO = pathlib.Path(__file__).with_name('envios.log')

def log(texto):
    linea = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {texto}"
    print(linea)
    with REGISTRO.open('a', encoding='utf-8') as f:
        f.write(linea + '\n')

def leer(ruta):
    cabeceras, cuerpo = {}, []
    lineas = ruta.read_text(encoding='utf-8').splitlines()
    while lineas and lineas[0].strip():
        clave, _, valor = lineas.pop(0).partition(':')
        cabeceras[clave.strip().lower()] = valor.strip()
    cuerpo = '\n'.join(lineas).strip('\n') + '\n'
    if 'para' not in cabeceras or 'asunto' not in cabeceras:
        sys.exit('El fichero necesita las cabeceras «Para:» y «Asunto:».')
    return cabeceras, cuerpo

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ruta = pathlib.Path(sys.argv[1])
    probar = '--probar' in sys.argv
    marca = ruta.with_suffix(ruta.suffix + '.enviado')
    if marca.exists() and not probar:
        log(f'{ruta.name}: ya se envió ({marca.read_text().strip()}). No se repite.')
        return
    cab, cuerpo = leer(ruta)
    msg = EmailMessage()
    msg['From'] = REMITENTE
    msg['To'] = cab['para']
    msg['Subject'] = cab['asunto']
    if cab.get('cc'):
        msg['Cc'] = cab['cc']
    if cab.get('en-respuesta-a'):
        msg['In-Reply-To'] = cab['en-respuesta-a']
        msg['References'] = cab['en-respuesta-a']
    msg['Date'] = formatdate(localtime=True)
    msg['Message-ID'] = make_msgid(domain='codeintime.com')
    msg.set_content(cuerpo, charset='utf-8')
    for adj in [a.strip() for a in cab.get('adjunto', '').split(';') if a.strip()]:
        f = (ruta.parent / adj).resolve()
        if not f.exists():
            sys.exit(f'No existe el adjunto {f}')
        tipo, _ = mimetypes.guess_type(f.name)
        maintype, subtype = (tipo or 'application/octet-stream').split('/', 1)
        msg.add_attachment(f.read_bytes(), maintype=maintype, subtype=subtype, filename=f.name)

    clave = CLAVE.read_text().strip()
    if probar:
        with smtplib.SMTP_SSL('smtp.zoho.eu', 465, timeout=30) as s:
            s.login(USUARIO, clave)
        print('Acceso SMTP correcto. Correo que se enviaría:\n')
        print(msg.as_string())
        return

    with smtplib.SMTP_SSL('smtp.zoho.eu', 465, timeout=30) as s:
        s.login(USUARIO, clave)
        s.send_message(msg)
    log(f'{ruta.name}: enviado a {cab["para"]} «{cab["asunto"]}» {msg["Message-ID"]}')
    marca.write_text(f'{datetime.datetime.now():%Y-%m-%d %H:%M} {msg["Message-ID"]}\n')

    # Copia en Enviados: Zoho suele guardarla sola; si no está, se añade.
    try:
        time.sleep(20)
        m = imaplib.IMAP4_SSL('imappro.zoho.eu', 993)
        m.login(USUARIO, clave)
        m.select('"Sent"', readonly=True)
        typ, datos = m.search(None, 'HEADER', 'Message-ID', msg['Message-ID'])
        if not datos[0].split():
            m.select('"Sent"')
            m.append('"Sent"', '\\Seen', imaplib.Time2Internaldate(time.time()), msg.as_bytes())
            log(f'{ruta.name}: copia añadida a Enviados por IMAP.')
        else:
            log(f'{ruta.name}: la copia ya estaba en Enviados.')
        m.logout()
    except Exception as e:
        log(f'{ruta.name}: no se pudo comprobar Enviados ({type(e).__name__}: {e}).')

if __name__ == '__main__':
    main()
