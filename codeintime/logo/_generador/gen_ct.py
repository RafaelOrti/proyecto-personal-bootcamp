# Propuestas "estilo CT": el nombre completo Codeintime con la estética del
# logo actual (dos azules, formas geométricas, cortes afilados).
import os, sys, math, base64
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-ct')
CLARO = '#1a9be8'    # azul claro del logo actual
OSCURO = '#0d6fb3'   # azul oscuro del logo actual
GRIS = '#202124'
BLANCO = '#ffffff'
LOGO_PNG = '/home/rafa/projects/codeintimes/codeintime-web/apps/platform/public/logo.png'

_cache = {}


def load(fontfile, wght=None):
    key = (fontfile, wght)
    if key in _cache:
        return _cache[key]
    path = os.path.join(FONTS, fontfile)
    tt = TTFont(path)
    loc = {'wght': wght} if (wght and 'fvar' in tt) else None
    gs = tt.getGlyphSet(location=loc) if loc else tt.getGlyphSet()
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob)
    font = hb.Font(face)
    if loc:
        font.set_variations(loc)
    upem = tt['head'].unitsPerEm
    cap = tt['OS/2'].sCapHeight or int(upem * 0.7)
    _cache[key] = (tt, gs, font, upem, cap)
    return _cache[key]


def shape(font, text, tracking=0):
    buf = hb.Buffer()
    buf.add_codepoints([ord(c) for c in text])
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    x = 0
    out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((info.cluster, info.codepoint, x + pos.x_offset, pos.y_offset))
        x += pos.x_advance + tracking
    return out, x - tracking


def word(fontfile, text, cap_px, wght=None, tracking=0, skew=0):
    """Glifos posicionados en px: lista de dicts {ci, d (path), bbox} y ancho.
    Línea base en y=0, letras hacia y negativo."""
    tt, gs, font, upem, cap = load(fontfile, wght)
    order = tt.getGlyphOrder()
    scale = cap_px / cap
    glyphs, adv = shape(font, text, tracking * upem)
    res = []
    for ci, gid, gx, gy in glyphs:
        gname = order[gid]
        pen = SVGPathPen(gs)
        dx = gx * scale
        # skew: cizalla horizontal para dar inclinación (tan del ángulo)
        tpen = TransformPen(pen, (scale, 0, -skew * scale, -scale, dx - gy * scale * 0, -gy * scale))
        gs[gname].draw(tpen)
        bp = BoundsPen(gs)
        gs[gname].draw(bp)
        b = bp.bounds
        bbox = (dx + b[0] * scale, -b[3] * scale, dx + b[2] * scale, -b[1] * scale) if b else None
        res.append({'ci': ci, 'd': pen.getCommands(), 'bbox': bbox})
    return res, adv * scale, cap_px


def color_words(text, spans, colors):
    """spans: lista de (ini, fin) por palabra; colors: color por span."""
    def f(ci):
        for (a, b), col in zip(spans, colors):
            if a <= ci < b:
                return col
        return colors[-1]
    return f


def render_flat(glyphs, colfn):
    return ''.join(f'<path fill="{colfn(g["ci"])}" d="{g["d"]}"/>' for g in glyphs if g['d'])


def render_ribbon(glyphs, uid, claro=CLARO, oscuro=OSCURO, ang=-35, frac=0.42):
    """Cada letra en claro con una banda diagonal oscura (efecto cinta plegada
    del logo actual). frac = qué parte de la altura ocupa la banda oscura."""
    out = []
    for i, g in enumerate(glyphs):
        if not g['d'] or not g['bbox']:
            continue
        x0, y0, x1, y1 = g['bbox']
        cid = f'c{uid}{i}'
        h = y1 - y0
        w = x1 - x0
        # Polígono: franja inferior derecha inclinada
        k = math.tan(math.radians(abs(ang))) * w
        y_top_l = y1 - h * frac + k / 2
        y_top_r = y1 - h * frac - k / 2
        poly = f'{x0-2:.1f},{y_top_l:.1f} {x1+2:.1f},{y_top_r:.1f} {x1+2:.1f},{y1+2:.1f} {x0-2:.1f},{y1+2:.1f}'
        out.append(f'<clipPath id="{cid}"><path d="{g["d"]}"/></clipPath>'
                   f'<path fill="{claro}" d="{g["d"]}"/>'
                   f'<polygon clip-path="url(#{cid})" fill="{oscuro}" points="{poly}"/>')
    return ''.join(out)


def render_extrude(glyphs, colfn, depth, oscuro=OSCURO):
    """Copia oscura desplazada detrás (volumen), letra clara delante."""
    back = ''.join(f'<path fill="{oscuro}" transform="translate({depth:.1f} {depth:.1f})" d="{g["d"]}"/>' for g in glyphs if g['d'])
    # relleno entre ambas: varias copias intermedias
    steps = ''.join(f'<path fill="{oscuro}" transform="translate({depth*k/4:.1f} {depth*k/4:.1f})" d="{g["d"]}"/>'
                    for k in range(1, 4) for g in glyphs if g['d'])
    return back + steps + render_flat(glyphs, colfn)


def render_cut(glyphs, colfn, uid, text, cuts=None, ang=45, ribbon=False):
    """Corte afilado: rebana en diagonal la esquina superior derecha de las letras
    indicadas en `cuts` {letra: fracción del ancho}, como el remate de la T del
    logo actual. Si ribbon=True, la letra lleva además la banda oscura."""
    cuts = cuts or {'C': 0.55, 't': 0.5, 'T': 0.3}
    out = []
    for i, g in enumerate(glyphs):
        if not g['d'] or not g['bbox']:
            continue
        ch = text[g['ci']]
        inner = render_ribbon([g], f'{uid}b{i}') if ribbon else f'<path fill="{colfn(g["ci"])}" d="{g["d"]}"/>'
        if ch not in cuts:
            out.append(inner)
            continue
        x0, y0, x1, y1 = g['bbox']
        w, h = x1 - x0, y1 - y0
        cid = f'k{uid}{i}'
        cw = w * cuts[ch]
        chh = cw * math.tan(math.radians(ang))
        keep = (f'{x0-2:.1f},{y0-2:.1f} {x1-cw:.1f},{y0-2:.1f} {x1+2:.1f},{y0+chh:.1f} '
                f'{x1+2:.1f},{y1+2:.1f} {x0-2:.1f},{y1+2:.1f}')
        out.append(f'<clipPath id="{cid}"><polygon points="{keep}"/></clipPath>'
                   f'<g clip-path="url(#{cid})">{inner}</g>')
    return ''.join(out)


def svg_wrap(body, w, h, pad, bg=None):
    W, H = w + 2 * pad, h + 2 * pad
    rect = f'<rect width="{W:.1f}" height="{H:.1f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.1f}" height="{H:.1f}">{rect}{body}</svg>')


def bounds_of(glyphs):
    xs0 = [g['bbox'][0] for g in glyphs if g['bbox']]
    ys0 = [g['bbox'][1] for g in glyphs if g['bbox']]
    xs1 = [g['bbox'][2] for g in glyphs if g['bbox']]
    ys1 = [g['bbox'][3] for g in glyphs if g['bbox']]
    return min(xs0), min(ys0), max(xs1), max(ys1)


def compose_word(body, glyphs, extra_right=0, extra_bottom=0, bg=None, pad=40):
    x0, y0, x1, y1 = bounds_of(glyphs)
    w = x1 - x0 + extra_right
    h = y1 - y0 + extra_bottom
    inner = f'<g transform="translate({pad - x0:.1f} {pad - y0:.1f})">{body}</g>'
    return svg_wrap(inner, w, h, pad, bg)


def ct_mark_b64():
    with open(LOGO_PNG, 'rb') as f:
        return base64.b64encode(f.read()).decode()


def main():
    os.makedirs(OUT, exist_ok=True)
    files = []

    def save(name, content):
        p = os.path.join(OUT, name + '.svg')
        open(p, 'w').write(content)
        files.append(name)

    CAP = 100
    T = 'Codeintime'
    spans = [(0, 4), (4, 6), (6, 10)]          # Code / in / time
    dos = color_words(T, spans, [CLARO, OSCURO, CLARO])
    dos_inv = color_words(T, spans, [OSCURO, CLARO, OSCURO])
    todo_claro = lambda ci: CLARO

    # 1. Montserrat ExtraBold, Code claro / in oscuro / time claro, plano
    g, adv, _ = word('Montserrat[wght].ttf', T, CAP, wght=800, tracking=-0.01)
    save('ct1-montserrat-dos-azules', compose_word(render_flat(g, dos), g))

    # 2. Montserrat, cinta plegada (banda oscura diagonal en cada letra)
    save('ct2-montserrat-cinta', compose_word(render_ribbon(g, 'r2'), g))

    # 3. Montserrat, corte afilado en cada letra + dos azules
    save('ct3-montserrat-corte-afilado', compose_word(render_cut(g, dos, 'k3', T), g))
    save('ct3b-montserrat-cinta-y-corte', compose_word(render_cut(g, dos, 'k3b', T, ribbon=True), g))

    # 5. Exo 2 ExtraBold (angulosa, tecnológica), dos azules
    g5, adv5, _ = word('Exo2[wght].ttf', T, CAP, wght=800)
    save('ct5-exo2-dos-azules', compose_word(render_flat(g5, dos), g5))

    # 6. Rajdhani Bold (afilada, condensada), mayúsculas, dos azules
    g6, adv6, _ = word('Rajdhani-Bold.ttf', 'CODEINTIME', CAP, tracking=0.03)
    save('ct6-rajdhani-mayusculas', compose_word(render_flat(g6, dos), g6))

    # 7. Saira ExtraBold, CamelCase "CodeInTime": Code claro, In oscuro, Time claro
    g7, adv7, _ = word('Saira[wdth,wght].ttf', 'CodeInTime', CAP, wght=800)
    save('ct7-saira-camelcase', compose_word(render_flat(g7, dos), g7))

    # 8. Montserrat mayúsculas con cinta plegada (lo más parecido al CT)
    g8, adv8, _ = word('Montserrat[wght].ttf', 'CODEINTIME', CAP, wght=800, tracking=0.0)
    save('ct8-montserrat-mayusculas-cinta', compose_word(render_cut(g8, dos, 'k8', 'CODEINTIME', cuts={'C': 0.5, 'T': 0.3}, ribbon=True), g8))

    # 9. Marca CT actual + Codeintime Montserrat dos azules
    b64 = ct_mark_b64()
    x0, y0, x1, y1 = bounds_of(g)
    mark = CAP * 1.35
    gap = CAP * 0.25
    body = (f'<image href="data:image/png;base64,{b64}" x="0" y="{-mark*0.5 - CAP/2:.1f}" width="{mark:.1f}" height="{mark:.1f}"/>'
            f'<g transform="translate({mark + gap - x0:.1f} 0)">{render_flat(g, dos)}</g>')
    W = mark + gap + (x1 - x0)
    pad = 40
    save('ct9-marca-ct-mas-palabra', svg_wrap(f'<g transform="translate({pad:.1f} {pad + mark/2 + CAP/2 - CAP/2 + CAP*0.5:.1f})">{body}</g>', W, mark, pad))

    # 10. Montserrat con cinta + corte: primera y última letra remate afilado
    save('ct10-montserrat-cinta-invertida', compose_word(render_ribbon(g, 'r10', claro=OSCURO, oscuro=CLARO, frac=0.5), g))

    # Previsualización
    rows = ''.join(
        f'<div class="fila"><div class="et">{n}</div><div class="card"><img src="{n}.svg" height="{110 if "ct9" not in n else 150}"></div>'
        f'<div class="card dark"><img src="{n}.svg" height="{110 if "ct9" not in n else 150}"></div><div class="card"><img src="{n}.svg" height="30"></div></div>'
        for n in files)
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;padding:20px 28px;font-family:system-ui;background:#f1f3f4;width:1700px;box-sizing:border-box}}
    h1{{font-size:20px;margin:0 0 14px}} .fila{{display:flex;align-items:center;gap:16px;margin-bottom:12px}}
    .et{{width:250px;font-size:13px;color:#5f6368}} .card{{background:#fff;border-radius:14px;padding:16px 28px;display:flex;align-items:center}}
    .dark{{background:#202124}} img{{display:block}}
    .actual{{display:flex;align-items:center;gap:10px;margin-bottom:16px;font-size:13px;color:#5f6368}}
    </style></head><body><h1>Codeintime con el estilo del logo actual (azules #1a9be8 / #0d6fb3)</h1>
    <div class="actual"><img src="data:image/png;base64,{b64}" height="70"> ← logo actual, referencia de estilo y colores</div>{rows}</body></html>'''
    open(os.path.join(OUT, 'preview.html'), 'w').write(html)
    print('generadas', len(files))


if __name__ == '__main__':
    main()
