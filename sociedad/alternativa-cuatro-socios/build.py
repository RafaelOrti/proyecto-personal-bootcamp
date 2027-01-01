"""Genera los PDF del plan de sociedad de cuatro socios (plan general + uno por socio).

Uso: python3 build.py  → deja los PDF en ./pdf/
El contenido está aquí mismo; para cambiar algo, se edita y se vuelve a ejecutar.
La versión alternativa de tres socios está en ./alternativa-tres/.
"""
import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
OUT = BASE / "pdf"
HTML = BASE / "html"
FECHA = "Octubre de 2026"
PIE = "Plan de sociedad · Rafa, Paula, Christian y Miguel"

CSS = """
@page { size: A4; margin: 22mm 20mm 20mm 20mm;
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
table { width: 100%; border-collapse: collapse; margin: 6px 0 12px; font-size: 9.6pt; break-inside: avoid; }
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
""".replace("%PIE%", PIE)


def page(title, kicker, subtitle, body):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body>
<div class="cover"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{subtitle}</p>
<div class="meta">{FECHA} · Documento interno entre socios</div></div>
{body}</body></html>"""


def ul(xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


def card(who, role, items):
    return f'<div class="card"><div class="who">{who}</div><div class="role">{role}</div>{ul(items)}</div>'


# ---------------------------------------------------------------- bloques del plan general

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
<li><strong>Facturas y pagos.</strong> Miguel factura al cliente en cada hito y recibe las facturas de los comerciales. Paula emite las de la LLC. El sistema calcula la liquidación y Paula hace las transferencias de la SL y la LLC. <span class="who-tag">Miguel + Paula</span></li>
</ol>
"""

REPARTO = """
<h2>Cómo se reparte el dinero</h2>
<p>Cada mes, con lo <strong>cobrado</strong> (no con lo facturado), se aplica este orden:</p>
<ol class="steps">
<li><strong>Comisión comercial: 30 %</strong> de cada cobro para el comercial que trajo a ese cliente. Se liquida cuando el cliente paga, no antes.</li>
<li><strong>Costes directos</strong>: programadores externos, servidores, IA, herramientas y gestoría.</li>
<li><strong>Reparto a socios</strong>: lo que queda se reparte a partes iguales entre los cuatro, <strong>hasta 1.000 € al mes por socio</strong> (4.000 € en total).</li>
<li><strong>Fondo de la empresa</strong>: todo lo que supere esos 4.000 € se queda en la empresa para crecer.</li>
<li><strong>Subir el tope</strong>: cuando el fondo lo permita, los cuatro decidimos juntos subir los 1.000 €. Se revisa cada trimestre.</li>
</ol>
<h3>Dos ejemplos</h3>
<table>
<tr><th></th><th class="num">Mes bueno</th><th class="num">Mes flojo</th></tr>
<tr><td>Cobrado a clientes</td><td class="num">15.000 €</td><td class="num">5.000 €</td></tr>
<tr><td>Comisión comercial (30 %)</td><td class="num">−4.500 €</td><td class="num">−1.500 €</td></tr>
<tr><td>Costes directos</td><td class="num">−2.500 €</td><td class="num">−1.000 €</td></tr>
<tr class="total"><td>Beneficio del mes</td><td class="num">8.000 €</td><td class="num">2.500 €</td></tr>
<tr><td>Reparto a socios</td><td class="num">4 × 1.000 €</td><td class="num">4 × 625 €</td></tr>
<tr class="total"><td>Al fondo de la empresa</td><td class="num">4.000 €</td><td class="num">0 €</td></tr>
</table>
<p class="small">Importes brutos. Cada socio tributa por lo que recibe según su situación personal.</p>
<h3>Cobros y pagos automáticos</h3>
<ul>
<li><strong>Cobros:</strong> Miguel emite la factura de cada hito (anticipo y entrega) desde nuestro propio sistema de facturación, adaptado a Veri*factu, con enlace de pago o domiciliación. El sistema cruza cada ingreso con su factura y recuerda al cliente los pagos pendientes.</li>
<li><strong>Comerciales y LLC:</strong> los comerciales envían su factura de comisión a Miguel, que la comprueba con lo cobrado. Paula emite las facturas de la LLC a la SL.</li>
<li><strong>Pagos:</strong> el día 5 el sistema calcula la liquidación; Paula la revisa y hace las transferencias, que salen solo a destinatarios de una lista cerrada. Todo queda registrado y los cuatro reciben el extracto.</li>
</ul>
<h3>Para qué sirve el fondo</h3>
<ul>
<li>Primero, un colchón equivalente a tres meses de costes fijos.</li>
<li>Después, contratar programadores, y adelantar comisiones a comerciales nuevos.</li>
<li>Cualquier gasto del fondo por encima de 1.000 € no previsto se decide entre los cuatro.</li>
</ul>
"""

AUSENCIAS = """
<h2>Si alguien no puede estar</h2>
<p>Cualquiera puede pasar por una baja, una enfermedad o un nacimiento. Lo que no puede pasar es que el trabajo se quede sin dueño. Por eso esto queda pactado desde el primer día, igual para los cuatro:</p>
<table>
<tr><th>Duración de la ausencia</th><th>Qué pasa con el rol</th><th>Qué pasa con el reparto</th></tr>
<tr><td>Hasta 2 meses</td><td>Lo cubre el sustituto fijado para ese rol.</td><td>Se cobra completo.</td></tr>
<tr><td>Del 3.º al 6.º mes</td><td>Lo cubre el sustituto o una persona contratada con cargo al fondo.</td><td>Se cobra la mitad; la otra mitad va a quien cubre el rol.</td></tr>
<tr><td>Más de 6 meses</td><td>El sustituto asume el rol de forma estable.</td><td>Se aplica el relevo: el sustituto adquiere el porcentaje.</td></tr>
</table>
<table>
<tr><th>Rol</th><th>Sustituto</th></tr>
<tr><td>Estrategia y legal (Rafa)</td><td>La persona de confianza que Rafa designe y los otros socios aprueben.</td></tr>
<tr><td>Negocio y finanzas (Paula)</td><td>Antonio, según compromiso firmado en el pacto; los pagos los hace la administración de su SL.</td></tr>
<tr><td>Tecnología (Christian)</td><td>El programador sénior de confianza que Christian deja formado.</td></tr>
<tr><td>Comercial (Miguel)</td><td>El comercial con más cartera activa.</td></tr>
</table>
<p>Avisar con tiempo es parte del compromiso: quien sepa que va a ausentarse lo comunica en cuanto lo sabe y deja su traspaso escrito.</p>

<h2>Relevo: cada socio tiene sustituto</h2>
<p>Ningún socio es imprescindible. Cada uno tiene un sustituto preparado y, si sale, ese sustituto ocupa su lugar y se queda con su porcentaje.</p>
<ol class="steps">
<li><strong>Designación.</strong> En los primeros 90 días cada socio propone a su sustituto y los demás lo aprueban. Su nombre queda escrito en el pacto de socios.</li>
<li><strong>Preparación.</strong> El sustituto tiene acceso a la documentación del rol, conoce los proyectos en marcha y asiste a la revisión trimestral.</li>
<li><strong>Cuándo entra.</strong> Cuando el socio sale de la empresa o lleva más de 6 meses fuera de su rol.</li>
<li><strong>Qué adquiere.</strong> El porcentaje completo del socio que sale. Lo que el socio que sale aún no había consolidado pasa directamente al sustituto.</li>
<li><strong>Cómo se paga lo consolidado.</strong> En una salida buena, al valor que fije la gestoría con el último cierre, pagado por el sustituto con hasta el 50 % de su reparto mensual, en un máximo de 24 meses. En una salida mala, a valor nominal.</li>
<li><strong>Cómo se lo gana.</strong> El sustituto consolida su porcentaje en 4 años con mínimo de 1 año, igual que los socios fundadores.</li>
<li><strong>Si el sustituto no puede.</strong> Los socios que quedan compran ese porcentaje y eligen a otro sustituto por unanimidad.</li>
</ol>
"""

GENERAL = f"""
<h2>La idea en una página</h2>
<p>Montamos una empresa de desarrollo de software a medida para empresas, con cuatro socios a partes iguales y cada uno dueño de un área. Los clientes llegan por comerciales a comisión; nosotros cerramos, construimos con Claude Code y entregamos. Antonio González-Barros, presidente de Grupo Intercom, nos respalda: el negocio opera a través de su SL y nosotros participamos por contrato.</p>
<div class="grid">
{card("Rafa", "Estrategia y legal", ["Estrategia: sectores, precios, material de venta y automatización con Claude Code", "Definir la parte legal, con Paula", "Apoyo: visto bueno al margen de cada propuesta"])}
{card("Paula", "Negocio y finanzas", ["Abrir y escalar el negocio", "Plan financiero, facturas, transferencias y pagos de la SL y la LLC", "Definir la parte legal, con Rafa"])}
{card("Christian", "Tecnología (CTO)", ["Desarrollo y entregas con Claude Code", "Estimar plazos y precio de cada propuesta", "Fichar y dirigir a los programadores"])}
{card("Miguel", "Comercial", ["Fichar y dirigir a los comerciales", "Llevar a los clientes hasta el cierre", "Facturas y contratos: de clientes y de comerciales"])}
</div>
<table>
<tr><th>Socio</th><th class="num">Participación</th></tr>
<tr><td>Rafa</td><td class="num">25 %</td></tr>
<tr><td>Paula</td><td class="num">25 %</td></tr>
<tr><td>Christian</td><td class="num">25 %</td></tr>
<tr><td>Miguel</td><td class="num">25 %</td></tr>
</table>

<h2>Estructura legal</h2>
<p>Ningún socio constituye ni figura en ninguna sociedad. El negocio funciona hacia fuera a través de la SL de Antonio, y nuestra relación con ella y entre nosotros va por contratos privados.</p>
<h3>La SL de Antonio</h3>
<p>Factura a los clientes, firma los contratos y paga a los comerciales, que cobran a porcentaje. Si algún día hay que pagar sueldos, salen de esa SL.</p>
<h3>Contrato de cuentas en participación</h3>
<p>Los cuatro socios firmamos con la SL de Antonio un contrato de cuentas en participación (artículos 239 a 243 del Código de Comercio): participamos en el resultado del negocio sin figurar frente a clientes, proveedores ni terceros. Cada socio responde solo de lo que aporta. El contrato recoge:</p>
<ul>
<li>El reparto del resultado del proyecto: 25 % para cada socio, según las reglas de este plan.</li>
<li>Que cada socio responde solo de lo que aporta y que la SL lo mantiene indemne ante cualquier reclamación de terceros.</li>
<li>Que la SL aplica en cada pago a los socios la retención que corresponda y la ingresa a Hacienda, de modo que cada socio solo tiene que confirmarlo en su declaración de la renta.</li>
<li>Que los clientes, los contratos y el código del proyecto se gestionan para los cuatro socios y, si salimos de la SL, se nos traspasan.</li>
<li>Liquidación mensual, antes del día 10, con extracto de cobros, pagos y saldo.</li>
<li>Que el fondo de la empresa queda registrado como saldo a favor del proyecto.</li>
<li>Salida ordenada con 60 días de preaviso, entrega de toda la documentación y traspaso del fondo.</li>
</ul>
<h3>Pacto privado entre socios</h3>
<p>Entre los cuatro firmamos además un pacto privado con los roles, la toma de decisiones, las ausencias, el relevo y la salida. Si en el futuro conviene tener una sociedad propia, se decide por unanimidad.</p>
<h3>Quién firma qué</h3>
<table>
<tr><th>Documento</th><th>Firma por la empresa</th><th>Firma la otra parte</th></tr>
<tr><td>Facturas</td><td colspan="2">No llevan firma: salen del sistema a nombre de la SL con los datos obligatorios y el código de Veri*factu.</td></tr>
<tr><td>Contratos con clientes (los prepara Miguel)</td><td>El representante de la SL</td><td>El cliente</td></tr>
<tr><td>Contratos de comerciales (los prepara Miguel)</td><td>El representante de la SL</td><td>El comercial</td></tr>
<tr><td>Contrato entre la SL y la LLC</td><td>El administrador de la SL y el Manager de la LLC</td><td>—</td></tr>
<tr><td>Contratos de programadores (los prepara Christian)</td><td>El Manager de la LLC</td><td>El programador</td></tr>
<tr><td>Cuentas en participación</td><td>El administrador de la SL</td><td>Cada socio</td></tr>
<tr><td>Pacto entre socios</td><td colspan="2">Los cuatro socios, y Antonio por su compromiso como sustituto</td></tr>
</table>
<p>Todo se firma con firma electrónica. Ningún socio firma en nombre de la SL ni de la LLC: firman sus representantes.</p>

<h3>Protección de los socios</h3>
<p>El objetivo es que ningún socio responda personalmente de nada del negocio. Para eso:</p>
<ul>
<li><strong>Sin cargos.</strong> Ningún socio es administrador de la SL ni Manager de la LLC.</li>
<li><strong>Sin acceso al dinero salvo el de Paula.</strong> Solo Paula opera las cuentas de la SL y la LLC, con su propio acceso de usuaria autorizada. Los demás socios no tienen firma ni acceso.</li>
<li><strong>Sin avales.</strong> Ningún socio avala préstamos, alquileres ni compromisos de la empresa con su patrimonio.</li>
<li><strong>Responsabilidad limitada a lo aportado.</strong> Los socios aportan trabajo, no capital. Frente a clientes y proveedores solo responde la SL, que es quien contrata (artículo 242 del Código de Comercio).</li>
<li><strong>Cláusula de indemnidad.</strong> El contrato de cuentas en participación recoge que la SL mantiene indemne a cada socio ante cualquier reclamación de terceros derivada del negocio.</li>
<li><strong>Seguro de responsabilidad civil profesional</strong> a cargo de la SL, que cubre errores en los proyectos entregados.</li>
<li><strong>Límite de responsabilidad en cada contrato con cliente</strong>: como máximo, el importe cobrado por ese proyecto.</li>
<li><strong>Protección de datos.</strong> La SL es la responsable de los datos de los clientes; los socios y programadores firman su compromiso de confidencialidad.</li>
<li><strong>Impuestos en orden.</strong> La SL aplica la retención en cada pago a los socios, y cada socio lo confirma en su renta.</li>
<li><strong>Revisión por abogado.</strong> El contrato de cuentas en participación, el pacto y el contrato tipo con clientes los revisa un abogado antes de firmarlos.</li>
</ul>
<h3>Pagos a terceros</h3>
<ul>
<li><strong>Comerciales:</strong> autónomos a comisión, con contrato de mediación sin poder de firma.</li>
<li><strong>Programadores en España:</strong> autónomos con contrato de servicios.</li>
<li><strong>Programadores en otros países:</strong> a través de una LLC que no pertenece a ningún socio y actúa como proveedora de la SL, o de una plataforma de contratación internacional (tipo Deel o Remote).</li>
</ul>

{CIRCUITO}
{REPARTO}

<h2>Cómo decidimos</h2>
<ul>
<li><strong>Cada uno decide solo en su área</strong>, dentro del presupuesto acordado.</li>
<li><strong>Por mayoría (3 de 4):</strong> lo que afecta a más de un área, como entrar en un sector nuevo o cambiar precios.</li>
<li><strong>En empate (2 a 2):</strong> decide el socio responsable del área más afectada. Si no hay un área clara, Antonio hace de árbitro.</li>
<li><strong>Por unanimidad:</strong> entrada de un socio nuevo, cambiar porcentajes, subir el tope de reparto, endeudarse o gastos del fondo por encima de 1.000 € no previstos.</li>
<li><strong>Reunión de socios:</strong> una al mes, online, de una hora. Cada uno trae sus números: Paula la caja y el plan financiero, Rafa la estrategia y los sistemas, Christian las entregas y el equipo, y Miguel la cartera y las facturas.</li>
</ul>

{AUSENCIAS}

<h2>Pacto de socios</h2>
<p>Antes de facturar el primer euro firmamos el pacto privado entre los cuatro con estos puntos:</p>
<ul>
<li><strong>Consolidación en 4 años, con mínimo de 1 año.</strong> Cada socio se gana su 25 % trabajando: quien se va antes del primer año no se lleva participación; después, la parte proporcional al tiempo trabajado.</li>
<li><strong>Salida buena y salida mala.</strong> Quien sale de forma ordenada (preaviso de 3 meses y traspaso hecho) cobra lo consolidado a su valor. Quien abandona su rol sin avisar, compite con la empresa o incumple el pacto, lo cede a valor nominal. En los dos casos el porcentaje pasa a su sustituto.</li>
<li><strong>Sustitutos.</strong> Cada socio tiene un sustituto nombrado en el pacto, según la sección de relevo. El compromiso de Antonio como sustituto de Paula se firma en el propio pacto.</li>
<li><strong>Dedicación.</strong> Cada socio cumple las responsabilidades de su documento de rol. Dos meses seguidos sin cumplirlas, sin causa de ausencia pactada, se trata como salida.</li>
<li><strong>No competencia.</strong> Mientras se es socio y 12 meses después, no se ofrecen los mismos servicios a los clientes de la empresa por fuera.</li>
<li><strong>Propiedad.</strong> Todo el código, los diseños, los contratos y la cartera de clientes son de la empresa.</li>
<li><strong>Socios nuevos.</strong> Cualquier entrada diluye a los cuatro por igual y requiere unanimidad.</li>
</ul>

<h2>Primeros 90 días</h2>
<table>
<tr><th>Cuándo</th><th>Qué</th><th>Quién</th></tr>
<tr><td>Semana 1-2</td><td>Leer los documentos y ajustarlos</td><td>Los cuatro</td></tr>
<tr><td>Semana 2-3</td><td>Definir la parte legal: plantillas de contrato de cliente, comercial y programador, pacto y cuentas en participación, revisados por abogado; firma de todo</td><td>Rafa y Paula</td></tr>
<tr><td>Semana 2-3</td><td>Plan financiero, gestoría y acceso de Paula a las cuentas de la SL y la LLC</td><td>Paula</td></tr>
<tr><td>Semana 2-4</td><td>Primeros comerciales fichados y circuito de facturas</td><td>Miguel</td></tr>
<tr><td>Semana 2-4</td><td>Repositorios a nombre del proyecto, bolsa de programadores y onboarding</td><td>Christian</td></tr>
<tr><td>Semana 2-4</td><td>Lista de precios, sectores del primer trimestre, material de venta y sistemas de facturación, cobros y pagos</td><td>Rafa</td></tr>
<tr><td>Mes 2</td><td>Primeras propuestas por el circuito completo, con revisión cruzada</td><td>Los cuatro</td></tr>
<tr><td>Mes 3</td><td>Primera revisión trimestral: números, tope de reparto, sustitutos nombrados y ajustes de roles</td><td>Los cuatro</td></tr>
</table>
<div class="sign"><div>Rafa</div><div>Paula</div><div>Christian</div><div>Miguel</div></div>
"""


# ---------------------------------------------------------------- documentos de rol

RECIBE = [
    "25 % de la empresa, consolidado en 4 años con mínimo de 1 año.",
    "Protección legal: sin cargos, sin avales y sin responder ante terceros; la SL te mantiene indemne por contrato.",
    "Una cuarta parte del beneficio mensual, hasta 1.000 € al mes mientras no decidamos subir el tope.",
    "Voto en las decisiones por mayoría y por unanimidad del plan general.",
]


def rol_doc(nombre, rol, mision, responsabilidades, decide_solo, decide_con, entregables, metricas, sustituto, recibe=None):
    resp = "".join(f"<h3>{t}</h3>{ul(xs)}" for t, xs in responsabilidades)
    met = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in metricas)
    body = f"""
<div class="box"><p><strong>Tu misión:</strong> {mision}</p></div>
<h2>Tus responsabilidades</h2>
{resp}
<h2>Qué decides tú</h2>
<h3>Solo, sin consultar</h3>{ul(decide_solo)}
<h3>Con los demás socios</h3>{ul(decide_con)}
<h2>Qué entregas y cada cuánto</h2>{ul(entregables)}
<h2>Cómo se mide que tu área va bien</h2>
<table><tr><th>Indicador</th><th>Objetivo</th></tr>{met}</table>
<h2>Si no puedes estar</h2>
<p>{sustituto}</p>
<p>Las reglas de ausencia del plan general aplican igual a todos: hasta 2 meses se cobra completo; del 3.º al 6.º, la mitad del reparto va a quien te cubre; a partir del 6.º, tu sustituto ocupa tu rol y adquiere tu porcentaje.</p>
<p>Tu tarea como socio es dejar a tu sustituto preparado: que conozca tu rol, tenga acceso a todo y pueda entrar sin que nada se pare.</p>
<h2>Qué recibes</h2>
{ul(recibe or RECIBE)}
<p class="small">Este documento complementa el plan general. El circuito de proyecto, el reparto y el pacto de socios están allí.</p>
"""
    return page(nombre, f"Rol de socio · {rol}", "Qué te toca, qué decides y cómo sabemos que va bien.", body)


RAFA = rol_doc(
    "Rafa", "Estrategia y legal",
    "decidir qué vendemos y cómo, dejar bien definida la parte legal y automatizar la empresa para que funcione sola.",
    [
        ("Estrategia", [
            "Elegir los sectores y servicios en los que nos centramos cada trimestre.",
            "Mantener el catálogo de soluciones y la lista de precios y comisiones.",
            "Preparar el material de venta de los comerciales: dossiers, vídeos de demostración y argumentarios.",
            "Llevar la revisión trimestral: qué se hace más, qué se deja y cuándo se sube el tope de reparto.",
            "Automatizar la empresa con Claude Code: facturación, cobros, liquidación, pagos, estimaciones y propuestas, y mantenerlo funcionando y documentado.",
        ]),
        ("Legal", [
            "Definir con Paula la parte legal de la empresa: plantillas de contrato, cuentas en participación y pacto entre socios, revisados por abogado.",
        ]),
        ("Apoyo", [
            "Dar el visto bueno al precio, el margen y las condiciones de pago de cada propuesta antes de que salga.",
        ]),
    ],
    ["Sectores prioritarios dentro del plan trimestral.", "Contenido del material de venta.", "Cómo se construyen y cambian los sistemas.", "Parar una propuesta que no deja margen o no lleva anticipo."],
    ["Cambios de precios o comisiones (mayoría).", "Entrar en un sector nuevo fuera del plan (mayoría).", "Cambios en la parte legal (con Paula y unanimidad).", "Subir el tope de reparto (unanimidad)."],
    ["Plan trimestral de sectores, precios y canales.", "Material de venta al día para cada servicio.", "Sistemas de facturación, cobros y pagos funcionando.", "Visto bueno de cada propuesta en menos de 48 horas."],
    [("Plan trimestral", "Presentado en la primera semana del trimestre"), ("Margen por proyecto", "Beneficio de al menos el 40 % del precio, después de comisión y costes"), ("Material de venta", "Cada servicio con su dossier y su demostración"), ("Sistemas", "Facturas, liquidación y pagos sin trabajo manual")],
    "Te cubre la persona de confianza que designes y aprueben los demás socios. Para que pueda hacerlo, el plan trimestral, el catálogo, el material y los sistemas están documentados y accesibles para todos.",
    recibe=[x for x in RECIBE if not x.startswith("Protección legal")],
)

PAULA = rol_doc(
    "Paula", "Negocio y finanzas",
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
            "Hacer todas las transferencias y pagos de la SL: socios, comerciales, LLC y proveedores.",
            "Hacer todas las transferencias y pagos de la LLC: programadores y proveedores.",
            "Emitir las facturas de la LLC a la SL y recibir las de los programadores.",
            "Llevar la relación con la gestoría.",
        ]),
        ("Legal", [
            "Definir con Rafa la parte legal de la empresa: plantillas de contrato, cuentas en participación y pacto entre socios, revisados por abogado.",
        ]),
    ],
    ["A quién de tu red presentas la empresa y cuándo.", "Calendario de pagos.", "Elegir y cambiar de gestoría."],
    ["Pagos fuera de la liquidación por encima de 1.000 € (con Rafa).", "Cambios en la parte legal (con Rafa y unanimidad).", "Endeudarse o firmar compromisos de pago a largo plazo (unanimidad)."],
    ["Pagos de la SL y la LLC hechos antes del día 10.", "Facturas de la LLC emitidas cada mes.", "Plan financiero actualizado cada trimestre.", "Oportunidades y alianzas abiertas en la reunión mensual."],
    [("Pagos del mes", "Hechos antes del día 10"), ("Plan financiero", "Actualizado en la primera semana del trimestre"), ("Oportunidades abiertas", "Al menos 2 al mes pasadas a Miguel"), ("Alianzas", "Al menos una nueva cada trimestre")],
    "Te cubre Antonio, según el compromiso firmado en el pacto de socios; los pagos los hace la administración de su SL. Para que pueda hacerlo, el plan financiero, el calendario de pagos y tus contactos abiertos están documentados y accesibles para los socios.",
)

CHRISTIAN = rol_doc(
    "Christian", "Tecnología (CTO)",
    "que todo lo que vendemos se construya bien y en plazo, con Claude Code y con el equipo que haga falta.",
    [
        ("Desarrollo", [
            "Desarrollar cada proyecto con Claude Code o dirigir a quien lo desarrolle.",
            "Revisar todo lo que genera la IA antes de entregarlo.",
            "Enviar al cliente un avance semanal, entregar y atender la garantía.",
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
        ("Activos técnicos", [
            "Todo el código en repositorios a nombre del proyecto, con accesos documentados.",
        ]),
    ],
    ["Tecnologías, arquitectura y forma de trabajar.", "A qué programador se contrata, dentro del presupuesto del proyecto.", "Rechazar un plazo que no es realista.", "Cuándo un entregable está listo para el cliente."],
    ["Contratar a alguien con coste mensual sin proyecto detrás (unanimidad).", "Herramientas o servicios con coste por encima de 1.000 € no previstos (unanimidad)."],
    ["Estimación de cada propuesta en menos de 48 horas.", "Avance semanal a cada cliente activo.", "Estado de entregas y del equipo en la reunión mensual."],
    [("Entregas en plazo", "Al menos 9 de cada 10 hitos en la fecha pactada"), ("Desvío de horas", "Menos del 20 % sobre lo estimado"), ("Incidencias graves", "Resueltas en menos de 48 horas"), ("Onboarding", "Programador nuevo productivo en su primera semana")],
    "Te cubre el programador sénior de confianza que tengas formado. Para que pueda hacerlo, cada proyecto tiene su documentación de arranque y despliegue al día.",
)

MIGUEL = rol_doc(
    "Miguel", "Comercial",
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
    ["Descuentos fuera de la lista de precios (con Rafa).", "Plazos y alcance (con Christian).", "Comisiones distintas del 30 % (mayoría)."],
    ["Cartera de oportunidades en la reunión mensual.", "Facturas a clientes emitidas en cada hito.", "Facturas de comerciales comprobadas antes del día 5."],
    [("Comerciales activos", "Al menos 3 trayendo oportunidades cada mes"), ("Propuestas enviadas", "Al menos 2 al mes"), ("Cierre", "Al menos 1 de cada 3 propuestas firmadas"), ("Cobros vencidos", "Ninguno con más de 30 días sin llamada")],
    "Te cubre el comercial con más cartera activa. Para que pueda hacerlo, la cartera, los contactos de cada cliente y el estado de las facturas están en un registro compartido.",
)

GENERAL_HTML = page("Plan de sociedad", "Plan general",
                    "Cómo nos organizamos, cómo se trabaja un proyecto y cómo se reparte el dinero entre Rafa, Paula, Christian y Miguel.",
                    GENERAL)

DOCS = {
    "00-plan-general": GENERAL_HTML,
    "01-rol-rafa": RAFA,
    "02-rol-paula": PAULA,
    "03-rol-christian": CHRISTIAN,
    "04-rol-miguel": MIGUEL,
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    HTML.mkdir(exist_ok=True)
    for name, html in DOCS.items():
        src = HTML / f"{name}.html"
        src.write_text(html, encoding="utf-8")
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={OUT / (name + '.pdf')}", src.as_uri()],
                       check=True, capture_output=True)
        print("ok", name)
