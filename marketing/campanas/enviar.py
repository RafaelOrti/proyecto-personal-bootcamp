#!/usr/bin/env python3
"""
Envío de campañas en frío — Codeintime.

Por defecto NO envía nada: hay que pasar --enviar de forma explícita.

    python3 enviar.py --lista                        # qué campañas hay y su estado
    python3 enviar.py -c verifactu                   # simulacro
    python3 enviar.py -c verifactu --enviar          # envía de verdad

IMPORTANTE — el cupo diario es del BUZÓN, no de cada campaña.
Todas las campañas salen desde rafael.oriol@codeintime.com, así que comparten
un único tope al día. Si mandas 5 de cinco campañas distintas son 25 correos
desde el mismo remitente y te cargas el calentamiento. El script lo controla
solo: lleva la cuenta de lo enviado hoy sumando TODAS las campañas.

Cada campaña vive en c/<nombre>/ con:
    plantilla.txt   una o varias líneas "Asunto: ..." y debajo el cuerpo
    lista.csv       nombre,empresa,email
    enviados.log    lo genera el script; permite parar y reanudar

bajas.txt es GLOBAL: quien esté ahí no recibe nada de ninguna campaña, nunca.
"""

import argparse
import csv
import pathlib
import random
import re
import smtplib
import ssl
import subprocess
import sys
import time
from datetime import datetime, date, timedelta
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

import respuestas

BASE = pathlib.Path(__file__).parent
CAMPANAS = BASE / 'c'
CLAVE = pathlib.Path.home() / '.secrets' / 'zoho_smtp'

REMITENTE = 'Rafael Orti <rafael.oriol@codeintime.com>'
USUARIO_SMTP = 'rafael.oriol@codeintime.com'
RESPUESTAS_A = 'info@codeintime.com'

# Buzones desde los que se envía. Cada uno tiene su propio cupo diario y su
# propio calentamiento; los seguimientos salen del mismo buzón que el primer
# contacto. El 19-sep-2026 se añadió info@ para doblar el ritmo (589 correos a
# 10/día eran dos meses).
#
# 24-sep-2026: info@ QUEDA FUERA DEL ENVÍO EN FRÍO. Dos motivos:
#   1. Es el buzón donde entran los leads del formulario de la web y las
#      respuestas de las campañas. Si se quema, no se pierde una campaña: se
#      pierden los clientes que sí nos buscan.
#   2. Las direcciones genéricas (info@, ventas@, contacto@) reciben entre 2 y
#      5 veces más quejas de spam que una dirección con nombre y apellido, así
#      que además convierten peor.
# Si hiciera falta más volumen, la salida NO es reactivar info@: es crear otro
# buzón con nombre de persona (rafa@, r.oriol@...) o un dominio secundario.
#
# 25-sep-2026: la política de uso de Zoho Mail PROHÍBE el correo promocional y
# masivo, así que el frío no puede salir de Zoho (de ahí el 550 5.4.6 que no se
# levanta). Cada buzón lleva ahora su propio servidor SMTP para poder añadir
# buzones de otro proveedor (Google Workspace en un dominio secundario) sin
# tocar el código: basta con añadir una entrada aquí y su archivo de clave.
# Las respuestas siguen llegando a info@ por el Reply-To, y las lee
# respuestas.py por IMAP en Zoho.
#
# 29-sep-2026: Rafa decide no comprar dominio ni buzones nuevos: se trabaja solo
# con Zoho. Eso obliga a enviar POCO y ESPACIADO, carta a carta, que es lo que
# Zoho tolera (info@ mandó 3-4 al día del 22 al 24 de septiembre sin bloqueo;
# rafael.oriol@ cayó al mandar 10 en 35 minutos). Por eso:
#   - info@ vuelve a enviar, con tope de 4 al día y 50-80 min entre correos (los dos buzones se turnan: ~2 h por buzón).
#     Un bloqueo de SALIDA no impide recibir: los leads siguen entrando.
#   - rafael.oriol@ queda en pausa ('pausado') para que su bloqueo caduque. Cada
#     intento lo renovaba. Se quita la pausa tras pasar por mail.zoho.eu/UnblockMe.
# 'tope_max' y 'esperas' mandan sobre la tabla CALENTAMIENTO para ese buzón.
BUZONES = [
    {'usuario': 'rafael.oriol@codeintime.com',
     'remitente': 'Rafael Orti <rafael.oriol@codeintime.com>',
     'clave': pathlib.Path.home() / '.secrets' / 'zoho_smtp',
     'smtp': ('smtp.zoho.eu', 465),
     # 29-sep-2026: UnblockMe dice "no blocks" y un envío de prueba sale bien.
     # Vuelve con los mismos límites que info@. NUNCA tandas: fue lo que lo tumbó.
     'tope_max': 4,
     'esperas': (50 * 60, 80 * 60)},
    {'usuario': 'info@codeintime.com',
     'remitente': 'Rafael Orti <info@codeintime.com>',
     'clave': pathlib.Path.home() / '.secrets' / 'zoho_smtp_info',
     'smtp': ('smtp.zoho.eu', 465),
     'tope_max': 4,
     'esperas': (50 * 60, 80 * 60)},
    # Plantilla para los buzones del dominio secundario (Google Workspace):
    # {'usuario': 'rafael@DOMINIO-SECUNDARIO',
    #  'remitente': 'Rafael Orti <rafael@DOMINIO-SECUNDARIO>',
    #  'clave': pathlib.Path.home() / '.secrets' / 'gws_rafael',
    #  'smtp': ('smtp.gmail.com', 465)},
]
REMITENTES_LOG = BASE / 'remitentes.log'   # fecha hora<TAB>usuario<TAB>destino
SERVIDOR, PUERTO = 'smtp.zoho.eu', 465     # por defecto, si un buzón no trae 'smtp'

# Calentamiento POR BUZÓN: tope diario y espera entre envíos.
# El 22-sep-2026 Zoho bloqueó rafael.oriol@ ("550 5.4.6 Unusual sending activity")
# tras 10 correos en 35 minutos. Zoho Free no está pensado para esto: lo que
# tolera es poco volumen repartido a lo largo del día, no tandas. Por eso los
# topes son bajos y las esperas largas (el proceso arranca a las 8 y va soltando
# correos hasta las 18). Subir esto sin cambiar de proveedor vuelve a bloquear.
CALENTAMIENTO = {
    1: (5,  (25 * 60, 45 * 60)),
    2: (8,  (30 * 60, 55 * 60)),
    3: (10, (30 * 60, 60 * 60)),
    4: (12, (30 * 60, 60 * 60)),
}
BLOQUEOS_LOG = BASE / 'bloqueos.log'   # fecha<TAB>usuario<TAB>motivo: buzón frenado por Zoho ese día

HORA_INICIO, HORA_FIN = 8, 18
DIAS_BUENOS = {0, 1, 2, 3}  # lunes a jueves (el viernes convierte mal)


def campanas_existentes():
    return sorted(d.name for d in CAMPANAS.iterdir() if d.is_dir())


# Secuencia: días laborables que deben pasar antes de cada seguimiento.
SEGUIMIENTOS = [('seguimiento-1.txt', 4), ('seguimiento-2.txt', 10)]

# Los seguimientos solo salen si los buzones están revisados al día: mandar un
# "te escribo por si no lo viste" a quien ya contestó queda fatal.
# Desde el 24-sep-2026 esa revisión la hace sola respuestas.py por IMAP (timer
# revisar-buzon, lun-vie 9:30), así que este candado ya no frena nada salvo que
# el IMAP se caiga, que es justo cuando debe frenar.
REVISION_MAX_DIAS = 4


def leer_log(ruta):
    """Devuelve [(fecha, email, toque)] de un enviados.log.

    Formato: fecha<TAB>email<TAB>toque. Las líneas antiguas sin toque se tratan
    como toque 1.
    """
    if not ruta.exists():
        return []
    filas = []
    for linea in ruta.read_text(encoding='utf-8').splitlines():
        partes = linea.split('\t')
        if len(partes) >= 2:
            toque = int(partes[2]) if len(partes) > 2 and partes[2].strip().isdigit() else 1
            filas.append((partes[0].strip()[:10], partes[1].strip().lower(), toque))
    return filas


def dias_laborables(desde, hasta):
    d, n = desde, 0
    while d < hasta:
        d += timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def seguimientos_pendientes(campana, respondieron):
    """Quién toca que reciba el siguiente toque de la secuencia.

    Devuelve [(email, nº de toque, archivo de plantilla)]. Si no se sabe quién
    ha respondido (respondieron is None) devuelve lista vacía: más vale perder
    un seguimiento que escribir otra vez a quien ya contestó.
    """
    if respondieron is None:
        return []

    dir_campana = CAMPANAS / campana
    historial = leer_log(dir_campana / 'enviados.log')
    if not historial:
        return []

    ultimo = {}
    for fecha, email, toque in historial:
        anterior = ultimo.get(email)
        if not anterior or toque >= anterior[1]:
            ultimo[email] = (fecha, toque)

    hoy = date.today()
    pendientes = []
    for email, (fecha, toque) in ultimo.items():
        if email in respondieron or toque > len(SEGUIMIENTOS):
            continue
        archivo, espera = SEGUIMIENTOS[toque - 1]
        if not (dir_campana / archivo).exists():
            continue
        try:
            enviado = date.fromisoformat(fecha)
        except ValueError:
            continue
        if dias_laborables(enviado, hoy) >= espera:
            pendientes.append((email, toque + 1, archivo))
    return pendientes


def leer_remitentes():
    """[(fecha, usuario, destino)] de remitentes.log."""
    if not REMITENTES_LOG.exists():
        return []
    filas = []
    for linea in REMITENTES_LOG.read_text(encoding='utf-8').splitlines():
        p = linea.split('\t')
        if len(p) >= 3:
            filas.append((p[0][:10], p[1].strip().lower(), p[2].strip().lower()))
    return filas


def enviados_hoy_buzon(usuario):
    hoy = date.today().isoformat()
    n = sum(1 for f, u, _d in leer_remitentes() if f == hoy and u == usuario)
    if usuario == USUARIO_SMTP and not REMITENTES_LOG.exists():
        n = enviados_hoy()   # antes del log de remitentes todo salía de este buzón
    return n


def semana_buzon(usuario):
    """Semana de calentamiento de UN buzón, contada desde su primer envío."""
    fechas = [f for f, u, _d in leer_remitentes() if u == usuario]
    if usuario == USUARIO_SMTP:
        fechas += [f for d in CAMPANAS.iterdir() if d.is_dir()
                   for f, _, _t in leer_log(d / 'enviados.log')]
    if not fechas:
        return 1
    primero = date.fromisoformat(min(fechas))
    lunes_primero = primero - timedelta(days=primero.weekday())
    lunes_hoy = date.today() - timedelta(days=date.today().weekday())
    return min(4, 1 + (lunes_hoy - lunes_primero).days // 7)


def bloqueado_hoy(usuario):
    hoy = date.today().isoformat()
    if not BLOQUEOS_LOG.exists():
        return False
    return any(l.startswith(hoy) and usuario in l for l in BLOQUEOS_LOG.read_text().splitlines())


def anotar_bloqueo(usuario, motivo):
    with BLOQUEOS_LOG.open('a', encoding='utf-8') as f:
        f.write(f'{datetime.now():%Y-%m-%d %H:%M}\t{usuario}\t{motivo[:160]}\n')


def buzon_de(destino):
    """Buzón que ya escribió a este destino (para que el seguimiento salga del mismo)."""
    destino = destino.strip().lower()
    for f, u, d in reversed(leer_remitentes()):
        if d == destino:
            return next((b for b in BUZONES if b['usuario'] == u), None)
    if any(destino == e for dd in CAMPANAS.iterdir() if dd.is_dir()
           for _, e, _t in leer_log(dd / 'enviados.log')):
        return BUZONES[0]   # envíos anteriores al log de remitentes
    return None


def semana_actual():
    """Semana de calentamiento del buzón: 1 la semana natural del primer envío,
    2 la siguiente, etc., con tope en 4. Así el cupo sube solo sin tocar el timer."""
    fechas = [f for d in CAMPANAS.iterdir() if d.is_dir()
              for f, _, _t in leer_log(d / 'enviados.log')]
    if not fechas:
        return 1
    primero = date.fromisoformat(min(fechas))
    lunes_primero = primero - timedelta(days=primero.weekday())
    lunes_hoy = date.today() - timedelta(days=date.today().weekday())
    return min(4, 1 + (lunes_hoy - lunes_primero).days // 7)


def enviados_hoy():
    """Cuenta los correos ya enviados hoy sumando TODAS las campañas."""
    hoy = date.today().isoformat()
    return sum(1 for d in CAMPANAS.iterdir() if d.is_dir()
               for f, _, _t in leer_log(d / 'enviados.log') if f == hoy)


def todos_los_contactados():
    """Emails ya escritos en cualquier campaña + bajas globales."""
    fuera = set()
    for d in CAMPANAS.iterdir():
        if d.is_dir():
            fuera.update(e for _, e, _t in leer_log(d / 'enviados.log'))
    bajas = BASE / 'bajas.txt'
    if bajas.exists():
        for linea in bajas.read_text(encoding='utf-8').splitlines():
            linea = linea.strip()
            if linea and not linea.startswith('#'):
                fuera.add(linea.lower())
    return fuera


def personalizar(texto, contacto):
    """Sustituye {empresa} y {nombre} por los datos del contacto.

    Los bloques ((si empresa: ... )) desaparecen enteros cuando el dato falta,
    de modo que la frase sigue teniendo sentido sin él y nunca sale un correo
    con un hueco a medio rellenar. Lo que quede sin sustituir lo caza la guarda
    de más abajo, que aborta el envío."""
    empresa = (contacto.get('empresa') or '').strip()
    nombre = (contacto.get('nombre') or '').strip()

    def bloque(m):
        campo, dentro = m.group(1), m.group(2)
        valor = {'empresa': empresa, 'nombre': nombre}.get(campo, '')
        return dentro if valor else ''

    texto = re.sub(r'\(\(si (empresa|nombre):(.*?)\)\)', bloque, texto, flags=re.S)
    return texto.replace('{empresa}', empresa).replace('{nombre}', nombre)


def cargar_plantilla(campana):
    ruta = CAMPANAS / campana / 'plantilla.txt'
    if not ruta.exists():
        sys.exit(f'Falta {ruta}')
    lineas = ruta.read_text(encoding='utf-8').splitlines()
    asuntos = []
    while lineas and lineas[0].lower().startswith('asunto:'):
        asuntos.append(lineas.pop(0).split(':', 1)[1].strip())
    if not asuntos:
        sys.exit(f'{ruta} debe empezar por al menos una línea "Asunto: ..."')
    return asuntos, '\n'.join(lineas).strip() + '\n'


def cargar_lista(campana):
    ruta = CAMPANAS / campana / 'lista.csv'
    if not ruta.exists():
        return []
    with ruta.open(encoding='utf-8') as f:
        return [r for r in csv.DictReader(f) if r.get('email', '').strip()]


def esperar_red(minutos=10):
    """El timer dispara al encender el portátil y a veces aún no hay DNS. Si se
    comprueban dominios sin red, todos parecen inexistentes y no se envía nada
    (pasó el 17-sep-2026). Espera hasta que resuelva un dominio conocido."""
    limite = time.time() + minutos * 60
    while time.time() < limite:
        try:
            r = subprocess.run(['dig', '+short', 'MX', 'zoho.com'],
                               capture_output=True, text=True, timeout=10)
            if r.stdout.strip():
                return True
        except Exception:
            pass
        print('  sin red todavía, espero 30 s...', flush=True)
        time.sleep(30)
    return False


def tiene_mx(email):
    """Los rebotes duros queman la reputación más rápido que nada. Filtrar antes."""
    dominio = email.rsplit('@', 1)[-1].strip().lower()
    for tipo in ('MX', 'A'):
        try:
            r = subprocess.run(['dig', '+short', tipo, dominio],
                               capture_output=True, text=True, timeout=10)
            if r.stdout.strip():
                return True
        except Exception:
            return True
    return False


def mostrar_estado():
    hoy = enviados_hoy()
    print(f'Enviados hoy desde el buzón: {hoy}\n')
    print(f'{"campaña":28} {"lista":>6} {"enviados":>9} {"pendientes":>11}')
    print('-' * 58)
    fuera = todos_los_contactados()
    for nombre in campanas_existentes():
        lista = cargar_lista(nombre)
        env = len(leer_log(CAMPANAS / nombre / 'enviados.log'))
        pend = sum(1 for c in lista if c['email'].strip().lower() not in fuera)
        aviso = '' if lista else '  (falta lista.csv)'
        print(f'{nombre:28} {len(lista):>6} {env:>9} {pend:>11}{aviso}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-c', '--campana', help='nombre de la carpeta en c/')
    ap.add_argument('--auto', action='store_true',
                    help='elige campaña sola: la que menos se ha enviado con lista pendiente')
    ap.add_argument('--lista', action='store_true', help='ver campañas y estado')
    ap.add_argument('--semana', type=int, default=None, choices=[1, 2, 3, 4],
                    help='semana de calentamiento; si no se indica, se calcula desde el primer envío')
    ap.add_argument('--max', type=int, help='tope para esta ejecución')
    ap.add_argument('--enviar', action='store_true', help='enviar de verdad')
    ap.add_argument('--ignorar-horario', action='store_true')
    args = ap.parse_args()
    args.semana_forzada = args.semana is not None
    if args.semana is None:
        args.semana = semana_actual()

    if args.auto and not args.campana:
        # Rotación: la campaña con pendientes que menos correos lleva enviados.
        # Así ninguna se queda parada y no se agota una antes de empezar otra.
        fuera = todos_los_contactados()
        candidatas = []
        for nombre in campanas_existentes():
            pend = sum(1 for c in cargar_lista(nombre)
                       if c['email'].strip().lower() not in fuera)
            if pend:
                candidatas.append((len(leer_log(CAMPANAS / nombre / 'enviados.log')),
                                   nombre))
        if not candidatas:
            print('Nada que enviar: ninguna campaña tiene destinatarios pendientes.')
            return
        args.campana = min(candidatas)[1]
        print(f'Modo automático: elegida "{args.campana}"\n')

    if args.lista or not args.campana:
        mostrar_estado()
        if not args.campana:
            print(f'\nCampañas: {", ".join(campanas_existentes())}')
            print('Uso: python3 enviar.py -c <campaña> [--enviar]')
            print('     python3 enviar.py --auto --enviar    (elige campaña sola)')
        return

    if args.campana not in campanas_existentes():
        sys.exit(f'No existe "{args.campana}". Hay: {", ".join(campanas_existentes())}')

    asuntos, cuerpo_base = cargar_plantilla(args.campana)
    fuera = todos_los_contactados()

    # Los seguimientos van primero: un contacto ya tocado vale más que uno nuevo.
    respondieron = respuestas.quien_respondio()
    if respondieron is not None and not respuestas.imap_disponible():
        # Sin IMAP, respondidos.txt lo mantiene una persona mirando el webmail.
        # Si nadie lo ha revisado en los últimos días, no hay garantía de que
        # esté al día: mejor no mandar seguimientos que escribir a quien contestó.
        dias = respuestas.dias_desde_revision()
        if dias is None or dias > REVISION_MAX_DIAS:
            print(f'Aviso: respondidos.txt lleva {dias} días sin revisar (máx. {REVISION_MAX_DIAS}).')
            print('       Revisa info@ y rafael.oriol@ en el webmail y ejecuta ./revisado.')
            respondieron = None
    if respondieron is None:
        print('Aviso: no se puede saber quién ha respondido (IMAP desactivado).')
        print('       No se envían seguimientos, solo primeros contactos.\n')
    seguir = seguimientos_pendientes(args.campana, respondieron)

    nuevos = [c for c in cargar_lista(args.campana)
              if c['email'].strip().lower() not in fuera]

    if not seguir and not nuevos:
        print(f'{args.campana}: no hay nada pendiente.')
        print(f'Rellena c/{args.campana}/lista.csv (columna email)')
        return

    # Cupo del buzón, compartido por todas las campañas.
    # Cada buzón tiene su semana de calentamiento y su cupo; el total es la suma.
    cupos = {}
    for b in BUZONES:
        sem = args.semana if args.semana_forzada else semana_buzon(b['usuario'])
        tope_b, esperas_b = CALENTAMIENTO[sem]
        tope_b = min(tope_b, b.get('tope_max', tope_b))
        esperas_b = b.get('esperas', esperas_b)
        cupos[b['usuario']] = {'semana': sem, 'tope': tope_b,
                               'ya': enviados_hoy_buzon(b['usuario']), 'esperas': esperas_b}
        if b.get('pausado'):
            cupos[b['usuario']]['ya'] = tope_b
            print(f'Aviso: {b["usuario"]} está en pausa; no se envía desde él.')
        elif bloqueado_hoy(b['usuario']):
            cupos[b['usuario']]['ya'] = tope_b
            print(f'Aviso: {b["usuario"]} está frenado por Zoho hoy; no se envía desde él.')
    tope_dia = sum(c['tope'] for c in cupos.values())
    ya = sum(c['ya'] for c in cupos.values())
    activos = [cupos[b['usuario']] for b in BUZONES if not b.get('pausado')] or list(cupos.values())
    espera_min, espera_max = min(c['esperas'] for c in activos)
    margen = sum(max(0, c['tope'] - c['ya']) for c in cupos.values())
    if args.enviar and margen == 0:
        sys.exit(f'Cupo diario agotado: {ya}/{tope_dia} enviados hoy entre los '
                 f'{len(BUZONES)} buzones (sumando todas las campañas). Sigue mañana.')
    tope = min(margen, args.max) if args.max else margen
    if not args.enviar:
        tope = args.max or tope_dia

    # La tanda del dia: primero seguimientos, y se rellena con contactos nuevos.
    tanda = [{'email': e, 'toque': n, 'archivo': a} for e, n, a in seguir][:tope]

    if len(tanda) < tope and nuevos:
        print('Comprobando dominios de destino...')
        if not esperar_red():
            sys.exit('Sin red tras 10 minutos: no se envía nada hoy. Se reintenta en el próximo disparo.')
        validos, malos = [], []
        faltan = tope - len(tanda)
        # Se baja por la lista hasta llenar el cupo: una racha de dominios malos
        # al principio dejaba la tanda en 0 y la campaña no arrancaba nunca.
        for c in nuevos[:max(faltan * 2, 40)]:
            if len(validos) >= faltan:
                break
            (validos if tiene_mx(c['email']) else malos).append(c)
        if malos and not validos:
            sys.exit(f'Los {len(malos)} dominios comprobados fallan a la vez: parece un '
                     f'problema de red, no de los dominios. No se envía nada hoy.')
        if malos:
            print(f'  {len(malos)} descartados, dominio inexistente:')
            for c in malos:
                print(f'    - {c["email"]}')
        for c in validos[:tope - len(tanda)]:
            tanda.append({'email': c['email'].strip(), 'toque': 1, 'archivo': None})
    pendientes = tanda
    if seguir:
        print(f'  {min(len(seguir), tope)} seguimientos + '
              f'{len([x for x in tanda if x["toque"] == 1])} primeros contactos')
    print()

    ahora = datetime.now()
    if args.enviar and not args.ignorar_horario:
        if not (ahora.weekday() < 5 and HORA_INICIO <= ahora.hour < HORA_FIN):
            sys.exit(f'Fuera de horario ({ahora:%H:%M}, {ahora:%A}). De 8 a 18 entre '
                     f'semana, o --ignorar-horario.')
        if ahora.weekday() not in DIAS_BUENOS:
            if args.auto:
                # En automático no se fuerza: lunes y viernes no se envía y punto.
                print(f'Hoy es {ahora:%A}. En automático solo se envía martes-jueves.')
                return
            print(f'Aviso: hoy es {ahora:%A}. Martes-jueves funciona mejor.\n')

    print(f'Campaña   : {args.campana}')
    for u, c in cupos.items():
        print(f'Buzón {u}: semana {c["semana"]} · cupo {c["tope"]}/día · hoy {c["ya"]}')
    print(f'Total: cupo {tope_dia}/día · ya enviados hoy: {ya}')
    print(f'Esta tanda: {len(pendientes)}  · espera {espera_min//60}-{espera_max//60} min')
    print(f'Modo      : {"ENVÍO REAL" if args.enviar else "SIMULACRO"}\n')

    if not pendientes:
        return

    conexiones = {}

    def conectar(b):
        host, puerto = b.get('smtp', (SERVIDOR, PUERTO))
        srv = smtplib.SMTP_SSL(host, puerto, timeout=30,
                               context=ssl.create_default_context())
        srv.login(b['usuario'], b['clave'].read_text().strip())
        conexiones[b['usuario']] = srv
        return srv

    def elegir_buzon(destino, toque):
        """Seguimiento: el buzón que empezó. Nuevo: el que más cupo tenga hoy."""
        if toque > 1:
            b = buzon_de(destino)
            if b is not None and not b.get('pausado'):
                c = cupos[b['usuario']]
                return b if c['ya'] < c['tope'] else None
        libres = [(c['tope'] - c['ya'], b) for b in BUZONES
                  for c in [cupos[b['usuario']]] if c['ya'] < c['tope']]
        return max(libres, key=lambda x: x[0])[1] if libres else None

    registro = (CAMPANAS / args.campana / 'enviados.log').open('a', encoding='utf-8')
    registro_rem = REMITENTES_LOG.open('a', encoding='utf-8')
    try:
        for i, contacto in enumerate(pendientes, 1):
            destino = contacto['email'].strip()
            toque = contacto['toque']

            if contacto['archivo']:
                # Seguimiento: su propia plantilla, con el asunto encadenado al
                # correo anterior (Re:) para que caiga en el mismo hilo.
                lineas = (CAMPANAS / args.campana / contacto['archivo']).read_text(
                    encoding='utf-8').splitlines()
                asuntos_s = []
                while lineas and lineas[0].lower().startswith('asunto:'):
                    asuntos_s.append(lineas.pop(0).split(':', 1)[1].strip())
                asunto = (asuntos_s or ['Re: ' + asuntos[0]])[0]
                cuerpo = '\n'.join(lineas).strip() + '\n'
            else:
                asunto = random.choice(asuntos)
                cuerpo = cuerpo_base

            asunto = personalizar(asunto, contacto)
            cuerpo = personalizar(cuerpo, contacto)

            # Ningún correo sale con un hueco sin rellenar tipo [nombre] o {nombre}.
            for marca in ('[', '{'):
                if marca in asunto or marca in cuerpo:
                    sys.exit(f'ABORTADO: el texto para {destino} contiene "{marca}" '
                             f'(un campo sin rellenar). Revisa plantilla.txt.')

            if not args.enviar:
                etiqueta = f'toque {toque}' if toque > 1 else 'primer contacto'
                print(f'[{i}/{len(pendientes)}] {destino}  ({etiqueta})\n    Asunto: {asunto}')
                print('    ' + cuerpo.strip().replace('\n', '\n    ')[:300] + '\n')
                continue

            buzon = elegir_buzon(destino, toque)
            if buzon is None:
                print(f'[{i}/{len(pendientes)}] {destino}: su buzón ya no tiene cupo hoy, mañana.')
                continue

            msg = EmailMessage()
            msg['From'] = buzon['remitente']
            msg['To'] = destino
            msg['Reply-To'] = RESPUESTAS_A
            msg['Subject'] = asunto
            msg['Date'] = formatdate(localtime=True)
            msg['Message-ID'] = make_msgid(domain='codeintime.com')
            msg.set_content(cuerpo)

            if datetime.now().hour >= HORA_FIN and not args.ignorar_horario:
                print(f'Son las {datetime.now():%H:%M}: se para hasta el próximo día de envío.')
                break

            servidor = conexiones.get(buzon['usuario']) or conectar(buzon)
            try:
                try:
                    servidor.send_message(msg)
                except smtplib.SMTPServerDisconnected:
                    servidor = conectar(buzon)
                    servidor.send_message(msg)
            except (smtplib.SMTPDataError, smtplib.SMTPRecipientsRefused, smtplib.SMTPSenderRefused) as e:
                texto = str(e)
                if '5.4.6' in texto or 'Unusual sending' in texto or texto.startswith('(421') or texto.startswith('(450'):
                    # Zoho ha frenado este buzón. No insistir: se aparta hasta mañana.
                    anotar_bloqueo(buzon['usuario'], texto)
                    cupos[buzon['usuario']]['ya'] = cupos[buzon['usuario']]['tope']
                    print(f'[{i}/{len(pendientes)}] Zoho frena a {buzon["usuario"]}: {texto[:90]}')
                    if all(c['ya'] >= c['tope'] for c in cupos.values()):
                        print('Ningún buzón disponible. Lo pendiente sale el próximo día.')
                        break
                    continue
                print(f'[{i}/{len(pendientes)}] {destino}: rechazado ({texto[:90]}). Se salta.')
                continue

            registro.write(f'{datetime.now():%Y-%m-%d %H:%M}\t{destino}\t{toque}\n')
            registro.flush()
            registro_rem.write(f'{datetime.now():%Y-%m-%d %H:%M}\t{buzon["usuario"]}\t{destino}\n')
            registro_rem.flush()
            cupos[buzon['usuario']]['ya'] += 1
            etiqueta = f'toque {toque}' if toque > 1 else 'primer contacto'
            print(f'[{i}/{len(pendientes)}] enviado a {destino} ({etiqueta}) desde {buzon["usuario"]}')

            if i < len(pendientes):
                espera = random.randint(espera_min, espera_max)
                print(f'    siguiente sobre las '
                      f'{datetime.fromtimestamp(time.time() + espera):%H:%M}')
                time.sleep(espera)
    except KeyboardInterrupt:
        print('\nCortado. Lo enviado queda registrado; al relanzar sigue donde iba.')
    finally:
        registro.close()
        registro_rem.close()
        for srv in conexiones.values():
            try:
                srv.quit()
            except Exception:
                pass

    print('\nTanda terminada.' if args.enviar else 'Simulacro. Añade --enviar para enviar.')


if __name__ == '__main__':
    main()
