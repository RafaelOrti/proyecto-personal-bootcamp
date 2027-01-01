# Generador de propuestas de logo para Codeintime.
# Convierte el texto a trazados (Roboto Bold) para que el SVG sea portable
# sin depender de fuentes instaladas, y compone marca + palabra en varias
# disposiciones. Salida: SVG por variante + preview.html.
import os, sys, math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'Roboto-Bold.ttf')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')

AZUL = '#1a73e8'
AZUL_OSCURO = '#1967d2'
GRIS = '#202124'
BLANCO = '#ffffff'
NEGRO = '#000000'

tt = TTFont(FONT)
GS = tt.getGlyphSet()
ORDER = tt.getGlyphOrder()
CMAP = tt.getBestCmap()
UPEM = tt['head'].unitsPerEm
CAP = tt['OS/2'].sCapHeight      # 1456
XH = tt['OS/2'].sxHeight         # 1082

blob = hb.Blob.from_file_path(FONT)
face = hb.Face(blob)
hbfont = hb.Font(face)


def shape(text):
    """Devuelve lista de glifos posicionados en unidades de fuente:
    (indice_caracter, nombre_glifo, x, y) y el avance total."""
    buf = hb.Buffer()
    buf.add_codepoints([ord(c) for c in text])
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    x = y = 0
    out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((info.cluster, ORDER[info.codepoint], x + pos.x_offset, y + pos.y_offset))
        x += pos.x_advance
        y += pos.y_advance
    return out, x


def glyph_path(gname, scale, dx, dy):
    """Trazado SVG del glifo, con el eje Y invertido (SVG crece hacia abajo).
    La línea base queda en dy; las letras suben hacia y menor."""
    pen = SVGPathPen(GS)
    tpen = TransformPen(pen, (scale, 0, 0, -scale, dx, dy))
    GS[gname].draw(tpen)
    return pen.getCommands()


def glyph_bounds(gname):
    bp = BoundsPen(GS)
    GS[gname].draw(bp)
    return bp.bounds


def wordmark(text, cap_px, colors, clock_i=False, tracking=0.0, clock_style='hands', clock_all=False, clock_color=None):
    """Palabra como trazados. cap_px = altura de mayúsculas en px.
    colors: función indice_caracter -> color.
    clock_i: sustituye el punto de la última 'i' por un reloj.
    Devuelve (svg_fragment, ancho_px, alto_sobre_baseline_px, bajo_baseline_px)."""
    scale = cap_px / CAP
    t = text
    idx_clock = None
    idxs = []
    if clock_i:
        idxs = [i for i, ch in enumerate(t) if ch == 'i'] if clock_all else [t.rfind('i')]
        idx_clock = idxs[-1]
        for k in idxs:
            t = t[:k] + '\u0131' + t[k + 1:]
    glyphs, adv = shape(t)
    parts = []
    extra = 0.0
    top = 0
    bottom = 0
    clock_x = None
    clock_xs = {}
    for i, (ci, gname, gx, gy) in enumerate(glyphs):
        dx = (gx + extra) * scale
        d = glyph_path(gname, scale, dx, -gy * scale)
        parts.append(f'<path fill="{colors(ci)}" d="{d}"/>')
        b = glyph_bounds(gname)
        if b:
            top = max(top, b[3])
            bottom = min(bottom, b[1])
            if ci in idxs:
                clock_xs[ci] = dx + (b[0] + b[2]) / 2 * scale
                clock_x = clock_xs[ci]
        extra += tracking * UPEM
    width = (adv + extra - tracking * UPEM) * scale if glyphs else 0
    if idx_clock is not None and clock_xs:
        # Reloj en el hueco del punto de la i. Radios en unidades de fuente.
        if clock_style == 'ring':
            r_out, stroke, gap_y = 250, 120, 120
        else:
            r_out, stroke, gap_y = 300, 110, 110
        cy = -(XH + gap_y + r_out) * scale
        r = (r_out - stroke / 2) * scale
        sw = stroke * scale
        hand = (r_out - stroke) * 0.78 * scale
        for k, cx in clock_xs.items():
            col = clock_color or colors(k)
            manos = '' if clock_style == 'ring' else f'<path d="M{cx:.2f} {cy - hand:.2f} V{cy:.2f} H{cx + hand * 0.8:.2f}"/>'
            parts.append(
                f'<g fill="none" stroke="{col}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round">'
                f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/>{manos}</g>')
        top = max(top, XH + gap_y + 2 * r_out)
    return ''.join(parts), width, top * scale, -bottom * scale


def _anillo(size, color, gap_deg, sw):
    c = size / 2
    r = c - sw / 2 - size * 0.02
    if gap_deg == 0:
        return f'<circle cx="{c:.2f}" cy="{c:.2f}" r="{r:.2f}" fill="none" stroke="{color}" stroke-width="{sw:.2f}"/>'
    a0 = math.radians(gap_deg)
    a1 = math.radians(360 - gap_deg)
    return (f'<path fill="none" stroke="{color}" stroke-width="{sw:.2f}" stroke-linecap="round" '
            f'd="M{c + r * math.cos(a0):.2f} {c + r * math.sin(a0):.2f} A{r:.2f} {r:.2f} 0 1 1 '
            f'{c + r * math.cos(a1):.2f} {c + r * math.sin(a1):.2f}"/>')


def mark_reloj(size, color, color2=None, stroke_ratio=0.135, gap_deg=40, apex_off=0.10, hand_len=0.30, hand_deg=45):
    """Marca A: anillo abierto por la derecha (la C de Codeintime, y la esfera de
    un reloj) con un chevrón > que apunta hacia la abertura (código, avanzar,
    entregar). size = lado en px."""
    color2 = color2 or color
    c = size / 2
    sw = size * stroke_ratio
    ax = c + apex_off * size
    dx = hand_len * size * math.cos(math.radians(hand_deg))
    dy = hand_len * size * math.sin(math.radians(hand_deg))
    return (f'<g stroke-linejoin="round" stroke-linecap="round">{_anillo(size, color, gap_deg, sw)}'
            f'<path fill="none" stroke="{color2}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round" '
            f'd="M{ax - dx:.2f} {c - dy:.2f} L{ax:.2f} {c:.2f} L{ax - dx:.2f} {c + dy:.2f}"/></g>')


def mark_manecillas(size, color, color2=None, stroke_ratio=0.135, gap_deg=40, l1=0.30, l2=0.24, deg2=-30):
    """Marca C: la misma C abierta, pero con manecillas de reloj (12 y 2)."""
    color2 = color2 or color
    c = size / 2
    sw = size * stroke_ratio
    x2 = c + l2 * size * math.cos(math.radians(deg2))
    y2 = c + l2 * size * math.sin(math.radians(deg2))
    return (f'<g>{_anillo(size, color, gap_deg, sw)}'
            f'<path fill="none" stroke="{color2}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round" '
            f'd="M{c:.2f} {c - l1 * size:.2f} L{c:.2f} {c:.2f} L{x2:.2f} {y2:.2f}"/></g>')


def mark_tile(size, bg, fg):
    """Ficha redondeada (estilo icono de app) con la marca en negativo."""
    r = size * 0.24
    inner = size * 0.68
    off = (size - inner) / 2
    return (f'<rect width="{size}" height="{size}" rx="{r:.2f}" fill="{bg}"/>'
            f'<g transform="translate({off:.2f} {off:.2f})">{mark_manecillas(inner, fg)}</g>')


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w:.2f}" height="{h:.2f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" '
            f'width="{w:.2f}" height="{h:.2f}">{rect}{body}</svg>')


def compose(mark_fn, mark_size, word, layout, bg=None, pad_ratio=0.35):
    """Compone marca + palabra. word = (frag, ancho, arriba, abajo).
    layout: horizontal | apilado | icono | palabra."""
    frag, ww, wtop, wbot = word
    wh = wtop + wbot
    pad = mark_size * pad_ratio if mark_size else wh * 0.6
    if layout == 'icono':
        W = H = mark_size + 2 * pad
        body = f'<g transform="translate({pad:.2f} {pad:.2f})">{mark_fn(mark_size)}</g>'
    elif layout == 'palabra':
        W = ww + 2 * pad
        H = wh + 2 * pad
        body = f'<g transform="translate({pad:.2f} {pad + wtop:.2f})">{frag}</g>'
    elif layout == 'horizontal':
        gap = mark_size * 0.28
        W = mark_size + gap + ww + 2 * pad
        H = mark_size + 2 * pad
        # La palabra se centra ópticamente respecto a la marca por la altura de mayúsculas.
        cap_h = wtop  # altura visible sobre la línea base (aprox. mayúscula/ascendente)
        baseline = pad + mark_size / 2 + cap_h / 2 - (wtop - cap_h)
        body = (f'<g transform="translate({pad:.2f} {pad:.2f})">{mark_fn(mark_size)}</g>'
                f'<g transform="translate({pad + mark_size + gap:.2f} {baseline:.2f})">{frag}</g>')
    elif layout == 'apilado':
        gap = mark_size * 0.22
        W = max(mark_size, ww) + 2 * pad
        H = mark_size + gap + wh + 2 * pad
        body = (f'<g transform="translate({(W - mark_size) / 2:.2f} {pad:.2f})">{mark_fn(mark_size)}</g>'
                f'<g transform="translate({(W - ww) / 2:.2f} {pad + mark_size + gap + wtop:.2f})">{frag}</g>')
    return svg(W, H, body, bg)


def colores(azul, gris):
    """'Code' gris, 'in' azul, 'time' gris."""
    return lambda ci: azul if ci in (4, 5) else gris


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {}

    def save(name, content):
        p = os.path.join(OUT, name + '.svg')
        with open(p, 'w') as f:
            f.write(content)
        files[name] = p

    CAPPX = 100.0   # altura de mayúsculas de la palabra en px (el SVG escala)
    MARK = 150.0    # lado de la marca en px

    # ---------- Propuesta A: reloj-chevrón + Codeintime ----------
    wA = wordmark('Codeintime', CAPPX, colores(AZUL, GRIS))
    wA_neg = wordmark('Codeintime', CAPPX, lambda ci: BLANCO)
    wA_mono = wordmark('Codeintime', CAPPX, lambda ci: NEGRO)
    mA = lambda s: mark_reloj(s, AZUL, AZUL_OSCURO)
    mA_neg = lambda s: mark_reloj(s, BLANCO)
    mA_mono = lambda s: mark_reloj(s, NEGRO)
    save('A-horizontal', compose(mA, MARK, wA, 'horizontal'))
    save('A-apilado', compose(mA, MARK, wA, 'apilado'))
    save('A-icono', compose(mA, MARK, wA, 'icono'))
    save('A-horizontal-negativo', compose(mA_neg, MARK, wA_neg, 'horizontal', bg=AZUL))
    save('A-apilado-negativo', compose(mA_neg, MARK, wA_neg, 'apilado', bg=AZUL))
    save('A-icono-negativo', compose(mA_neg, MARK, wA_neg, 'icono', bg=AZUL))
    save('A-horizontal-mono', compose(mA_mono, MARK, wA_mono, 'horizontal'))
    save('A-horizontal-blanco', compose(mA_neg, MARK, wA_neg, 'horizontal'))

    # ---------- Propuesta B: solo palabra, anillos azules en las dos íes ----------
    kwB = dict(clock_i=True, clock_style='ring', clock_all=True)
    wB = wordmark('Codeintime', CAPPX, lambda ci: GRIS, clock_color=AZUL, **kwB)
    wB_neg = wordmark('Codeintime', CAPPX, lambda ci: BLANCO, clock_color=BLANCO, **kwB)
    wB_mono = wordmark('Codeintime', CAPPX, lambda ci: NEGRO, clock_color=NEGRO, **kwB)
    # Icono de B: el mismo anillo del punto de la i, a tamaño de marca.
    def anillo_i(s, col):
        return _anillo(s, col, 0, s * 0.24)
    save('B-palabra', compose(None, 0, wB, 'palabra'))
    save('B-palabra-negativo', compose(None, 0, wB_neg, 'palabra', bg=AZUL))
    save('B-palabra-mono', compose(None, 0, wB_mono, 'palabra'))
    save('B-palabra-blanco', compose(None, 0, wB_neg, 'palabra'))
    save('B-icono', compose(lambda s: anillo_i(s, AZUL), MARK, wB, 'icono'))
    save('B-icono-negativo', compose(lambda s: anillo_i(s, BLANCO), MARK, wB_neg, 'icono', bg=AZUL))

    # ---------- Propuesta C: ficha azul + Codeintime en gris ----------
    wC = wordmark('Codeintime', CAPPX, lambda ci: GRIS)
    wC_neg = wordmark('Codeintime', CAPPX, lambda ci: BLANCO)
    mC = lambda s: mark_tile(s, AZUL, BLANCO)
    mC_neg = lambda s: mark_tile(s, BLANCO, AZUL)
    mC_mono = lambda s: mark_tile(s, NEGRO, BLANCO)
    save('C-horizontal', compose(mC, MARK, wC, 'horizontal'))
    save('C-apilado', compose(mC, MARK, wC, 'apilado'))
    save('C-icono', compose(mC, MARK, wC, 'icono', pad_ratio=0.0))
    save('C-horizontal-negativo', compose(mC_neg, MARK, wC_neg, 'horizontal', bg=AZUL))
    save('C-apilado-negativo', compose(mC_neg, MARK, wC_neg, 'apilado', bg=AZUL))
    save('C-horizontal-mono', compose(mC_mono, MARK, wordmark('Codeintime', CAPPX, lambda ci: NEGRO), 'horizontal'))

    with open(os.path.join(OUT, 'index.txt'), 'w') as f:
        f.write('\n'.join(sorted(files)))
    print('generados', len(files), 'SVG en', OUT)


if __name__ == '__main__':
    main()
