"""Genera <comercial>/Descripcion-<comercial>.pdf: quién es, en qué sectores trabaja, una
descripción corta de cada sector y qué herramientas (carpetas) le tocan en cada uno.

Uso: python3 generar_descripcion.py
A diferencia de Resumen-<comercial>.pdf, no lleva la valoración ni los apuntes de la
entrevista: se le puede enseñar al comercial. El perfil sale de generar_resumen.py.
"""
import html, os, subprocess, tempfile

from datos_sectores import MAPA, SECTORES
from herramientas import TOOLS, carpetas

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)  # Comerciales/ (los scripts viven en Comerciales/scripts/)

# Lista C (perfil de cada comercial) de generar_resumen.py, sin ejecutar su generación de PDF
fuente = open(os.path.join(AQUI, 'generar_resumen.py')).read()
ns = {'__file__': os.path.join(AQUI, 'generar_resumen.py')}
exec(fuente[:fuente.index('from datos_sectores import MAPA')], ns)
PERFIL = {c['carpeta']: c for c in ns['C']}

CSS = """
@page { size: A4; margin: 14mm 15mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans', 'DejaVu Sans', sans-serif; font-size: 9.9pt; color: #1d2733; margin: 0; line-height: 1.38; }
header { border-bottom: 2.5px solid #0E72B2; padding-bottom: 7px; margin-bottom: 10px; }
h1 { font-size: 22pt; margin: 0; color: #0E72B2; font-weight: 600; }
.sub { color: #5b6875; margin-top: 2px; }
h2 { font-size: 10pt; text-transform: uppercase; letter-spacing: .08em; color: #0E72B2; margin: 12px 0 5px; }
.sector { border: 1.3px solid #cfdae4; border-radius: 6px; overflow: hidden; break-inside: avoid; margin-bottom: 8px; }
.sector .tit { background: #0E72B2; color: #fff; font-weight: 600; font-size: 11pt; padding: 4px 10px; }
.sector .cuerpo { padding: 6px 10px 7px; }
.sector p { margin: 0 0 4px; }
.sector .tam { color: #5b6875; font-size: 9pt; }
table { width: 100%; border-collapse: collapse; margin-top: 4px; font-size: 9.2pt; }
td { padding: 3px 6px; border-top: 1px solid #e3e9ef; vertical-align: top; }
td.h { width: 30%; font-weight: 600; color: #0E72B2; }
ul { margin: 0; padding-left: 17px; }
li { margin-bottom: 3px; }
.nota { margin-top: 10px; background: #eef4f9; border-left: 4px solid #0E72B2; padding: 8px 12px; font-size: 9.2pt; }
footer { margin-top: 12px; color: #8a96a2; font-size: 8pt; }
"""


def e(t): return html.escape(t)


def ficha(sector):
    return SECTORES.get(sector) or SECTORES['Automoción']


def bloque_sector(sector, hs):
    f = ficha(sector)
    filas = []
    for etiqueta, uso in hs:
        carps = carpetas(sector, etiqueta)
        nombre = ' · '.join(carps) if carps else f'{etiqueta} (servicio, sin demo)'
        filas.append(f'<tr><td class="h">{e(nombre)}</td><td>{e(uso)}</td></tr>')
    return (f'<div class="sector"><div class="tit">{e(sector)}</div><div class="cuerpo">'
            f'<p>{e(f["funciona"][0])}</p><p class="tam"><b>A qué empresas ir:</b> {e(f["tamano"])}</p>'
            f'<table>{"".join(filas)}</table></div></div>')


def pagina(carpeta):
    c = PERFIL[carpeta]
    sectores = MAPA[carpeta]
    nombres = ', '.join(s for s, _ in sectores)
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<header><h1>{e(c['nombre'])}</h1><div class="sub">{e(c['lugar'].split(' · ')[0])} · Comercial de Codeintime · {e(nombres)}</div></header>
<h2>Perfil</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in c['perfil'])}</ul>
<h2>Sectores y herramientas</h2>
{''.join(bloque_sector(s, hs) for s, hs in sectores)}
<div class="nota">En esta carpeta hay una subcarpeta por sector y, dentro, una por herramienta con el
vídeo de PC, el vídeo de móvil y el dossier comercial en PDF. Todas las herramientas, también las que no
son de sus sectores, están en <b>Todos/Español</b>. Cómo venderlas, precios y objeciones:
<b>Como-vender-{e(carpeta)}.pdf</b>.</div>
<footer>Codeintime · {len(TOOLS)} herramientas con demo · 3-oct-2026</footer>
</body></html>"""


with tempfile.TemporaryDirectory() as tmp:
    for carpeta in MAPA:
        src = os.path.join(tmp, carpeta + '.html')
        with open(src, 'w') as f:
            f.write(pagina(carpeta))
        out = os.path.join(BASE, 'Agentes', carpeta, f'Descripcion-{carpeta}.pdf')
        subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={out}', 'file://' + src], check=True, capture_output=True)
        print('OK', out)
