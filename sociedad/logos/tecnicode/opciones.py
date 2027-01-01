#!/usr/bin/env python3
"""Opciones de logo para Tecnicode (empresa de software). Uso: python3 opciones.py"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "velmek"))
import build as B

OUT = pathlib.Path(__file__).parent
B.OUT = OUT
NAVY, ACC, WHITE = "#0B1F3A", "#2F7BFF", "#FFFFFF"

# ---- Letras: trazos de grosor t, altura 100. Devuelven (ancho, cuerpo SVG)
def L_T(t, w=78.0): return w, f'<path d="M0,{t/2} H{w}"/><path d="M{w/2},0 V100"/>'
def L_E(t, w=60.0): return B.letter_E(t=t, w=w)
def L_I(t, w=None): return t, f'<path d="M{t/2},0 V100"/>'
def L_N(t, w=86.0):
    h = t / 2; dx = w - 2*h
    return w, (f'<path d="M{h},0 V100"/><path d="M{w-h},0 V100"/>'
               f'<path d="M{h-dx*0.3:.2f},-30 L{w-h+dx*0.3:.2f},130"/>')
def L_O(t, w=100.0): return w, f'<circle cx="50" cy="50" r="{50-t/2}"/>'
def L_C(t, w=None, ang=44.0):
    r = 50 - t/2; a = math.radians(ang)
    x, dy = 50 + r*math.cos(a), r*math.sin(a)
    return 50 + (50)*math.cos(a) + 2, f'<path d="M{x:.2f},{50-dy:.2f} A{r},{r} 0 1 0 {x:.2f},{50+dy:.2f}"/>'
def L_D(t, w=86.0):
    h = t / 2; r = 50 - h; c = w - 50
    return w, f'<path d="M{h},{h} H{c} A{r},{r} 0 0 1 {c},{100-h} H{h} Z"/>'
LET = dict(T=L_T, E=L_E, I=L_I, N=L_N, O=L_O, C=L_C, D=L_D)

def word(text, colors, t=15.0, track=22.0, pid="w"):
    if isinstance(colors, str): colors = [colors] * len(text)
    x, parts = 0.0, []
    for i, (ch, c) in enumerate(zip(text, colors)):
        w, body = LET[ch](t)
        parts.append(f'<g transform="translate({x:.2f},0)" clip-path="url(#{pid}{i})" stroke="{c}">'
                     f'<clipPath id="{pid}{i}"><rect x="-1" y="0" width="{w+2:.2f}" height="100"/></clipPath>{body}</g>')
        x += w + track
    return x - track, (f'<g fill="none" stroke-width="{t}" stroke-miterlimit="20" stroke-linejoin="miter">'
                       f'{"".join(parts)}</g>')

def two(fg, t=15.0, track=22.0):          # TECNI + CODE en dos tonos
    return word("TECNICODE", [fg]*5 + [ACC]*4, t=t, track=track)

def lockup(mark, mark_w, wordsvg, ww, bg, s=1.35, gap=50.0, pad=60.0, post="", post_w=0.0):
    W, H = pad*2 + mark_w*s + gap + ww + post_w, pad*2 + 100*s
    y = pad + (100*s - 100) / 2
    body = (f'<g transform="translate({pad},{pad}) scale({s})">{mark}</g>'
            f'<g transform="translate({pad+mark_w*s+gap:.2f},{y:.2f})">{wordsvg}{post}</g>')
    return B.svg(W, H, body, bg)

# A · Dos tonos: TECNI en marino, CODE en azul, grueso
def op_a(fg, bg):
    ww, w = word("TECNICODE", [fg]*5 + [ACC]*4, t=20.0, track=19.0)
    return B.svg(ww + 120, 220, f'<g transform="translate(60,60)">{w}</g>', bg)

# B · Cursor: icono con la T y el cursor de escribir código
def op_b(fg, bg):
    ink = bg or WHITE
    mark = (f'<rect width="100" height="100" rx="20" fill="{fg}"/>'
            f'<rect x="20" y="24" width="44" height="15" fill="{ink}"/><rect x="34.5" y="24" width="15" height="54" fill="{ink}"/>'
            f'<rect x="60" y="63" width="22" height="15" fill="{ACC}"/>')
    ww, w = two(fg)
    return lockup(mark, 100, w, ww, bg)

# C · Prompt: el «>» de la terminal delante del nombre, con cursor al final
def op_c(fg, bg):
    mark = (f'<clipPath id="pc"><rect x="0" y="0" width="60" height="100"/></clipPath>'
            f'<path clip-path="url(#pc)" d="M-6,-8 L42,50 L-6,108" fill="none" stroke="{ACC}" stroke-width="18" stroke-miterlimit="20"/>')
    ww, w = word("TECNICODE", fg)
    post = f'<rect x="{ww+16:.1f}" y="85" width="54" height="15" fill="{ACC}"/>'
    return lockup(mark, 56, w, ww, bg, s=1.0, gap=34.0, post=post, post_w=70.0)

# D · Etiqueta: la T entre «<» y «>», como una etiqueta de código
def op_d(fg, bg):
    def chev(x, d): return (f'<path d="M{x+d*30},6 L{x},50 L{x+d*30},94" fill="none" stroke="{ACC}" '
                            f'stroke-width="13" stroke-miterlimit="20"/>')
    mark = (chev(10, 1) + chev(150, -1) +
            f'<rect x="50" y="10" width="60" height="15" fill="{fg}"/><rect x="72.5" y="10" width="15" height="80" fill="{fg}"/>')
    ww, w = two(fg)
    return lockup(mark, 160, w, ww, bg, s=1.2)

# E · Corchetes: el nombre entre corchetes
def op_e(fg, bg):
    ww, w = word("TECNICODE", fg)
    br = lambda x, d: (f'<path d="M{x+d*26},-17 H{x} V117 H{x+d*26}" fill="none" stroke="{ACC}" stroke-width="13"/>')
    body = f'<g transform="translate(110,80)">{br(-44, 1)}{w}{br(ww+44, -1)}</g>'
    return B.svg(ww + 220, 260, body, bg)

# F · Módulos: T hecha de bloques, uno en azul (software a medida, por piezas)
def op_f(fg, bg):
    q, g = 29.0, 6.5
    cells = [(0,0,fg),(1,0,fg),(2,0,ACC),(1,1,fg),(1,2,fg)]
    mark = "".join(f'<rect x="{c*(q+g):.1f}" y="{r*(q+g):.1f}" width="{q}" height="{q}" rx="4" fill="{col}"/>'
                   for c, r, col in cells)
    ww, w = two(fg)
    return lockup(mark, 100, w, ww, bg)

# G · Comentario: «//» delante del nombre, como un comentario de código
def op_g(fg, bg):
    mark = (f'<polygon points="30,0 50,0 20,100 0,100" fill="{ACC}"/>'
            f'<polygon points="66,0 86,0 56,100 36,100" fill="{ACC}"/>')
    ww, w = word("TECNICODE", fg, t=17.0, track=21.0)
    return lockup(mark, 86, w, ww, bg, s=1.0, gap=40.0)

OPS = [("a", "Dos tonos", "Solo el nombre, grueso: TECNI en marino y CODE en azul. Se lee de un vistazo.", op_a),
       ("b", "Cursor", "Icono con la T y el cursor de escribir código. Sirve solo como icono de app.", op_b),
       ("c", "Prompt", "El «>» de la terminal delante y el cursor detrás.", op_c),
       ("d", "Etiqueta", "La T entre «<» y «>», como una etiqueta de código.", op_d),
       ("e", "Corchetes", "El nombre entre corchetes azules.", op_e),
       ("f", "Módulos", "T hecha de bloques, uno en azul: software a medida, pieza a pieza.", op_f),
       ("g", "Comentario", "«//» delante del nombre, como un comentario de código.", op_g)]

if __name__ == "__main__":
    (OUT / "png").mkdir(exist_ok=True)
    cards = []
    for key, name, desc, fn in OPS:
        (OUT / f"tecnicode-{key}.svg").write_text(fn(NAVY, None))
        (OUT / f"tecnicode-{key}-oscuro.svg").write_text(fn(WHITE, NAVY))
        B.png(f"tecnicode-{key}.svg")
        cards.append(f'<figure><div class="pair"><div><img src="tecnicode-{key}.svg"></div>'
                     f'<div class="dark"><img src="tecnicode-{key}-oscuro.svg"></div></div>'
                     f'<figcaption><b>{key.upper()} · {name}</b> {desc}</figcaption></figure>')
    (OUT / "opciones.html").write_text(f'''<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Tecnicode — opciones de logo</title>
<style>
body{{margin:0;font-family:system-ui,sans-serif;background:#eef1f5;color:#0B1F3A}}
h1{{max-width:1200px;margin:0 auto;padding:28px 16px 0;font-size:22px}}
main{{max-width:1200px;margin:0 auto;padding:20px 16px 40px;display:grid;gap:18px}}
figure{{margin:0;background:#fff;border-radius:10px;overflow:hidden;border:1px solid #d9dee6}}
.pair{{display:grid;grid-template-columns:1fr 1fr}}
.pair>div{{display:flex;align-items:center;justify-content:center;padding:14px;min-height:150px}}
.pair>.dark{{background:#0B1F3A}}
img{{max-width:100%;max-height:120px}}
figcaption{{padding:12px 18px;font-size:14px;border-top:1px solid #d9dee6}}figcaption b{{margin-right:8px}}
@media(max-width:700px){{.pair{{grid-template-columns:1fr}}}}
</style><h1>Tecnicode — opciones de logo</h1><main>{"".join(cards)}</main></html>''')
    print("OK")
