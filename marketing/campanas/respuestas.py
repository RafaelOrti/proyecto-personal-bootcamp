#!/usr/bin/env python3
"""
Lee los buzones por IMAP y separa el grano de la paja.

    python3 respuestas.py            # revisa, actualiza respondidos.txt y avisa
    python3 respuestas.py --verbose  # además explica los errores de conexión

Qué hace con cada correo que entra:

  RESPUESTA  el remitente está en la lista de gente a la que hemos escrito.
             Va a respondidos.txt (deja de recibir seguimientos) y se avisa.
  AUTO       respuesta automática de vacaciones o acuse de recibo. No cuenta
             como respuesta: esa persona no ha leído nada, sigue en la cola.
  REBOTE     la dirección no existe. Se propone darla de baja.
  IGNORADO   todo lo demás: Zoho, LinkedIn, spam, candidaturas, la web...

Antes de tener IMAP esto se hacía a ojo en el webmail. La versión anterior
metía en respondidos.txt a cualquiera que escribiese al buzón, así que bastaba
un correo de LinkedIn para ensuciar la lista. Ahora solo cuenta quien está en
remitentes.log, es decir, alguien a quien de verdad le escribimos.
"""

import argparse
import email
import imaplib
import pathlib
import re
import ssl
import sys
from datetime import date, datetime, timedelta
from email.header import decode_header, make_header
from email.utils import parseaddr

BASE = pathlib.Path(__file__).parent
ARCHIVO = BASE / 'respondidos.txt'
BAJAS = BASE / 'bajas.txt'
REMITENTES_LOG = BASE / 'remitentes.log'
CAMPANAS = BASE / 'c'

SERVIDOR = 'imappro.zoho.eu'

# Buzones a revisar, cada uno con su contraseña. info@ tiene la suya propia:
# usar la de rafael.oriol@ para los dos era el motivo de que fallara la mitad.
CUENTAS = [
    ('rafael.oriol@codeintime.com', pathlib.Path.home() / '.secrets' / 'zoho_smtp'),
    ('info@codeintime.com', pathlib.Path.home() / '.secrets' / 'zoho_web_info'),
]

# Cuántos días atrás mirar. Las campañas empezaron a mediados de septiembre.
DIAS_ATRAS = 30

MARCAS_AUTO = (
    'out of office', 'fuera de la oficina', 'ausencia', 'vacaciones',
    'respuesta automática', 'respuesta automatica', 'mensaje automático',
    'mensaje automatico', 'automatic reply', 'auto-reply', 'autoreply',
    'acuse de recibo', 'confirmación de recepción',
)
MARCAS_REBOTE = (
    'undeliver', 'returned to sender', 'delivery status notification',
    'mail delivery failed', 'no se ha entregado', 'devuelto al remitente',
)
RE_CORREO = re.compile(r'[\w\.\-\+]+@[\w\-]+\.[\w\.\-]+')


GENERICOS = {'gmail.com', 'hotmail.com', 'outlook.com', 'outlook.es', 'yahoo.com',
             'yahoo.es', 'icloud.com', 'live.com', 'telefonica.net', 'me.com',
             'protonmail.com', 'gmx.com', 'aol.com', 'msn.com'}


def _clave(ruta):
    """La contraseña del archivo, tolerando el formato CLAVE=valor."""
    lineas = [l for l in ruta.read_text(encoding='utf-8').strip().splitlines() if l.strip()]
    valor = lineas[-1].strip()
    if '=' in valor and ' ' not in valor.split('=', 1)[0]:
        valor = valor.split('=', 1)[1].strip().strip('"\'')
    return valor


def _texto(valor):
    try:
        return str(make_header(decode_header(valor or '')))
    except Exception:
        return valor or ''


def del_archivo():
    if not ARCHIVO.exists():
        return set()
    return {l.strip().lower() for l in ARCHIVO.read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')}


def de_baja():
    if not BAJAS.exists():
        return set()
    return {l.strip().lower() for l in BAJAS.read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')}


def escritos():
    """Direcciones a las que hemos enviado algo alguna vez.

    remitentes.log es la fuente buena (fecha, buzón, destino). Se completa con
    los enviados.log de cada campaña por si hay envíos anteriores a ese log.
    """
    destinos = set()
    if REMITENTES_LOG.exists():
        for linea in REMITENTES_LOG.read_text(encoding='utf-8').splitlines():
            partes = linea.split('\t')
            if len(partes) >= 3 and '@' in partes[2]:
                destinos.add(partes[2].strip().lower())
    if CAMPANAS.exists():
        for log in CAMPANAS.glob('*/enviados.log'):
            for linea in log.read_text(encoding='utf-8').splitlines():
                partes = linea.split('\t')
                if len(partes) >= 2 and '@' in partes[1]:
                    destinos.add(partes[1].strip().lower())
    return destinos


def indice_por_dominio(destinos):
    """dominio -> dirección a la que escribimos, para reconocer al compañero
    que contesta desde otra cuenta de la misma empresa. Los proveedores de
    correo genéricos quedan fuera: ahí un dominio no identifica a nadie."""
    indice = {}
    for d in destinos:
        dominio = d.rsplit('@', 1)[-1]
        if dominio not in GENERICOS:
            indice.setdefault(dominio, d)
    return indice


def _clasifica(remitente, asunto, cabeceras):
    de = (remitente or '').lower()
    asu = (asunto or '').lower()
    if 'mailer-daemon' in de or 'postmaster' in de or any(m in asu for m in MARCAS_REBOTE):
        return 'REBOTE'
    if cabeceras.get('Auto-Submitted', '').lower().startswith('auto') \
            or cabeceras.get('X-Autoreply') or cabeceras.get('X-Autorespond'):
        return 'AUTO'
    if any(m in asu for m in MARCAS_AUTO):
        return 'AUTO'
    return None


def revisar(verbose=False):
    """Recorre los buzones y devuelve (respuestas, autos, rebotes, ok).

    ok es False si no se pudo conectar a ningún buzón: en ese caso el enviador
    no debe fiarse y no manda seguimientos.
    """
    destinos = escritos()
    por_dominio = indice_por_dominio(destinos)
    respuestas, autos, rebotes = {}, {}, set()
    alguna_ok = False
    desde = (datetime.now() - timedelta(days=DIAS_ATRAS)).strftime('%d-%b-%Y')

    for usuario, ruta_clave in CUENTAS:
        if not ruta_clave.exists():
            if verbose:
                print(f'  {usuario}: falta {ruta_clave}', file=sys.stderr)
            continue
        try:
            m = imaplib.IMAP4_SSL(SERVIDOR, 993, ssl_context=ssl.create_default_context(),
                                  timeout=30)
            m.login(usuario, _clave(ruta_clave))
        except Exception as e:
            if verbose:
                print(f'  {usuario}: {type(e).__name__}: {str(e)[:120]}', file=sys.stderr)
            continue
        alguna_ok = True

        for carpeta in ('INBOX', 'Spam'):
            try:
                if m.select(carpeta, readonly=True)[0] != 'OK':
                    continue
                typ, datos = m.search(None, f'(SINCE {desde})')
                ids = datos[0].split()
                for ident in ids:
                    typ, res = m.fetch(ident, '(BODY.PEEK[])')
                    if not res or not res[0] or not isinstance(res[0], tuple):
                        continue
                    msg = email.message_from_bytes(res[0][1])
                    remitente = parseaddr(msg.get('From', ''))[1].strip().lower()
                    asunto = _texto(msg.get('Subject'))
                    fecha = _texto(msg.get('Date'))[:25]
                    tipo = _clasifica(msg.get('From', ''), asunto, msg)

                    if tipo == 'REBOTE':
                        cuerpo = ''
                        for parte in msg.walk():
                            if parte.get_content_type() in ('text/plain', 'message/delivery-status'):
                                try:
                                    cuerpo += parte.get_payload(decode=True).decode('utf-8', 'ignore')
                                except Exception:
                                    pass
                        for direccion in RE_CORREO.findall(cuerpo):
                            direccion = direccion.lower()
                            if 'codeintime' in direccion or 'zoho' in direccion:
                                continue
                            if direccion in destinos:
                                rebotes.add(direccion)
                        continue

                    if not remitente or 'codeintime.com' in remitente:
                        continue
                    if remitente not in destinos:
                        # Puede haber contestado un compañero desde otra
                        # dirección de la misma empresa (nos pasó con CREAMA:
                        # escribimos a una dirección y contestó otra persona).
                        # Sin esto, el seguimiento le seguiría llegando a la
                        # dirección original como si nadie hubiera respondido.
                        original = por_dominio.get(remitente.rsplit('@', 1)[-1])
                        if not original:
                            continue   # no le escribimos nosotros: no es respuesta
                        remitente = original

                    if tipo == 'AUTO':
                        autos.setdefault(remitente, (fecha, asunto))
                    else:
                        respuestas.setdefault(remitente, (fecha, asunto, usuario))
            except Exception:
                continue
        try:
            m.logout()
        except Exception:
            pass

    return respuestas, autos, rebotes, alguna_ok


def quien_respondio(verbose=False):
    """Direcciones que han respondido de verdad. None si no se pudo consultar.

    Escribe respondidos.txt, lo que además actualiza su fecha y sirve al
    enviador como prueba de que los buzones están revisados al día.
    """
    manual = del_archivo()
    respuestas, _autos, _rebotes, ok = revisar(verbose)
    if not ok:
        return manual if ARCHIVO.exists() else None
    todos = set(respuestas) | manual
    cabecera = ('# Direcciones que ya han respondido: no reciben seguimientos.\n'
                '# Lo actualiza respuestas.py por IMAP; se puede añadir a mano.\n')
    ARCHIVO.write_text(cabecera + '\n'.join(sorted(todos)) + '\n', encoding='utf-8')
    return todos


def imap_disponible():
    """True si se pudo entrar en algún buzón."""
    return revisar()[3]


def dias_desde_revision():
    """Días desde la última revisión de los buzones."""
    if not ARCHIVO.exists():
        return None
    return (date.today() - date.fromtimestamp(ARCHIVO.stat().st_mtime)).days


def main():
    ap = argparse.ArgumentParser(description='Revisa los buzones por IMAP.')
    ap.add_argument('--verbose', action='store_true', help='explica los fallos de conexión')
    ap.add_argument('--dar-de-baja', action='store_true',
                    help='añade las direcciones rebotadas a bajas.txt')
    args = ap.parse_args()

    respuestas, autos, rebotes, ok = revisar(args.verbose)
    if not ok:
        print('No se pudo entrar en ningún buzón por IMAP.')
        print('Comprueba las contraseñas de ~/.secrets y que IMAP siga activo en Zoho.')
        sys.exit(1)

    manual = del_archivo()
    todos = set(respuestas) | manual
    cabecera = ('# Direcciones que ya han respondido: no reciben seguimientos.\n'
                '# Lo actualiza respuestas.py por IMAP; se puede añadir a mano.\n')
    ARCHIVO.write_text(cabecera + '\n'.join(sorted(todos)) + '\n', encoding='utf-8')

    if respuestas:
        print(f'*** {len(respuestas)} RESPUESTA(S) DE CAMPAÑA ***')
        for direccion, (fecha, asunto, buzon) in sorted(respuestas.items()):
            print(f'  {direccion}')
            print(f'      {fecha} · llegó a {buzon}')
            print(f'      «{asunto}»')
        print()
    else:
        print('Sin respuestas nuevas de campaña.')

    if autos:
        print(f'{len(autos)} respuesta(s) automática(s) (no cuentan, siguen en la cola):')
        for direccion, (fecha, asunto) in sorted(autos.items()):
            print(f'  {direccion} · {asunto[:60]}')
        print()

    nuevos = sorted(rebotes - de_baja())
    if nuevos:
        print(f'{len(nuevos)} dirección(es) rebotada(s) que no existen:')
        for direccion in nuevos:
            print(f'  {direccion}')
        if args.dar_de_baja:
            with BAJAS.open('a', encoding='utf-8') as f:
                for direccion in nuevos:
                    f.write(direccion + '\n')
            print(f'  -> añadidas a bajas.txt')
        else:
            print('  Para darlas de baja: python3 respuestas.py --dar-de-baja')
        print()

    print(f'{len(todos)} direcciones marcadas como respondidas en total.')


if __name__ == '__main__':
    main()
