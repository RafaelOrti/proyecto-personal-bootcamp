# Logo final: marca CT (vectorizada, suavizada) arriba y "Codeintime" debajo,
# con centrado óptico, proporciones por grosor de trazo y colores exactos.
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r', os.path.join(HERE, 'gen_ct_real.py'))
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
g = r.g
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-final2')
os.makedirs(OUT, exist_ok=True)
CLARO, OSCURO = '#1d9cea', '#1072b2'      # colores medidos en el PNG original
BL, NG, VELO = '#ffffff', '#111111', 'rgba(0,0,0,0.22)'

def trazar_suave(mask):
    bm = r.potrace.Bitmap(~mask)
    path = bm.trace(turdsize=12, alphamax=1.2, opticurve=True, opttolerance=0.6)
    d = []
    for c in path:
        sp = c.start_point; d.append(f'M{sp.x:.1f} {sp.y:.1f}')
        for s in c.segments:
            if s.is_corner: d.append(f'L{s.c.x:.1f} {s.c.y:.1f} L{s.end_point.x:.1f} {s.end_point.y:.1f}')
            else: d.append(f'C{s.c1.x:.1f} {s.c1.y:.1f} {s.c2.x:.1f} {s.c2.y:.1f} {s.end_point.x:.1f} {s.end_point.y:.1f}')
        d.append('Z')
    return ' '.join(d)

D_ALL = trazar_suave(r.mask_all); D_DARK = trazar_suave(r.mask_dark)
BX0, BX1, BY0, BY1 = 200, 998, 293, 907           # bbox de la marca en el PNG
MW, MH = BX1 - BX0, BY1 - BY0
CENTRO_OPTICO = 0.6 * (BX0 + BX1) / 2 + 0.4 * 573.0   # entre centro geométrico y centroide

def marca(col_claro, col_oscuro, sombra=True):
    s = f'<path fill="{col_claro}" fill-rule="evenodd" d="{D_ALL}"/>'
    if sombra: s += f'<path fill="{col_oscuro}" fill-rule="evenodd" d="{D_DARK}"/>'
    return s

def palabra(col, cap):
    gl, adv, _ = g.word('Montserrat[wght].ttf', 'Codeintime', cap, wght=800, tracking=-0.005)
    x0 = min(x['bbox'][0] for x in gl); x1 = max(x['bbox'][2] for x in gl)
    y0 = min(x['bbox'][1] for x in gl); y1 = max(x['bbox'][3] for x in gl)
    return ''.join(f'<path fill="{col}" d="{x["d"]}"/>' for x in gl), x0, y0, x1, y1

def logo(col_palabra, col_claro=CLARO, col_oscuro=OSCURO, bg=None, sombra=True, cap=100.0,
         ratio_marca=0.50, gap_ratio=0.42, pad_ratio=0.75):
    paths, x0, y0, x1, y1 = palabra(col_palabra, cap)
    W = x1 - x0; H = y1 - y0
    mw = W * ratio_marca; esc = mw / MW; mh = MH * esc
    gap = cap * gap_ratio; pad = cap * pad_ratio
    TW = W + 2 * pad; TH = mh + gap + H + 2 * pad
    fondo = f'<rect width="{TW:.1f}" height="{TH:.1f}" fill="{bg}"/>' if bg else ''
    # marca: su centro óptico cae en el centro de la palabra
    mx = TW / 2 - (CENTRO_OPTICO - BX0) * esc
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW:.1f}" height="{TH:.1f}">{fondo}'
            f'<g transform="translate({mx:.2f} {pad:.2f}) scale({esc:.5f}) translate({-BX0} {-BY0})">{marca(col_claro, col_oscuro, sombra)}</g>'
            f'<g transform="translate({pad - x0:.2f} {pad + mh + gap - y0:.2f})">{paths}</g></svg>')

files = {
    'codeintime-logo': logo(OSCURO),
    'codeintime-logo-negativo': logo(BL, BL, VELO, bg=OSCURO),
    'codeintime-logo-blanco': logo(BL, BL, VELO),
    'codeintime-logo-mono': logo(NG, NG, NG, sombra=False),
    'codeintime-logo-fondo-blanco': logo(OSCURO, bg='#ffffff'),
}
for n, s in files.items():
    open(os.path.join(OUT, n + '.svg'), 'w').write(s)
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;font-family:system-ui;background:#fff;width:1600px}}
.hero{{padding:80px 0 60px;display:flex;justify-content:center}}
.row{{display:flex;gap:20px;padding:0 40px 40px;background:#fff}}
.card{{flex:1;border-radius:16px;display:flex;align-items:center;justify-content:center;padding:30px;background:#f1f3f4;min-height:200px;gap:40px}}
.navy{{background:{OSCURO}}} .dark{{background:#202124}} img{{display:block}}
</style></head><body>
<div class="hero"><img src="codeintime-logo.svg" height="520"></div>
<div class="row"><div class="card navy"><img src="codeintime-logo-negativo.svg" height="200"></div>
<div class="card dark"><img src="codeintime-logo-blanco.svg" height="200"></div>
<div class="card"><img src="codeintime-logo-mono.svg" height="200"></div>
<div class="card"><img src="codeintime-logo.svg" height="110"><img src="codeintime-logo.svg" height="56"></div></div>
</body></html>'''
open(os.path.join(OUT, 'presentacion.html'), 'w').write(html)
print('ok', len(files))
