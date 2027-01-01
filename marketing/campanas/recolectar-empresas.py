#!/usr/bin/env python3
"""
Recolector de empresas a partir de directorios públicos de asociaciones.

Pensado para la campaña «rescate» (software a medida sin quien lo mantenga):
el objetivo son pymes industriales y de distribución de la Comunidad
Valenciana, que son las que más sistemas a medida antiguos tienen.

    python3 recolectar-empresas.py --fuentes fedacova --probar
    python3 recolectar-empresas.py --fuentes fedacova,avia --salida c/rescate/lista-pendiente-aprobacion.csv

Qué hace, por pasos:
  1. Descarga la página de asociados de cada fuente y saca los enlaces a webs
     de empresa (el texto del enlace se usa como nombre).
  2. Entra en cada web y busca un correo de contacto (portada y /contacto).
  3. Descarta los no válidos y comprueba que el dominio acepta correo (MX).
  4. Excluye a quien ya fue escrito en cualquier campaña o está en bajas.txt.
  5. Escribe los nuevos en el CSV de salida, sin duplicar.

Las direcciones salen SIEMPRE de la web de cada empresa. Nunca se inventan con
el patrón nombre.apellido@: los rebotes duros queman la reputación del buzón.
"""

import argparse
import csv
import pathlib
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from urllib.parse import urlparse

BASE = pathlib.Path(__file__).parent
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/127.0 Safari/537.36'

RE_EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
RE_ENLACE = re.compile(r'<a\s[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', re.I | re.S)

BASURA = re.compile(
    r'(noreply|no-reply|donotreply|postmaster|abuse|webmaster|mailer|'
    r'example|tu-?correo|tucorreo|sentry|wixpress|@sentry|'
    r'\.png|\.jpg|\.jpeg|\.gif|\.webp|\.svg)', re.I)

# Dominios que nunca son una empresa asociada: redes, CMS, analítica, bancos
# patrocinadores, la propia asociación... Se amplía sin miedo.
NO_EMPRESA = re.compile(
    r'(facebook|twitter|x\.com|linkedin|instagram|youtube|tiktok|whatsapp|'
    r'flickr|bsky|pinterest|vimeo|spotify|telegram|'
    r'w3\.org|schema\.org|ogp\.me|gmpg\.org|wordpress|wp\.org|w\.org|'
    r'jquery|bootstrap|cloudflare|gstatic|googleapis|google\.|goo\.gl|'
    r'yoast|rankmath|metricool|metricsalad|cookiedatabase|cookie-compliance|'
    r'joedolson|whistleblowersoftware|addtoany|adobe|apple\.com|'
    r'ipyme\.org|camara|europa\.eu|gob\.es|gva\.es|red\.es|'
    r'aktrion)', re.I)

# Directorios de asociaciones empresariales de la Comunidad Valenciana.
FUENTES = {
    'fedacova': {
        'nombre': 'FEDACOVA — alimentación y bebidas CV',
        'urls': ['https://www.fedacova.org/asociados/'],
        'sector': 'alimentacion',
    },
    'avia': {
        'nombre': 'AVIA — automoción y movilidad CV',
        'urls': ['https://avia.com.es/socios/'],
        'sector': 'automocion',
    },
    'avep': {
        'nombre': 'AVEP — plásticos CV',
        'urls': ['https://www.avep.es/asociados/'],
        'sector': 'plastico',
    },
    'ascer': {
        'nombre': 'ASCER — cerámica (Castellón)',
        'urls': ['https://www.ascer.es/asociados.aspx'],
        'sector': 'ceramica',
    },
    'coeval': {
        'nombre': 'COEVAL — empresas de la Ribera (Alzira y comarca)',
        'urls': ['https://coeval.es/empresas-asociadas/'],
        'sector': 'industria-ribera',
    },
    'cev': {
        'nombre': 'CEV — Confederación Empresarial de la C. Valenciana',
        'urls': ['https://www.cev.es/asociados/'],
        'sector': 'multisector',
    },
}


def bajar(url, timeout=25):
    try:
        r = subprocess.run(
            ['curl', '-sL', '--max-time', str(timeout), '-A', UA, url],
            capture_output=True, text=True, errors='replace', timeout=timeout + 10)
        return r.stdout or ''
    except Exception:
        return ''


def limpiar_texto(html):
    txt = re.sub(r'<[^>]+>', ' ', html)
    return re.sub(r'\s+', ' ', unescape(txt)).strip()


def empresas_de_directorio(url, sector):
    """Saca de una página de asociados los enlaces que apuntan a webs de empresa."""
    h = bajar(url, 40)
    if not h:
        return []

    propio = urlparse(url).netloc.lower().replace('www.', '')
    vistas, fichas = set(), []

    for enlace, texto in RE_ENLACE.findall(h):
        host = urlparse(enlace).netloc.lower()
        if not host or NO_EMPRESA.search(host) or propio in host:
            continue
        dominio = host.replace('www.', '')
        if dominio in vistas:
            continue
        vistas.add(dominio)

        nombre = limpiar_texto(texto)[:80]
        if not nombre or nombre.lower().startswith('http'):
            nombre = dominio.split('.')[0].replace('-', ' ').title()

        fichas.append({'empresa': nombre, 'web': f'https://{host}',
                       'sector': sector, 'fuente': propio})
    return fichas


def email_de_web(ficha):
    """Busca un correo de contacto en la portada y en la página de contacto.

    Prefiere un correo del mismo dominio que la web; si no, guarda el primero
    aceptable como reserva.
    """
    base = ficha['web'].rstrip('/')
    dominio_web = urlparse(base).netloc.lower().replace('www.', '')
    reserva = None

    for ruta in ('', '/contacto', '/contact', '/contacto/', '/es/contacto'):
        h = bajar(base + ruta, 8)
        if not h:
            continue

        if not ficha.get('titulo'):
            m = re.search(r'<title[^>]*>([^<]{3,120})</title>', h, re.I)
            if m:
                ficha['titulo'] = unescape(m.group(1)).strip()

        candidatos = [unescape(m).strip() for m in re.findall(r'mailto:([^"\'?>\s]+)', h)]
        candidatos += RE_EMAIL.findall(h)

        for bruto in candidatos:
            c = bruto.strip().strip('.').lower()
            if BASURA.search(c) or len(c) > 70 or '@' not in c:
                continue
            dominio_mail = c.rsplit('@', 1)[-1]
            if dominio_mail == dominio_web or dominio_mail.endswith('.' + dominio_web):
                ficha['email'] = c
                return ficha
            if reserva is None:
                reserva = c

    if reserva:
        ficha['email'] = reserva
    return ficha


def tiene_mx(email):
    dominio = email.rsplit('@', 1)[-1]
    for tipo in ('MX', 'A'):
        try:
            r = subprocess.run(['dig', '+short', tipo, dominio],
                               capture_output=True, text=True, timeout=10)
            if r.stdout.strip():
                return True
        except Exception:
            return True
    return False


def ya_contactados():
    fuera = set()
    for d in (BASE / 'c').iterdir():
        log = d / 'enviados.log'
        if d.is_dir() and log.exists():
            for linea in log.read_text(encoding='utf-8').splitlines():
                # fecha<TAB>email<TAB>toque: el correo es el campo con @, no el último
                # (desde que existe el toque, el último campo es "1", "2"...).
                for campo in linea.split('\t'):
                    if '@' in campo:
                        fuera.add(campo.strip().lower())
    bajas = BASE / 'bajas.txt'
    if bajas.exists():
        for linea in bajas.read_text(encoding='utf-8').splitlines():
            linea = linea.strip()
            if linea and not linea.startswith('#'):
                fuera.add(linea.lower())
    return fuera


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fuentes', default='fedacova',
                    help='separadas por comas: ' + ', '.join(FUENTES))
    ap.add_argument('--salida', default='c/rescate/lista-pendiente-aprobacion.csv')
    ap.add_argument('--probar', action='store_true',
                    help='solo enseña lo que encontraría, no escribe el CSV')
    args = ap.parse_args()

    salida = BASE / args.salida
    fichas = []

    for clave in [f.strip() for f in args.fuentes.split(',') if f.strip()]:
        if clave not in FUENTES:
            sys.exit(f'Fuente desconocida: {clave}. Disponibles: {", ".join(FUENTES)}')
        fuente = FUENTES[clave]
        print(f'{fuente["nombre"]}')
        for url in fuente['urls']:
            lote = empresas_de_directorio(url, fuente['sector'])
            fichas += lote
            print(f'  {url}: {len(lote)} empresas con web')
            time.sleep(1)

    # Quitar dominios repetidos entre fuentes.
    unicas, vistos = [], set()
    for f in fichas:
        d = urlparse(f['web']).netloc.lower().replace('www.', '')
        if d not in vistos:
            vistos.add(d)
            unicas.append(f)
    fichas = unicas

    if not fichas:
        sys.exit('No se ha encontrado ninguna empresa. ¿Ha cambiado el directorio?')

    print(f'\n{len(fichas)} empresas. Buscando correo en sus webs...')
    with ThreadPoolExecutor(max_workers=16) as pool:
        fichas = list(pool.map(email_de_web, fichas))

    con_email = [f for f in fichas if f.get('email')]
    print(f'  {len(con_email)} con correo encontrado')

    # Los directorios de asociados mezclan empresas con patrocinadores y
    # proveedores de la asociación (bufetes, hosting, consultoras, eventos) y
    # a veces solo publican la dirección de protección de datos. Desde el
    # 29-sep-2026 esto va directo a lista.csv sin revisión a mano, así que se
    # filtra aquí. Se aprendió con AVIA: 6 de 6 "empresas" eran de este tipo.
    no_local = re.compile(r'^(rgpd|gdpr|privacidad|privacy|dpo|lopd|protecciondatos|'
                          r'legal|communications?|comunicacion|prensa|press|rrhh|'
                          r'empleo|jobs|careers|trabaja|marketing)@', re.I)
    no_nombre = re.compile(r'abogad|hosting|dominio|consult|asesor|seguros|banco|bank|'
                           r'encuentro|congreso|feria|jornada|legales|fiscal', re.I)
    antes = len(con_email)
    con_email = [f for f in con_email
                 if not no_local.search(f['email'])
                 and not no_nombre.search(f.get('titulo') or f.get('empresa') or '')]
    if antes != len(con_email):
        print(f'  {antes - len(con_email)} descartados (patrocinadores, proveedores o rgpd@)')

    print('Comprobando que los dominios aceptan correo...')
    con_email = [f for f in con_email if tiene_mx(f['email'])]
    print(f'  {len(con_email)} válidos')

    fuera = ya_contactados()
    existentes = set()
    if salida.exists():
        with salida.open(encoding='utf-8') as f:
            existentes = {(r.get('email') or '').strip().lower()
                          for r in csv.DictReader(f)}

    nuevos = [f for f in con_email
              if f['email'] not in fuera and f['email'] not in existentes]
    print(f'  {len(nuevos)} nuevos (sin repetir ni escritos antes)')

    if args.probar:
        for f in nuevos[:25]:
            print(f'    {f["email"]:<42} {f["empresa"][:40]:<42} {f["web"]}')
        if len(nuevos) > 25:
            print(f'    ... y {len(nuevos) - 25} más')
        print('\nModo prueba: no se ha escrito nada.')
        return

    salida.parent.mkdir(parents=True, exist_ok=True)
    nuevo_fichero = not salida.exists()
    with salida.open('a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if nuevo_fichero:
            w.writerow(['nombre', 'empresa', 'email', 'web', 'sector', 'fuente'])
        for x in nuevos:
            w.writerow(['', x.get('titulo') or x['empresa'], x['email'],
                        x['web'], x['sector'], x['fuente']])

    print(f'\nEscrito en {salida}')
    print('Revisar a mano antes de renombrar a lista.csv: los directorios '
          'mezclan empresas con patrocinadores y proveedores.')


if __name__ == '__main__':
    main()
