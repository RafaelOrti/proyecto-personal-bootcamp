# "Codeintime" con las letras al estilo del logo CT actual: la C como anillo con
# sombra interior azul oscuro, las t con el remate diagonal y el pliegue oscuro
# de la T del logo, y el resto en Montserrat ExtraBold plano.
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('g', os.path.join(HERE, 'gen_ct.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-ctstyle')
CLARO, OSCURO = '#1a9be8', '#0d6fb3'
MARINO = '#083d6b'
T = 'Codeintime'


def letra_C(bbox, uid, claro, oscuro, grosor=None):
    """Anillo cortado en vertical por la derecha, con media luna oscura por dentro
    (la sombra del pliegue del logo)."""
    x0, y0, x1, y1 = bbox
    h = y1 - y0
    R = h / 2
    cx, cy = x0 + R, y0 + R
    t = grosor or h * 0.215          # grosor del trazo
    r = R - t
    cut = cx + R * 0.60              # línea vertical de corte de los extremos (abertura de la C)
    ring = (f'M{cx+R:.1f} {cy:.1f} A{R:.1f} {R:.1f} 0 1 0 {cx-R:.1f} {cy:.1f} A{R:.1f} {R:.1f} 0 1 0 {cx+R:.1f} {cy:.1f} Z '
            f'M{cx+r:.1f} {cy:.1f} A{r:.1f} {r:.1f} 0 1 1 {cx-r:.1f} {cy:.1f} A{r:.1f} {r:.1f} 0 1 1 {cx+r:.1f} {cy:.1f} Z')
    # media luna: entre el radio interior r y r+e(θ), de 95° a 265° (lado izquierdo)
    def P(rad, deg):
        a = math.radians(deg)
        return f'{cx + rad*math.cos(a):.1f} {cy - rad*math.sin(a):.1f}'
    e = t * 0.42
    a0, a1 = 95, 262
    luna = (f'M{P(r, a0)} A{r:.1f} {r:.1f} 0 0 0 {P(r, a1)} '
            f'A{r+e:.1f} {r+e:.1f} 0 0 1 {P(r+e, a1)} A{r+e:.1f} {r+e:.1f} 0 0 1 {P(r+e, a0)} Z')
    # sombra del remate inferior: pequeño triángulo oscuro en el extremo de abajo
    return (f'<clipPath id="c{uid}"><rect x="{x0-2:.1f}" y="{y0-2:.1f}" width="{cut-x0+2:.1f}" height="{h+4:.1f}"/></clipPath>'
            f'<g clip-path="url(#c{uid})"><path fill="{claro}" fill-rule="evenodd" d="{ring}"/>'
            f'<path fill="{oscuro}" d="{luna}"/></g>')


def letra_t(bbox, uid, claro, oscuro, xh, stem_w, bar_h):
    """t como la T del logo: barra arriba con el extremo derecho cortado en
    diagonal, asta con la base cortada en diagonal y pliegue oscuro bajo la barra."""
    x0, y0, x1, y1 = bbox
    w = x1 - x0
    sx0 = x0 + (w - stem_w) * 0.5
    sx1 = sx0 + stem_w
    by0 = y0
    by1 = y0 + bar_h
    bx0 = x0 - bar_h * 0.15
    bx1 = x1 + bar_h * 0.15
    slant = bar_h * 0.7                 # extremo derecho: arriba sobresale más que abajo
    base = stem_w * 0.6                 # base del asta: sube hacia la derecha
    forma = (f'M{bx0:.1f} {by0:.1f} H{bx1:.1f} L{bx1-slant:.1f} {by1:.1f} H{sx1:.1f} '
             f'V{y1-base:.1f} L{sx0:.1f} {y1:.1f} V{by1:.1f} H{bx0:.1f} Z')
    # pliegue: cuña oscura en la parte alta del asta, justo bajo la barra
    pl = f'M{sx0:.1f} {by1:.1f} H{sx1:.1f} L{sx0:.1f} {by1 + stem_w*0.7:.1f} Z'
    # sombra bajo la barra a la derecha del asta (la barra "vuela" sobre el fondo)
    return f'<path fill="{claro}" d="{forma}"/><path fill="{oscuro}" d="{pl}"/>'


def palabra(colores, uid, estilo_t=True, estilo_C=True, in_oscuro_pliegue=True):
    gl, adv, _ = g.word('Montserrat[wght].ttf', T, 100, wght=800, tracking=-0.01)
    tt, gs, font, upem, cap = g.load('Montserrat[wght].ttf', 800)
    xh_px = -tt['OS/2'].sxHeight * 100 / cap
    # grosor de asta y barra medidos de la propia t de Montserrat
    tb = [x for x in gl if T[x['ci']] == 't'][0]['bbox']
    lb = [x for x in gl if T[x['ci']] == 'l'] if 'l' in T else None
    ib = [x for x in gl if T[x['ci']] == 'i'][0]['bbox']
    stem_w = (ib[2] - ib[0])            # ancho del asta de la i
    bar_h = stem_w * 0.92
    partes = []
    for k, x in enumerate(gl):
        ch = T[x['ci']]
        col = colores[x['ci']]
        if ch == 'C' and estilo_C:
            partes.append(letra_C(x['bbox'], f'{uid}{k}', col, OSCURO if col != OSCURO else MARINO))
        elif ch == 't' and estilo_t:
            b = x['bbox']
            partes.append(letra_t((b[0], b[1], b[2], b[3]), f'{uid}{k}', col, OSCURO if col != OSCURO else MARINO, xh_px, stem_w, bar_h))
        else:
            partes.append(f'<path fill="{col}" d="{x["d"]}"/>')
    return g.compose_word(''.join(partes), gl)


def main():
    os.makedirs(OUT, exist_ok=True)
    def cols(a, b, c):
        return [a]*4 + [b]*2 + [c]*4
    files = [
        ('s1  Code/time azul claro del CT · in azul oscuro · C y t estilo CT', palabra(cols(CLARO, OSCURO, CLARO), 's1')),
        ('s2  igual, "in" en azul marino', palabra(cols(CLARO, MARINO, CLARO), 's2')),
        ('s3  todo azul claro, solo C y t con la sombra', palabra(cols(CLARO, CLARO, CLARO), 's3')),
        ('s4  Code claro · in oscuro · time claro, letras planas (sin C ni t especiales)', palabra(cols(CLARO, OSCURO, CLARO), 's4', estilo_t=False, estilo_C=False)),
        ('s5  solo la C estilo CT, t normal', palabra(cols(CLARO, OSCURO, CLARO), 's5', estilo_t=False)),
    ]
    rows = ''
    for label, svg in files:
        name = label.split()[0]
        open(os.path.join(OUT, name + '.svg'), 'w').write(svg)
        rows += (f'<div class="fila"><div class="et">{label}</div><div class="card"><img src="{name}.svg" height="120"></div>'
                 f'<div class="card dark"><img src="{name}.svg" height="120"></div><div class="card"><img src="{name}.svg" height="30"></div></div>')
    b64 = g.ct_mark_b64()
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;padding:20px 28px;font-family:system-ui;background:#f1f3f4;width:1750px;box-sizing:border-box}}
    h1{{font-size:20px;margin:0 0 10px}} .fila{{display:flex;align-items:center;gap:14px;margin-bottom:12px}}
    .et{{width:300px;font-size:13px;color:#5f6368}} .card{{background:#fff;border-radius:12px;padding:16px 26px;display:flex;align-items:center}}
    .dark{{background:#202124}} img{{display:block}} .ref{{display:flex;align-items:center;gap:10px;font-size:13px;color:#5f6368;margin-bottom:14px}}
    </style></head><body><h1>Codeintime con las letras al estilo del logo CT</h1>
    <div class="ref"><img src="data:image/png;base64,{b64}" height="90"> ← referencia: la C con su sombra interior y la T con el corte diagonal y el pliegue</div>{rows}</body></html>'''
    open(os.path.join(OUT, 'preview.html'), 'w').write(html)
    print('ok', len(files))


if __name__ == '__main__':
    main()
