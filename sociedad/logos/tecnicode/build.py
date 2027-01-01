#!/usr/bin/env python3
"""Genera el logo de Tecnicode (SVG + PNG). Uso: python3 build.py
Misma familia que Velmek: letras geométricas de trazo, azul marino + un acento."""
import subprocess, pathlib

OUT = pathlib.Path(__file__).parent
NAVY, ACCENT, WHITE = "#0B1F3A", "#1F7AF5", "#FFFFFF"
T = 15.0          # grosor del trazo (altura de mayúscula = 100)
TRACK = 24.0      # espacio entre letras
R = 50 - T / 2    # radio del eje del trazo en las letras redondas

def letter_T(t=T, w=78.0):
    return w, f'<path d="M0,{t/2} H{w}"/><path d="M{w/2},0 V100"/>'

def letter_E(t=T, w=60.0):
    h = t / 2
    return w, (f'<path d="M{h},0 V100"/><path d="M0,{h} H{w}"/>'
               f'<path d="M0,50 H{w-8}"/><path d="M0,{100-h} H{w}"/>')

def letter_C(t=T, w=80.0):
    return w, f'<circle cx="50" cy="50" r="{R}"/>'          # el recorte de la caja abre la C

def letter_N(t=T, w=86.0):
    h = t / 2
    dx, dy = (w - t) * 0.4, 40.0
    return w, (f'<path d="M{h},0 V100"/><path d="M{w-h},0 V100"/>'
               f'<path d="M{h-dx:.2f},{-dy} L{w-h+dx:.2f},{100+dy}"/>')

def letter_I(t=T, w=T):
    return w, f'<path d="M{t/2},0 V100"/>'

def letter_O(t=T, w=100.0):
    return w, f'<circle cx="50" cy="50" r="{R}"/>'

def letter_D(t=T, w=88.0):
    h = t / 2
    x = w - 50
    return w, f'<path d="M{h},0 V100"/><path d="M0,{h} H{x} A{R},{R} 0 0 1 {x},{100-h} H0"/>'

WORD = [letter_T, letter_E, letter_C, letter_N, letter_I, letter_C, letter_O, letter_D, letter_E]

def wordmark(color):
    x, parts = 0.0, []
    for i, fn in enumerate(WORD):
        w, body = fn()
        parts.append(f'<g transform="translate({x:.2f},0)" clip-path="url(#c{i})">'
                     f'<clipPath id="c{i}"><rect x="0" y="0" width="{w}" height="100"/></clipPath>{body}</g>')
        x += w + TRACK
    width = x - TRACK
    return width, (f'<g fill="none" stroke="{color}" stroke-width="{T}" stroke-miterlimit="20" '
                   f'stroke-linejoin="miter">{"".join(parts)}</g>')

SYM_W = 100.0

def symbol(bar, acc, size=SYM_W):
    """Símbolo: dos corchetes de código < > que abrazan una T. Caja cuadrada."""
    t = 13.0
    d = 18.0                                   # fondo de cada corchete
    tw = 11.5                                  # mitad del ancho de la barra de la T (sin el trazo)
    c = size / 2
    k = 0.5                                    # prolongación para que el recorte corte en horizontal
    def chev(x_tip, x_open):
        dx = (x_open - x_tip)
        return (f'<path clip-path="url(#cs)" d="M{x_open+dx*k:.2f},{-50*k:.2f} L{x_tip:.2f},50 '
                f'L{x_open+dx*k:.2f},{100+50*k:.2f}" fill="none" stroke="{bar}" stroke-width="{t}" stroke-miterlimit="20"/>')
    tip = t * 0.5 * (1 + (50 / d) ** 2) ** 0.5 * d / 50   # la punta exterior toca el borde de la caja
    return (f'<g><clipPath id="cs"><rect x="0" y="0" width="{size}" height="100"/></clipPath>'
            f'{chev(tip, tip + d)}{chev(size - tip, size - tip - d)}'
            f'<rect x="{c-tw-t/2}" y="20" width="{2*tw+t}" height="{t}" fill="{acc}"/>'
            f'<rect x="{c-t/2}" y="20" width="{t}" height="60" fill="{acc}"/></g>')

def svg(w, h, body, bg=None):
    rect = f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Tecnicode">{rect}{body}</svg>\n')

def horizontal(bar, acc, text, bg=None, pad=60.0):
    ww, wm = wordmark(text)
    s, ws = 1.3, 1.0
    sym_h, sym_w = 100 * s, SYM_W * s
    gap = 52.0
    W = pad * 2 + sym_w + gap + ww * ws
    H = pad * 2 + sym_h
    body = (f'<g transform="translate({pad},{pad}) scale({s})">{symbol(bar, acc)}</g>'
            f'<g transform="translate({pad+sym_w+gap:.2f},{pad+(sym_h-100*ws)/2:.2f}) scale({ws})">{wm}</g>')
    return svg(W, H, body, bg)

def vertical(bar, acc, text, bg=None, pad=70.0):
    ww, wm = wordmark(text)
    s, ws = 1.9, 0.6
    W = pad * 2 + max(SYM_W * s, ww * ws)
    H = pad * 2 + 100 * s + 56 + 100 * ws
    body = (f'<g transform="translate({(W-SYM_W*s)/2:.2f},{pad}) scale({s})">{symbol(bar, acc)}</g>'
            f'<g transform="translate({(W-ww*ws)/2:.2f},{pad+100*s+56:.2f}) scale({ws})">{wm}</g>')
    return svg(W, H, body, bg)

def square_logo(bar, acc, text, bg, size=800.0):
    """Logo vertical centrado en un cuadrado con fondo: perfiles y redes."""
    ww, wm = wordmark(text)
    s, ws, gap = 2.6, 0.72, 78.0
    h = 100 * s + gap + 100 * ws
    y0 = (size - h) / 2
    body = (f'<g transform="translate({(size-SYM_W*s)/2:.2f},{y0:.2f}) scale({s})">{symbol(bar, acc)}</g>'
            f'<g transform="translate({(size-ww*ws)/2:.2f},{y0+100*s+gap:.2f}) scale({ws})">{wm}</g>')
    return svg(size, size, body, bg)

def only_symbol(bar, acc, bg=None, pad=40.0):
    return svg(SYM_W + pad * 2, 100 + pad * 2, f'<g transform="translate({pad},{pad})">{symbol(bar, acc)}</g>', bg)

def icon(bg, bar, acc, size=512.0, radius=112.0):
    s = 3.1
    body = (f'<rect width="{size}" height="{size}" rx="{radius}" fill="{bg}"/>'
            f'<g transform="translate({(size-SYM_W*s)/2:.2f},{(size-100*s)/2:.2f}) scale({s})">{symbol(bar, acc)}</g>')
    return svg(size, size, body)

FILES = {
    "tecnicode-logo.svg":                 vertical(NAVY, ACCENT, NAVY),
    "tecnicode-logo-cuadrado.svg":        square_logo(NAVY, ACCENT, NAVY, WHITE),
    "tecnicode-logo-cuadrado-marino.svg": square_logo(WHITE, ACCENT, WHITE, NAVY),
    "tecnicode-horizontal.svg":           horizontal(NAVY, ACCENT, NAVY),
    "tecnicode-horizontal-negativo.svg":  horizontal(WHITE, ACCENT, WHITE, bg=NAVY),
    "tecnicode-horizontal-blanco.svg":    horizontal(WHITE, ACCENT, WHITE),
    "tecnicode-horizontal-mono.svg":      horizontal(NAVY, NAVY, NAVY),
    "tecnicode-vertical-negativo.svg":    vertical(WHITE, ACCENT, WHITE, bg=NAVY),
    "tecnicode-simbolo.svg":              only_symbol(NAVY, ACCENT),
    "tecnicode-icono.svg":                icon(NAVY, WHITE, ACCENT),
}

def png(svg_name, scale=2):
    src = OUT / svg_name
    txt = src.read_text()
    vb = txt.split('viewBox="0 0 ')[1].split('"')[0].split()
    w, h = int(float(vb[0])), int(float(vb[1]))
    html = OUT / "_tmp.html"
    html.write_text(f'<html><body style="margin:0;background:transparent">{txt}</body></html>')
    dst = OUT / "png" / svg_name.replace(".svg", ".png")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars",
                    "--default-background-color=00000000", f"--force-device-scale-factor={scale}",
                    f"--window-size={w},{h+300}", f"--screenshot={dst}", html.as_uri()],
                   check=True, capture_output=True)
    html.unlink()
    from PIL import Image
    Image.open(dst).crop((0, 0, w * scale, h * scale)).save(dst)

if __name__ == "__main__":
    (OUT / "png").mkdir(exist_ok=True)
    for name, content in FILES.items():
        (OUT / name).write_text(content)
        png(name)
    print("OK:", ", ".join(FILES))
