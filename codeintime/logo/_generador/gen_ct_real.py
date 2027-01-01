# "Codeintime" con la C y la T del logo actual (vectorizadas del PNG de 1200 px)
# y el resto de letras en Montserrat Black.
import os, sys, math, importlib.util
import numpy as np
from PIL import Image
import potrace

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', os.path.join(HERE, 'gen_ct.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-ctreal')
PNG = '/home/rafa/empresa/marketing/logo-google-ads-1200.png'
CLARO, OSCURO = '#1898e8', '#1078b8'
CY = 600.0                 # centro vertical del anillo en la imagen

# ---------- vectorizar ----------
im = np.array(Image.open(PNG).convert('RGB')).astype(int)
r, gg, b = im[..., 0], im[..., 1], im[..., 2]
mask_all = (b > 120) & (b > r + 40)
mask_dark = mask_all & (b < 205)


def trazar(mask):
    bm = potrace.Bitmap(~mask)
    path = bm.trace(turdsize=6, alphamax=1.0, opticurve=True, opttolerance=0.2)
    d = []
    for curve in path:
        sp = curve.start_point
        d.append(f'M{sp.x:.1f} {sp.y:.1f}')
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f'L{seg.c.x:.1f} {seg.c.y:.1f} L{seg.end_point.x:.1f} {seg.end_point.y:.1f}')
            else:
                d.append(f'C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}')
        d.append('Z')
    return ' '.join(d)


D_ALL = trazar(mask_all)
D_DARK = trazar(mask_dark)

# ---------- recortes en coordenadas de la imagen ----------
# C: mitad inferior del anillo (y >= 600, x <= 700) y su reflejo para la mitad superior.
C_X0, C_X1 = 200, 640
_CX, _R = 507.0, 307.0
_pts = [(198, 601.5), (198, 291), (_CX, 291)]
for _y in range(293, 324, 3):
    _pts.append((_CX + math.sqrt(max(_R*_R - (_y - 600)**2, 0)), _y))
_pts += [(640, 323), (640, 601.5)]
C_CLIP = '<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in _pts) + ' Z"/>'
# T: barra (x >= 640, y <= 440) + asta (x >= 712) + tramo izquierdo de barra reconstruido.
T_BAR_X0 = 560
T_CLIP = f'<rect x="640" y="280" width="380" height="{440-280}"/><rect x="712" y="280" width="320" height="640"/>'
T_RECT = f'<rect x="{T_BAR_X0}" y="293" width="{640-T_BAR_X0+1}" height="140"/>'
T_X0, T_X1 = T_BAR_X0, 998


def letra_C(uid, col_claro=CLARO, col_oscuro=OSCURO, sombra=True):
    """Grupo con la C en coordenadas de la imagen; origen = esquina sup. izq. del bbox (200,293)."""
    body = f'<path fill="{col_claro}" fill-rule="evenodd" d="{D_ALL}"/>'
    if sombra:
        body += f'<path fill="{col_oscuro}" fill-rule="evenodd" d="{D_DARK}"/>'
    half = f'<clipPath id="cC{uid}">{C_CLIP}</clipPath><g clip-path="url(#cC{uid})">{body}</g>'
    return (f'<g transform="translate({-C_X0} {-293})">{half}'
            f'<g transform="translate(0 {2*CY}) scale(1 -1)">{half.replace(f"cC{uid}", f"cC{uid}m")}</g></g>'), C_X1 - C_X0, 614


def letra_T(uid, col_claro=CLARO, col_oscuro=OSCURO, sombra=True):
    body = f'<path fill="{col_claro}" fill-rule="evenodd" d="{D_ALL}"/>'
    if sombra:
        body += f'<path fill="{col_oscuro}" fill-rule="evenodd" d="{D_DARK}"/>'
    return (f'<g transform="translate({-T_X0} {-293})"><clipPath id="cT{uid}">{T_CLIP}</clipPath>'
            f'<g clip-path="url(#cT{uid})">{body}</g>{T_RECT.replace("<rect", f"<rect fill=\'{col_claro}\'")}</g>'), T_X1 - T_X0, 614


# ---------- palabra ----------

def palabra(uid, colores, font='Montserrat[wght].ttf', wght=900, cap=100.0, gap_ct=0.0, sombra=True, pad=40, bg=None, ct_claro=CLARO, ct_oscuro=OSCURO, c_claro=None, c_oscuro=None, t_escala=1.16, letras_escala=1.06):
    """colores: dict letra_indice -> color para las letras normales."""
    T = 'Codeintime'
    esc = cap / 614.0                 # la C del logo mide lo que una mayúscula
    tt, gs, font_hb, upem, capu = g.load(font, wght)
    partes = []
    x = 0.0
    # avances de las letras normales con harfbuzz, letra a letra (sin kerning con C/T)
    for k, ch in enumerate(T):
        if ch == 'C':
            body, w, h = letra_C(f'{uid}{k}', c_claro or ct_claro, c_oscuro or ct_oscuro, sombra=sombra)
            partes.append(f'<g transform="translate({x:.2f} {-cap:.2f}) scale({esc:.5f})">{body}</g>')
            x += w * esc + cap * 0.09
        elif ch == 't':
            body, w, h = letra_T(f'{uid}{k}', ct_claro, ct_oscuro, sombra=sombra)
            et = esc * t_escala
            partes.append(f'<g transform="translate({x:.2f} {-cap*t_escala:.2f}) scale({et:.5f})">{body}</g>')
            x += w * et + cap * 0.045
        else:
            # grupo de letras normales consecutivas
            gl, adv, _ = g.word(font, ch, cap * letras_escala, wght=wght)
            # recortar el margen izquierdo del glifo para controlar el espaciado
            b = gl[0]['bbox']
            lsb = b[0]
            rsb = adv - b[2]
            partes.append(f'<g transform="translate({x - lsb + cap*0.02:.2f} 0)"><path fill="{colores[k]}" d="{gl[0]["d"]}"/></g>')
            x += (b[2] - b[0]) + cap * 0.11
    W = x - cap * 0.11
    H = cap * max(1.02 * letras_escala, t_escala)
    top = H          # el punto de la i sube algo por encima de la mayúscula
    inner = ''.join(partes)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 2*pad:.2f} {top + 2*pad:.2f}" width="{W + 2*pad:.2f}" height="{top + 2*pad:.2f}">'
            + (f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')
            + f'<g transform="translate({pad} {pad + top})">{inner}</g></svg>')


def icono_ct(uid, col_claro=CLARO, col_oscuro=OSCURO, bg=None, redondeado=False, sombra=True):
    """El logo CT completo vectorizado, en un cuadrado de 1000."""
    body = f'<path fill="{col_claro}" fill-rule="evenodd" d="{D_ALL}"/>'
    if sombra:
        body += f'<path fill="{col_oscuro}" fill-rule="evenodd" d="{D_DARK}"/>'
    # bbox del logo: x 200-998, y 293-907 → centrar en 1000x1000 al 70 %
    w, h = 798, 614
    esc = 700 / w
    ox = (1000 - w*esc)/2 - 200*esc
    oy = (1000 - h*esc)/2 - 293*esc
    fondo = ''
    if bg:
        fondo = f'<rect width="1000" height="1000" rx="{220 if redondeado else 0}" fill="{bg}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{fondo}<g transform="translate({ox:.1f} {oy:.1f}) scale({esc:.4f})">{body}</g></svg>'


def apilado(uid, colores, bg=None, ct_claro=CLARO, ct_oscuro=OSCURO, pad=50, c_claro=None, c_oscuro=None):
    pal = palabra(uid, colores, pad=0, ct_claro=ct_claro, ct_oscuro=ct_oscuro, c_claro=c_claro, c_oscuro=c_oscuro)
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', pal); W, H = float(m.group(1)), float(m.group(2))
    inner = pal[pal.index('>', pal.index('<svg')) + 1: pal.rindex('</svg>')]
    ico = icono_ct(uid + 'i', ct_claro, ct_oscuro)
    ico_inner = ico[ico.index('>', ico.index('<svg')) + 1: ico.rindex('</svg>')]
    iw = W * 0.34
    esc = iw / 1000
    gap = 10
    TW, TH = W + 2*pad, iw + gap + H + 2*pad
    fondo = f'<rect width="{TW:.1f}" height="{TH:.1f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW:.1f} {TH:.1f}" width="{TW:.1f}" height="{TH:.1f}">{fondo}'
            f'<g transform="translate({(TW-iw)/2:.1f} {pad}) scale({esc:.4f})">{ico_inner}</g>'
            f'<g transform="translate({pad} {pad + iw + gap:.1f})">{inner}</g></svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    BL = '#ffffff'; NG = '#111111'; VELO = 'rgba(0,0,0,0.22)'
    NEGRO_AZUL, NEGRO_AZUL_S = '#0d1b2a', '#243a55'
    cols = {k: (NEGRO_AZUL if k < 4 else OSCURO if k in (4, 5) else CLARO) for k in range(10)}
    blancos = {k: BL for k in range(10)}
    negros = {k: NG for k in range(10)}
    files = {
        'codeintime-logo': palabra('p', cols, c_claro=NEGRO_AZUL, c_oscuro=NEGRO_AZUL_S),
        'codeintime-logo-negativo': palabra('pn', blancos, bg=OSCURO, ct_claro=BL, ct_oscuro=VELO),
        'codeintime-logo-blanco': palabra('pb', blancos, ct_claro=BL, ct_oscuro=VELO),
        'codeintime-logo-mono': palabra('pm', negros, sombra=False, ct_claro=NG, ct_oscuro=NG),
        'codeintime-apilado': apilado('a', cols, c_claro=NEGRO_AZUL, c_oscuro=NEGRO_AZUL_S),
        'codeintime-apilado-negativo': apilado('an', blancos, bg=OSCURO, ct_claro=BL, ct_oscuro=VELO),
        'codeintime-icono': icono_ct('i'),
        'codeintime-icono-app': icono_ct('ia', BL, VELO, bg=OSCURO, redondeado=True),
        'codeintime-icono-mono': icono_ct('im', NG, NG, sombra=False),
    }
    for name, sv in files.items():
        open(os.path.join(OUT, name + '.svg'), 'w').write(sv)
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;font-family:system-ui;background:#f1f3f4;width:1800px}}
    .hero{{background:#fff;padding:90px 0;display:flex;justify-content:center}}
    .row{{display:flex;gap:20px;padding:20px 40px 0}}
    .card{{flex:1;border-radius:16px;display:flex;align-items:center;justify-content:center;padding:36px;background:#fff;min-height:170px;gap:30px}}
    .navy{{background:{OSCURO}}} .dark{{background:#202124}} .grey{{background:#e8eaed}}
    .nav{{background:#fff;height:64px;display:flex;align-items:center;padding:0 24px;border-bottom:1px solid #dadce0;gap:36px;font-size:15px;color:#3c4043}}
    .nav span{{margin-left:auto;background:{CLARO};color:#fff;padding:8px 18px;border-radius:999px;font-weight:600}}
    </style></head><body>
    <div class="hero"><img src="codeintime-logo.svg" height="200"></div>
    <div class="row"><div class="card navy"><img src="codeintime-logo-negativo.svg" height="130"></div>
    <div class="card"><img src="codeintime-apilado.svg" height="250"></div>
    <div class="card dark"><img src="codeintime-logo-blanco.svg" height="130"></div></div>
    <div class="row"><div class="card grey"><img src="codeintime-icono.svg" height="150"></div>
    <div class="card"><img src="codeintime-icono-app.svg" height="150"></div>
    <div class="card"><img src="codeintime-logo-mono.svg" height="100"></div>
    <div class="card"><img src="codeintime-icono.svg" height="32"><img src="codeintime-icono.svg" height="16"><img src="codeintime-logo.svg" height="30"></div></div>
    <div class="row"><div class="card" style="padding:0;overflow:hidden;display:block"><div class="nav"><img src="codeintime-logo.svg" height="38">Inicio &nbsp; Soluciones &nbsp; Servicios &nbsp; Proyectos<span>Contactar</span></div>
    <div style="padding:26px 24px;font-size:14px;color:#5f6368">Cabecera de la web con el logo a 38 px</div></div></div>
    <div style="height:30px"></div></body></html>'''
    open(os.path.join(OUT, 'presentacion.html'), 'w').write(html)
    print('ok', len(files))


if __name__ == '__main__':
    main()
