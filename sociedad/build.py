"""Genera los PDF del plan de empresa (plan general + un documento de rol por persona).

Modelo: Rafa y Paula son los socios (50 % cada uno); Christian y Miguel son colaboradores
con retribución mensual. El negocio opera a través de la SL de Antonio.

Uso: .venv/bin/python build.py  → deja los PDF en ./pdf/ (el venv tiene pypdf)
Versiones anteriores: ./alternativa-tres/ (tres socios) y ./alternativa-cuatro-socios/ (25 % cada uno).
"""
import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
OUT = BASE / "pdf"
HTML = BASE / "html"
FECHA = "Octubre de 2026"
PIE = "Plan de empresa · Rafa, Paula, Christian y Miguel"

CSS = """
@page { size: A4; margin: 15mm 18mm 15mm 18mm;
  @bottom-left { content: "%PIE%"; font: 8pt 'Liberation Sans', Arial, sans-serif; color: #7a8699; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'Liberation Sans', Arial, sans-serif; color: #7a8699; } }
@page :first { @bottom-left { content: none; } }
* { box-sizing: border-box; }
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10.2pt; line-height: 1.5; color: #1d2733; margin: 0; }
.cover { background: #12355b; color: #fff; padding: 11mm 12mm 10mm; margin: 0 0 6mm; border-radius: 6px; }
.cover .kicker { text-transform: uppercase; letter-spacing: .14em; font-size: 8.5pt; color: #9cc1ea; }
.cover h1 { font-size: 25pt; line-height: 1.15; margin: 6px 0 8px; }
.cover p { margin: 0; color: #d6e4f3; font-size: 11pt; max-width: 150mm; }
.cover .meta { margin-top: 14px; font-size: 8.5pt; color: #9cc1ea; }
h2 { font-size: 14pt; color: #12355b; margin: 20px 0 6px; padding-bottom: 4px; border-bottom: 2px solid #d5e2f1; break-after: avoid; }
h3 { font-size: 11pt; color: #1f5a96; margin: 14px 0 4px; break-after: avoid; }
p { margin: 0 0 8px; }
ul, ol { margin: 0 0 8px; padding-left: 18px; }
li { margin-bottom: 3px; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 12px; font-size: 9.6pt; }
tr { break-inside: avoid; }
thead, tr:first-child { break-after: avoid; }
th { background: #eaf1f9; color: #12355b; text-align: left; padding: 6px 8px; border-bottom: 1px solid #c4d5ea; }
td { padding: 6px 8px; border-bottom: 1px solid #e3e9f0; vertical-align: top; }
td.num, th.num { text-align: right; white-space: nowrap; }
tr.total td { font-weight: bold; background: #f4f8fc; }
.box { background: #f4f8fc; border-left: 4px solid #1f5a96; padding: 9px 12px; margin: 8px 0 12px; break-inside: avoid; }
.box p:last-child, .box ul:last-child { margin-bottom: 0; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 8px 0 12px; }
.card { border: 1px solid #d5e2f1; border-radius: 6px; padding: 10px 11px; break-inside: avoid; }
.card .who { font-weight: bold; color: #12355b; font-size: 11pt; }
.card .role { color: #1f5a96; font-size: 9pt; text-transform: uppercase; letter-spacing: .06em; margin-bottom: 5px; }
.card ul { padding-left: 15px; font-size: 9.3pt; margin-bottom: 0; }
.steps { counter-reset: s; list-style: none; padding: 0; }
.steps li { counter-increment: s; position: relative; padding: 0 0 7px 34px; break-inside: avoid; }
.steps li::before { content: counter(s); position: absolute; left: 0; top: 0; width: 23px; height: 23px; border-radius: 50%;
  background: #12355b; color: #fff; font-weight: bold; font-size: 9pt; text-align: center; line-height: 23px; }
.who-tag { display: inline-block; font-size: 8pt; font-weight: bold; color: #1f5a96; background: #eaf1f9; border-radius: 3px; padding: 0 5px; margin-left: 4px; }
.small { font-size: 8.8pt; color: #56637a; }
.sign { display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 14px; margin-top: 26px; break-inside: avoid; }
.sign div { border-top: 1px solid #1d2733; padding-top: 4px; font-size: 9pt; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 0 16px; }
body.compact { font-size: 8.9pt; line-height: 1.38; }
body.compact .cover { padding: 7mm 10mm 6mm; margin-bottom: 4mm; }
body.compact .cover h1 { font-size: 20pt; margin: 3px 0 4px; }
body.compact .cover .meta { margin-top: 6px; }
body.compact h2 { font-size: 11.5pt; margin: 10px 0 4px; padding-bottom: 2px; }
body.compact h3 { font-size: 9.8pt; margin: 6px 0 2px; }
body.compact li { margin-bottom: 1px; }
body.compact ul { margin-bottom: 4px; }
body.compact p { margin-bottom: 4px; }
body.compact table { font-size: 8.6pt; margin: 4px 0 6px; }
body.compact td, body.compact th { padding: 3px 6px; }
body.compact .box { padding: 6px 10px; margin: 4px 0 6px; }
""".replace("%PIE%", PIE)


def page(title, kicker, subtitle, body, compact=False):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body class="{'compact' if compact else ''}">
<div class="cover"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{subtitle}</p>
<div class="meta">{FECHA} · Documento interno</div></div>
{body}</body></html>"""


def ul(xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


def card(who, role, items):
    return f'<div class="card"><div class="who">{who}</div><div class="role">{role}</div>{ul(items)}</div>'


# ---------------------------------------------------------------- plan general

CIRCUITO = """
<h2>El circuito de un proyecto</h2>
<ol class="steps">
<li><strong>Captación.</strong> Un comercial detecta un cliente y lo registra a su nombre; ese registro le asegura la comisión. <span class="who-tag">Comercial</span></li>
<li><strong>Primera llamada.</strong> Miguel habla con el cliente y comprueba que encaja: necesidad real, presupuesto y decisor. <span class="who-tag">Miguel</span></li>
<li><strong>Reunión de alcance.</strong> Miguel, Christian y el cliente definen qué se hace, en cuánto tiempo y a qué precio. <span class="who-tag">Miguel + Christian</span></li>
<li><strong>Estimación.</strong> Christian prepara con Claude Code la estimación de horas, plazos y precio a partir del alcance. <span class="who-tag">Christian</span></li>
<li><strong>Revisión cruzada.</strong> Antes de enviar nada: Christian da el visto bueno a plazos y alcance técnico; Rafa, a precio, margen y condiciones de pago. Sin los dos vistos buenos, no sale. <span class="who-tag">Christian + Rafa</span></li>
<li><strong>Firma y anticipo.</strong> Miguel envía la propuesta y el contrato. Al firmar se cobra el 50 % y el otro 50 % a la entrega. En proyectos de más de 10.000 €, 40 % al firmar, 30 % a mitad y 30 % a la entrega. <span class="who-tag">Miguel</span></li>
<li><strong>Desarrollo.</strong> Christian construye con Claude Code y con su equipo, y envía un avance semanal al cliente. <span class="who-tag">Christian</span></li>
<li><strong>Entrega.</strong> El cliente firma la aceptación y empieza el periodo de garantía. <span class="who-tag">Christian</span></li>
<li><strong>Facturas y pagos.</strong> Miguel factura al cliente en cada hito y recibe las facturas de los comerciales. El sistema calcula la liquidación y Paula hace las transferencias de la SL y la LLC. <span class="who-tag">Miguel + Paula</span></li>
</ol>
"""

REPARTO = """
<h2>Cómo se reparte el dinero</h2>
<p>Cada mes, con lo <strong>cobrado</strong> (no con lo facturado), se aplica este orden:</p>
<ol class="steps">
<li><strong>Comisión comercial: 30 %</strong> de cada cobro para el comercial que trajo a ese cliente. Se liquida cuando el cliente paga.</li>
<li><strong>Costes directos</strong>: programadores externos, servidores, IA, herramientas y gestoría.</li>
<li><strong>Retribución del equipo</strong>: lo que queda se reparte a partes iguales entre Rafa, Paula, Christian y Miguel, <strong>hasta 1.000 € al mes cada uno</strong> (4.000 € en total).</li>
<li><strong>Fondo de la empresa</strong>: todo lo que supere esos 4.000 € es de la empresa y lo gestionan los socios.</li>
<li><strong>Subir la retribución</strong>: cuando el fondo lo permita, los socios suben los 1.000 €. Se revisa cada trimestre.</li>
</ol>
<h3>Dos ejemplos</h3>
<table>
<tr><th></th><th class="num">Mes bueno</th><th class="num">Mes flojo</th></tr>
<tr><td>Cobrado a clientes</td><td class="num">15.000 €</td><td class="num">5.000 €</td></tr>
<tr><td>Comisión comercial (30 %)</td><td class="num">−4.500 €</td><td class="num">−1.500 €</td></tr>
<tr><td>Costes directos</td><td class="num">−2.500 €</td><td class="num">−1.000 €</td></tr>
<tr class="total"><td>Beneficio del mes</td><td class="num">8.000 €</td><td class="num">2.500 €</td></tr>
<tr><td>Retribución del equipo</td><td class="num">4 × 1.000 €</td><td class="num">4 × 625 €</td></tr>
<tr class="total"><td>Al fondo de la empresa</td><td class="num">4.000 €</td><td class="num">0 €</td></tr>
</table>
<p class="small">Importes brutos. Cada persona tributa por lo que recibe según su situación.</p>
<h3>El fondo de la empresa</h3>
<p>El fondo es de la empresa, es decir, de sus dos socios, y se divide así:</p>
<table>
<tr><th>Parte</th><th class="num">Porcentaje</th><th>Para qué</th></tr>
<tr><td>Funcionamiento</td><td class="num">50 %</td><td>Colchón de tres meses de costes, contratar programadores, adelantar comisiones y gastos de la empresa.</td></tr>
<tr><td>Inversión</td><td class="num">50 %</td><td>Nuevos negocios que montan Rafa y Paula.</td></tr>
</table>
<h3>Cobros y pagos automáticos</h3>
<ul>
<li><strong>Cobros:</strong> Miguel emite la factura de cada hito (anticipo y entrega) desde nuestro propio sistema de facturación, adaptado a Veri*factu, con enlace de pago o domiciliación. El sistema cruza cada ingreso con su factura y recuerda al cliente los pagos pendientes.</li>
<li><strong>Comerciales:</strong> envían su factura de comisión a Miguel, que la comprueba con lo cobrado.</li>
<li><strong>Pagos:</strong> el día 5 el sistema calcula la liquidación; Paula la revisa y hace las transferencias, que salen solo a destinatarios de una lista cerrada. Todo queda registrado.</li>
</ul>
"""

AUSENCIAS = """
<h2>Si alguien no puede estar</h2>
<p>Cualquiera puede pasar por una baja, una enfermedad o un nacimiento. Lo que no puede pasar es que el trabajo se quede sin dueño. Por eso cada rol tiene un sustituto fijado desde el primer día:</p>
<table>
<tr><th>Rol</th><th>Sustituto</th></tr>
<tr><td>Estrategia y legal (Rafa)</td><td>La persona de confianza que Rafa designe y Paula apruebe.</td></tr>
<tr><td>Negocio y finanzas (Paula)</td><td>La persona de confianza que Paula designe y Rafa apruebe.</td></tr>
<tr><td>Tecnología (Christian)</td><td>El programador sénior de confianza que Christian deja formado.</td></tr>
<tr><td>Comercial (Miguel)</td><td>El comercial con más cartera activa.</td></tr>
</table>
<table>
<tr><th>Duración de la ausencia</th><th>Socios (Rafa y Paula)</th><th>Equipo (Christian y Miguel)</th></tr>
<tr><td>Hasta 2 meses</td><td>Lo cubre el sustituto; se cobra completo.</td><td>Lo cubre el sustituto; se cobra completo.</td></tr>
<tr><td>Del 3.º al 6.º mes</td><td>La mitad de la retribución va a quien cubre el rol.</td><td>La retribución pasa a quien cubre el rol.</td></tr>
<tr><td>Más de 6 meses</td><td>Relevo: el sustituto adquiere la participación del socio.</td><td>El colaborador deja el rol y se sustituye de forma estable.</td></tr>
</table>
<p>Avisar con tiempo es parte del compromiso: quien sepa que va a ausentarse lo comunica en cuanto lo sabe y deja su traspaso escrito.</p>
<h3>Relevo de un socio</h3>
<ul>
<li>El sustituto ocupa el rol y adquiere la participación del socio que sale.</li>
<li>En una salida buena, lo consolidado se paga al valor que fije la gestoría con el último cierre, con hasta el 50 % de la retribución mensual del sustituto, en un máximo de 24 meses. En una salida mala, a valor nominal.</li>
<li>El sustituto consolida su participación en 4 años con mínimo de 1 año.</li>
</ul>
"""

GENERAL = f"""
<h2>La idea en una página</h2>
<p>Montamos una empresa de desarrollo de software a medida para empresas. <strong>Rafa y Paula son los socios</strong>, al 50 % cada uno. <strong>Christian y Miguel forman el equipo</strong>: llevan la tecnología y la parte comercial a cambio de una retribución mensual que empieza en 1.000 € y sube con la empresa. Los clientes llegan por comerciales a comisión; construimos con Claude Code y entregamos. El negocio opera a través de la SL de Antonio González-Barros.</p>
<p>Lo que la empresa acumula por encima de la retribución forma un fondo que los socios usan para mantener la empresa y para montar nuevos negocios.</p>
<div class="grid">
{card("Rafa · socio", "Estrategia y legal", ["Estrategia: sectores, precios, material de venta y automatización con Claude Code", "Definir la parte legal, con Paula", "Apoyo: visto bueno al margen de cada propuesta"])}
{card("Paula · socia", "Negocio y finanzas", ["Abrir y escalar el negocio", "Plan financiero, facturas, transferencias y pagos de la SL y la LLC", "Definir la parte legal, con Rafa"])}
{card("Christian · equipo", "Tecnología (CTO)", ["Desarrollo y entregas con Claude Code", "Estimar plazos y precio de cada propuesta", "Fichar y dirigir a los programadores"])}
{card("Miguel · equipo", "Comercial", ["Fichar y dirigir a los comerciales", "Llevar a los clientes hasta el cierre", "Facturas y contratos: de clientes y de comerciales"])}
</div>
<table>
<tr><th>Persona</th><th>Relación con la empresa</th><th class="num">Participación</th><th>Retribución</th></tr>
<tr><td>Rafa</td><td>Socio</td><td class="num">50 %</td><td>Hasta 1.000 € al mes, ampliable</td></tr>
<tr><td>Paula</td><td>Socia</td><td class="num">50 %</td><td>Hasta 1.000 € al mes, ampliable</td></tr>
<tr><td>Christian</td><td>Colaborador</td><td class="num">—</td><td>Hasta 1.000 € al mes, ampliable</td></tr>
<tr><td>Miguel</td><td>Colaborador</td><td class="num">—</td><td>Hasta 1.000 € al mes, ampliable</td></tr>
</table>

<h2>Estructura legal</h2>
<p>Ninguna persona del equipo constituye ni figura en ninguna sociedad. El negocio funciona hacia fuera a través de la SL de Antonio, y nuestra relación con ella va por contratos privados.</p>
<h3>La SL de Antonio</h3>
<p>Factura a los clientes, firma los contratos y paga a los comerciales, que cobran a porcentaje.</p>
<h3>Socios: cuentas en participación</h3>
<p>Rafa y Paula firman con la SL de Antonio un contrato de cuentas en participación (artículos 239 a 243 del Código de Comercio): participan en el resultado del negocio sin figurar frente a terceros. El contrato recoge:</p>
<ul>
<li>El reparto del resultado: retribución del equipo y fondo de la empresa, según las reglas de este plan.</li>
<li>Que cada socio responde solo de lo que aporta y que la SL lo mantiene indemne ante cualquier reclamación de terceros.</li>
<li>Que la SL aplica en cada pago la retención que corresponda y la ingresa a Hacienda.</li>
<li>Que los clientes, los contratos y el código del proyecto se gestionan para los socios y, si salen de la SL, se les traspasan junto con el fondo.</li>
<li>Liquidación mensual, antes del día 10, con extracto de cobros, pagos y saldo.</li>
</ul>
<h3>Equipo: contrato de colaboración</h3>
<p>Christian y Miguel firman un contrato de colaboración con la LLC, que les paga cada mes desde su cuenta. Cada uno emite su factura mensual y lo declara en España como autónomo. El contrato recoge:</p>
<ul>
<li>Sus funciones, según su documento de rol.</li>
<li>Su retribución: un cuarto del beneficio mensual, hasta 1.000 € al mes, que los socios suben cuando el fondo lo permite.</li>
<li>Que no tienen participación en la empresa ni en su fondo, ni en los negocios que se monten con él.</li>
<li>Confidencialidad, no competencia con los clientes de la empresa durante 12 meses tras salir, y que todo el trabajo es propiedad de la empresa.</li>
<li>Preaviso de un mes para dejar la colaboración, con traspaso hecho.</li>
</ul>
<h3>Quién firma qué</h3>
<table>
<tr><th>Documento</th><th>Firma por la empresa</th><th>Firma la otra parte</th></tr>
<tr><td>Facturas</td><td colspan="2">No llevan firma: salen del sistema a nombre de la SL con los datos obligatorios y el código de Veri*factu.</td></tr>
<tr><td>Contratos con clientes y comerciales (los prepara Miguel)</td><td>El representante de la SL</td><td>El cliente o el comercial</td></tr>
<tr><td>Contratos de programadores (los prepara Christian)</td><td>El Manager de la LLC</td><td>El programador</td></tr>
<tr><td>Contrato entre la SL y la LLC</td><td>El administrador de la SL y el Manager de la LLC</td><td>—</td></tr>
<tr><td>Cuentas en participación</td><td>El administrador de la SL</td><td>Rafa y Paula</td></tr>
<tr><td>Contrato de colaboración</td><td>El Manager de la LLC</td><td>Christian y Miguel</td></tr>
<tr><td>Pacto entre socios</td><td colspan="2">Rafa y Paula</td></tr>
</table>
<h3>Protección</h3>
<ul>
<li><strong>Sin cargos ni avales.</strong> Nadie del equipo es administrador de la SL ni Manager de la LLC, ni avala nada con su patrimonio.</li>
<li><strong>Acceso al dinero solo de Paula</strong>, con su propio acceso de usuaria autorizada a las cuentas de la SL y la LLC.</li>
<li><strong>Seguro de responsabilidad civil profesional</strong> a cargo de la SL, y en cada contrato con cliente la responsabilidad limitada al importe cobrado.</li>
<li><strong>Protección de datos.</strong> La SL es la responsable de los datos de los clientes; todo el equipo firma su compromiso de confidencialidad.</li>
<li><strong>Revisión por abogado</strong> de las plantillas de contrato, las cuentas en participación, el contrato de colaboración y el pacto antes de firmarlos.</li>
</ul>
<h3>Pagos a terceros</h3>
<ul>
<li><strong>Comerciales:</strong> autónomos a comisión, con contrato de mediación sin poder de firma.</li>
<li><strong>Programadores en España:</strong> autónomos con contrato de servicios.</li>
<li><strong>Programadores en otros países:</strong> a través de una LLC que actúa como proveedora de la SL, o de una plataforma de contratación internacional (tipo Deel o Remote).</li>
</ul>

{CIRCUITO}
{REPARTO}

<h2>Cómo decidimos</h2>
<ul>
<li><strong>Cada responsable decide en su área</strong>, dentro del presupuesto acordado.</li>
<li><strong>Los socios deciden</strong> lo que afecta a la empresa: precios, sectores nuevos, subir la retribución, uso del fondo, nuevos negocios, contratar o cambiar a alguien del equipo.</li>
<li><strong>Si los socios no se ponen de acuerdo</strong>, decide el socio responsable del área más afectada.</li>
<li><strong>Reunión mensual del equipo:</strong> online, de una hora, los cuatro. Paula trae la caja y el plan financiero, Rafa la estrategia y los sistemas, Christian las entregas y el equipo técnico, y Miguel la cartera y las facturas.</li>
</ul>

{AUSENCIAS}

<h2>Pacto entre socios</h2>
<p>Rafa y Paula firman un pacto privado con estos puntos:</p>
<ul>
<li><strong>Consolidación en 4 años, con mínimo de 1 año.</strong> Cada socio se gana su 50 % trabajando.</li>
<li><strong>Salida buena y salida mala.</strong> Quien sale de forma ordenada (preaviso de 3 meses y traspaso hecho) cobra lo consolidado a su valor; quien abandona su rol o incumple el pacto, lo cede a valor nominal. En los dos casos la participación pasa a su sustituto.</li>
<li><strong>Fondo.</strong> 50 % para el funcionamiento de la empresa y 50 % para nuevos negocios de los dos socios.</li>
<li><strong>Nuevos negocios.</strong> Los montan los dos socios con el fondo de inversión, cada uno con su propio equipo.</li>
<li><strong>No competencia y propiedad.</strong> Ningún socio ofrece por fuera los servicios de la empresa a sus clientes; todo el código, contratos y cartera son de la empresa.</li>
</ul>

<h2>Primeros 90 días</h2>
<table>
<tr><th>Cuándo</th><th>Qué</th><th>Quién</th></tr>
<tr><td>Semana 1-2</td><td>Leer los documentos y ajustarlos</td><td>Los cuatro</td></tr>
<tr><td>Semana 2-3</td><td>Definir la parte legal: plantillas de contrato, cuentas en participación, contrato de colaboración y pacto, revisados por abogado; firma de todo</td><td>Rafa y Paula</td></tr>
<tr><td>Semana 2-3</td><td>Plan financiero, gestoría y acceso de Paula a las cuentas de la SL y la LLC</td><td>Paula</td></tr>
<tr><td>Semana 2-4</td><td>Primeros comerciales fichados y circuito de facturas</td><td>Miguel</td></tr>
<tr><td>Semana 2-4</td><td>Repositorios a nombre del proyecto, bolsa de programadores y onboarding</td><td>Christian</td></tr>
<tr><td>Semana 2-4</td><td>Lista de precios, sectores del primer trimestre, material de venta y sistemas de facturación, cobros y pagos</td><td>Rafa</td></tr>
<tr><td>Mes 2</td><td>Primeras propuestas por el circuito completo, con revisión cruzada</td><td>Los cuatro</td></tr>
<tr><td>Mes 3</td><td>Primera revisión trimestral: números, retribución, sustitutos nombrados y ajustes de roles</td><td>Rafa y Paula</td></tr>
</table>
<div class="sign"><div>Rafa</div><div>Paula</div><div>Christian</div><div>Miguel</div></div>
"""


# ---------------------------------------------------------------- documentos de rol

RECIBE_SOCIO = [
    "50 % de la empresa y de su fondo, consolidado en 4 años con mínimo de 1 año.",
    "Retribución mensual: un cuarto del beneficio, hasta 1.000 € al mes, ampliable.",
    "Decisión, junto con el otro socio, sobre precios, retribución, fondo y nuevos negocios.",
]

RECIBE_EQUIPO = [
    "Retribución mensual: un cuarto del beneficio, hasta 1.000 € al mes.",
    "Subidas de la retribución cuando el fondo de la empresa lo permita, revisadas cada trimestre.",
    "La retribución se cobra cada mes desde la LLC, con contrato de colaboración y factura mensual; no incluye participación en la empresa ni en su fondo.",
]

AUSENCIA_SOCIO = """<p>Hasta 2 meses se cobra completo; del 3.º al 6.º, la mitad de la retribución va a quien te cubre; a partir del 6.º, tu sustituto ocupa tu rol y adquiere tu participación.</p>"""
AUSENCIA_EQUIPO = """<p>Hasta 2 meses se cobra completo; a partir del 3.º, la retribución pasa a quien cubre tu rol, y a partir del 6.º el rol se sustituye de forma estable.</p>"""


def rol_doc(nombre, kicker, mision, responsabilidades, decide_solo, decide_con, entregables, metricas, sustituto, socio):
    resp = "".join(f"<h3>{t}</h3>{ul(xs)}" for t, xs in responsabilidades)
    met = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in metricas)
    body = f"""
<div class="box"><p><strong>Tu misión:</strong> {mision}</p></div>
<h2>Tus responsabilidades</h2>
{resp}
<h2>Qué decides tú</h2>
<div class="two"><div><h3>Solo, sin consultar</h3>{ul(decide_solo)}</div><div><h3>Con otros</h3>{ul(decide_con)}</div></div>
<div class="two"><div><h2>Qué entregas y cada cuánto</h2>{ul(entregables)}</div><div><h2>Qué recibes</h2>{ul(RECIBE_SOCIO if socio else RECIBE_EQUIPO)}</div></div>
<div class="two"><div><h2>Cómo se mide que tu área va bien</h2>
<table><tr><th>Indicador</th><th>Objetivo</th></tr>{met}</table></div>
<div><h2>Si no puedes estar</h2>
<p>{sustituto} Tu tarea es dejarlo preparado: que conozca tu rol, tenga acceso a todo y pueda entrar sin que nada se pare.</p>
{AUSENCIA_SOCIO if socio else AUSENCIA_EQUIPO}</div></div>
"""
    return page(nombre, kicker, "Qué te toca, qué decides y cómo sabemos que va bien.", body, compact=True)


RAFA = rol_doc(
    "Rafa", "Socio · Estrategia y legal",
    "decidir qué vendemos y cómo, dejar bien definida la parte legal y automatizar la empresa para que funcione sola.",
    [
        ("Estrategia", [
            "Elegir los sectores y servicios en los que nos centramos cada trimestre.",
            "Mantener el catálogo de soluciones y la lista de precios y comisiones.",
            "Preparar el material de venta de los comerciales: dossiers, vídeos de demostración y argumentarios.",
            "Llevar con Paula la revisión trimestral: qué se hace más, qué se deja y cuándo se sube la retribución.",
            "Automatizar la empresa con Claude Code: facturación, cobros, liquidación, pagos, estimaciones y propuestas, y mantenerlo funcionando y documentado.",
        ]),
        ("Legal", [
            "Definir con Paula la parte legal: plantillas de contrato, cuentas en participación, contrato de colaboración y pacto entre socios, revisados por abogado.",
        ]),
        ("Apoyo", [
            "Dar el visto bueno al precio, el margen y las condiciones de pago de cada propuesta antes de que salga.",
        ]),
    ],
    ["Sectores prioritarios dentro del plan trimestral.", "Contenido del material de venta.", "Cómo se construyen y cambian los sistemas.", "Parar una propuesta que no deja margen o no lleva anticipo."],
    ["Precios, sectores nuevos, retribución, fondo y nuevos negocios (con Paula).", "Cambios en la parte legal (con Paula)."],
    ["Plan trimestral de sectores, precios y canales.", "Material de venta al día para cada servicio.", "Sistemas de facturación, cobros y pagos funcionando.", "Visto bueno de cada propuesta en menos de 48 horas."],
    [("Plan trimestral", "Presentado en la primera semana del trimestre"), ("Margen por proyecto", "Beneficio de al menos el 40 % del precio, después de comisión y costes"), ("Material de venta", "Cada servicio con su dossier y su demostración"), ("Sistemas", "Facturas, liquidación y pagos sin trabajo manual")],
    "Te cubre la persona de confianza que designes y Paula apruebe. Para que pueda hacerlo, el plan trimestral, el catálogo, el material y los sistemas están documentados y accesibles.",
    socio=True,
)

PAULA = rol_doc(
    "Paula", "Socia · Negocio y finanzas",
    "abrir puertas y escalar el negocio, con un plan financiero claro y los pagos siempre en orden.",
    [
        ("Abrir y escalar el negocio", [
            "Presentar a la empresa ante tu red: empresarios, asociaciones, directivos y posibles clientes grandes.",
            "Cerrar alianzas con empresas y canales que traigan proyectos de forma recurrente.",
            "Pasar a Miguel cada oportunidad que abras, para que siga el circuito.",
        ]),
        ("Plan financiero, facturas y pagos", [
            "Preparar el plan financiero: previsión de ingresos y gastos, caja y fondo, y revisarlo cada trimestre.",
            "Revisar la liquidación mensual que calcula el sistema.",
            "Hacer todas las transferencias y pagos de la SL: retribución de los socios, comerciales, LLC y proveedores.",
            "Hacer todas las transferencias y pagos de la LLC: retribución de Christian y Miguel, programadores y proveedores.",
            "Emitir las facturas de la LLC a la SL y recibir las de los programadores.",
            "Llevar la relación con la gestoría.",
        ]),
        ("Legal", [
            "Definir con Rafa la parte legal: plantillas de contrato, cuentas en participación, contrato de colaboración y pacto entre socios, revisados por abogado.",
        ]),
    ],
    ["A quién de tu red presentas la empresa y cuándo.", "Calendario de pagos.", "Elegir y cambiar de gestoría."],
    ["Precios, sectores nuevos, retribución, fondo y nuevos negocios (con Rafa).", "Pagos fuera de la liquidación por encima de 1.000 € (con Rafa).", "Cambios en la parte legal (con Rafa)."],
    ["Pagos de la SL y la LLC hechos antes del día 10.", "Facturas de la LLC emitidas cada mes.", "Plan financiero actualizado cada trimestre.", "Oportunidades y alianzas abiertas en la reunión mensual."],
    [("Pagos del mes", "Hechos antes del día 10"), ("Plan financiero", "Actualizado en la primera semana del trimestre"), ("Oportunidades abiertas", "Al menos 2 al mes pasadas a Miguel"), ("Alianzas", "Al menos una nueva cada trimestre")],
    "Te cubre la persona de confianza que designes y Rafa apruebe; mientras tanto, los pagos los hace la administración de la SL. Para que pueda hacerlo, el plan financiero, el calendario de pagos y tus contactos abiertos están documentados y accesibles.",
    socio=True,
)

CHRISTIAN = rol_doc(
    "Christian", "Equipo · Tecnología (CTO)",
    "que todo lo que vendemos se construya bien y en plazo, con Claude Code y con el equipo que haga falta.",
    [
        ("Desarrollo", [
            "Desarrollar cada proyecto con Claude Code o dirigir a quien lo desarrolle.",
            "Revisar todo lo que genera la IA antes de entregarlo.",
            "Enviar al cliente un avance semanal, entregar y atender la garantía.",
            "Mantener todo el código en repositorios a nombre del proyecto, con accesos documentados.",
        ]),
        ("Propuestas", [
            "Estar con Miguel en la reunión de alcance.",
            "Estimar con Claude Code horas, plazos y precio, y darle el visto bueno antes de que la propuesta salga.",
        ]),
        ("Fichar y dirigir a los programadores", [
            "Buscar programadores cuando hagan falta: publicar los anuncios y filtrar a los candidatos.",
            "Hacer la prueba técnica y decidir a quién se contrata.",
            "Darles su contrato, adaptado de la plantilla, y hacerles el onboarding.",
            "Formar a un programador sénior que pueda sustituirte si no estás.",
        ]),
    ],
    ["Tecnologías, arquitectura y forma de trabajar.", "A qué programador se contrata, dentro del presupuesto del proyecto.", "Rechazar un plazo que no es realista.", "Cuándo un entregable está listo para el cliente."],
    ["Plazos y alcance de cada propuesta (con Miguel).", "Contratar a alguien con coste mensual sin proyecto detrás (lo deciden los socios).", "Herramientas o servicios con coste por encima de 1.000 € no previstos (lo deciden los socios)."],
    ["Estimación de cada propuesta en menos de 48 horas.", "Avance semanal a cada cliente activo.", "Estado de entregas y del equipo en la reunión mensual."],
    [("Entregas en plazo", "Al menos 9 de cada 10 hitos en la fecha pactada"), ("Desvío de horas", "Menos del 20 % sobre lo estimado"), ("Incidencias graves", "Resueltas en menos de 48 h"), ("Onboarding", "Productivo en su primera semana")],
    "Te cubre el programador sénior de confianza que tengas formado. Para que pueda hacerlo, cada proyecto tiene su documentación de arranque y despliegue al día.",
    socio=False,
)

MIGUEL = rol_doc(
    "Miguel", "Equipo · Comercial",
    "que entren clientes buenos de forma constante y que cada uno se facture y se cobre bien.",
    [
        ("Comerciales", [
            "Buscar, fichar y formar comerciales a comisión.",
            "Dirigirlos y apartar a quien no trae oportunidades.",
        ]),
        ("Clientes", [
            "Primera llamada con cada cliente, para comprobar que encaja.",
            "Llevar la reunión de alcance con Christian.",
            "Enviar la propuesta y negociar hasta la firma.",
            "Ser el contacto del cliente para todo lo que no es técnico.",
        ]),
        ("Facturas y contratos", [
            "Preparar el contrato de cada cliente y de cada comercial a partir de la plantilla.",
            "Emitir con el sistema la factura a cliente de cada hito: anticipo y entrega.",
            "Recibir las facturas de comisión de los comerciales y comprobarlas con lo cobrado.",
            "Llamar al cliente si una factura pasa de 30 días sin pagar.",
        ]),
    ],
    ["Qué comerciales entran y cuáles salen.", "A qué clientes merece la pena dedicar una reunión de alcance.", "Cómo se negocia cada propuesta, dentro del precio revisado."],
    ["Descuentos fuera de la lista de precios (con Rafa).", "Plazos y alcance (con Christian).", "Comisiones distintas del 30 % (lo deciden los socios)."],
    ["Cartera de oportunidades en la reunión mensual.", "Facturas a clientes emitidas en cada hito.", "Facturas de comerciales comprobadas antes del día 5."],
    [("Comerciales activos", "Al menos 3 trayendo oportunidades cada mes"), ("Propuestas enviadas", "Al menos 2 al mes"), ("Cierre", "Al menos 1 de cada 3 propuestas firmadas"), ("Cobros vencidos", "Ninguno con más de 30 días sin llamada")],
    "Te cubre el comercial con más cartera activa. Para que pueda hacerlo, la cartera, los contactos de cada cliente y el estado de las facturas están en un registro compartido.",
    socio=False,
)

GENERAL_HTML = page("Plan de empresa", "Plan general",
                    "Cómo nos organizamos, cómo se trabaja un proyecto y cómo se reparte el dinero entre Rafa, Paula, Christian y Miguel.",
                    GENERAL)


NEGOCIO = """
<h2>Resumen</h2>
<p>Empresa de desarrollo de software para empresas, construido con Claude Code. Vendemos proyectos a medida y dos productos propios adaptables: un CRM para inmobiliarias y Portal Doc para clínicas. Cada proyecto deja una cuota mensual de mantenimiento, que forma la base de ingresos fijos. Los clientes llegan por comerciales a comisión y por la red de contactos de Paula.</p>
<div class="box"><p><strong>Objetivo del primer año de venta:</strong> 100.000 € facturados y ritmo de 180.000 € al año en el mes 15.</p></div>

<h2>Qué vendemos</h2>
<table>
<tr><th>Línea</th><th>Qué es</th><th>Precio</th></tr>
<tr><td>Desarrollo a medida</td><td>Aplicaciones y automatizaciones para empresas medianas</td><td>5.000 – 15.000 € por proyecto</td></tr>
<tr><td>CRM inmobiliario</td><td>CRM y web de promotora con catálogo de viviendas y formulario de visita, adaptado a cada cliente</td><td>3.000 – 6.000 € de implantación + 150 – 300 € al mes</td></tr>
<tr><td>Portal Doc</td><td>Acompañamiento del paciente durante su tratamiento, para clínicas</td><td>Piloto con una clínica; precio a partir de los resultados del piloto</td></tr>
<tr><td>Mantenimiento</td><td>Servidor, IA y soporte de todo lo entregado</td><td>Cuota mensual por cliente</td></tr>
</table>

<h2>A quién y cómo</h2>
<table>
<tr><th>Cliente</th><th>Cómo llegamos</th><th>Referencia</th></tr>
<tr><td>Empresas medianas de Valencia y alrededores</td><td>Comerciales a comisión y red de Paula</td><td>AQO</td></tr>
<tr><td>Inmobiliarias y promotoras</td><td>Comercial con cartera en el sector</td><td>Ariadna</td></tr>
<tr><td>Clínicas</td><td>Marcel y su red médica</td><td>Clínica piloto</td></tr>
</table>
<p>Los comerciales cobran el 30 % de cada cobro de los clientes que traen. Solo cuestan cuando la empresa cobra.</p>

<h2>Cómo gana dinero la empresa</h2>
<table>
<tr><th>De cada 100 € cobrados</th><th class="num">Importe</th></tr>
<tr><td>Comercial que trajo al cliente</td><td class="num">30 €</td></tr>
<tr><td>Costes directos: programadores externos, servidores, IA y gestoría</td><td class="num">17 €</td></tr>
<tr class="total"><td>Beneficio</td><td class="num">53 €</td></tr>
</table>
<p>Del beneficio sale la retribución del equipo (hasta 1.000 € al mes para cada uno de los cuatro) y el resto va al fondo de la empresa: 50 % para funcionamiento y 50 % para nuevos negocios.</p>
<table>
<tr><th>Facturación anual</th><th class="num">Beneficio</th><th class="num">Retribución (4 × 1.000 €)</th><th class="num">Ahorro al año</th><th class="num">Para invertir</th></tr>
<tr><td>100.000 €</td><td class="num">53.000 €</td><td class="num">48.000 €</td><td class="num">5.000 €</td><td class="num">2.500 €</td></tr>
<tr><td>150.000 €</td><td class="num">79.500 €</td><td class="num">48.000 €</td><td class="num">31.500 €</td><td class="num">15.750 €</td></tr>
<tr><td>180.000 €</td><td class="num">95.400 €</td><td class="num">48.000 €</td><td class="num">47.400 €</td><td class="num">23.700 €</td></tr>
<tr><td>200.000 €</td><td class="num">106.000 €</td><td class="num">48.000 €</td><td class="num">58.000 €</td><td class="num">29.000 €</td></tr>
</table>
<p class="small">Importes antes de impuestos.</p>

<h2>Fases</h2>
<table>
<tr><th>Fase</th><th>Meses</th><th>Meta de cobro</th><th>Qué pasa</th></tr>
<tr><td>0 · Montaje</td><td>1 – 3</td><td>—</td><td>Contratos, sistemas de facturación y pagos, material de venta y primeros comerciales.</td></tr>
<tr><td>1 · Arranque</td><td>4 – 9</td><td>8.300 €/mes · 100.000 €/año</td><td>CRM inmobiliario como primera línea y piloto de Portal Doc. Retribución completa para los cuatro.</td></tr>
<tr><td>2 · Estabilizar</td><td>10 – 15</td><td>15.000 €/mes · 180.000 €/año</td><td>Colchón de tres meses, segundo programador y Portal Doc de pago si el piloto funciona.</td></tr>
<tr><td>3 · Crecer</td><td>16 – 27</td><td>23.000 €/mes · 276.000 €/año</td><td>Nuevos sectores, más comerciales y subida de la retribución.</td></tr>
</table>
<p>El mes 1 es el mes en que decidimos empezar. Se pasa de fase al cumplir la meta, no por fecha.</p>

<h2>Objetivos por hitos</h2>
<table>
<tr><th>Mes</th><th>Facturado acumulado</th><th>Hitos</th></tr>
<tr><td>3</td><td>0 €</td><td>Montaje terminado: contratos, sistemas y 3 comerciales</td></tr>
<tr><td>6</td><td>8.000 – 12.000 €</td><td>Primer cliente de CRM y piloto de Portal Doc en marcha</td></tr>
<tr><td>9</td><td>25.000 – 35.000 €</td><td>3 clientes de CRM y ritmo de 100.000 € al año</td></tr>
<tr><td>12</td><td>50.000 – 65.000 €</td><td>Primera clínica de pago en Portal Doc, o se para</td></tr>
<tr><td>15</td><td>85.000 – 110.000 €</td><td>Ritmo de 180.000 € al año, colchón de tres meses y segundo programador</td></tr>
<tr><td>21</td><td>170.000 – 215.000 €</td><td>10 clientes de CRM y 10.000 € en el fondo de inversión</td></tr>
<tr><td>27</td><td>270.000 – 340.000 €</td><td>Ritmo de 276.000 € al año</td></tr>
</table>
<p>Si en un hito estamos por debajo del mínimo, no se pasa de fase: se revisan comerciales, precios o línea de producto. Si estamos por encima, se adelanta lo siguiente.</p>

<h2>Equipo</h2>
<table>
<tr><th>Persona</th><th>Rol</th></tr>
<tr><td>Rafa · socio</td><td>Estrategia, material de venta, automatización con Claude Code y parte legal</td></tr>
<tr><td>Paula · socia</td><td>Abrir y escalar el negocio, plan financiero, facturas, transferencias y pagos</td></tr>
<tr><td>Christian · equipo</td><td>Desarrollo y entregas, estimaciones y programadores</td></tr>
<tr><td>Miguel · equipo</td><td>Comerciales, clientes, facturas y contratos</td></tr>
</table>

<h2>Riesgos y cómo los gestionamos</h2>
<table>
<tr><th>Riesgo</th><th>Cómo lo gestionamos</th></tr>
<tr><td>Proyectos sin margen</td><td>Ninguna propuesta sale sin visto bueno al margen (mínimo 40 % de beneficio).</td></tr>
<tr><td>Clientes que no pagan</td><td>Anticipo del 50 % al firmar y recordatorios automáticos.</td></tr>
<tr><td>Capacidad técnica limitada</td><td>Proyectos medianos, no muchos pequeños; segundo programador al llegar a 15.000 € al mes.</td></tr>
<tr><td>Competencia en CRM inmobiliario</td><td>Nicho de promotoras pequeñas y adaptación a medida, que los CRM estándar no ofrecen.</td></tr>
<tr><td>Portal Doc no se vende</td><td>Piloto primero; si en el mes 12 no hay clínica de pago, se para.</td></tr>
<tr><td>Alguien del equipo falta</td><td>Cada rol tiene sustituto fijado desde el primer día.</td></tr>
</table>

<h2>Después de la empresa 1</h2>
<p>Cuando la empresa cumpla los hitos del mes 21 y el fondo de inversión llegue a 10.000 €, los socios estudian el siguiente negocio. Se invierte por tramos: una primera parte para validar la idea y el resto solo con clientes reales.</p>
"""

NEGOCIO_HTML = page("Plan de negocio", "Empresa 1",
                    "Qué vendemos, a quién, cuánto tenemos que facturar y cómo vamos a crecer.",
                    NEGOCIO)

DOCS = {
    "00-plan-general": GENERAL_HTML,
    "01-rol-rafa": RAFA,
    "02-rol-paula": PAULA,
    "03-rol-christian": CHRISTIAN,
    "04-rol-miguel": MIGUEL,
    "05-plan-de-negocio": NEGOCIO_HTML,
}

def un_columna(pdf):
    """Marca el PDF para que los visores lo abran página a página, en una sola columna."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject
    w = PdfWriter(clone_from=PdfReader(pdf))
    w._root_object[NameObject("/PageLayout")] = NameObject("/OneColumn")
    with open(pdf, "wb") as f:
        w.write(f)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    HTML.mkdir(exist_ok=True)
    for name, html in DOCS.items():
        src = HTML / f"{name}.html"
        src.write_text(html, encoding="utf-8")
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={OUT / (name + '.pdf')}", src.as_uri()],
                       check=True, capture_output=True)
        un_columna(OUT / (name + ".pdf"))
        print("ok", name)
