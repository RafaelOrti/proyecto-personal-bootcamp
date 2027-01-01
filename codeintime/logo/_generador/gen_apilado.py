# Logo apilado: marca CT original (vectorizada) arriba y "Codeintime" debajo.
import os, sys, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r', os.path.join(HERE, 'gen_ct_real.py'))
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
g = r.g
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-apilado')
os.makedirs(OUT, exist_ok=True)
CLARO, OSCURO = r.CLARO, r.OSCURO
NEGRO_AZUL = '#0d1b2a'; BL = '#ffffff'; NG = '#111111'; VELO = 'rgba(0,0,0,0.22)'

def palabra(col, cap=100.0, tracking=0.01):
    gl, adv, _ = g.word('Montserrat[wght].ttf', 'Codeintime', cap, wght=800, tracking=tracking)
    x0 = min(x['bbox'][0] for x in gl); x1 = max(x['bbox'][2] for x in gl)
    y0 = min(x['bbox'][1] for x in gl); y1 = max(x['bbox'][3] for x in gl)
    paths = ''.join(f'<path fill="{col}" d="{x["d"]}"/>' for x in gl)
    return paths, x0, y0, x1, y1

def apilado(uid, col_palabra, ct_claro=CLARO, ct_oscuro=OSCURO, bg=None, sombra=True, pad=60, mark_ratio=0.42):
    paths, x0, y0, x1, y1 = palabra(col_palabra)
    W = x1 - x0; H = y1 - y0
    ico = r.icono_ct(uid, ct_claro, ct_oscuro, sombra=sombra)
    inner = ico[ico.index('>', ico.index('<svg')) + 1: ico.rindex('</svg>')]
    # el icono ocupa un cuadrado de 1000 con la marca al 70 %: ancho real de la marca = 700
    iw_marca = W * mark_ratio
    esc = iw_marca / 700
    iw = 1000 * esc; ih_marca = 614 / 798 * 700 * esc
    gap = H * 0.55
    TW = W + 2 * pad
    TH = ih_marca + gap + H + 2 * pad
    fondo = f'<rect width="{TW:.1f}" height="{TH:.1f}" fill="{bg}"/>' if bg else ''
    # centrar la marca: el grupo del icono está centrado en 1000x1000, así que desplazamos
    top_marca = pad - (1000 * esc - ih_marca) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW:.1f}" height="{TH:.1f}">{fondo}'
            f'<g transform="translate({(TW - iw)/2:.1f} {top_marca:.1f}) scale({esc:.5f})">{inner}</g>'
            f'<g transform="translate({pad - x0:.1f} {pad + ih_marca + gap - y0:.1f})">{paths}</g></svg>')

files = {
    'codeintime-apilado': apilado('a', NEGRO_AZUL),
    'codeintime-apilado-azul': apilado('az', OSCURO),
    'codeintime-apilado-negativo': apilado('an', BL, BL, VELO, bg=OSCURO),
    'codeintime-apilado-blanco': apilado('ab', BL, BL, VELO),
    'codeintime-apilado-mono': apilado('am', NG, NG, NG, sombra=False),
}
for n, s in files.items():
    open(os.path.join(OUT, n + '.svg'), 'w').write(s)
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;font-family:system-ui;background:#f1f3f4;width:1800px}}
.hero{{background:#fff;padding:70px 0;display:flex;justify-content:center;gap:120px;align-items:center}}
.row{{display:flex;gap:20px;padding:20px 40px 30px}}
.card{{flex:1;border-radius:16px;display:flex;align-items:center;justify-content:center;padding:36px;background:#fff;min-height:220px;gap:40px}}
.navy{{background:{OSCURO}}} .dark{{background:#202124}} img{{display:block}}
</style></head><body>
<div class="hero"><img src="codeintime-apilado.svg" height="420"><img src="codeintime-apilado-azul.svg" height="300"></div>
<div class="row"><div class="card navy"><img src="codeintime-apilado-negativo.svg" height="260"></div>
<div class="card dark"><img src="codeintime-apilado-blanco.svg" height="260"></div>
<div class="card"><img src="codeintime-apilado-mono.svg" height="260"></div>
<div class="card"><img src="codeintime-apilado.svg" height="120"><img src="codeintime-apilado.svg" height="64"></div></div>
</body></html>'''
open(os.path.join(OUT, 'presentacion.html'), 'w').write(html)
print('ok', len(files))
