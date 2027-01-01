# Alfabeto geométrico al estilo del logo CT para escribir "Codeintime".
# Sistema: altura de la x = 100, ascendente = 140, grosor de trazo S = 26.
# Coordenadas SVG (y hacia abajo), línea base en y = 0.
# Cada letra devuelve (path_relleno, [paths_sombra], avance). La sombra se recorta
# siempre con la propia letra, así nunca se sale del trazo.
import os, sys, math

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out-alfa')
S = 26            # grosor de trazo
XH = 100          # altura de la x
ASC = 140         # ascendente (C, d)
TASC = 126        # ascendente de la t
GAP = 22          # separación entre letras
CUT = 12          # desnivel del corte diagonal en los remates de asta (sube a la derecha)
WEDGE = 0.7       # profundidad de la cuña de pliegue, relativa al grosor
CRES = 0.42       # grosor de la media luna, relativo al grosor


def P(cx, cy, rad, deg):
    a = math.radians(deg)
    return f'{cx + rad*math.cos(a):.2f} {cy - rad*math.sin(a):.2f}'


def anillo(cx, cy, R, r):
    return (f'M{cx+R:.2f} {cy:.2f} A{R} {R} 0 1 0 {cx-R:.2f} {cy:.2f} A{R} {R} 0 1 0 {cx+R:.2f} {cy:.2f} Z '
            f'M{cx+r:.2f} {cy:.2f} A{r} {r} 0 1 1 {cx-r:.2f} {cy:.2f} A{r} {r} 0 1 1 {cx+r:.2f} {cy:.2f} Z')


def luna(cx, cy, r, a0, a1, e):
    """Media luna pegada al borde interior del anillo entre los ángulos a0 y a1
    (grados, sentido antihorario, 0 = derecha), de grosor e."""
    big = 1 if (a1 - a0) > 180 else 0
    return (f'M{P(cx, cy, r, a0)} A{r} {r} 0 {big} 0 {P(cx, cy, r, a1)} '
            f'L{P(cx, cy, r+e, a1)} A{r+e} {r+e} 0 {big} 1 {P(cx, cy, r+e, a0)} Z')


def cuña(x0, x1, y):
    """Cuña oscura bajo una barra o arco, sobre un asta entre x0 y x1: ancha
    arriba, se afila hacia abajo-izquierda (como la T del logo)."""
    return f'M{x0:.2f} {y:.2f} H{x1:.2f} L{x0:.2f} {y + S*WEDGE:.2f} Z'


def asta(x0, y_top, y_bot, corte=True):
    """Rectángulo vertical de grosor S; el remate superior cortado en diagonal
    (esquina derecha más alta)."""
    x1 = x0 + S
    if corte:
        return f'M{x0:.2f} {y_top + CUT:.2f} L{x1:.2f} {y_top:.2f} V{y_bot:.2f} H{x0:.2f} Z'
    return f'M{x0:.2f} {y_top:.2f} H{x1:.2f} V{y_bot:.2f} H{x0:.2f} Z'


# ---------------- letras ----------------

def L_C():
    R = ASC / 2; r = R - S; cx = R; cy = -R
    cut = cx + R * 0.52
    fill = f'<clipPath id="CLIP"><rect x="-5" y="{-ASC-5}" width="{cut+5:.2f}" height="{ASC+10}"/></clipPath>' \
           f'<path clip-path="url(#CLIP)" fill-rule="evenodd" d="{anillo(cx, cy, R, r)}"/>'
    sombra = [luna(cx, cy, r, 95, 262, S * CRES)]
    return fill, sombra, cut


def L_o():
    R = XH / 2; r = R - S; cx = R; cy = -R
    return f'<path fill-rule="evenodd" d="{anillo(cx, cy, R, r)}"/>', [luna(cx, cy, r, 95, 262, S * CRES)], XH


def L_d():
    R = XH / 2; r = R - S; cx = R; cy = -R
    x0 = XH - S
    fill = f'<path fill-rule="evenodd" d="{anillo(cx, cy, R, r)}"/><path d="{asta(x0, -ASC, 0)}"/>'
    yj = cy - math.sqrt(R*R - (x0 - cx)**2)     # donde el arco exterior toca el asta
    sombra = [luna(cx, cy, r, 95, 262, S * CRES), cuña(x0, XH, yj + 2)]
    return fill, sombra, XH


def L_e():
    R = XH / 2; r = R - S; cx = R; cy = -R
    bh = S
    by0, by1 = cy - bh/2, cy + bh/2
    # abertura inferior derecha: desde el borde inferior de la barra hasta una recta a -52°
    a = math.radians(-52)
    far = 3 * R
    pts = [(cx, by1), (cx + far, by1), (cx + far, cy - far*math.sin(a)), (cx + far*math.cos(a), cy - far*math.sin(a))]
    poly = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z'
    fill = (f'<clipPath id="CLIP" clip-rule="evenodd"><path clip-rule="evenodd" d="M-5 {-XH-5} H{XH+5} V5 H-5 Z {poly}"/></clipPath>'
            f'<g clip-path="url(#CLIP)"><path fill-rule="evenodd" d="{anillo(cx, cy, R, r)}"/></g>'
            f'<path d="M{cx - r - 1:.2f} {by0:.2f} H{cx + R - 1:.2f} V{by1:.2f} H{cx - r - 1:.2f} Z"/>')
    xr0 = cx + math.sqrt(r*r - (bh/2)**2)
    sombra = [luna(cx, cy, r, 95, 163, S * CRES), luna(cx, cy, r, 197, 262, S * CRES), cuña(xr0, cx + R, by1)]
    return fill, sombra, XH


def L_i(punto=True):
    fill = f'<path d="{asta(0, -XH, 0)}"/>'
    if punto:
        rd = 14
        fill += f'<circle cx="{S/2}" cy="{-XH - 14 - rd}" r="{rd}"/>'
    return fill, [], S


def L_n():
    w = 96; R = w / 2; r = R - S; cx = R; cy = -XH + R
    arco = (f'M{0} {cy:.2f} A{R} {R} 0 0 1 {w} {cy:.2f} H{w - S} A{r} {r} 0 0 0 {S} {cy:.2f} Z')
    fill = f'<path d="{asta(0, -XH, 0)}"/><path d="{arco}"/><path d="{asta(w - S, cy, 0, corte=False)}"/>'
    sombra = [luna(cx, cy, r, 100, 178, S * CRES), cuña(w - S, w, cy)]
    return fill, sombra, w


def L_m():
    w = 160; R = (w - S) / 4 + S / 2       # dos arcos que comparten el asta central
    r = R - S
    c1 = R; c2 = w - R; cy = -XH + R
    def arco(cx):
        return f'M{cx-R:.2f} {cy:.2f} A{R} {R} 0 0 1 {cx+R:.2f} {cy:.2f} H{cx+R-S:.2f} A{r} {r} 0 0 0 {cx-R+S:.2f} {cy:.2f} Z'
    xm = (c1 + R) - S                     # asta central: borde derecho del arco 1
    fill = (f'<path d="{asta(0, -XH, 0)}"/><path d="{arco(c1)}"/><path d="{arco(c2)}"/>'
            f'<path d="{asta(xm, cy, 0, corte=False)}"/><path d="{asta(w - S, cy, 0, corte=False)}"/>')
    sombra = [luna(c1, cy, r, 100, 178, S * CRES), luna(c2, cy, r, 100, 178, S * CRES),
              cuña(xm, xm + S, cy), cuña(w - S, w, cy)]
    return fill, sombra, w


def L_t():
    w = 82; x0 = 22; x1 = x0 + S
    by0, by1 = -XH, -XH + S
    slant = S * 0.7
    barra = f'M0 {by0} H{w} L{w - slant:.2f} {by1} H0 Z'
    fill = f'<path d="{asta(x0, -TASC, 0)}"/><path d="{barra}"/>'
    sombra = [cuña(x0, x1, by1)]
    return fill, sombra, w


LETRAS = {'C': L_C, 'o': L_o, 'd': L_d, 'e': L_e, 'i': L_i, 'n': L_n, 'm': L_m, 't': L_t}


# ---------------- color ----------------

def hex2rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def rgb2hex(c):
    return '#%02x%02x%02x' % tuple(max(0, min(255, int(round(v)))) for v in c)


def mix(a, b, t):
    A, B = hex2rgb(a), hex2rgb(b)
    return rgb2hex(tuple(A[i] + (B[i] - A[i]) * t for i in range(3)))


def oscurecer(h, f=0.70):
    return rgb2hex(tuple(v * f for v in hex2rgb(h)))


# ---------------- composición ----------------

def palabra(text, colores, uid, sombra=True, pad=40):
    """colores: lista de colores de relleno por letra."""
    x = 0
    partes = []
    for k, ch in enumerate(text):
        fill, sombras, adv = LETRAS[ch]()
        col = colores[k]
        fill = fill.replace('CLIP', f'clip{uid}{k}')
        cid = f'm{uid}{k}'
        partes.append(f'<g transform="translate({x:.2f} 0)" fill="{col}">{fill}</g>')
        if sombra and sombras:
            # la sombra se recorta con la propia letra
            mask_paths = fill
            partes.append(f'<clipPath id="{cid}">{fill.replace("clip-path", "data-x").replace("fill-rule", "clip-rule")}</clipPath>'
                          f'<g clip-path="url(#{cid})" transform="translate({x:.2f} 0)" fill="{oscurecer(col)}">'
                          + ''.join(f'<path d="{d}"/>' for d in sombras) + '</g>')
        x += adv + GAP
    W = x - GAP
    top = -ASC
    H = ASC
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 2*pad:.2f} {H + 2*pad:.2f}" '
            f'width="{W + 2*pad:.2f}" height="{H + 2*pad:.2f}"><g transform="translate({pad} {pad + ASC})">'
            + ''.join(partes) + '</g></svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    T = 'Codeintime'
    CLARO, OSCURO, MARINO = '#1a9be8', '#0d6fb3', '#083d6b'
    n = len(T)
    variantes = [
        ('g1  degradado letra a letra: marino → azul claro del CT', [mix(MARINO, CLARO, k / (n - 1)) for k in range(n)]),
        ('g2  degradado letra a letra: azul oscuro del CT → azul claro', [mix(OSCURO, CLARO, k / (n - 1)) for k in range(n)]),
        ('g3  por bloques: Code marino · in azul oscuro · time azul claro', [MARINO]*4 + [OSCURO]*2 + [CLARO]*4),
        ('g4  por bloques: Code azul oscuro · in intermedio · time azul claro', [OSCURO]*4 + [mix(OSCURO, CLARO, 0.5)]*2 + [CLARO]*4),
        ('g5  degradado marino → celeste (más recorrido)', [mix('#0a3f70', '#3fb4f2', k / (n - 1)) for k in range(n)]),
        ('g6  todo azul claro del CT, solo sombras', [CLARO]*n),
    ]
    rows = ''
    for label, cols in variantes:
        name = label.split()[0]
        svg = palabra(T, cols, name)
        open(os.path.join(OUT, name + '.svg'), 'w').write(svg)
        rows += (f'<div class="fila"><div class="et">{label}</div><div class="card"><img src="{name}.svg" height="130"></div>'
                 f'<div class="card dark"><img src="{name}.svg" height="130"></div><div class="card"><img src="{name}.svg" height="32"></div></div>')
    import base64
    b64 = base64.b64encode(open('/home/rafa/projects/codeintimes/codeintime-web/apps/platform/public/logo.png', 'rb').read()).decode()
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;padding:20px 28px;font-family:system-ui;background:#f1f3f4;width:1800px;box-sizing:border-box}}
    h1{{font-size:20px;margin:0 0 10px}} .fila{{display:flex;align-items:center;gap:14px;margin-bottom:12px}}
    .et{{width:300px;font-size:13px;color:#5f6368}} .card{{background:#fff;border-radius:12px;padding:18px 28px;display:flex;align-items:center}}
    .dark{{background:#202124}} img{{display:block}} .ref{{display:flex;align-items:center;gap:10px;font-size:13px;color:#5f6368;margin-bottom:14px}}
    </style></head><body><h1>Codeintime: todas las letras con la geometría del logo CT, de oscuro a claro</h1>
    <div class="ref"><img src="data:image/png;base64,{b64}" height="90"> ← referencia</div>{rows}</body></html>'''
    open(os.path.join(OUT, 'preview.html'), 'w').write(html)
    print('ok', len(variantes))


if __name__ == '__main__':
    main()
