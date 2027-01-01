#!/usr/bin/env python3
"""Genera el logo de Velmek (SVG + PNG). Uso: python3 build.py"""
import math, subprocess, pathlib

OUT = pathlib.Path(__file__).parent
NAVY, ACCENT, WHITE = "#0B1F3A", "#F2541B", "#FFFFFF"
T = 15.0          # grosor del trazo de las letras (altura de mayúscula = 100)
TRACK = 24.0      # espacio entre letras

def apex_y(half_w, t, tip=100.0):
    """Altura del vértice (eje del trazo) para que la punta exterior toque `tip`."""
    y = 70.0
    for _ in range(40):
        ang = math.atan2(half_w, y)          # semiángulo en el vértice
        y = tip - (t / 2) / math.sin(ang)
    return y

def letter_V(t=T, w=92.0):
    hw = w / 2 - t * 0.62
    ay = apex_y(hw, t)
    k = 40 / ay                               # prolongación por encima de y=0
    return w, f'<path d="M{w/2-hw*(1+k):.2f},-40 L{w/2:.2f},{ay:.2f} L{w/2+hw*(1+k):.2f},-40"/>'

def letter_E(t=T, w=60.0):
    h = t / 2
    return w, (f'<path d="M{h},0 V100"/><path d="M0,{h} H{w}"/>'
               f'<path d="M0,50 H{w-8}"/><path d="M0,{100-h} H{w}"/>')

def letter_L(t=T, w=56.0):
    h = t / 2
    return w, f'<path d="M{h},0 V100"/><path d="M0,{100-h} H{w}"/>'

def letter_M(t=T, w=104.0):
    h = t / 2
    hw = w / 2 - h
    ay = apex_y(hw, t * 0.9, tip=86.0)
    k = 40 / ay
    return w, (f'<path d="M{h},0 V100"/><path d="M{w-h},0 V100"/>'
               f'<path d="M{w/2-hw*(1+k):.2f},-40 L{w/2:.2f},{ay:.2f} L{w/2+hw*(1+k):.2f},-40"/>')

def letter_K(t=T, w=74.0):
    h = t / 2
    x0 = t + 1.5
    return w, (f'<path d="M{h},0 V100"/>'
               f'<path d="M{w+22},-30 L{x0:.2f},50 L{w+22},130" stroke-linejoin="miter"/>')

def wordmark(color):
    x, parts = 0.0, []
    for i, fn in enumerate([letter_V, letter_E, letter_L, letter_M, letter_E, letter_K]):
        w, body = fn()
        parts.append(f'<g transform="translate({x:.2f},0)" clip-path="url(#c{i})">'
                     f'<clipPath id="c{i}"><rect x="0" y="0" width="{w}" height="100"/></clipPath>{body}</g>')
        x += w + TRACK
    width = x - TRACK
    g = (f'<g fill="none" stroke="{color}" stroke-width="{T}" stroke-miterlimit="20" '
         f'stroke-linejoin="miter">{"".join(parts)}</g>')
    return width, g

SYM_W = 100.0     # símbolo cuadrado: cabe en favicon y perfiles sin aire sobrante

def symbol(bar, vee, size=SYM_W):
    """Símbolo: una M cuyos montantes abrazan una V. Caja cuadrada."""
    t = 17.0
    hw = 17.5
    ay = apex_y(hw, t, tip=100.0)
    k = 40 / ay
    c = size / 2
    return (f'<g><clipPath id="cs"><rect x="0" y="0" width="{size}" height="100"/></clipPath>'
            f'<rect x="0" y="0" width="{t}" height="100" fill="{bar}"/>'
            f'<rect x="{size-t}" y="0" width="{t}" height="100" fill="{bar}"/>'
            f'<path clip-path="url(#cs)" d="M{c-hw*(1+k):.2f},-40 L{c:.2f},{ay:.2f} L{c+hw*(1+k):.2f},-40" '
            f'fill="none" stroke="{vee}" stroke-width="{t}" stroke-miterlimit="20"/></g>')

def svg(w, h, body, bg=None):
    rect = f'<rect width="{w:.0f}" height="{h:.0f}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Velmek">{rect}{body}</svg>\n')

def horizontal(bar, vee, text, bg=None, pad=60.0):
    ww, wm = wordmark(text)
    s, ws = 1.3, 1.0                       # escala del símbolo y de la palabra
    sym_h, sym_w = 100 * s, SYM_W * s
    gap = 52.0
    W = pad * 2 + sym_w + gap + ww * ws
    H = pad * 2 + sym_h
    body = (f'<g transform="translate({pad},{pad}) scale({s})">{symbol(bar, vee)}</g>'
            f'<g transform="translate({pad+sym_w+gap:.2f},{pad+(sym_h-100*ws)/2:.2f}) scale({ws})">{wm}</g>')
    return svg(W, H, body, bg)

def vertical(bar, vee, text, bg=None, pad=70.0):
    ww, wm = wordmark(text)
    s, ws = 1.9, 0.72
    W = pad * 2 + max(SYM_W * s, ww * ws)
    H = pad * 2 + 100 * s + 56 + 100 * ws
    body = (f'<g transform="translate({(W-SYM_W*s)/2:.2f},{pad}) scale({s})">{symbol(bar, vee)}</g>'
            f'<g transform="translate({(W-ww*ws)/2:.2f},{pad+100*s+56:.2f}) scale({ws})">{wm}</g>')
    return svg(W, H, body, bg)

def square_logo(bar, vee, text, bg, size=800.0):
    """Logo principal (vertical) centrado en un cuadrado con fondo: perfiles y redes."""
    ww, wm = wordmark(text)
    s, ws, gap = 2.6, 0.95, 78.0
    h = 100 * s + gap + 100 * ws
    y0 = (size - h) / 2
    body = (f'<g transform="translate({(size-SYM_W*s)/2:.2f},{y0:.2f}) scale({s})">{symbol(bar, vee)}</g>'
            f'<g transform="translate({(size-ww*ws)/2:.2f},{y0+100*s+gap:.2f}) scale({ws})">{wm}</g>')
    return svg(size, size, body, bg)

def only_symbol(bar, vee, bg=None, pad=40.0):
    return svg(SYM_W + pad * 2, 100 + pad * 2, f'<g transform="translate({pad},{pad})">{symbol(bar, vee)}</g>', bg)

def icon(bg, bar, vee, size=512.0, radius=112.0):
    s = 3.1
    body = (f'<rect width="{size}" height="{size}" rx="{radius}" fill="{bg}"/>'
            f'<g transform="translate({(size-SYM_W*s)/2:.2f},{(size-100*s)/2:.2f}) scale({s})">{symbol(bar, vee)}</g>')
    return svg(size, size, body)

FILES = {
    "velmek-logo.svg":                vertical(NAVY, ACCENT, NAVY),          # LOGO PRINCIPAL (elegido 14-nov-2026)
    "velmek-logo-cuadrado.svg":       square_logo(NAVY, ACCENT, NAVY, WHITE),
    "velmek-logo-cuadrado-marino.svg": square_logo(WHITE, ACCENT, WHITE, NAVY),
    "velmek-horizontal.svg":          horizontal(NAVY, ACCENT, NAVY),
    "velmek-horizontal-negativo.svg": horizontal(WHITE, ACCENT, WHITE, bg=NAVY),
    "velmek-horizontal-blanco.svg":   horizontal(WHITE, ACCENT, WHITE),
    "velmek-horizontal-mono.svg":     horizontal(NAVY, NAVY, NAVY),
    "velmek-vertical.svg":            vertical(NAVY, ACCENT, NAVY),
    "velmek-vertical-negativo.svg":   vertical(WHITE, ACCENT, WHITE, bg=NAVY),
    "velmek-simbolo.svg":             only_symbol(NAVY, ACCENT),
    "velmek-icono.svg":               icon(NAVY, WHITE, ACCENT),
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
