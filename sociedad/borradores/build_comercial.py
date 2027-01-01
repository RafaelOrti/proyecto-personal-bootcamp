"""Genera el material comercial de cada empresa por separado y lo deja en su repo de documentación.

Tecnicode -> ~/projects/codeintime/DOCUMENTACION/para-organizaciones/tecnicode/documentacion/comercial/
Velmek    -> ~/projects/codeintime/DOCUMENTACION/para-organizaciones/velmek/documentacion/comercial/

En cada carpeta: anuncio de LinkedIn y mensajes, acuerdo de mediación comercial y folleto de servicios,
en HTML (autocontenido, logos incrustados) y PDF. Cada repo lleva solo lo de su empresa.

Los textos del anuncio y del acuerdo salen de build.py (sin ejecutarlo). Uso: python3 build_comercial.py
"""
import ast
import base64
import pathlib
import re
import subprocess

BASE = pathlib.Path(__file__).parent
LOGOS = BASE.parent / "logos"
REPOS = pathlib.Path.home() / "projects/codeintime/DOCUMENTACION/para-organizaciones"
FECHA = "Noviembre de 2026"

# Textos y estilo de los borradores, leídos de build.py sin ejecutarlo
_src = {n.targets[0].id: n.value.value for n in ast.parse((BASE / "build.py").read_text()).body
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)}
CSS_DOC, ANUNCIO, CONTRATO = _src["CSS"], _src["ANUNCIO"], _src["CONTRATO"]


def svg_uri(path):
    return "data:image/svg+xml;base64," + base64.b64encode(path.read_bytes()).decode()


MARCAS = {
    "tecnicode": dict(nombre="Tecnicode", acento="#1F7AF5", acento_l="#7FB0FF",
                      logo=LOGOS / "tecnicode/tecnicode-horizontal.svg",
                      logo_blanco=LOGOS / "tecnicode/tecnicode-horizontal-blanco.svg"),
    "velmek": dict(nombre="Velmek", acento="#F2541B", acento_l="#FF9A70",
                   logo=LOGOS / "velmek/velmek-horizontal.svg",
                   logo_blanco=LOGOS / "velmek/velmek-horizontal-blanco.svg"),
}


def imprimir(html_path, pdf_path):
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True)


# ───────────────────────── Documentos de texto (anuncio y acuerdo) ─────────────────────────
def documento(clave, nombre_archivo, pie, kicker, titulo, entrada, cuerpo, nsign):
    m = MARCAS[clave]
    css = (CSS_DOC.replace("%PIE%", pie).replace("%NSIGN%", str(nsign))
           .replace("#12355b", "#0B1F3A").replace("#c2571a", m["acento"]))
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo} · {m['nombre']}</title>
<style>{css}</style></head><body>
<div class="cover"><div class="logos"><img src="{svg_uri(m['logo'])}"></div><div class="kicker">{kicker}</div>
<h1>{titulo}</h1><p>{entrada}</p><div class="meta">{FECHA}</div></div>
{cuerpo}</body></html>"""
    return nombre_archivo, html


def bloques_anuncio():
    """Separa el anuncio común en sus partes para montar el de cada empresa."""
    partes = re.split(r"(?=<h2>)", ANUNCIO)
    intro, config, of_tec, of_vel, publi, mensajes = partes
    config = config.replace("<h2>1. Configuración de la oferta</h2>", "<h2>1. Configuración de la oferta</h2>")
    return config, of_tec, of_vel, publi, mensajes


def anuncio(clave):
    config, of_tec, of_vel, publi, mensajes = bloques_anuncio()
    if clave == "tecnicode":
        oferta = of_tec.replace("<h2>2. Oferta de Tecnicode</h2>", "<h2>2. Texto de la oferta</h2>")
        publi = re.sub(r'<p class="small">.*?</p>', "", publi, flags=re.S)
        publi = publi.replace("<h2>4.", "<h2>3.")
        msgs = mensajes.replace("<h2>5.", "<h2>4.")
        intro = "<p>La oferta sale desde la página de LinkedIn de Tecnicode y se firma «El equipo de Tecnicode». Los textos están listos para copiar.</p>"
    else:
        oferta = of_vel.replace("<h2>3. Oferta de Velmek</h2>", "<h2>2. Texto de la oferta</h2>")
        config = (config.replace("Ventas B2B, desarrollo de negocio, negociación, captación de clientes",
                                 "Venta técnica industrial, desarrollo de negocio, negociación, captación de clientes")
                  .replace("¿En qué sector tienes tu cartera y cuántos años llevas vendiendo en él?",
                           "¿Qué tipo de plantas o fabricantes tienes en tu cartera y cuántos años llevas vendiéndoles?"))
        publi = """<h2>3. Publicación corta para acompañar la oferta</h2>
<div class="msg">Estamos ampliando la red comercial de Velmek.

Buscamos agentes comerciales independientes con cartera propia en la industria. Tú presentas a las plantas y fabricantes que ya conoces; nosotros ponemos la ingeniería, el presupuesto y la entrega.

30 % de las seis primeras facturas de cada cliente. En remoto, sin horario y sin exclusividad.

La oferta completa está en el primer comentario.</div>
"""
        msgs = (mensajes.replace("<h2>5.", "<h2>4.").replace("Tecnicode", "Velmek")
                .replace("con cartera en tu sector", "con cartera en la industria")
                .replace("dinos tres empresas a las que podrías llamar", "dinos tres plantas o fabricantes a los que podrías llamar")
                .replace("te enviamos el material de tu sector", "te enviamos el material comercial y las demostraciones")
                .replace("perfiles con cartera en otros sectores", "perfiles con cartera en otros sectores industriales"))
        intro = "<p>La oferta sale desde la página de LinkedIn de Velmek y se firma «El equipo de Velmek». Los textos están listos para copiar.</p>"
    nombre = MARCAS[clave]["nombre"]
    return documento(clave, "anuncio-linkedin-y-mensajes", f"{nombre} · Anuncio de LinkedIn y mensajes",
                     f"{nombre} · Captación de comerciales", "Se busca comercial",
                     "La oferta de LinkedIn y los mensajes para contactar y escribir a los candidatos.",
                     intro + config + oferta + publi + msgs, 2)


def acuerdo(clave):
    nombre = MARCAS[clave]["nombre"]
    c = CONTRATO.replace("<b>la Empresa</b>, titular de la marca indicada en la hoja de firma",
                         f"<b>la Empresa</b>, titular de la marca {nombre}, con los datos que figuran en la hoja de firma")
    c = c.replace("<tr><td style=\"width:38%\"><b>Empresa y marca</b></td>",
                  f"<tr><td style=\"width:38%\"><b>Empresa titular de la marca {nombre}</b></td>")
    if clave == "tecnicode":
        c = c.replace(" En los proyectos que incluyen equipos o materiales, el 30 % se calcula sobre el importe de la factura una vez descontado su coste.", "")
    else:
        c = c.replace("En los proyectos que incluyen equipos o materiales, el 30 % se calcula sobre el importe de la factura una vez descontado su coste.",
                      "Como los proyectos de Velmek incluyen equipos y materiales, el 30 % se calcula sobre el importe de la factura una vez descontado su coste, es decir, sobre la ingeniería y el desarrollo.")
    return documento(clave, "acuerdo-mediacion-comercial", f"{nombre} · Acuerdo de mediación comercial",
                     f"{nombre} · Borrador", "Acuerdo de mediación comercial",
                     f"Condiciones para los profesionales independientes que presentan clientes a {nombre}.", c, 2)


# ───────────────────────── Folleto de servicios (diseño del folleto de Ancla) ─────────────────────────
CSS_FOLLETO = """
:root { --navy:#0B1F3A; --navy-2:#132A4A; --navy-line:#24406A; --navy-text:#93A3BF;
  --ink:#101828; --ink-2:#3A4556; --ink-3:#6B7585; --line:#D9DEE6; --line-2:#EBEEF2; --tint:#F4F6F9;
  --acc:%ACC%; --acc-l:%ACCL%; }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; font-family: 'Inter', sans-serif; color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.pg { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; padding: 24mm 18mm 20mm; }
.pg:last-child { page-break-after: auto; }
.run { position: absolute; top: 10mm; left: 18mm; right: 18mm; display: flex; justify-content: space-between; align-items: center; font-size: 6.8pt; color: var(--ink-3); }
.run img { height: 5.2mm; }
.pie { position: absolute; bottom: 10mm; left: 18mm; right: 18mm; display: flex; justify-content: space-between; font-size: 6.8pt; color: var(--ink-3); border-top: .25mm solid var(--line); padding-top: 2.5mm; }
.eyebrow { font-size: 7.2pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--acc); margin-bottom: 4mm; }
h1, h2, h3 { font-family: 'Inter Tight', sans-serif; margin: 0; }
h2 { font-size: 23pt; line-height: 1.12; font-weight: 400; letter-spacing: -0.022em; margin-bottom: 5mm; }
h2 b { font-weight: 600; }
h3 { font-size: 10.5pt; font-weight: 600; margin-bottom: 1.5mm; }
p { font-size: 9.2pt; line-height: 1.58; color: var(--ink-2); margin: 0 0 3mm; }
.entrada { font-size: 11pt; line-height: 1.55; color: var(--ink-2); font-weight: 300; margin-bottom: 8mm; }
.entrada b { font-weight: 500; color: var(--ink); }
.g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 9mm; }
.g3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7mm; }
.g4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6mm; }
.mod-g { display: grid; grid-template-columns: repeat(2, 1fr); column-gap: 9mm; }
.mod { border-top: .25mm solid var(--line); padding: 3.6mm 0 4mm; break-inside: avoid; }
.mod .k { font: 500 7.6pt 'Inter Tight', sans-serif; letter-spacing: .06em; color: var(--acc); }
.mod h3 { font-size: 10.2pt; margin: 1mm 0 1.2mm; }
.mod p { font-size: 8.4pt; line-height: 1.5; margin: 0; }
.mod p + p { margin-top: 1.2mm; }
.mod p b { color: var(--ink); font-weight: 600; }
.grupo { font-size: 7pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--acc); grid-column: 1 / -1; padding: 4mm 0 1.5mm; }
.cifra { border-top: .25mm solid var(--line); padding: 4mm 0 5mm; }
.cifra b { display: block; font: 300 30pt/1 'Inter Tight', sans-serif; letter-spacing: -0.035em; color: var(--acc); }
.cifra span { display: block; font-size: 8.2pt; line-height: 1.45; color: var(--ink-2); margin-top: 2mm; }
.lista { list-style: none; padding: 0; margin: 0; }
.lista li { font-size: 8.8pt; line-height: 1.5; color: var(--ink-2); padding: 2.2mm 0 2.2mm 5mm; border-top: .25mm solid var(--line-2); position: relative; }
.lista li::before { content: ''; position: absolute; left: 0; top: 4.1mm; width: 2mm; height: .35mm; background: var(--acc); }
.lista li b { color: var(--ink); font-weight: 600; }
.pasos { counter-reset: paso; }
.pasos li { counter-increment: paso; padding-left: 8mm; }
.pasos li::before { content: counter(paso); width: 5.2mm; height: 5.2mm; top: 2.1mm; border-radius: 50%; background: var(--navy); color: #fff; font: 600 7pt/5.2mm 'Inter', sans-serif; text-align: center; }
.col-rule { border-top: .35mm solid var(--ink); padding-top: 3mm; }
.col-rule.acc { border-top-color: var(--acc); }
.col-rule h3 { font-size: 9.6pt; }
.col-rule p { font-size: 8.4pt; margin: 0; }
table.t { width: 100%; border-collapse: collapse; }
.t th { text-align: left; font-size: 6.8pt; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--ink-3); padding: 2mm 0; border-bottom: .35mm solid var(--ink); }
.t td { font-size: 8.6pt; padding: 2.3mm 4mm 2.3mm 0; border-bottom: .25mm solid var(--line-2); color: var(--ink-2); vertical-align: top; }
.t td b { color: var(--ink); font-weight: 600; }
.recuadro { background: var(--tint); padding: 5mm 6mm; border-radius: .6mm; }
.recuadro .k { font-size: 6.8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--acc); margin-bottom: 2mm; }
.recuadro p { font-size: 8.6pt; margin: 0; }
.cita { border-left: .6mm solid var(--acc); padding: 1mm 0 1mm 6mm; font: 300 14pt/1.35 'Inter Tight', sans-serif; letter-spacing: -0.015em; color: var(--ink); }
p, .lista li { text-align: justify; hyphens: auto; }
.col-rule p, .recuadro p, .mod p { text-align: left; hyphens: manual; }
.portada, .contra { background: var(--navy); padding: 0; }
.rej { position: absolute; inset: 0; background-image: linear-gradient(var(--navy-2) .2mm, transparent .2mm), linear-gradient(90deg, var(--navy-2) .2mm, transparent .2mm); background-size: 12mm 12mm; opacity: .6; }
.portada .logo { position: absolute; top: 15mm; left: 18mm; height: 10mm; }
.portada .tipo { position: absolute; top: 18.5mm; right: 18mm; font-size: 7pt; letter-spacing: .14em; text-transform: uppercase; color: var(--navy-text); }
.portada .titulo { position: absolute; top: 70mm; left: 18mm; right: 24mm; }
.portada .eyebrow { color: var(--acc-l); }
.portada h1 { font-size: 44pt; line-height: 1.04; font-weight: 300; letter-spacing: -0.035em; color: #fff; }
.portada h1 b { font-weight: 600; }
.portada .sub { font-size: 12.5pt; line-height: 1.5; font-weight: 300; color: #C3CDDD; margin-top: 8mm; max-width: 140mm; text-align: left; }
.portada .indice { position: absolute; left: 18mm; right: 18mm; bottom: 34mm; display: grid; grid-template-columns: repeat(%NIND%, 1fr); gap: 5mm; }
.portada .indice div { border-top: .35mm solid var(--acc); padding-top: 3mm; font-size: 8.2pt; line-height: 1.45; color: #C3CDDD; }
.portada .indice b { display: block; color: #fff; font: 500 9.4pt 'Inter Tight', sans-serif; margin-bottom: 1mm; }
.portada .fin, .contra .fin { position: absolute; left: 18mm; right: 18mm; bottom: 12mm; display: flex; justify-content: space-between; font-size: 7.2pt; color: var(--navy-text); }
.contra .bloque { position: absolute; left: 18mm; right: 18mm; top: 92mm; }
.contra h2 { color: #fff; font-size: 34pt; font-weight: 300; letter-spacing: -0.03em; }
.contra h2 b { font-weight: 600; }
.contra p { color: #C3CDDD; font-size: 12pt; font-weight: 300; text-align: left; max-width: 135mm; }
.contra .datos { margin-top: 14mm; display: grid; grid-template-columns: repeat(3, 1fr); gap: 6mm; }
.contra .datos div { border-top: .35mm solid var(--acc); padding-top: 3mm; color: #fff; font: 400 11pt 'Inter Tight', sans-serif; }
.contra .datos small { display: block; font: 600 6.8pt 'Inter', sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--navy-text); margin-bottom: 1.5mm; }
.contra .logo { position: absolute; left: 18mm; bottom: 26mm; height: 9mm; }
"""


def folleto(clave, paginas, titulo):
    m = MARCAS[clave]
    css = (CSS_FOLLETO.replace("%ACC%", m["acento"]).replace("%ACCL%", m["acento_l"])
           .replace("%NIND%", "4"))
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Inter+Tight:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
{paginas.replace('%LOGO%', svg_uri(m['logo'])).replace('%LOGOB%', svg_uri(m['logo_blanco']))}
</body></html>"""
    return "folleto-servicios", html


def run(nombre, pagina, total):
    return (f'<div class="run"><img src="%LOGO%"><span>{nombre} · Servicios</span></div>'
            f'<div class="pie"><span>{nombre}.com</span><span>{pagina} / {total}</span></div>')


TEC_FOLLETO = f"""
<section class="pg portada"><div class="rej"></div>
<img class="logo" src="%LOGOB%"><div class="tipo">Servicios · {FECHA}</div>
<div class="titulo"><div class="eyebrow">Software a medida e inteligencia artificial</div>
<h1>Software que hace el <b>trabajo repetitivo</b> por tu empresa.</h1>
<p class="sub">Aplicaciones web y móviles, automatización con IA e integraciones entre sistemas, para que tu equipo trabaje sobre un solo dato y dedique su tiempo a lo que importa.</p></div>
<div class="indice">
<div><b>Desarrollo a medida</b>Web, móvil y herramientas internas</div>
<div><b>Automatización con IA</b>Funcionando en dos semanas</div>
<div><b>Integraciones</b>ERP, CRM y facturación conectados</div>
<div><b>Soporte continuo</b>Mantenimiento y mejoras</div></div>
<div class="fin"><span>tecnicode.com</span><span>info@tecnicode.com</span></div></section>

<section class="pg">{run("Tecnicode", 2, 4)}
<div class="eyebrow">Servicios</div>
<h2>Seis formas de trabajar <b>con nosotros</b>.</h2>
<p class="entrada">Se contratan sueltas o una detrás de otra. Empezamos por lo que más tiempo te hace perder hoy y crecemos <b>al ritmo de tu empresa</b>.</p>
<div class="mod-g">
<div class="mod"><div class="k">01</div><h3>Desarrollo a medida</h3><p>Aplicaciones que se usan desde el navegador o el móvil: paneles de gestión, portales para clientes y herramientas internas que sustituyen a las hojas de cálculo.</p><p><b>Te llevas</b> la aplicación funcionando, con su código y su documentación.</p></div>
<div class="mod"><div class="k">02</div><h3>Automatización con IA</h3><p>Agentes que leen facturas y documentos, clasifican lo que llega, atienden a tus clientes a cualquier hora y preparan respuestas y presupuestos.</p><p><b>Te llevas</b> el proceso automatizado y funcionando en dos semanas.</p></div>
<div class="mod"><div class="k">03</div><h3>Integraciones</h3><p>Conectamos tu web, tu app, el ERP, el CRM y la facturación, para que un pedido nuevo cree la ficha del cliente y el presupuesto sin que nadie los teclee.</p><p><b>Te llevas</b> un dato que se escribe una sola vez y llega a todos tus programas.</p></div>
<div class="mod"><div class="k">04</div><h3>Equipo dedicado</h3><p>Ingenieros que se incorporan a tu proyecto con tu metodología y tus herramientas, para avanzar más rápido sin ampliar plantilla.</p><p><b>Te llevas</b> capacidad de desarrollo estable, mes a mes.</p></div>
<div class="mod"><div class="k">05</div><h3>Mantenimiento y soporte</h3><p>Actualizaciones de seguridad, copias de seguridad verificadas y mejoras continuas de lo que ya funciona, con un informe mensual de lo que ha cambiado.</p><p><b>Te llevas</b> tu sistema al día y alguien que responde por él.</p></div>
<div class="mod"><div class="k">06</div><h3>Rescate de software</h3><p>Si el programa de tus pedidos, tu almacén o tu facturación lo hizo alguien que ya no está, lo auditamos en una semana: qué tienes, en qué estado está y qué cuesta mantenerlo o sustituirlo.</p><p><b>Te llevas</b> un informe claro y la opción de mantenerlo, adaptarlo o sustituirlo.</p></div>
</div>
<div class="recuadro" style="margin-top:7mm"><div class="k">Soluciones listas para implantar</div>
<p><b>Contabilidad automatizada:</b> facturas y tickets leídos, validados y listos para la gestoría. <b>Gestión sin Excels sueltos:</b> ventas, compras, existencias y cobros en una sola aplicación. <b>RRHH y control horario:</b> fichajes, turnos y vacaciones adaptados a tu convenio. <b>Inspecciones y calidad:</b> checklist y fotos desde planta, sin papel.</p></div>
</section>

<section class="pg">{run("Tecnicode", 3, 4)}
<div class="eyebrow">Cómo trabajamos</div>
<h2>De tu primer mensaje a <b>una propuesta cerrada</b>.</h2>
<div class="g2" style="margin-top:2mm">
<div><ul class="lista pasos">
<li><b>Nos cuentas tu caso.</b> Con dos líneas nos sobra; te respondemos en menos de 24 horas laborables.</li>
<li><b>Lo aclaramos juntos.</b> Por correo o en una llamada corta, sin compromiso.</li>
<li><b>Propuesta y presupuesto cerrado</b> en 5 días laborables: alcance, plazo y qué se entrega.</li>
<li><b>Entregas por fases,</b> con una demostración en cada una para que veas el avance.</li>
<li><b>Mantenimiento y mejoras</b> cuando el sistema ya está en marcha.</li></ul></div>
<div class="g2" style="gap:6mm">
<div class="cifra"><b>+10</b><span>años desarrollando software a medida</span></div>
<div class="cifra"><b>24 h</b><span>para responder a tu consulta</span></div>
<div class="cifra"><b>5 días</b><span>para tu propuesta cerrada</span></div>
<div class="cifra"><b>2 sem.</b><span>para tener una automatización con IA funcionando</span></div></div>
</div>
<div class="cita" style="margin:8mm 0">Construimos el software para que lo entienda quien lo usa: sin tecnicismos y con el código siempre a tu nombre.</div>
<div class="g3">
<div class="col-rule acc"><h3>Productos propios</h3><p>CestoAI, Contalia AI, Synchronex, Inspecheck, ChatOkay, MarketOkay y Clone Teacher: plataformas en funcionamiento que adaptamos a cada cliente.</p></div>
<div class="col-rule acc"><h3>Sectores</h3><p>Industria, retail, educación, hostelería, inmobiliaria, servicios profesionales y administración de empresas.</p></div>
<div class="col-rule acc"><h3>Tecnología</h3><p>React, Next.js, Angular, Node.js, NestJS, Python, Spring Boot, PostgreSQL, MongoDB, AWS, Google Cloud, Docker y Kubernetes.</p></div>
</div></section>

<section class="pg contra"><div class="rej"></div>
<div class="bloque"><div class="eyebrow" style="color:var(--acc-l)">Contacto</div>
<h2>¿Hablamos de <b>tu proyecto</b>?</h2>
<p>Cuéntanos qué necesitas y te decimos cómo podemos ayudarte. Con dos líneas nos sobra.</p>
<div class="datos"><div><small>Correo</small>info@tecnicode.com</div><div><small>Web</small>tecnicode.com</div><div><small>Respuesta</small>En menos de 24 h</div></div></div>
<img class="logo" src="%LOGOB%">
<div class="fin"><span>Tecnicode · Software a medida e inteligencia artificial</span><span>4 / 4</span></div></section>
"""

VEL_FOLLETO = f"""
<section class="pg portada"><div class="rej"></div>
<img class="logo" src="%LOGOB%"><div class="tipo">Servicios · {FECHA}</div>
<div class="titulo"><div class="eyebrow">Automatización industrial y maquinaria a medida</div>
<h1>Hacemos que las máquinas <b>hagan su trabajo</b>.</h1>
<p class="sub">Velmek diseña, automatiza y mantiene maquinaria industrial, del cuadro eléctrico a la pantalla del operario.</p></div>
<div class="indice">
<div><b>Máquina nueva</b>Mecatrónica, control, HMI y equipos a medida</div>
<div><b>La que ya tienes</b>Retrofit e Industria 4.0</div>
<div><b>Después de la entrega</b>Soporte y mantenimiento</div>
<div><b>En cualquier fase</b>Inteligencia artificial</div></div>
<div class="fin"><span>velmek.com</span><span>Península e islas, con puesta en marcha en planta</span></div></section>

<section class="pg">{run("Velmek", 2, 4)}
<div class="eyebrow">Servicios</div>
<h2>Ocho servicios para <b>la vida entera de una máquina</b>.</h2>
<p class="entrada">Sueltos o uno detrás de otro: igual para una máquina entera que para <b>una avería o una pantalla</b>.</p>
<div class="mod-g">
<div class="grupo">Máquina nueva</div>
<div class="mod"><div class="k">01 · Mecatrónica</div><h3>Siete piezas, un solo movimiento</h3><p>Mecánica, accionamientos y sensores calculados juntos: ejes lineales y rotativos, servoaccionamientos, neumática y visión.</p><p><b>Te llevas</b> el conjunto calculado, montado y ajustado, con planos y lista de materiales.</p></div>
<div class="mod"><div class="k">02 · Control industrial</div><h3>La lógica vive en el armario</h3><p>Programamos PLC, variadores y seguridad, y montamos el cuadro eléctrico que los aloja.</p><p><b>Te llevas</b> el cuadro montado y probado, el programa con su código fuente y los esquemas al día.</p></div>
<div class="mod"><div class="k">03 · HMI y SCADA</div><h3>Una pantalla que el operario entiende</h3><p>Sinópticos claros, alarmas que dicen qué pasa y qué hacer, e históricos consultables, también con varias máquinas en un mismo SCADA.</p><p><b>Te llevas</b> pantallas, alarmas e históricos configurados, y el operario formado.</p></div>
<div class="mod"><div class="k">04 · Equipos a medida</div><h3>Si no existe, lo construimos</h3><p>De tu proceso al plano, al prototipo y a la máquina funcionando en tu planta. Y si la placa electrónica no existe, también la diseñamos.</p><p><b>Te llevas</b> la máquina produciendo, con su documentación y tu equipo formado.</p></div>
<div class="grupo">La máquina que ya tienes</div>
<div class="mod"><div class="k">05 · Retrofit</div><h3>La misma máquina, al día</h3><p>Control, accionamientos y seguridad nuevos para mecánicas sanas con electrónica sin repuestos. Lo que sigue funcionando, se queda.</p><p><b>Te llevas</b> tu máquina con control nuevo, en una parada planificada con tu producción.</p></div>
<div class="mod"><div class="k">06 · IIoT e Industria 4.0</div><h3>La máquina ya tiene los datos</h3><p>Conectamos máquinas nuevas o antiguas, de cualquier marca, y convertimos sus señales en indicadores para decidir.</p><p><b>Te llevas</b> un panel de ciclos, paradas y disponibilidad, con los datos en tu servidor.</p></div>
<div class="grupo">Después de la entrega · En cualquier fase</div>
<div class="mod"><div class="k">07 · Soporte y mantenimiento</div><h3>Seguimos ahí cuando ya está en marcha</h3><p>Asistencia remota, preventivo, correctivo en planta y gestión de repuestos, para cualquier equipo, lo hayamos construido o no.</p><p><b>Te llevas</b> un contrato a tu medida, con informe de cada visita.</p></div>
<div class="mod"><div class="k">08 · Inteligencia artificial</div><h3>IA en el software y en la máquina</h3><p>Modelos que leen los datos de planta y ayudan a decidir, y modelos que se ejecutan en cámaras, sensores y controladores, sin depender de la nube.</p><p><b>Te llevas</b> el modelo integrado y probado con tus piezas y tus datos.</p></div>
</div></section>

<section class="pg">{run("Velmek", 3, 4)}
<div class="eyebrow">Cómo trabajamos</div>
<h2>Un equipo pequeño que <b>firma lo que entrega</b>.</h2>
<div class="g2" style="margin-top:2mm">
<div><ul class="lista pasos">
<li><b>Nos cuentas la máquina o el problema,</b> aunque no sepas qué servicio necesitas.</li>
<li><b>Primera valoración técnica,</b> sin coste.</li>
<li><b>Visita a tu planta</b> si hace falta verla.</li>
<li><b>Oferta cerrada:</b> alcance, plazo, precio y qué se entrega.</li></ul>
<div class="g3" style="margin-top:7mm;gap:5mm">
<div class="col-rule acc"><h3>Un solo equipo</h3><p>Quien diseña tu máquina la pone en marcha y coge el teléfono después.</p></div>
<div class="col-rule acc"><h3>Entregada en planta</h3><p>Damos la máquina por terminada cuando produce, no cuando sale del taller.</p></div>
<div class="col-rule acc"><h3>Documentación tuya</h3><p>Esquemas, programa y manuales actualizados se quedan contigo.</p></div></div></div>
<div><table class="t"><tr><th colspan="2">Con qué trabajamos</th></tr>
<tr><td><b>PLC</b></td><td>Siemens, Beckhoff, Omron</td></tr>
<tr><td><b>HMI y SCADA</b></td><td>WinCC, Ignition, TwinCAT HMI</td></tr>
<tr><td><b>Accionamientos</b></td><td>SEW, Festo, Schneider</td></tr>
<tr><td><b>Comunicaciones</b></td><td>PROFINET, EtherCAT, OPC UA, MQTT</td></tr>
<tr><td><b>Visión</b></td><td>Cognex, Keyence</td></tr>
<tr><td><b>Campo</b></td><td>IO-Link, robots colaborativos, sensores inteligentes</td></tr>
<tr><td><b>Datos e IA</b></td><td>Cómputo en el borde, gemelo digital, visión con aprendizaje profundo, detección de anomalías</td></tr></table></div>
</div>
<div class="g2" style="margin-top:8mm">
<div class="recuadro"><div class="k">Máquinas</div><p>Envasadoras, líneas de montaje, prensas, transportadores, células de inspección y bancos de ensayo, para plantas de producción y fabricantes de maquinaria que subcontratan la ingeniería o el control.</p></div>
<div class="recuadro"><div class="k">Sectores</div><p>Alimentación y bebidas, automoción, cerámica, envase y embalaje, farmacia, madera, metal, plástico y logística.</p></div></div>
<table class="t" style="margin-top:8mm"><tr><th>Equipo</th><th>Área</th></tr>
<tr><td><b>Rafa</b> · CSO / CEO</td><td>Estrategia y negocio</td></tr>
<tr><td><b>José María</b> · COO / CEO</td><td>Ingeniería y operaciones</td></tr>
<tr><td><b>Garín Escorcia</b> · CTO</td><td>Dirección técnica</td></tr>
<tr><td><b>Miguel Ángel</b> · CCO</td><td>Dirección comercial</td></tr>
<tr><td><b>Christian</b> · Head of Software</td><td>Software de cada máquina, de la pantalla a la nube</td></tr></table>
</section>

<section class="pg contra"><div class="rej"></div>
<div class="bloque"><div class="eyebrow" style="color:var(--acc-l)">Contacto</div>
<h2>Cuéntanos qué máquina tienes <b>en la cabeza</b>.</h2>
<p>Te respondemos con una primera valoración técnica, sin coste. Si tu caso no encaja en ninguno de los ocho servicios, cuéntanoslo igual.</p>
<div class="datos"><div><small>Web</small>velmek.com</div><div><small>Zona de servicio</small>Península e islas</div><div><small>Valoración</small>Sin coste</div></div></div>
<img class="logo" src="%LOGOB%">
<div class="fin"><span>Velmek · Automatización industrial y maquinaria a medida</span><span>4 / 4</span></div></section>
"""

LEEME = """# Material comercial de {nombre}

| Archivo | Qué es |
|---|---|
| `folleto-servicios.pdf` | Folleto de servicios para clientes (4 páginas). Fuente: `folleto-servicios.html` |
| `anuncio-linkedin-y-mensajes.pdf` | Oferta de LinkedIn para captar comerciales y los mensajes para escribir a los candidatos |
| `acuerdo-mediacion-comercial.pdf` | Acuerdo para los comerciales independientes que presentan clientes. **Borrador**: pasar por la asesoría antes de firmar |

Los HTML son la fuente de cada PDF y se abren en cualquier navegador (los logos van incrustados).
Para regenerar el PDF desde un HTML:

```bash
google-chrome --headless --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=archivo.pdf archivo.html
```
"""


def main():
    for clave in ("tecnicode", "velmek"):
        destino = REPOS / clave / "documentacion" / "comercial"
        destino.mkdir(parents=True, exist_ok=True)
        docs = [anuncio(clave), acuerdo(clave),
                folleto(clave, TEC_FOLLETO if clave == "tecnicode" else VEL_FOLLETO,
                        f"{MARCAS[clave]['nombre']} · Servicios")]
        for nombre, html in docs:
            otra = "velmek" if clave == "tecnicode" else "tecnicode"
            assert otra not in html.lower(), f"{clave}/{nombre} menciona {otra}"
            h = destino / f"{nombre}.html"
            h.write_text(html, encoding="utf-8")
            imprimir(h, destino / f"{nombre}.pdf")
            print("ok", clave, nombre)
        (destino / "README.md").write_text(LEEME.format(nombre=MARCAS[clave]["nombre"]), encoding="utf-8")


if __name__ == "__main__":
    main()
