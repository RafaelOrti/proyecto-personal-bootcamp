"""PDF de imprenta de la tarjeta «Azul profundo» a una cara, uno por agente.

Tamaño final 85 × 55 mm con 3 mm de sangrado (documento de 91 × 61 mm). El texto
queda a más de 4 mm del corte. Para añadir el teléfono de un agente, rellenar
`tel` en AGENTES y volver a ejecutar:  python3 generar_pdf.py
Necesita conexión (fuentes de Google y librería del QR) y google-chrome.
"""
import html
import pathlib
import subprocess
import tempfile

AQUI = pathlib.Path(__file__).resolve().parent
LOGO = (AQUI.parents[1] / 'codeintime' / 'logo' / 'DEFINITIVO' / 'codeintime-logo-blanco.png').as_uri()
SALIDA = AQUI / 'PDF-imprenta'

AGENTES = [
    {'n': 'Lorenzo Morbiani', 'm': 'lorenzo.morbiani', 'tel': ''},
    {'n': 'Pedro Latorre', 'm': 'pedro.latorre', 'tel': '+34 685 440 222'},
    {'n': 'Daniel Granell', 'm': 'daniel.granell', 'tel': ''},
    {'n': 'Manuel Dueñas', 'm': 'manuel.duenas', 'tel': '+593 98 019 0261'},
    {'n': 'Aleix Aracil', 'm': 'aleix.aracil', 'tel': ''},
    {'n': 'Daniel van der Vlag', 'm': 'daniel.vandervlag', 'tel': '', 'en': True},
]

TEXTOS = {
    False: {'rol': 'Desarrollo de negocio', 'tag': 'Aplicaciones a medida e IA'},
    True: {'rol': 'Business Development', 'tag': 'Custom apps & AI'},
}

PLANTILLA = """<!doctype html><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800&family=Roboto:wght@400;500&family=JetBrains+Mono&display=block">
<style>
@page{size:91mm 61mm;margin:0}
*{margin:0;box-sizing:border-box}
html,body{width:91mm;height:61mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sangre{position:relative;width:91mm;height:61mm;overflow:hidden;font-family:Roboto,sans-serif;color:#fff;
  background:radial-gradient(120% 140% at 100% 0%,#1f8fd8 0%,#0e72b2 38%,#10273b 78%,#0a1622 100%)}
.corte{position:absolute;left:3mm;top:3mm;width:85mm;height:55mm;container-type:inline-size}
.ring{position:absolute;right:-18%;top:-40%;width:75%;aspect-ratio:1;border-radius:50%;border:2.4cqw solid rgba(255,255,255,.07)}
.logo{position:absolute;left:7%;top:11%;width:24%}
.tag{position:absolute;right:7%;top:11%;width:44%;text-align:right;font-weight:500;font-size:2.5cqw;color:#9fd6fb;letter-spacing:.04em}
.who{position:absolute;left:7%;top:42%;width:58%}
.name{font-family:Montserrat,sans-serif;font-weight:800;font-size:6.4cqw;line-height:1.05;letter-spacing:-.01em}
.role{font-weight:500;font-size:2.4cqw;letter-spacing:.14em;text-transform:uppercase;color:#9fd6fb;margin-top:1.6cqw}
.who::after{content:"";display:block;width:9cqw;height:.35cqw;background:#199aeb;margin-top:2.4cqw}
.contact{position:absolute;left:7%;bottom:11%;font-size:2.6cqw;color:#e6f1fa;display:flex;flex-direction:column;gap:.45em;letter-spacing:.01em}
.contact span{display:flex;gap:.6em;align-items:center}
.contact i{font-style:normal;font-family:"JetBrains Mono",monospace;opacity:.6;width:1.1em}
.qr{position:absolute;right:7%;bottom:12%;width:23%;background:#fff;border-radius:6%;padding:4%;line-height:0}
.qr svg{width:100%;height:auto;display:block}
</style>
<div class="sangre"><div class="corte">
  <img class="logo" src="{logo}" alt="Codeintime">
  <p class="tag">{tag}</p>
  <div class="who"><p class="name">{nombre}</p><p class="role">{rol}</p></div>
  <div class="contact">{tel}<span>{correo}</span><span>codeintime.com</span></div>
  <div class="qr" id="qr"></div>
</div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>
<script>const q=qrcode(0,"M");q.addData("https://codeintime.com");q.make();
document.getElementById("qr").innerHTML=q.createSvgTag({cellSize:4,margin:0,scalable:true});</script>
"""


def nombre_html(n):
    # Si el nombre no cabe en una línea, se parte detrás del nombre de pila
    # para que no quede una palabra suelta (Daniel / van der Vlag).
    if len(n) <= 15:
        return html.escape(n)
    pila, resto = n.split(' ', 1)
    return f'{html.escape(pila)}<br>{html.escape(resto)}'

def main():
    SALIDA.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for a in AGENTES:
            t = TEXTOS[a.get('en', False)]
            tel = f'<span>{html.escape(a["tel"])}</span>' if a['tel'] else ''
            pagina = (PLANTILLA.replace('{logo}', LOGO).replace('{tag}', t['tag'])
                      .replace('{nombre}', nombre_html(a['n'])).replace('{rol}', t['rol'])
                      .replace('{tel}', tel).replace('{correo}', f'{a["m"]}@codeintime.com'))
            fuente = pathlib.Path(tmp) / f'{a["m"]}.html'
            fuente.write_text(pagina, encoding='utf-8')
            pdf = SALIDA / f'Tarjeta-{a["n"].replace(" ", "-")}.pdf'
            subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                            '--allow-file-access-from-files', '--virtual-time-budget=8000',
                            f'--print-to-pdf={pdf}', fuente.as_uri()],
                           check=True, capture_output=True)
            print(pdf.name)


if __name__ == '__main__':
    main()
