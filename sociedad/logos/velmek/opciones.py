#!/usr/bin/env python3
"""Opciones alternativas de logo para Velmek. Uso: python3 opciones.py"""
import pathlib, subprocess
import build as B

OUT = pathlib.Path(__file__).parent / "opciones"
B.OUT = OUT
NAVY, ACC, WHITE = B.NAVY, B.ACCENT, B.WHITE

def wm(colors, t=15.0, track=24.0, widths=(92, 60, 56, 104, 60, 74), pid="w"):
    """Palabra VELMEK. `colors`: un color o lista de 6."""
    if isinstance(colors, str): colors = [colors] * 6
    fns = [B.letter_V, B.letter_E, B.letter_L, B.letter_M, B.letter_E, B.letter_K]
    x, parts = 0.0, []
    for i, (fn, w, c) in enumerate(zip(fns, widths, colors)):
        w, body = fn(t=t, w=float(w))
        parts.append(f'<g transform="translate({x:.2f},0)" clip-path="url(#{pid}{i})" stroke="{c}">'
                     f'<clipPath id="{pid}{i}"><rect x="0" y="0" width="{w}" height="100"/></clipPath>{body}</g>')
        x += w + track
    return x - track, (f'<g fill="none" stroke-width="{t}" stroke-miterlimit="20" stroke-linejoin="miter">'
                       f'{"".join(parts)}</g>')

def vpoly(cx, top, bottom, half, arm):
    """V maciza de puntas planas arriba y vértice en punta."""
    inner = top + (half - arm) * (bottom - top) / half
    pts = [(cx-half, top), (cx-half+arm, top), (cx, inner), (cx+half-arm, top), (cx+half, top), (cx, bottom)]
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)

def lockup(mark, mark_w, text, bg, s=1.35, ws=1.0, gap=54.0, pad=60.0, t=15.0):
    ww, w = wm(text, t=t)
    W, H = pad*2 + mark_w*s + gap + ww*ws, pad*2 + 100*s
    body = (f'<g transform="translate({pad},{pad}) scale({s})">{mark}</g>'
            f'<g transform="translate({pad+mark_w*s+gap:.2f},{pad+(100*s-100*ws)/2:.2f}) scale({ws})">{w}</g>')
    return B.svg(W, H, body, bg)

# ---- B · Logotipo puro: solo el nombre, grueso, con la V en naranja
def op_b(fg, bg):
    ww, w = wm([ACC] + [fg]*5, t=21.0, track=21.0, widths=(106, 68, 62, 118, 68, 86))
    pad = 60.0
    return B.svg(ww + pad*2, 100 + pad*2, f'<g transform="translate({pad},{pad})">{w}</g>', bg)

# ---- C · Placa: el nombre dentro de una placa industrial con filete naranja
def op_c(fg, bg):
    plate, text = (fg, bg or WHITE)
    ww, w = wm(text, t=16.0, track=26.0)
    px, py, pad, s = 64.0, 48.0, 50.0, 0.9
    PW, PH = ww*s + px*2 + 22, 100*s + py*2
    body = (f'<g transform="translate({pad},{pad})"><rect width="{PW:.1f}" height="{PH:.1f}" fill="{plate}"/>'
            f'<rect width="22" height="{PH:.1f}" fill="{ACC}"/>'
            f'<g transform="translate({px+22},{py}) scale({s})">{w}</g></g>')
    return B.svg(PW + pad*2, PH + pad*2, body, bg)

# ---- D · Tuerca: hexágono con la V dentro
def op_d(fg, bg):
    hexa = "50,0 93.3,25 93.3,75 50,100 6.7,75 6.7,25"
    mark = (f'<polygon points="{hexa}" fill="{fg}"/>'
            f'<polygon points="{vpoly(50, 27, 80, 27, 13.5)}" fill="{ACC}"/>')
    return lockup(mark, 100, fg, bg)

# ---- E · Doble cheurón: dos V encajadas (precisión, avance)
def op_e(fg, bg):
    mark = (f'<polygon points="{vpoly(50, 0, 100, 50, 17)}" fill="{fg}"/>'
            f'<polygon points="{vpoly(50, 0, 48, 24, 15)}" fill="{ACC}"/>')
    return lockup(mark, 100, fg, bg)

# ---- F · Circuito: V de pistas con nodos (mecánica + electrónica)
def op_f(fg, bg):
    hole = bg or WHITE
    mark = (f'<path d="M16,16 L50,84 L84,16" fill="none" stroke="{fg}" stroke-width="10" stroke-linejoin="round"/>'
            f'<circle cx="16" cy="16" r="11" fill="{hole}" stroke="{fg}" stroke-width="8"/>'
            f'<circle cx="84" cy="16" r="11" fill="{hole}" stroke="{fg}" stroke-width="8"/>'
            f'<circle cx="50" cy="84" r="15" fill="{ACC}"/>')
    return lockup(mark, 100, fg, bg)

# ---- G · Chapa plegada: V de dos piezas que se cruzan
def op_g(fg, bg):
    mark = (f'<polygon points="100,0 72,0 36,100 64,100" fill="{ACC}"/>'
            f'<polygon points="0,0 28,0 64,100 36,100" fill="{fg}"/>')
    return lockup(mark, 100, fg, bg)

# ---- H · Dinámico: nombre inclinado con trazo naranja
def op_h(fg, bg):
    ww, w = wm(fg, t=19.0, track=20.0, widths=(100, 64, 60, 112, 64, 82))
    pad, k = 60.0, 0.249  # tan(14°)
    body = (f'<g transform="translate({pad+100*k:.1f},{pad}) skewX(-14)">'
            f'<rect x="0" y="0" width="20" height="100" fill="{ACC}"/>'
            f'<rect x="32" y="0" width="9" height="100" fill="{ACC}"/>'
            f'<g transform="translate(66,0)">{w}</g></g>')
    return B.svg(ww + 66 + 100*k + pad*2, 100 + pad*2, body, bg)

OPS = [("b", "Logotipo puro", "Solo el nombre, grueso, con la V en naranja. El más directo para ferias y rótulos.", op_b),
       ("c", "Placa", "El nombre en una placa, como la chapa de características de una máquina.", op_c),
       ("d", "Tuerca", "Hexágono con la V dentro. Lectura mecánica inmediata.", op_d),
       ("e", "Doble cheurón", "Dos V encajadas: precisión y avance.", op_e),
       ("f", "Circuito", "V hecha de pistas y nodos: mecánica más electrónica.", op_f),
       ("g", "Chapa plegada", "V de dos piezas que se cruzan, como chapa doblada.", op_g),
       ("h", "Dinámico", "Nombre inclinado con trazo naranja. Sensación de velocidad.", op_h)]

if __name__ == "__main__":
    (OUT / "png").mkdir(parents=True, exist_ok=True)
    cards = ['<figure class="ref"><div class="pair"><div><img src="../velmek-horizontal.svg"></div>'
             '<div class="dark"><img src="../velmek-horizontal-blanco.svg"></div></div>'
             '<figcaption><b>A · Monograma (el actual)</b> M que abraza una V.</figcaption></figure>']
    for key, name, desc, fn in OPS:
        (OUT / f"velmek-{key}.svg").write_text(fn(NAVY, None))
        (OUT / f"velmek-{key}-oscuro.svg").write_text(fn(WHITE, NAVY))
        B.png(f"velmek-{key}.svg")
        cards.append(f'<figure><div class="pair"><div><img src="velmek-{key}.svg"></div>'
                     f'<div class="dark"><img src="velmek-{key}-oscuro.svg"></div></div>'
                     f'<figcaption><b>{key.upper()} · {name}</b> {desc}</figcaption></figure>')
    (OUT / "opciones.html").write_text(f'''<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Velmek — opciones de logo</title>
<style>
body{{margin:0;font-family:system-ui,sans-serif;background:#eef1f5;color:#0B1F3A}}
h1{{max-width:1200px;margin:0 auto;padding:28px 16px 0;font-size:22px}}
main{{max-width:1200px;margin:0 auto;padding:20px 16px 40px;display:grid;gap:18px}}
figure{{margin:0;background:#fff;border-radius:10px;overflow:hidden;border:1px solid #d9dee6}}
.pair{{display:grid;grid-template-columns:1fr 1fr}}
.pair>div{{display:flex;align-items:center;justify-content:center;padding:14px;min-height:150px}}
.pair>.dark{{background:#0B1F3A}}
img{{max-width:100%;max-height:150px}}
figcaption{{padding:12px 18px;font-size:14px;border-top:1px solid #d9dee6}}figcaption b{{margin-right:8px}}
.ref{{opacity:.8}}
@media(max-width:700px){{.pair{{grid-template-columns:1fr}}}}
</style><h1>Velmek — opciones de logo</h1><main>{"".join(cards)}</main></html>''')
    print("OK")
