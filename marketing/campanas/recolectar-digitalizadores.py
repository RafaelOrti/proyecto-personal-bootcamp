#!/usr/bin/env python3
"""
Recolector de agentes digitalizadores del catálogo oficial de Acelera Pyme.

Fuente: https://www.acelerapyme.gob.es/kit-digital/catalogo-digitalizadores
(catálogo público del Gobierno; 10.600 empresas adheridas)

    python3 recolectar-digitalizadores.py --paginas 5
    python3 recolectar-digitalizadores.py --paginas 20 --provincia Valencia

Qué hace, por pasos:
  1. Recorre el catálogo y saca nombre, municipio, provincia y web de cada empresa.
  2. Entra en cada web y busca un correo de contacto (portada y /contacto).
  3. Descarta los no válidos y comprueba que el dominio acepta correo (MX).
  4. Excluye a quien ya fue escrito en cualquier campaña o está en bajas.txt.
  5. Añade los nuevos a c/kit-digital/lista.csv sin duplicar.

El catálogo NO publica correos: hay que sacarlos de la web de cada empresa, así
que lo que se consigue son direcciones de tipo info@ o contacto@. Convierten
menos que una dirección personal, pero es lo que hay en una fuente pública.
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
CATALOGO = 'https://www.acelerapyme.gob.es/kit-digital/catalogo-digitalizadores'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/127.0 Safari/537.36'

RE_EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')

# Direcciones que no sirven para una primera toma de contacto.
BASURA = re.compile(
    r'(noreply|no-reply|donotreply|postmaster|abuse|webmaster|mailer|'
    r'example|tu-?correo|tucorreo|sentry|wixpress|sistemas@|@sentry|'
    r'\.png|\.jpg|\.jpeg|\.gif|\.webp|\.svg)', re.I)


def bajar(url, timeout=25):
    try:
        r = subprocess.run(
            ['curl', '-sL', '--max-time', str(timeout), '-A', UA, url],
            capture_output=True, text=True, errors='replace', timeout=timeout + 10)
        return r.stdout or ''
    except Exception:
        return ''


def empresas_de_pagina(pagina, provincia=None):
    """Extrae las fichas de una página del catálogo."""
    url = f'{CATALOGO}?page={pagina}'
    h = bajar(url, 40)
    if not h:
        return []

    fichas = []
    # Cada ficha empieza en <article ... node--type-digitizer
    for bloque in h.split('node--type-digitizer')[1:]:
        bloque = bloque[:4000]

        m = re.search(r'field--name-title[^>]*>([^<]+)<', bloque)
        if not m:
            continue
        nombre = unescape(m.group(1)).strip()

        muni = prov = ''
        m = re.search(r'field--name-field-town.*?field__item">([^<]+)</div>\s*</div>\s*\(([^)]*)\)',
                      bloque, re.S)
        if m:
            muni = unescape(m.group(1)).strip()
            prov = unescape(m.group(2)).strip()

        webs = re.findall(r"digitalizer_card__link[^>]*>\s*<a href=\"(https?://[^\"]+)\"", bloque)
        web = ''
        for w in webs:
            host = urlparse(w).netloc.lower()
            if host and 'acelerapyme' not in host:
                web = f'{urlparse(w).scheme}://{host}'
                break

        if provincia and provincia.lower() not in prov.lower():
            continue
        if nombre and web:
            fichas.append({'empresa': nombre, 'municipio': muni,
                           'provincia': prov, 'web': web})
    return fichas


def email_de_web(ficha):
    """Busca un correo de contacto en la portada y en la página de contacto.

    Prefiere un correo del mismo dominio que la web; si no lo hay, se queda con
    el primero aceptable como reserva (evita perder contactos válidos, aunque
    a veces sea el correo de la agencia que les hizo la página).
    """
    base = ficha['web'].rstrip('/')
    dominio_web = urlparse(base).netloc.lower().replace('www.', '')
    reserva = None

    for ruta in ('', '/contacto', '/contact'):
        h = bajar(base + ruta, 8)
        if not h:
            continue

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
                if '\t' in linea:
                    fuera.add(linea.split('\t')[-1].strip().lower())
    bajas = BASE / 'bajas.txt'
    if bajas.exists():
        for linea in bajas.read_text(encoding='utf-8').splitlines():
            linea = linea.strip()
            if linea and not linea.startswith('#'):
                fuera.add(linea.lower())
    return fuera


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--paginas', type=int, default=5, help='páginas del catálogo a recorrer')
    ap.add_argument('--desde', type=int, default=0, help='página inicial')
    ap.add_argument('--provincia', help='filtrar por provincia, p. ej. Valencia')
    ap.add_argument('--salida', default='c/kit-digital/lista.csv')
    args = ap.parse_args()

    salida = BASE / args.salida
    print(f'Catálogo Acelera Pyme · páginas {args.desde}-{args.desde + args.paginas - 1}'
          + (f' · provincia: {args.provincia}' if args.provincia else ''))

    fichas = []
    for p in range(args.desde, args.desde + args.paginas):
        lote = empresas_de_pagina(p, args.provincia)
        fichas += lote
        print(f'  página {p}: {len(lote)} empresas con web')
        time.sleep(1)

    if not fichas:
        sys.exit('No se ha encontrado ninguna empresa. ¿Ha cambiado el catálogo?')

    print(f'\n{len(fichas)} empresas. Buscando correo en sus webs...')
    with ThreadPoolExecutor(max_workers=16) as pool:
        fichas = list(pool.map(email_de_web, fichas))

    con_email = [f for f in fichas if f.get('email')]
    print(f'  {len(con_email)} con correo encontrado')

    print('Comprobando que los dominios aceptan correo...')
    con_email = [f for f in con_email if tiene_mx(f['email'])]
    print(f'  {len(con_email)} válidos')

    # No repetir a nadie: ni ya escritos, ni bajas, ni los que ya están en la lista.
    fuera = ya_contactados()
    existentes = set()
    if salida.exists():
        with salida.open(encoding='utf-8') as f:
            existentes = {r['email'].strip().lower()
                          for r in csv.DictReader(f) if r.get('email')}

    nuevos, vistos = [], set()
    for f in con_email:
        e = f['email']
        if e in fuera or e in existentes or e in vistos:
            continue
        vistos.add(e)
        nuevos.append(f)

    if not nuevos:
        print('\nNada nuevo que añadir.')
        return

    escribir_cabecera = not salida.exists() or salida.stat().st_size == 0
    with salida.open('a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if escribir_cabecera:
            w.writerow(['nombre', 'empresa', 'email', 'web', 'municipio', 'provincia'])
        for x in nuevos:
            w.writerow(['', x['empresa'], x['email'], x['web'],
                        x['municipio'], x['provincia']])

    print(f'\n{len(nuevos)} contactos nuevos añadidos a {salida}')
    for x in nuevos[:10]:
        print(f'  {x["email"]:42} {x["empresa"][:34]:36} {x["provincia"][:20]}')
    if len(nuevos) > 10:
        print(f'  ... y {len(nuevos) - 10} más')


if __name__ == '__main__':
    main()
