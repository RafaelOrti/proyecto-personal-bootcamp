# Logo final con la marca CT ORIGINAL (raster de 1024 px, sin redibujar):
# 1) se separa la silueta del fondo con máscara continua (subpíxel),
# 2) se escala x3 con color premultiplicado y borde recortado nítido,
# 3) se compone con "Codeintime" vectorial (Montserrat ExtraBold) y se
#    renderiza a 4000 px de ancho con Chrome.
import os, sys, base64, io, importlib.util, subprocess
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', os.path.join(HERE, 'gen_ct.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, 'out-raster')
os.makedirs(OUT, exist_ok=True)
SRC = os.environ.get('CT_SRC', '/home/rafa/projects/codeintimes/codeintime-web/apps/platform/public/logo.png')
CLARO, OSCURO = '#199aeb', '#0e72b2'
BL, NG = '#ffffff', '#111111'
ESC = int(os.environ.get('CT_ESC', '4'))

# ---------- 1. máscara y color sin fondo ----------
_src = Image.open(SRC).convert('RGBA')
_arr = np.array(_src).astype(np.float64)
if _arr[..., 3].min() == 0:
    # el PNG ya trae transparencia real: se usa tal cual
    alpha = _arr[..., 3] / 255.0
    col = _arr[..., :3]
    # donde el píxel es transparente el color no significa nada: rellenar con el vecino más cercano
    from scipy import ndimage
    idx = ndimage.distance_transform_edt(alpha < 0.05, return_distances=False, return_indices=True)
    col = col[idx[0], idx[1]]
else:
    im = _arr[..., :3]
    r, gg, b = im[..., 0], im[..., 1], im[..., 2]
    FONDO = 253.0
    alpha = np.clip((FONDO - r) / (FONDO - 22.0), 0, 1)
    alpha[(b < r + 10)] = 0
    a3 = alpha[..., None]
    col = np.where(a3 > 0.02, (im - (1 - a3) * FONDO) / np.maximum(a3, 0.02), im)
    col = np.clip(col, 0, 255)
# Aplanar la zona oscura: todo lo que no es cara clara pasa a un único azul oscuro.
# CT_FLAT=1 aplana toda la zona oscura; CT_FLAT=2 conserva la zona más clara de la
# izquierda (donde la cinta gira) y aplana solo las facetas del centro y la derecha de la C.
_modo = os.environ.get('CT_FLAT', '2')
if _modo in ('1', '2'):
    _t = np.clip((155.0 - col[..., 1]) / (155.0 - 114.0), 0, 1)
    _w = np.clip((_t - 0.30) / 0.20, 0, 1)
    _w = _w * _w * (3 - 2 * _w)
    if _modo == '2':
        _ys, _xs = np.where(alpha > 0.5)
        _bx0, _bx1 = _xs.min(), _xs.max()
        _rel = (np.arange(alpha.shape[1]) - _bx0) / (_bx1 - _bx0)          # 0 izq. → 1 dcha. de la marca
        _wx = np.clip((_rel - 0.27) / 0.10, 0, 1) * (1 - np.clip((_rel - 0.615) / 0.02, 0, 1))
        _wx = _wx * _wx * (3 - 2 * _wx)
        _w = _w * _wx[None, :]
    _OSC = np.array([0x0e, 0x72, 0xb2], float)
    col = col * (1 - _w[..., None]) + _OSC * _w[..., None]
# Cara clara plana: todo lo que es cara clara (C y T) pasa al azul exacto del asta de la T
if os.environ.get('CT_LIGHT', '1') == '1':
    _t2 = np.clip((155.0 - col[..., 1]) / (155.0 - 114.0), 0, 1)
    _wl = np.clip((0.22 - _t2) / 0.10, 0, 1)
    _wl = _wl * _wl * (3 - 2 * _wl)
    _CLA = np.array([0x19, 0x9a, 0xeb], float)
    col = col * (1 - _wl[..., None]) + _CLA * _wl[..., None]
# proporción de "cara oscura" (para negativo): g claro=156, g oscuro=114
t_dark = np.clip((156.0 - col[..., 1]) / (156.0 - 114.0), 0, 1)

# recorte al bbox de la marca (+ margen)
ys, xs = np.where(alpha > 0.5)
x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
CENTROIDE = xs.mean()
CENTRO_OPT = 0.6 * (xs.min() + xs.max()) / 2 + 0.4 * CENTROIDE
alpha, col, t_dark = alpha[y0:y1, x0:x1], col[y0:y1, x0:x1], t_dark[y0:y1, x0:x1]
CENTRO_OPT -= x0
MW, MH = x1 - x0, y1 - y0


def escalar(arr, w, h, modo='F'):
    if arr.ndim == 2:
        return np.array(Image.fromarray(arr.astype(np.float32), 'F').resize((w, h), Image.LANCZOS))
    return np.stack([escalar(arr[..., i], w, h) for i in range(arr.shape[-1])], -1)


W2, H2 = MW * ESC, MH * ESC
# premultiplicado para que el color del borde sea correcto
pre = escalar(col * alpha[..., None], W2, H2)
a_up = np.clip(escalar(alpha, W2, H2), 0, 1)
col_up = np.clip(pre / np.maximum(a_up[..., None], 1e-3), 0, 255)
a_crisp = np.clip((a_up - 0.5) * 2.2 + 0.5, 0, 1)             # borde nítido (~1,5 px)
td_up = np.clip(escalar(t_dark, W2, H2), 0, 1)


def marca_png(variante):
    """RGBA de la marca: 'color' (original), 'blanco' (cara clara blanca, oscura al 78 %),
    'mono' (negro plano)."""
    if variante == 'color':
        rgb = col_up
        a = a_crisp
    elif variante == 'blanco':
        rgb = np.full_like(col_up, 255.0)
        a = a_crisp * (1 - 0.26 * td_up)
    else:
        rgb = np.full_like(col_up, 17.0)
        a = a_crisp
    out = np.dstack([rgb, a * 255]).astype(np.uint8)
    img = Image.fromarray(out, 'RGBA')
    buf = io.BytesIO(); img.save(buf, 'PNG', optimize=True)
    return img, base64.b64encode(buf.getvalue()).decode()


MARCAS = {v: marca_png(v) for v in ('color', 'blanco', 'mono')}
MARCAS['color'][0].save(os.path.join(OUT, 'codeintime-marca-ct-sola.png'))


# ---------- 2. palabra ----------
def palabra(colr, cap):
    gl, adv, _ = g.word('Montserrat[wght].ttf', 'Codeintime', cap, wght=800, tracking=-0.005)
    bx0 = min(x['bbox'][0] for x in gl); bx1 = max(x['bbox'][2] for x in gl)
    by0 = min(x['bbox'][1] for x in gl); by1 = max(x['bbox'][3] for x in gl)
    return ''.join(f'<path fill="{colr}" d="{x["d"]}"/>' for x in gl), bx0, by0, bx1, by1


def logo(col_palabra, marca, bg=None, cap=100.0, ratio_marca=0.50, gap_ratio=0.42, pad_ratio=0.75):
    paths, bx0, by0, bx1, by1 = palabra(col_palabra, cap)
    W = bx1 - bx0; H = by1 - by0
    mw = W * ratio_marca; esc = mw / MW; mh = MH * esc
    gap = cap * gap_ratio; pad = cap * pad_ratio
    TW = W + 2 * pad; TH = mh + gap + H + 2 * pad
    fondo = f'<rect width="{TW:.2f}" height="{TH:.2f}" fill="{bg}"/>' if bg else ''
    mx = TW / 2 - CENTRO_OPT * esc
    b64 = MARCAS[marca][1]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {TW:.2f} {TH:.2f}" width="{TW:.2f}" height="{TH:.2f}">{fondo}'
            f'<image href="data:image/png;base64,{b64}" x="{mx:.2f}" y="{pad:.2f}" width="{mw:.2f}" height="{mh:.2f}" '
            f'style="image-rendering:auto"/>'
            f'<g transform="translate({pad - bx0:.2f} {pad + mh + gap - by0:.2f})">{paths}</g></svg>'), TW, TH


FILES = {
    'codeintime-logo': logo(OSCURO, 'color'),
    'codeintime-logo-fondo-blanco': logo(OSCURO, 'color', bg='#ffffff'),
    'codeintime-logo-negativo': logo(BL, 'blanco', bg=OSCURO),
    'codeintime-logo-blanco': logo(BL, 'blanco'),
    'codeintime-logo-mono': logo(NG, 'mono'),
}
for n, (s, TW, TH) in FILES.items():
    open(os.path.join(OUT, n + '.svg'), 'w').write(s)


# ---------- 3. render PNG a 4000 px ----------
def render(svg_path, png_path, TW, TH, ancho=4000):
    alto = round(ancho * TH / TW)
    html = os.path.join(OUT, '_r.html')
    open(html, 'w').write(f'<!doctype html><html><body style="margin:0;background:transparent">'
                          f'<img src="file://{svg_path}" style="display:block;width:{ancho}px;height:{alto}px"></body></html>')
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--allow-file-access-from-files',
                    f'--user-data-dir={HERE}/chrome-profile-png', '--hide-scrollbars', '--default-background-color=00000000',
                    f'--window-size={ancho},{alto}', f'--screenshot={png_path}', f'file://{html}'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return ancho, alto


for n, (s, TW, TH) in FILES.items():
    print(n, render(os.path.join(OUT, n + '.svg'), os.path.join(OUT, n + '.png'), TW, TH))
os.remove(os.path.join(OUT, '_r.html'))

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;font-family:system-ui;background:#fff;width:1600px}}
.hero{{padding:70px 0 50px;display:flex;justify-content:center}}
.row{{display:flex;gap:20px;padding:0 40px 40px}}
.card{{flex:1;border-radius:16px;display:flex;align-items:center;justify-content:center;padding:30px;background:#f1f3f4;min-height:200px;gap:40px}}
.navy{{background:{OSCURO}}} .dark{{background:#202124}} img{{display:block}}
</style></head><body>
<div class="hero"><img src="codeintime-logo.png" height="560"></div>
<div class="row"><div class="card navy"><img src="codeintime-logo-negativo.png" height="200"></div>
<div class="card dark"><img src="codeintime-logo-blanco.png" height="200"></div>
<div class="card"><img src="codeintime-logo-mono.png" height="200"></div>
<div class="card"><img src="codeintime-logo.png" height="110"><img src="codeintime-logo.png" height="56"></div></div>
</body></html>'''
open(os.path.join(OUT, 'presentacion.html'), 'w').write(html)
print('ok')
