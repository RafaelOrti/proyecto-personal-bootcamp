"""Genera los PDF del plan de sociedad (plan general + uno por socio).

Uso: python3 build.py  → deja los PDF en ./pdf/
El contenido está aquí mismo; para cambiar algo, se edita y se vuelve a ejecutar.
"""
import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
OUT = BASE / "pdf"
HTML = BASE / "html"
FECHA = "Octubre de 2026"

CSS = """
@page { size: A4; margin: 22mm 20mm 20mm 20mm;
  @bottom-left { content: "Plan de sociedad · Rafa, Christian y Miguel"; font: 8pt 'Liberation Sans', Arial, sans-serif; color: #7a8699; }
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
.grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin: 8px 0 12px; }
.card { border: 1px solid #d5e2f1; border-radius: 6px; padding: 10px 11px; break-inside: avoid; }
.card .who { font-weight: bold; color: #12355b; font-size: 11pt; }
.card .role { color: #1f5a96; font-size: 9pt; text-transform: uppercase; letter-spacing: .06em; margin-bottom: 5px; }
.card ul { padding-left: 15px; font-size: 9.3pt; }
.steps { counter-reset: s; list-style: none; padding: 0; }
.steps li { counter-increment: s; position: relative; padding: 0 0 7px 34px; break-inside: avoid; }
.steps li::before { content: counter(s); position: absolute; left: 0; top: 0; width: 23px; height: 23px; border-radius: 50%;
  background: #12355b; color: #fff; font-weight: bold; font-size: 9pt; text-align: center; line-height: 23px; }
.who-tag { display: inline-block; font-size: 8pt; font-weight: bold; color: #1f5a96; background: #eaf1f9; border-radius: 3px; padding: 0 5px; margin-left: 4px; }
.small { font-size: 8.8pt; color: #56637a; }
.sign { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; margin-top: 26px; break-inside: avoid; }
.sign div { border-top: 1px solid #1d2733; padding-top: 4px; font-size: 9pt; }
"""


def page(title, kicker, subtitle, body):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body>
<div class="cover"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{subtitle}</p>
<div class="meta">{FECHA} · Documento interno entre socios</div></div>
{body}</body></html>"""


# ---------------------------------------------------------------- bloques comunes

REPARTO = """
<h2>Cómo se reparte el dinero</h2>
<p>Cada mes, con lo <strong>cobrado</strong> (no con lo facturado), se aplica este orden:</p>
<ol class="steps">
<li><strong>Comisión comercial: 30 %</strong> de cada cobro para el comercial que trajo a ese cliente. Se liquida cuando el cliente paga, no antes.</li>
<li><strong>Costes directos</strong>: programadores externos, servidores, IA, herramientas, gestoría y la comisión de gestión de la sociedad que factura.</li>
<li><strong>Reparto a socios</strong>: lo que queda se reparte a partes iguales entre los tres, <strong>hasta 1.000 € al mes por socio</strong> (3.000 € en total).</li>
<li><strong>Fondo de la empresa</strong>: todo lo que supere esos 3.000 € se queda en la empresa para crecer.</li>
<li><strong>Subir el tope</strong>: cuando el fondo lo permita, los tres decidimos juntos subir los 1.000 €. Se revisa cada trimestre.</li>
</ol>
<h3>Dos ejemplos</h3>
<table>
<tr><th></th><th class="num">Mes bueno</th><th class="num">Mes flojo</th></tr>
<tr><td>Cobrado a clientes</td><td class="num">15.000 €</td><td class="num">5.000 €</td></tr>
<tr><td>Comisión comercial (30 %)</td><td class="num">−4.500 €</td><td class="num">−1.500 €</td></tr>
<tr><td>Costes directos</td><td class="num">−2.500 €</td><td class="num">−1.000 €</td></tr>
<tr class="total"><td>Beneficio del mes</td><td class="num">8.000 €</td><td class="num">2.500 €</td></tr>
<tr><td>Reparto a socios</td><td class="num">3 × 1.000 €</td><td class="num">3 × 833 €</td></tr>
<tr class="total"><td>Al fondo de la empresa</td><td class="num">5.000 €</td><td class="num">0 €</td></tr>
</table>
<p class="small">Importes brutos. Cada socio tributa por lo que recibe según su situación personal.</p>
<h3>Para qué sirve el fondo</h3>
<ul>
<li>Primero, un colchón equivalente a tres meses de costes fijos.</li>
<li>Después, contratar programadores, adelantar comisiones a comerciales nuevos y la constitución de la SL propia.</li>
<li>Cualquier gasto del fondo por encima de 1.000 € no previsto se decide entre los tres.</li>
</ul>
"""

CIRCUITO = """
<h2>El circuito de un proyecto</h2>
<ol class="steps">
<li><strong>Captación.</strong> Un comercial detecta un cliente y lo registra a su nombre; ese registro le asegura la comisión. <span class="who-tag">Comercial</span></li>
<li><strong>Primera llamada.</strong> Miguel habla con el cliente y comprueba que encaja: necesidad real, presupuesto y decisor. <span class="who-tag">Miguel</span></li>
<li><strong>Reunión de alcance.</strong> Miguel, Christian y el cliente definen qué se hace, en cuánto tiempo y a qué precio. <span class="who-tag">Miguel + Christian</span></li>
<li><strong>Revisión cruzada.</strong> Antes de enviar nada: Christian firma los plazos y el alcance técnico; Rafa firma el precio, el margen y las condiciones de pago. Sin las dos firmas, no sale. <span class="who-tag">Christian + Rafa</span></li>
<li><strong>Firma y anticipo.</strong> Se envía la propuesta. Al firmar se cobra el 50 % y el otro 50 % a la entrega. En proyectos de más de 10.000 €, 40 % al firmar, 30 % a mitad y 30 % a la entrega. <span class="who-tag">Miguel + Rafa</span></li>
<li><strong>Desarrollo.</strong> Christian construye con su equipo y envía un avance semanal al cliente. <span class="who-tag">Christian</span></li>
<li><strong>Entrega.</strong> El cliente firma la aceptación y empieza el periodo de garantía. <span class="who-tag">Christian</span></li>
<li><strong>Cobro y liquidación.</strong> Rafa factura, comprueba el cobro y liquida la comisión y el reparto del mes. <span class="who-tag">Rafa</span></li>
</ol>
"""

AUSENCIAS = """
<h2>Si alguien no puede estar</h2>
<p>Cualquiera puede pasar por una baja, una enfermedad o un nacimiento. Lo que no puede pasar es que el trabajo se quede sin dueño. Por eso esto queda pactado desde el primer día, igual para los tres:</p>
<table>
<tr><th>Duración de la ausencia</th><th>Qué pasa con el rol</th><th>Qué pasa con el reparto</th></tr>
<tr><td>Hasta 2 meses</td><td>Lo cubre el suplente fijado para ese rol.</td><td>Se cobra completo.</td></tr>
<tr><td>Del 3.º al 6.º mes</td><td>Lo cubre el suplente o una persona contratada con cargo al fondo.</td><td>Se cobra la mitad; la otra mitad va a quien cubre el rol.</td></tr>
<tr><td>Más de 6 meses</td><td>El sustituto asume el rol de forma estable.</td><td>Se aplica el relevo: el sustituto adquiere el porcentaje.</td></tr>
</table>
<table>
<tr><th>Rol</th><th>Sustituto</th></tr>
<tr><td>Estrategia y finanzas (Rafa)</td><td>La persona de confianza que Rafa designe y los otros socios aprueben, con la gestoría en la parte contable.</td></tr>
<tr><td>Tecnología (Christian)</td><td>El programador sénior de confianza que Christian deja formado, con Rafa en las decisiones técnicas.</td></tr>
<tr><td>Comercial (Miguel)</td><td>El comercial con más cartera activa, con Christian en las reuniones de alcance.</td></tr>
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


def card(who, role, items):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="card"><div class="who">{who}</div><div class="role">{role}</div><ul>{lis}</ul></div>'


# ---------------------------------------------------------------- plan general

GENERAL = f"""
<h2>La idea en una página</h2>
<p>Montamos una empresa de desarrollo de software a medida para empresas con tres socios a partes iguales, cada uno dueño de un área. Los clientes llegan por comerciales a comisión; nosotros cerramos, construimos y entregamos.</p>
<div class="grid">
{card("Rafa", "Estrategia y finanzas", ["Hacia dónde va la empresa: sectores, servicios y precios", "Cobros, pagos, comisiones y reparto mensual", "Firma el precio y las condiciones de cada propuesta", "Relación con la gestoría y con la sociedad que factura"])}
{card("Christian", "Tecnología (CTO)", ["Todo el desarrollo y su calidad", "Elige y dirige a los programadores; los anuncios los ponemos entre todos", "Firma plazos y alcance técnico de cada propuesta", "Responde de que cada entrega salga"])}
{card("Miguel", "Comercial", ["Dirige a todos los comerciales", "Primer contacto y relación con los clientes", "Reunión de alcance con Christian y el cliente", "Ficha y forma a comerciales nuevos"])}
</div>
<table>
<tr><th>Socio</th><th class="num">Participación</th></tr>
<tr><td>Rafa</td><td class="num">33,3 %</td></tr>
<tr><td>Christian</td><td class="num">33,3 %</td></tr>
<tr><td>Miguel</td><td class="num">33,3 %</td></tr>
</table>

<h2>Estructura legal</h2>
<h3>Fase 1 · Arranque</h3>
<p>Facturamos a través de una sociedad española ya constituida de Ariadna. Ariadna no es socia del negocio: su sociedad presta el servicio de facturar y cobra por ello una comisión de gestión fija, pactada por escrito. Así arrancamos sin constituir nada y sin que ningún socio asuma riesgo personal.</p>
<p>El contrato con la sociedad de Ariadna recoge:</p>
<ul>
<li>Que los clientes, los contratos y el código son del proyecto de los tres socios, no de la sociedad que factura.</li>
<li>Liquidación mensual, antes del día 10, con extracto de cobros, pagos y saldo.</li>
<li>Que el fondo de la empresa queda registrado como saldo a favor del proyecto y se traspasa íntegro a la SL propia cuando exista.</li>
<li>Salida ordenada con 60 días de preaviso y entrega de toda la documentación.</li>
</ul>
<h3>Fase 2 · SL propia</h3>
<p>Cuando la facturación sea estable (tres meses seguidos por encima de 10.000 € cobrados), constituimos una SL de los tres. La SL protege el patrimonio personal de cada socio: si algo sale mal, cada uno responde solo con lo que ha aportado. El administrador será uno de los socios operativos; Rafa participa como socio, no como administrador.</p>
<h3>Pagos a terceros</h3>
<ul>
<li><strong>Comerciales:</strong> autónomos a comisión, con contrato de mediación sin poder de firma.</li>
<li><strong>Programadores en España:</strong> autónomos con contrato de servicios.</li>
<li><strong>Programadores en otros países:</strong> a través de una plataforma de contratación internacional (tipo Deel o Remote), que se encarga del contrato y del pago en cada país.</li>
</ul>

{CIRCUITO}
{REPARTO}

<h2>Cómo decidimos</h2>
<ul>
<li><strong>Cada uno decide solo en su área</strong>, dentro del presupuesto acordado.</li>
<li><strong>Por mayoría (2 de 3):</strong> lo que afecta a más de un área, como entrar en un sector nuevo o cambiar precios.</li>
<li><strong>Por unanimidad:</strong> entrada de un socio nuevo, cambiar porcentajes, subir el tope de reparto, endeudarse o gastos del fondo por encima de 1.000 € no previstos.</li>
<li><strong>Reunión de socios:</strong> una al mes, online, de una hora. Cada uno trae sus números: Rafa la caja, Christian las entregas y Miguel la cartera de oportunidades.</li>
</ul>

{AUSENCIAS}

<h2>Pacto de socios</h2>
<p>Antes de facturar el primer euro firmamos un pacto entre los tres con estos puntos:</p>
<ul>
<li><strong>Consolidación en 4 años, con mínimo de 1 año.</strong> Cada socio se gana su 33,3 % trabajando: quien se va antes del primer año no se lleva participación; después, se lleva la parte proporcional al tiempo trabajado.</li>
<li><strong>Salida buena y salida mala.</strong> Quien sale de forma ordenada (preaviso de 3 meses y traspaso hecho) cobra lo consolidado a su valor. Quien abandona su rol sin avisar, compite con la empresa o incumple el pacto, lo cede a valor nominal. En los dos casos el porcentaje pasa a su sustituto.</li>
<li><strong>Sustitutos.</strong> Cada socio tiene un sustituto nombrado en el pacto, según la sección de relevo.</li>
<li><strong>Dedicación.</strong> Cada socio cumple las responsabilidades de su documento de rol. Dos meses seguidos sin cumplirlas, sin causa de ausencia pactada, se trata como salida.</li>
<li><strong>No competencia.</strong> Mientras se es socio y 12 meses después, no se ofrecen los mismos servicios a los clientes de la empresa por fuera.</li>
<li><strong>Propiedad.</strong> Todo el código, los diseños, los contratos y la cartera de clientes son de la empresa.</li>
<li><strong>Socios nuevos.</strong> Cualquier entrada diluye a los tres por igual y requiere unanimidad.</li>
</ul>

<h2>Primeros 90 días</h2>
<table>
<tr><th>Cuándo</th><th>Qué</th><th>Quién</th></tr>
<tr><td>Semana 1-2</td><td>Leer los documentos, ajustarlos y firmar el pacto de socios</td><td>Los tres</td></tr>
<tr><td>Semana 2-3</td><td>Contrato con la sociedad de Ariadna y alta de la cuenta de cobros</td><td>Rafa</td></tr>
<tr><td>Semana 2-4</td><td>Contratos de comerciales y material de venta</td><td>Miguel</td></tr>
<tr><td>Semana 2-4</td><td>Repositorios a nombre del proyecto, plantilla de propuesta técnica y bolsa de programadores</td><td>Christian</td></tr>
<tr><td>Mes 2</td><td>Primeras propuestas por el circuito completo, con revisión cruzada</td><td>Los tres</td></tr>
<tr><td>Mes 3</td><td>Primera revisión trimestral: números, tope de reparto y ajustes de roles</td><td>Los tres</td></tr>
</table>
<div class="sign"><div>Rafa</div><div>Christian</div><div>Miguel</div></div>
"""


# ---------------------------------------------------------------- documentos de rol

def rol_doc(nombre, rol, mision, responsabilidades, decide_solo, decide_con, entregables, metricas, suplente, recibe):
    def ul(xs):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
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
<p>{suplente}</p>
<p>Las reglas de ausencia del plan general aplican igual a todos: hasta 2 meses se cobra completo; del 3.º al 6.º, la mitad del reparto va a quien te cubre; a partir del 6.º, tu sustituto ocupa tu rol y adquiere tu porcentaje.</p>
<p>Tu tarea como socio es dejar a tu sustituto preparado: que conozca tu rol, tenga acceso a todo y pueda entrar sin que nada se pare.</p>
<h2>Qué recibes</h2>
{ul(recibe)}
<p class="small">Este documento complementa el plan general. El circuito de proyecto, el reparto y el pacto de socios están allí.</p>
"""
    return page(nombre, f"Rol de socio · {rol}", "Qué te toca, qué decides y cómo sabemos que va bien.", body)


RECIBE = [
    "33,3 % de la empresa, consolidado en 4 años con mínimo de 1 año.",
    "Un tercio del beneficio mensual, hasta 1.000 € al mes mientras no decidamos subir el tope.",
    "Voto en las decisiones por mayoría y por unanimidad del plan general.",
]

RAFA = rol_doc(
    "Rafa", "Estrategia y finanzas",
    "decidir hacia dónde va la empresa y garantizar que cada euro que entra se cobra, se reparte bien y deja margen.",
    [
        ("Estrategia", [
            "Elegir los sectores y servicios en los que nos centramos cada trimestre.",
            "Fijar y mantener la lista de precios y las comisiones.",
            "Abrir y cuidar la red de socios comerciales y canales (gestorías, asociaciones, socios con cartera).",
            "Cuando Christian necesite programadores, publicar los anuncios y hacer el primer filtro de candidatos, junto con Miguel.",
            "Proponer en la revisión trimestral qué se hace más, qué se deja y cuándo se sube el tope de reparto.",
        ]),
        ("Finanzas", [
            "Emitir las facturas y perseguir los cobros pendientes.",
            "Pagar a programadores, proveedores y comerciales en plazo.",
            "Hacer la liquidación mensual: comisiones, costes, reparto a socios y fondo.",
            "Llevar la relación con la gestoría y con la sociedad de Ariadna.",
            "Preparar la constitución de la SL propia cuando se cumpla el umbral de la fase 2.",
        ]),
        ("Revisión de propuestas", [
            "Firmar el precio, el margen y las condiciones de pago de cada propuesta antes de que salga.",
            "Comprobar que el anticipo está cobrado antes de que empiece el desarrollo.",
        ]),
    ],
    ["Calendario de cobros y pagos.", "Reclamar a un cliente que no paga.", "Rechazar una propuesta que no deja margen o no lleva anticipo.", "Elegir y cambiar de gestoría."],
    ["Cambios de precios o comisiones (mayoría).", "Gastos del fondo por encima de 1.000 € no previstos (unanimidad).", "Subir el tope de reparto (unanimidad)."],
    ["Liquidación mensual a los socios, antes del día 10.", "Estado de caja y del fondo en la reunión mensual.", "Propuesta estratégica en cada revisión trimestral."],
    [("Liquidación mensual", "Enviada antes del día 10"), ("Cobros vencidos", "Ninguno con más de 30 días sin reclamar"), ("Margen por proyecto", "Beneficio de al menos el 40 % del precio, después de comisión y costes"), ("Propuestas revisadas", "Respuesta en menos de 48 horas")],
    "Te cubre la persona de confianza que designes y aprueben los demás socios, con la gestoría llevando la contabilidad. Para que pueda hacerlo, las cuentas, contraseñas compartidas y el calendario de pagos están documentados y accesibles para los tres.",
    RECIBE,
)

CHRISTIAN = rol_doc(
    "Christian", "Tecnología (CTO)",
    "que todo lo que vendemos se construya bien, en plazo, y que nunca nos falten manos para hacerlo.",
    [
        ("Desarrollo", [
            "Diseñar la arquitectura de cada proyecto y desarrollarlo con Claude Code o dirigir a quien lo desarrolle.",
            "Mantener la calidad: revisión de código, pruebas y despliegues ordenados.",
            "Enviar al cliente un avance semanal mientras dura el proyecto.",
            "Atender la garantía y el soporte después de la entrega.",
        ]),
        ("Equipo técnico", [
            "Detectar cuándo faltan programadores y avisar antes de que sea un problema.",
            "Hacer la prueba técnica a los candidatos y decidir a quién se contrata; Rafa y Miguel publican los anuncios y hacen el primer filtro.",
            "Dirigir a los programadores externos.",
            "Mantener una bolsa de programadores de confianza preparados para entrar.",
            "Formar a un programador sénior que pueda sustituirte si no estás.",
        ]),
        ("Propuestas", [
            "Participar con Miguel y el cliente en la reunión de alcance.",
            "Preparar con Claude Code la estimación de horas, plazos y precio a partir del alcance, y firmarla antes de que la propuesta salga.",
        ]),
        ("Activos técnicos", [
            "Todo el código en repositorios a nombre del proyecto, nunca en cuentas personales.",
            "Credenciales, servidores y dominios documentados y accesibles para los tres socios.",
        ]),
    ],
    ["Tecnologías, arquitectura y forma de trabajar.", "A qué programador se contrata, dentro del presupuesto del proyecto.", "Rechazar un plazo que no es realista.", "Cuándo un entregable está listo para el cliente."],
    ["Contratar a alguien de forma fija o con coste mensual sin proyecto detrás (unanimidad).", "Herramientas o servicios con coste por encima de 1.000 € no previstos (unanimidad)."],
    ["Avance semanal a cada cliente activo.", "Estado de entregas, carga del equipo y necesidades de contratación en la reunión mensual.", "Acta de aceptación firmada al cerrar cada proyecto."],
    [("Entregas en plazo", "Al menos 9 de cada 10 hitos en la fecha pactada"), ("Desvío de horas", "Menos del 20 % sobre lo estimado"), ("Incidencias graves tras la entrega", "Resueltas en menos de 48 horas"), ("Capacidad", "Siempre al menos un programador más listo para entrar")],
    "Te cubre el programador sénior de confianza que tengas formado, con Rafa en las decisiones técnicas. Para que pueda hacerlo, cada proyecto tiene su documentación de arranque y despliegue al día.",
    RECIBE,
)

MIGUEL = rol_doc(
    "Miguel", "Comercial",
    "que entren clientes buenos de forma constante, a través de un equipo de comerciales que funciona sin depender de que estés encima.",
    [
        ("Equipo comercial", [
            "Buscar, seleccionar y fichar comerciales a comisión.",
            "Formarlos en lo que vendemos, a quién y a qué precio.",
            "Hacerles seguimiento y apartar a quien no trae oportunidades.",
            "Mantener al día el material de venta: presentaciones, casos y argumentario.",
            "Cuando Christian necesite programadores, publicar los anuncios y hacer el primer filtro de candidatos, junto con Rafa.",
        ]),
        ("Clientes", [
            "Primera llamada con cada cliente que trae un comercial, para comprobar que encaja.",
            "Preparar y llevar la reunión de alcance con Christian y el cliente.",
            "Enviar la propuesta una vez revisada por Christian y Rafa, y negociar hasta la firma.",
            "Ser el contacto del cliente para todo lo que no es técnico, también después de la entrega.",
        ]),
        ("Cartera", [
            "Registrar cada oportunidad con el comercial que la trajo, para que su comisión quede asegurada.",
            "Detectar nuevos proyectos en los clientes que ya tenemos.",
        ]),
    ],
    ["Qué comerciales entran y cuáles salen.", "A qué clientes merece la pena dedicar una reunión de alcance.", "Cómo se presenta y negocia cada propuesta, dentro del precio revisado."],
    ["Descuentos o condiciones fuera de la lista de precios (con Rafa).", "Plazos y alcance (con Christian).", "Comisiones distintas del 30 % (mayoría)."],
    ["Cartera de oportunidades actualizada en la reunión mensual.", "Registro de cada cliente con su comercial desde el primer contacto.", "Propuesta enviada en menos de una semana desde la reunión de alcance."],
    [("Comerciales activos", "Al menos 3 trayendo oportunidades cada mes"), ("Oportunidades nuevas", "Al menos 6 al mes"), ("Propuestas enviadas", "Al menos 2 al mes"), ("Cierre", "Al menos 1 de cada 3 propuestas firmadas")],
    "Te cubre el comercial con más cartera activa, con Christian en las reuniones de alcance. Para que pueda hacerlo, la cartera de oportunidades y los contactos de cada cliente están en un registro compartido.",
    RECIBE,
)

GENERAL_HTML = page("Plan de sociedad", "Plan general", "Cómo nos organizamos, cómo se trabaja un proyecto y cómo se reparte el dinero entre Rafa, Christian y Miguel.", GENERAL)

DOCS = {
    "00-plan-general": GENERAL_HTML,
    "01-rol-rafa": RAFA,
    "02-rol-christian": CHRISTIAN,
    "03-rol-miguel": MIGUEL,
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
