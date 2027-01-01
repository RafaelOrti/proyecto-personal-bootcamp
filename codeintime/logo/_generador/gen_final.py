# Logo definitivo de Codeintime: palabra con el alfabeto geométrico propio
# (Code oscuro → time claro) + icono derivado de la C. Genera el kit completo.
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('A', os.path.join(HERE, 'gen_alfabeto.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out-final')
NAVY = '#0b3d6e'
MEDIO = '#0d6fb3'
CLARO = '#1a9be8'
BLANCO = '#ffffff'
NEGRO = '#111111'
T = 'Codeintime'
COLORES = [NAVY]*4 + [MEDIO]*2 + [CLARO]*4


def letras(text, colores, uid, sombra=True, sombra_col=None):
    """Devuelve (svg interno con la línea base en y=0, ancho, alto sobre baseline)."""
    x = 0; partes = []
    for k, ch in enumerate(text):
        fill, sombras, adv = A.LETRAS[ch]()
        col = colores[k]
        fill = fill.replace('CLIP', f'clip{uid}{k}')
        partes.append(f'<g transform="translate({x:.2f} 0)" fill="{col}">{fill}</g>')
        if sombra and sombras:
            cid = f'm{uid}{k}'
            sc = sombra_col or A.oscurecer(col)
            partes.append(f'<clipPath id="{cid}">{fill.replace("clip-path", "data-x").replace("fill-rule", "clip-rule")}</clipPath>'
                          f'<g clip-path="url(#{cid})" transform="translate({x:.2f} 0)" fill="{sc}">'
                          + ''.join(f'<path d="{d}"/>' for d in sombras) + '</g>')
        x += adv + A.GAP
    return ''.join(partes), x - A.GAP, A.ASC


def icono(col, col_punto, uid, sombra=True, sombra_col=None, punto=True):
    """La C del alfabeto con un punto (el de las íes) en la abertura. Cuadrado de 200."""
    fill, sombras, adv = A.L_C()
    fill = fill.replace('CLIP', f'clipI{uid}')
    R = A.ASC / 2
    cx, cy = R, -R
    cut = adv
    rd = 17
    px = cut + 8 + rd
    w = px + rd                       # ancho total de la marca
    h = A.ASC
    S = 200
    sc = S * 0.66 / max(w, h)          # la marca ocupa el 66 % del cuadrado
    ox = (S - w * sc) / 2
    oy = (S - h * sc) / 2 + h * sc     # línea base
    g = f'<g transform="translate({ox:.2f} {oy:.2f}) scale({sc:.4f})">'
    g += f'<g fill="{col}">{fill}</g>'
    if sombra:
        scol = sombra_col or A.oscurecer(col)
        g += (f'<clipPath id="mI{uid}">{fill.replace("clip-path", "data-x").replace("fill-rule", "clip-rule")}</clipPath>'
              f'<g clip-path="url(#mI{uid})" fill="{scol}">' + ''.join(f'<path d="{d}"/>' for d in sombras) + '</g>')
    if punto:
        g += f'<circle cx="{px:.2f}" cy="{cy:.2f}" r="{rd}" fill="{col_punto}"/>'
    g += '</g>'
    return g, S


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w:.2f}" height="{h:.2f}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}" height="{h:.2f}">{rect}{body}</svg>')


def lockup_h(cols, col_icono, col_punto, uid, bg=None, sombra=True, sombra_col=None, pad=40):
    """Icono a la izquierda + palabra."""
    inner, W, H = letras(T, cols, uid, sombra, sombra_col)
    ig, IS = icono(col_icono, col_punto, uid, sombra, sombra_col)
    # el icono se escala para que la C del icono mida lo mismo que la C de la palabra
    esc = A.ASC / (IS * 0.66) * (A.ASC / max(A.L_C()[2] + 8 + 34 + 17, A.ASC))
    esc = 0.98 * A.ASC / (IS * 0.66)   # aproximación: C del icono ≈ C de la palabra
    iw = IS * esc
    gap = 34
    tot_w = iw + gap + W + 2 * pad
    tot_h = H + 2 * pad
    body = (f'<g transform="translate({pad - (iw - A.ASC*0.98)/2*0:.2f} {pad + (H - iw)/2:.2f}) scale({esc:.4f})">{ig}</g>'
            f'<g transform="translate({pad + iw + gap:.2f} {pad + H:.2f})">{inner}</g>')
    return svg(tot_w, tot_h, body, bg)


def palabra_sola(cols, uid, bg=None, sombra=True, sombra_col=None, pad=40):
    inner, W, H = letras(T, cols, uid, sombra, sombra_col)
    return svg(W + 2*pad, H + 2*pad, f'<g transform="translate({pad} {pad + H})">{inner}</g>', bg)


def apilado(cols, col_icono, col_punto, uid, bg=None, sombra=True, sombra_col=None, pad=50):
    inner, W, H = letras(T, cols, uid, sombra, sombra_col)
    ig, IS = icono(col_icono, col_punto, uid, sombra, sombra_col)
    esc = (W * 0.30) / IS
    iw = IS * esc
    gap = 26
    tot_w = W + 2*pad
    tot_h = iw + gap + H + 2*pad
    body = (f'<g transform="translate({(tot_w - iw)/2:.2f} {pad:.2f}) scale({esc:.4f})">{ig}</g>'
            f'<g transform="translate({pad} {pad + iw + gap + H:.2f})">{inner}</g>')
    return svg(tot_w, tot_h, body, bg)


def icono_solo(col, col_punto, uid, bg=None, sombra=True, sombra_col=None, redondeado=False):
    ig, IS = icono(col, col_punto, uid, sombra, sombra_col)
    if redondeado:
        body = f'<rect width="{IS}" height="{IS}" rx="{IS*0.22:.1f}" fill="{bg}"/>' + ig
        return svg(IS, IS, body)
    return svg(IS, IS, ig, bg)


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {}
    def save(name, s):
        open(os.path.join(OUT, name + '.svg'), 'w').write(s); files[name] = s

    blancos = [BLANCO]*10
    negros = [NEGRO]*10
    SOMBRA_BLANCO = 'rgba(0,0,0,0.22)'     # sombras en negativo: un velo oscuro sobre el blanco
    # Principal: la palabra sola
    save('codeintime-logo', palabra_sola(COLORES, 'p'))
    save('codeintime-logo-negativo', palabra_sola(blancos, 'pn', bg=NAVY, sombra_col=SOMBRA_BLANCO))
    save('codeintime-logo-blanco', palabra_sola(blancos, 'pb', sombra_col=SOMBRA_BLANCO))
    save('codeintime-logo-mono', palabra_sola(negros, 'pm', sombra=False))
    # Apilado: icono + palabra (cuadrados, redes, roll-up)
    save('codeintime-apilado', apilado(COLORES, NAVY, CLARO, 'a'))
    save('codeintime-apilado-negativo', apilado(blancos, BLANCO, CLARO, 'an', bg=NAVY, sombra_col=SOMBRA_BLANCO))
    # Icono (favicon, avatar, app)
    save('codeintime-icono', icono_solo(NAVY, CLARO, 'i'))
    save('codeintime-icono-app', icono_solo(BLANCO, CLARO, 'ia', bg=NAVY, sombra_col=SOMBRA_BLANCO, redondeado=True))
    save('codeintime-icono-mono', icono_solo(NEGRO, NEGRO, 'im', sombra=False))

    # Lámina de presentación
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;padding:0;font-family:system-ui;background:#f1f3f4;width:1800px}}
    .hero{{background:#fff;padding:90px 0;display:flex;justify-content:center;align-items:center}}
    .row{{display:flex;gap:20px;padding:20px 40px 0}}
    .card{{flex:1;border-radius:16px;display:flex;align-items:center;justify-content:center;padding:36px;background:#fff;min-height:170px}}
    .navy{{background:{NAVY}}} .dark{{background:#202124}} .grey{{background:#e8eaed}}
    .nav{{background:#fff;height:64px;display:flex;align-items:center;padding:0 24px;border-bottom:1px solid #dadce0;gap:36px;font-size:15px;color:#3c4043}}
    .nav span{{margin-left:auto;background:{CLARO};color:#fff;padding:8px 18px;border-radius:999px;font-weight:600}}
    .small{{display:flex;gap:26px;align-items:center;justify-content:center}}
    .cap{{padding:16px 40px 30px;color:#5f6368;font-size:13px}}
    </style></head><body>
    <div class="hero"><img src="codeintime-logo.svg" height="200"></div>
    <div class="row"><div class="card navy"><img src="codeintime-logo-negativo.svg" height="130"></div>
    <div class="card"><img src="codeintime-apilado.svg" height="240"></div>
    <div class="card dark"><img src="codeintime-logo-blanco.svg" height="130"></div></div>
    <div class="row"><div class="card grey"><img src="codeintime-icono.svg" height="150"></div>
    <div class="card"><img src="codeintime-icono-app.svg" height="150"></div>
    <div class="card"><img src="codeintime-logo-mono.svg" height="100"></div>
    <div class="card small"><img src="codeintime-icono.svg" height="32"><img src="codeintime-icono.svg" height="16"><img src="codeintime-logo.svg" height="30"></div></div>
    <div class="row"><div class="card" style="padding:0;overflow:hidden;display:block"><div class="nav"><img src="codeintime-logo.svg" height="36">Inicio &nbsp; Soluciones &nbsp; Servicios &nbsp; Proyectos<span>Contactar</span></div>
    <div style="padding:26px 24px;font-size:14px;color:#5f6368">Cabecera de la web con el logo a 36 px</div></div></div>
    <div class="cap">Codeintime · logotipo con alfabeto geométrico propio · azules {NAVY} / {MEDIO} / {CLARO}</div>
    </body></html>'''
    open(os.path.join(OUT, 'presentacion.html'), 'w').write(html)
    print('ok', len(files))


if __name__ == '__main__':
    main()
