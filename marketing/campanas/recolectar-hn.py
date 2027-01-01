#!/usr/bin/env python3
"""
Recolector de empresas que están CONTRATANDO programadores, para la campaña
«hiring-intl»: se les ofrece hacer el trabajo mientras encuentran a alguien, o
las piezas que no justifican un puesto fijo.

    python3 recolectar-hn.py --probar          # no escribe nada
    python3 recolectar-hn.py --meses 2         # los dos últimos hilos

Fuente: el hilo mensual «Ask HN: Who is hiring?» de Hacker News, leído por la
API pública de Algolia (sin bloqueos, sin navegador). Cada comentario es una
oferta con el formato «Empresa | Puesto | Lugar | ... https://web». Probado el
29-sep-2026: 255 ofertas en septiembre.

Países: igual que agencies-intl, solo donde el correo en frío a empresas es
legal sin consentimiento previo y se trabaja en inglés. Se descartan las
ofertas que mencionan Alemania, Austria, Dinamarca, Francia, Italia, España o
Canadá (CASL). El resto (EE. UU., Reino Unido, Irlanda, Países Bajos, Bélgica,
Suecia, Finlandia y «remote») se acepta.

El correo sale de la web de la empresa (mismo dominio), nunca de la oferta:
las direcciones de las ofertas son para candidaturas.
"""

import argparse
import csv
import html
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

BASE = pathlib.Path(__file__).parent
SALIDA = BASE / 'c' / 'hiring-intl' / 'lista.csv'

_spec = importlib.util.spec_from_file_location('rec', BASE / 'recolectar-empresas.py')
rec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rec)

_spec2 = importlib.util.spec_from_file_location('intl', BASE / 'recolectar-agencias-intl.py')
intl = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(intl)

FUERA_PAIS = re.compile(
    r'german|deutschland|berlin|munich|münchen|hamburg|frankfurt|cologne|köln|'
    r'austria|vienna|wien|denmark|copenhagen|france|paris|lyon|italy|milan|rome|'
    r'spain|madrid|barcelona|canada|toronto|vancouver|montreal|ontario|quebec', re.I)
RUIDO = re.compile(r'news\.ycombinator|ycombinator\.com/apply|workatastartup|lever\.co|'
                   r'greenhouse\.io|ashbyhq|workable|bamboohr|notion\.so|docs\.google|'
                   r'linkedin|github\.com|calendly|forms\.gle|typeform|wellfound|'
                   r'angel\.co|breezy|recruitee|teamtailor|smartrecruiters|jobs\.', re.I)


def api(url):
    r = subprocess.run(['curl', '-s', '--max-time', '30', url],
                       capture_output=True, text=True, timeout=40)
    return json.loads(r.stdout)


def hilos(meses):
    d = api('https://hn.algolia.com/api/v1/search_by_date?query=%22Who%20is%20hiring%22'
            f'&tags=story,author_whoishiring&hitsPerPage={meses}')
    return [(h['objectID'], h['title']) for h in d['hits']]


def ofertas(hilo):
    d = api(f'https://hn.algolia.com/api/v1/items/{hilo}')
    for c in d.get('children', []):
        if not c.get('text'):
            continue
        crudo = c['text']
        texto = html.unescape(re.sub(r'<[^>]+>', ' ', crudo))
        primera = texto.strip().split('\n')[0][:300]
        partes = [p.strip() for p in primera.split('|')]
        if len(partes) < 2:
            continue
        webs = [html.unescape(u) for u in re.findall(r'href="([^"]+)"', crudo)]
        webs += re.findall(r'https?://[^\s<>"\')]+', texto)
        web = next((u for u in webs if urlparse(u).netloc and not RUIDO.search(u)), None)
        if not web:
            continue
        yield {
            'empresa': re.sub(r'\s*https?://\S+', '', partes[0])[:80],
            'puesto': partes[1][:80],
            'lugar': ' | '.join(partes[2:5])[:120],
            'web': f'https://{urlparse(web).netloc}',
        }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--meses', type=int, default=1, help='cuántos hilos mensuales leer')
    ap.add_argument('--probar', action='store_true')
    args = ap.parse_args()

    todas = {}
    for hid, titulo in hilos(args.meses):
        n = 0
        for o in ofertas(hid):
            if FUERA_PAIS.search(o['lugar'] + ' ' + o['empresa']):
                continue
            dom = urlparse(o['web']).netloc.lower().replace('www.', '')
            if dom not in todas:
                todas[dom] = o
                n += 1
        print(f'  {titulo}: {n} empresas válidas')

    fichas = list(todas.values())
    print(f'\n{len(fichas)} empresas. Buscando correo en sus webs...')
    with ThreadPoolExecutor(max_workers=16) as pool:
        fichas = list(pool.map(rec.email_de_web, fichas))

    buenas = []
    for f in fichas:
        e = (f.get('email') or '').lower()
        dom = urlparse(f['web']).netloc.lower().replace('www.', '')
        if not e or not (e.endswith('@' + dom) or e.endswith('.' + dom)):
            continue
        if re.match(r'^(privacy|gdpr|dpo|legal|careers|jobs|job|hiring|recruiting|talent|hr|'
                    r'press|abuse|noreply|no-reply|security|support)@', e):
            continue
        if intl.COMPETENCIA.search((f.get('titulo') or '') + ' ' + f['empresa']):
            continue
        buenas.append(f)
    buenas = [f for f in buenas if rec.tiene_mx(f['email'])]
    print(f'  {len(buenas)} con correo general de la empresa')

    fuera = rec.ya_contactados()
    existentes = set()
    if SALIDA.exists():
        existentes = {(r.get('email') or '').lower()
                      for r in csv.DictReader(SALIDA.open(encoding='utf-8'))}
    nuevas = [f for f in buenas if f['email'] not in fuera and f['email'] not in existentes]
    print(f'  {len(nuevas)} nuevas\n')
    for f in nuevas[:12]:
        print(f"  {f['email']:34s} {f['empresa'][:22]:22s} {f['puesto'][:30]:30s} {f['lugar'][:25]}")

    if args.probar:
        print('\nModo prueba: no se ha escrito nada.')
        return
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    nuevo = not SALIDA.exists()
    with SALIDA.open('a', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        if nuevo:
            w.writerow(['nombre', 'empresa', 'email', 'web', 'puesto', 'lugar', 'fuente'])
        for f in nuevas:
            w.writerow(['', f['empresa'], f['email'], f['web'], f['puesto'], f['lugar'],
                        'hn-who-is-hiring'])
    print(f'\nEscrito en {SALIDA}')


if __name__ == '__main__':
    sys.exit(main())
