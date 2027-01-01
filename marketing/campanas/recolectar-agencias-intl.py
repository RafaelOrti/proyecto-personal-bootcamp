#!/usr/bin/env python3
"""
Recolector de agencias en inglés (Reino Unido, EE. UU., Irlanda, Países Bajos,
Bélgica, Suecia y Finlandia) para la
campaña «agencies-intl»: programación en marca blanca para agencias.

    python3 recolectar-agencias-intl.py --probar            # no escribe nada
    python3 recolectar-agencias-intl.py --paginas 2         # 2 páginas por categoría

Fuente: DesignRush, que sí deja leer sus listados (Clutch devuelve 403 y
GoodFirms cambió las URL; probado el 29-sep-2026). Las páginas se cargan con
Playwright porque los enlaces se pintan con JavaScript.

Por qué solo estos tres países: fuera de España Rafa solo trabaja en inglés, y
son los tres donde el correo en frío a empresas es legal sin consentimiento
previo (CAN-SPAM en EE. UU.; en Reino Unido e Irlanda, a sociedades). En EE. UU.
el correo debe llevar dirección postal: la plantilla lleva la de la LLC.

Igual que recolectar-empresas.py: el correo sale siempre de la web de cada
agencia, se comprueba el MX y se excluye a quien ya recibió algo o está en
bajas.txt. Aquí además solo se acepta un correo DEL MISMO DOMINIO que la web:
las webs de agencias enseñan correos de sus clientes en los casos de éxito.
"""

import argparse
import asyncio
import csv
import importlib.util
import pathlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

BASE = pathlib.Path(__file__).parent
SALIDA = BASE / 'c' / 'agencies-intl' / 'lista.csv'
MARCA = BASE / '.pagina-intl'

_spec = importlib.util.spec_from_file_location('rec', BASE / 'recolectar-empresas.py')
rec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rec)

CATEGORIAS = [
    ('uk', 'https://www.designrush.com/agency/website-design-development/uk'),
    ('us', 'https://www.designrush.com/agency/website-design-development/us'),
    ('ie', 'https://www.designrush.com/agency/website-design-development/ie'),
    ('uk', 'https://www.designrush.com/agency/digital-marketing/uk'),
    ('us', 'https://www.designrush.com/agency/digital-marketing/us'),
    # 29-sep-2026: Europa en inglés donde el frío B2B se permite con opción de
    # baja (Países Bajos, Bélgica, Suecia, Finlandia). Fuera Alemania, Austria y
    # Dinamarca (exigen consentimiento previo también entre empresas) y Francia e
    # Italia (idioma). Noruega no está en DesignRush.
    ('nl', 'https://www.designrush.com/agency/website-design-development/nl'),
    ('nl', 'https://www.designrush.com/agency/digital-marketing/nl'),
    ('be', 'https://www.designrush.com/agency/website-design-development/be'),
    ('be', 'https://www.designrush.com/agency/digital-marketing/be'),
    ('se', 'https://www.designrush.com/agency/website-design-development/se'),
    ('se', 'https://www.designrush.com/agency/digital-marketing/se'),
    ('fi', 'https://www.designrush.com/agency/digital-marketing/fi'),
    # 29-sep-2026, ampliación al resto de Europa que la ley permite. Francia y
    # Portugal admiten el frío a empresas con opción de baja (CNIL para B2B
    # relacionado con la profesión; DL 7/2004 art. 22 para personas colectivas),
    # y se escribe en inglés: son agencias digitales, no pymes de barrio. Siguen
    # fuera Alemania, Austria, Dinamarca, Italia, Polonia y Suiza, que exigen
    # consentimiento previo también entre empresas.
    ('fr', 'https://www.designrush.com/agency/website-design-development/fr'),
    ('fr', 'https://www.designrush.com/agency/digital-marketing/fr'),
    ('pt', 'https://www.designrush.com/agency/website-design-development/pt'),
    ('pt', 'https://www.designrush.com/agency/digital-marketing/pt'),
    # Noruega y Luxemburgo no tienen listado propio en DesignRush (probado
    # el 29-sep-2026: devuelve "sin acceso"), así que se quedan fuera por falta
    # de fuente, no por ley.
]

RUIDO = re.compile(
    r'designrush|google|facebook|linkedin|twitter|instagram|youtube|x\.com|tiktok|'
    r'pinterest|cloudflare|apple\.com|microsoft|wa\.me|whatsapp|hubspot|calendly|'
    r'gstatic|doubleclick|trustpilot|clutch|goodfirms|sortlist|wikipedia|amazon|'
    r'vimeo|medium\.com|github|behance|dribbble|typeform|jsdelivr|cdnjs|w3\.org', re.I)


COMPETENCIA = re.compile(
    r'software (development|company|house|engineering)|custom software|'
    r'app development (company|services)|development company|blockchain|'
    r'engineering company|outsourc|offshore|it services|it solutions|'
    r'staff augmentation|dedicated (team|developers)|hire (developers|dedicated)|'
    r'product studio|product engineering|saas development|mobile app development|'
    r'ai-native|ai development|white[ -]?label|india|igaming|betting|custom app|'
    r'app in \d+ weeks|nearshore|devops|web3|crypto', re.I)


async def webs_de_listados(paginas, desde, solo_paises=None):
    from playwright.async_api import async_playwright
    encontradas = {}
    async with async_playwright() as p:
        nav = await p.chromium.launch()
        ctx = await nav.new_context(user_agent=rec.UA)
        for pais, url in CATEGORIAS:
            if solo_paises and pais not in solo_paises:
                continue
            for n in range(desde + 1, desde + paginas + 1):
                u = url if n == 1 else f'{url}?page={n}'
                html = ''
                for intento in range(2):   # Cloudflare a veces devuelve 403 pasajero
                    pg = await ctx.new_page()
                    try:
                        r = await pg.goto(u, wait_until='domcontentloaded', timeout=45000)
                        await pg.wait_for_timeout(3500 + 4000 * intento)
                        html = await pg.content()
                        estado = r.status if r else 0
                    except Exception as e:
                        print(f'  {u}: {str(e)[:60]}')
                        estado = 0
                    await pg.close()
                    if estado == 200:
                        break
                    html = ''
                if not html:
                    print(f'  {pais} · {u.split("/agency/")[1]}: sin acceso')
                    continue
                nuevas = 0
                for enlace in re.findall(r'href="(https?://[^"]+)"', html):
                    host = urlparse(enlace).netloc.lower().replace('www.', '')
                    if not host or '.' not in host or RUIDO.search(host):
                        continue
                    if host not in encontradas:
                        encontradas[host] = pais
                        nuevas += 1
                print(f'  {pais} · {u.split("/agency/")[1]}: {nuevas} webs nuevas')
        await nav.close()
    return encontradas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--paginas', type=int, default=1, help='páginas por categoría')
    ap.add_argument('--desde', type=int, default=None,
                    help='empezar tras esta página (por defecto, la guardada en .pagina-intl)')
    ap.add_argument('--probar', action='store_true', help='no escribe nada')
    ap.add_argument('--paises', default='', help='solo estos países, separados por comas (uk,us,ie,nl,be,se,fi)')
    args = ap.parse_args()

    desde = args.desde if args.desde is not None else int(MARCA.read_text().strip() or 0) if MARCA.exists() else 0
    print(f'DesignRush, páginas {desde + 1}-{desde + args.paginas} de cada categoría')
    webs = asyncio.run(webs_de_listados(args.paginas, desde, set(filter(None, args.paises.split(','))) or None))
    fichas = [{'empresa': '', 'web': f'https://{h}', 'pais': p} for h, p in webs.items()]
    print(f'\n{len(fichas)} agencias. Buscando correo en sus webs...')

    with ThreadPoolExecutor(max_workers=16) as pool:
        fichas = list(pool.map(rec.email_de_web, fichas))

    buenas = []
    for f in fichas:
        e = (f.get('email') or '').lower()
        dominio_web = urlparse(f['web']).netloc.lower().replace('www.', '')
        if not e or not (e.endswith('@' + dominio_web) or e.endswith('.' + dominio_web)):
            continue   # solo correos de la propia agencia
        if re.match(r'^(privacy|gdpr|dpo|legal|careers|jobs|hr|press|abuse|noreply|no-reply)@', e):
            continue
        # Fuera las desarrolladoras: venden lo mismo que nosotros (muchas son
        # outsourcing offshore). Interesan las de diseño y marketing, que
        # necesitan a alguien que les programe.
        if COMPETENCIA.search(f.get('titulo') or ''):
            continue
        buenas.append(f)
    print(f'  {len(buenas)} agencias con correo propio (sin desarrolladoras)')
    buenas = [f for f in buenas if rec.tiene_mx(f['email'])]
    print(f'  {len(buenas)} con dominio que acepta correo')

    fuera = rec.ya_contactados()
    existentes = set()
    if SALIDA.exists():
        existentes = {(r.get('email') or '').lower()
                      for r in csv.DictReader(SALIDA.open(encoding='utf-8'))}
    nuevas = [f for f in buenas if f['email'] not in fuera and f['email'] not in existentes]
    print(f'  {len(nuevas)} nuevas\n')
    for f in nuevas[:15]:
        print(f"  {f['email']:40s} {f['pais']}  {(f.get('titulo') or '')[:50]}")

    if args.probar:
        print('\nModo prueba: no se ha escrito nada.')
        return

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    nuevo_archivo = not SALIDA.exists()
    with SALIDA.open('a', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        if nuevo_archivo:
            w.writerow(['nombre', 'empresa', 'email', 'web', 'pais', 'fuente'])
        for f in nuevas:
            w.writerow(['', rec.limpiar_texto(f.get('titulo') or '')[:80], f['email'],
                        f['web'], f['pais'], 'designrush.com'])
    if not args.paises:   # una tanda parcial por países no avanza la marca común
        MARCA.write_text(str(desde + args.paginas))
    print(f'\nEscrito en {SALIDA}')


if __name__ == '__main__':
    sys.exit(main())
