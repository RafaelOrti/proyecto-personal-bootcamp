"""Genera los borradores del 15-nov-2026 (pactos de socios, flujo de comerciales, anuncio,
contrato de mediación y resumen) en ./html y ./pdf.

Uso: python3 build.py
Fuente de todo lo decidido: _dossier-investigacion.md (misma carpeta).
"""
import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
HTML = BASE / "html"
PDF = BASE / "pdf"
LOGOS = BASE.parent / "logos"
FECHA = "16 de noviembre de 2026"

CSS = """
@page { size: A4; margin: 16mm 18mm 16mm 18mm;
  @bottom-left { content: "%PIE%"; font: 8pt 'Liberation Sans', Arial, sans-serif; color: #7a8699; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'Liberation Sans', Arial, sans-serif; color: #7a8699; } }
* { box-sizing: border-box; }
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10.2pt; line-height: 1.5; color: #1d2733; margin: 0; }
.cover { border-top: 5px solid #12355b; border-bottom: 1px solid #c4d0de; padding: 8mm 0 6mm; margin: 0 0 7mm; }
.cover .logos { display: flex; gap: 14mm; align-items: center; margin-bottom: 7mm; }
.cover .logos img { height: 11mm; }
.cover .kicker { text-transform: uppercase; letter-spacing: .14em; font-size: 8.5pt; color: #c2571a; font-weight: bold; }
.cover h1 { font-size: 23pt; line-height: 1.15; margin: 5px 0 7px; color: #12355b; }
.cover p { margin: 0; color: #3d4a5c; font-size: 11pt; max-width: 155mm; }
.cover .meta { margin-top: 10px; font-size: 8.5pt; color: #7a8699; }
h2 { font-size: 13.5pt; color: #12355b; margin: 20px 0 6px; padding-bottom: 4px; border-bottom: 1px solid #c4d0de; break-after: avoid; }
h3 { font-size: 11pt; color: #12355b; margin: 14px 0 4px; break-after: avoid; }
p { margin: 0 0 8px; }
ul, ol { margin: 0 0 8px; padding-left: 18px; }
li { margin-bottom: 3px; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 12px; font-size: 9.5pt; }
tr { break-inside: avoid; }
th { color: #12355b; text-align: left; padding: 6px 8px; border-bottom: 1.5px solid #12355b; font-size: 8.8pt; text-transform: uppercase; letter-spacing: .05em; }
td { padding: 6px 8px; border-bottom: 1px solid #dfe5ec; vertical-align: top; }
td.num, th.num { text-align: right; white-space: nowrap; }
.box { border-left: 3px solid #c2571a; background: #f6f8fa; padding: 9px 12px; margin: 8px 0 12px; break-inside: avoid; }
.box p:last-child, .box ul:last-child { margin-bottom: 0; }
.msg { border: 1px solid #c4d0de; padding: 9px 12px; margin: 6px 0 12px; font-size: 9.8pt; break-inside: avoid; white-space: pre-line; }
.small { font-size: 8.8pt; color: #56637a; }
.sign { display: grid; grid-template-columns: repeat(%NSIGN%, 1fr); gap: 14px; margin-top: 30px; break-inside: avoid; }
.sign div { border-top: 1px solid #1d2733; padding-top: 4px; font-size: 9pt; }
.clause { break-inside: avoid; }
"""

TEC = LOGOS / "tecnicode" / "tecnicode-horizontal.svg"
VEL = LOGOS / "velmek" / "velmek-horizontal.svg"


def page(nombre, pie, kicker, titulo, entrada, cuerpo, logos=(TEC, VEL), nsign=4):
    imgs = "".join(f'<img src="{p.as_uri()}">' for p in logos if p.exists())
    css = CSS.replace("%PIE%", pie).replace("%NSIGN%", str(nsign))
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title>
<style>{css}</style></head><body>
<div class="cover"><div class="logos">{imgs}</div><div class="kicker">{kicker}</div>
<h1>{titulo}</h1><p>{entrada}</p><div class="meta">{FECHA}</div></div>
{cuerpo}</body></html>"""
    HTML.mkdir(exist_ok=True)
    PDF.mkdir(exist_ok=True)
    f = HTML / f"{nombre}.html"
    f.write_text(html, encoding="utf-8")
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF / (nombre + '.pdf')}", f.as_uri()],
                   check=True, capture_output=True)
    print("ok", nombre)


# ───────────────────────────── 01 PACTO TECNICODE ─────────────────────────────
PACTO_TEC = """
<div class="box"><p>Borrador de trabajo para comentarlo entre los cuatro socios y pasarlo después a la asesoría, que le dará la forma legal definitiva. Recoge lo acordado entre el 5 y el 16 de noviembre de 2026.</p></div>

<h2>1. Socios y reparto</h2>
<table><tr><th>Socio</th><th class="num">Participación</th><th>Responsabilidad</th></tr>
<tr><td>Rafa</td><td class="num">51 %</td><td><b>Dirección de negocio</b>: estructura, estrategia, qué proyectos se cogen, precios y márgenes, y el visto bueno final a todo lo comercial</td></tr>
<tr><td>Paula</td><td class="num">19 %</td><td>Administración, finanzas y pagos</td></tr>
<tr><td>Christian</td><td class="num">15 %</td><td><b>Operaciones</b>: hacer y entregar los proyectos; decide lo técnico (tecnología, herramientas y forma de trabajar), los plazos y la capacidad</td></tr>
<tr><td>Miguel</td><td class="num">15 %</td><td><b>Ventas</b>: traer clientes y cuidar la relación con ellos, propuestas, comerciales y facturas; es la cara de Tecnicode ante los clientes</td></tr></table>
<p>Tecnicode es la empresa de servicios de software. Es la base del grupo: desarrolla para sus clientes y también para Velmek y para los demás proyectos, con contrato y precio de mercado en cada caso.</p>

<h2>2. Cómo se decide</h2>
<ul>
<li><b>Día a día.</b> Cada socio decide en su área y lo que afecta a varias áreas se decide entre Rafa, Christian y Miguel. Si no hay acuerdo, decide Rafa como director de negocio.</li>
<li><b>Estrategia.</b> Qué proyectos y clientes se cogen y los precios mínimos: la última palabra es de Rafa.</li>
<li><b>Visto bueno a lo comercial.</b> Propuestas, PDF, presentaciones y web pasan por Rafa antes de salir. Rafa revisa si tienen el nivel para salir, no cómo están hechos. Si no lo tienen, explica qué falta y por qué. Si en 48 horas no ha contestado, se da por aprobado.</li>
<li><b>Junta.</b> Las decisiones ordinarias se toman por mayoría de participaciones.</li>
<li><b>Unanimidad de los cuatro.</b> Vender la empresa o sus activos principales, disolverla, repartir dividendos y cambiar este pacto. Si no votan a favor los cuatro, no se hace.</li>
<li><b>Estatutos.</b> Derecho de adquisición preferente entre socios y lista de materias reservadas a la junta: nombrar o cesar al administrador, entrada de nuevos socios y deuda por encima de 10.000 €.</li>
</ul>

<h2>3. La empresa solo se vende por unanimidad</h2>
<p>Tecnicode no nace para venderse. Solo se vende si los cuatro socios votan a favor. Si falta un voto, no se vende.</p>

<h2>4. Entrada de inversores y límite de dilución</h2>
<p>Si entran inversores, la dilución es proporcional al reparto actual y tiene un suelo: entre los cuatro socios nunca se baja del 20 % de la empresa.</p>
<table><tr><th>Socio</th><th class="num">Hoy</th><th class="num">Mínimo garantizado</th></tr>
<tr><td>Rafa</td><td class="num">51 %</td><td class="num">10,2 %</td></tr>
<tr><td>Paula</td><td class="num">19 %</td><td class="num">3,8 %</td></tr>
<tr><td>Christian</td><td class="num">15 %</td><td class="num">3,0 %</td></tr>
<tr><td>Miguel</td><td class="num">15 %</td><td class="num">3,0 %</td></tr>
<tr><td>Inversores</td><td class="num">0 %</td><td class="num">hasta 80 %</td></tr></table>

<h2>5. Consolidación de las participaciones</h2>
<ul>
<li>Las participaciones de Paula, Christian y Miguel se consolidan en <b>4 años</b>, con un primer año de prueba: quien sale antes del primer año no se lleva participación; después, la parte proporcional al tiempo trabajado.</li>
<li><b>Salida buena</b> (avisa con 3 meses y deja el traspaso hecho): la empresa o los socios le compran lo consolidado al valor que fije la gestoría con el último cierre, pagado en un máximo de 24 meses.</li>
<li><b>Salida mala</b> (abandona su función, compite con la empresa o incumple este pacto): cede sus participaciones por su valor nominal.</li>
<li>Lo no consolidado vuelve a la empresa.</li>
</ul>

<h2>6. Dinero</h2>
<ul>
<li><b>Dividendos.</b> Solo se reparten si los cuatro socios lo votan en la junta. Si no hay votación o falta un voto, no se reparte nada y el beneficio se queda en reservas. Cuando se reparte, va según las participaciones.</li>
<li><b>Sueldos.</b> Christian y Miguel cobran 2.000 € al mes cuando la facturación lo cubra de forma estable. La administración se retribuye con sueldo. Hasta entonces, la retribución es la participación.</li>
<li><b>Solo se reparte lo cobrado.</b> Nada se adelanta contra facturas pendientes.</li>
<li><b>Comerciales.</b> El 30 % reservado en cada proyecto es para los mediadores comerciales, no para los socios.</li>
</ul>

<h2>7. Desarrollo a éxito para proyectos nuevos</h2>
<p>Tecnicode puede desarrollar el proyecto de una empresa nueva sin cobrar por adelantado. Si esa empresa llega a constituirse y a facturar, paga el desarrollo a Tecnicode al precio pactado por escrito antes de empezar. Si no llega a constituirse, no se paga nada. Los gastos directos (servidores y licencias) los cubre desde el primer día quien promueve el proyecto.</p>
<p>Qué proyectos a éxito se hacen lo decide Rafa. Christian marca cuántas horas caben sin quitar tiempo a los proyectos que sí se cobran: si un proyecto a éxito no cabe, no entra.</p>

<h2>8. Dedicación y ausencias</h2>
<ul>
<li>Dos meses seguidos sin cumplir la función, sin ausencia pactada, se tratan como salida.</li>
<li>Ausencia justificada: hasta 2 meses se cobra completo; del tercero al sexto, la retribución pasa a quien cubre la función; a partir del sexto mes, relevo.</li>
</ul>

<h2>9. Propiedad, confidencialidad y no competencia</h2>
<ul>
<li>El código, los diseños, la marca, los contratos y la cartera de clientes son de la empresa.</li>
<li>Lo que se conoce por ser socio es confidencial, también después de salir.</li>
<li>Mientras se es socio y durante 12 meses después, ningún socio ofrece por su cuenta los mismos servicios a clientes de la empresa.</li>
</ul>

<h2>10. La sociedad que factura</h2>
<p>Mientras Tecnicode opere a través de una sociedad a nombre de uno solo de los socios, esa sociedad pertenece a los cuatro en la proporción 51 / 19 / 15 / 15. Quien figura como titular actúa por cuenta de todos, no dispone del dinero fuera de lo acordado y, si sale, traspasa la sociedad a quien designen los demás.</p>

<h2>11. Desacuerdos y revisión</h2>
<p>Un desacuerdo que no se resuelva entre los socios va primero a mediación y solo después a los juzgados. El pacto se revisa una vez al año y se firma antes de facturar el primer euro.</p>

<div class="sign"><div>Rafa</div><div>Paula</div><div>Christian</div><div>Miguel</div></div>
"""

# ───────────────────────────── 02 PACTO VELMEK ─────────────────────────────
PACTO_VEL = """
<div class="box"><p>Borrador de trabajo para comentarlo entre los cinco socios y pasarlo después a la asesoría, que le dará la forma legal definitiva. Recoge lo hablado entre el 4 y el 16 de noviembre de 2026.</p></div>

<h2>1. Socios y reparto</h2>
<table><tr><th>Socio</th><th class="num">Participación</th><th class="num">De 300</th><th>Qué aporta</th></tr>
<tr><td>José María</td><td class="num">23,33 %</td><td class="num">70</td><td>Dirección general (CEO), ingeniería industrial y producto</td></tr>
<tr><td>Arín</td><td class="num">23,33 %</td><td class="num">70</td><td>Dirección técnica (CTO), electrónica y fabricación</td></tr>
<tr><td>Rafa</td><td class="num">23,33 %</td><td class="num">70</td><td>Estructura de la empresa, estrategia de negocio junto con José María, visto bueno final a lo comercial y el equipo de Tecnicode a precio pactado</td></tr>
<tr><td>Christian</td><td class="num">15 %</td><td class="num">45</td><td>Software de los equipos y proyectos</td></tr>
<tr><td>Miguel</td><td class="num">15 %</td><td class="num">45</td><td>Comercial y marketing</td></tr></table>
<p>Velmek diseña y fabrica soluciones de ingeniería industrial: HMI y SCADA, sistemas mecatrónicos, control industrial, equipos a medida e IIoT. El capital se divide en 300 participaciones para que el reparto cuadre exacto.</p>

<h2>2. Cómo se decide</h2>
<ul>
<li><b>Administración.</b> Rafa y José María son administradores mancomunados: las decisiones importantes llevan la firma de los dos.</li>
<li><b>Con firma de los dos.</b> Contratos de más de 10.000 €, deuda, contrataciones, entrada de socios y uso de la marca.</li>
<li><b>Día a día.</b> José María dirige la empresa; Arín decide en lo técnico; Miguel en lo comercial; Christian en el software.</li>
<li><b>Visto bueno a lo comercial.</b> Propuestas, presentaciones y web pasan por Rafa antes de salir, para que todo lo que lleva la marca tenga nivel. Lo técnico no pasa por él. Si en 48 horas no ha contestado, se da por aprobado.</li>
<li><b>Junta.</b> Las decisiones ordinarias, por mayoría de participaciones. Vender la empresa, ampliar capital o cambiar este pacto, por dos tercios.</li>
</ul>

<h2>3. Consolidación de las participaciones</h2>
<ul>
<li>Las participaciones de los cinco se consolidan en <b>4 años</b> mientras se trabaja en la empresa, con un primer año de prueba.</li>
<li>Christian y Miguel pueden salir para centrarse en Tecnicode: conservan lo consolidado hasta ese día.</li>
<li><b>Salida buena</b> (avisa con 3 meses y deja el traspaso hecho): conserva lo consolidado o lo vende a los socios al valor que fije la gestoría con el último cierre, pagado en un máximo de 24 meses.</li>
<li><b>Salida mala</b> (abandona su función, compite con la empresa o incumple este pacto): cede sus participaciones por su valor nominal.</li>
</ul>

<h2>4. Dinero</h2>
<ul>
<li><b>Primero se recuperan los costes.</b> Los materiales y equipos que un socio adelante para prototipos y primeros pedidos se le devuelven de los primeros cobros, con factura o tique.</li>
<li><b>Después se reparte.</b> El beneficio se reparte según las participaciones, una vez cubiertas las reservas que acuerde la junta.</li>
<li><b>Cuotas de autónomo.</b> Cada socio asume la suya hasta que la empresa pueda pagar sueldos.</li>
<li><b>Tecnicode.</b> El software y el trabajo comercial que Tecnicode haga para Velmek se facturan con contrato y precio pactado por escrito antes de empezar.</li>
<li><b>Comerciales.</b> Los mediadores comerciales cobran el 30 % de las primeras facturas de cada cliente, calculado sobre el importe sin materiales ni equipos.</li>
<li><b>Solo se reparte lo cobrado.</b></li>
</ul>

<h2>5. Venta de la empresa</h2>
<p>Velmek puede venderse. Si llega una oferta aprobada por dos tercios, todos los socios venden en las mismas condiciones (arrastre), y si un socio vende su parte a un tercero, los demás pueden vender en las mismas condiciones (acompañamiento). Antes de vender a un tercero, los socios tienen preferencia de compra.</p>

<h2>6. Oportunidades y conflicto de interés</h2>
<ul>
<li>Las oportunidades del sector que un socio conozca se ofrecen primero a Velmek.</li>
<li>Si un socio tiene otro trabajo o empresa en el mismo sector, lo declara a los demás por escrito, y la junta decide caso a caso qué proyectos van por Velmek.</li>
<li>Mientras se es socio y durante 12 meses después, ningún socio ofrece por su cuenta los mismos servicios a clientes de la empresa.</li>
</ul>

<h2>7. Propiedad y confidencialidad</h2>
<ul>
<li>Los diseños, esquemas, firmware, software, la marca y la cartera de clientes creados para Velmek son de la empresa.</li>
<li>Los equipos de fabricación de cada socio siguen siendo suyos; la empresa los usa de acuerdo con él.</li>
<li>Lo que se conoce por ser socio es confidencial, también después de salir.</li>
</ul>

<h2>8. Constitución de la sociedad</h2>
<p>Hasta el primer pedido, este documento firmado por los cinco fija el reparto y lo que pone cada uno. Con el primer pedido en firme se constituye la sociedad con este mismo reparto y la asesoría convierte este pacto en estatutos y pacto de socios definitivos.</p>

<h2>9. Desacuerdos y revisión</h2>
<p>Un desacuerdo que no se resuelva entre los socios va primero a mediación y solo después a los juzgados. El pacto se revisa una vez al año.</p>

<div class="sign"><div>José María</div><div>Arín</div><div>Rafa</div><div>Christian</div><div>Miguel</div></div>
"""

# ───────────────────────────── 03 FLUJO COMERCIALES ─────────────────────────────
FLUJO = """
<p>Un solo flujo para las dos empresas. Cambia únicamente quién hace la parte técnica: el <b>área técnica</b> de cada empresa. El <b>área comercial</b> lleva a los comerciales en las dos.</p>

<h2>A. Captar comerciales</h2>
<table><tr><th>#</th><th>Paso</th><th>Quién</th><th>Se automatiza</th></tr>
<tr><td>1</td><td>Publicar la oferta en la página de LinkedIn de la empresa, con las tres preguntas de criba</td><td>Área comercial</td><td>Texto desde plantilla</td></tr>
<tr><td>2</td><td>Publicación normal a las 8:30, sin enlaces; el enlace a la oferta va en el primer comentario</td><td>Área comercial</td><td>Programada</td></tr>
<tr><td>3</td><td>Búsqueda activa: «agente comercial» + sector, 15-20 invitaciones al día con la nota corta</td><td>Área comercial</td><td>Lista de perfiles y nota</td></tr>
<tr><td>4</td><td>Colegio de Agentes Comerciales: versión corta del anuncio en su bolsa</td><td>Área comercial</td><td>—</td></tr>
<tr><td>5</td><td>Criba por las tres respuestas: autónomo de alta, número de empresas a las que puede llamar por su nombre y acepta solo comisión</td><td>Área comercial</td><td>Clasificación de candidaturas</td></tr>
<tr><td>6</td><td>Primer mensaje al candidato pidiendo tres nombres de empresas y dos huecos para hablar</td><td>Área comercial</td><td>Mensaje desde plantilla</td></tr>
<tr><td>7</td><td>Videollamada de 30 minutos, grabada. Si convence, se le propone empezar en la misma llamada</td><td>Área comercial</td><td>Ficha y resumen desde la grabación</td></tr></table>
<div class="box"><p><b>Quién pasa la criba:</b> autónomo ya de alta, vende a empresas, tiene agenda propia en un sector y contesta con nombres y números. <b>Quién no:</b> pide exclusividad o fijo en la primera llamada, habla de estrategia en lugar de dar nombres, o vende a particulares.</p></div>

<h2>B. Alta del comercial</h2>
<table><tr><th>#</th><th>Paso</th><th>Quién</th><th>Se automatiza</th></tr>
<tr><td>8</td><td>Pedir datos: nombre como en el documento, NIF, domicilio fiscal y confirmación de alta de autónomo</td><td>Área comercial</td><td>Correo desde plantilla</td></tr>
<tr><td>9</td><td>Acuerdo de mediación firmado</td><td>Área comercial</td><td>Contrato desde plantilla y firma electrónica</td></tr>
<tr><td>10</td><td>Material de su sector: vídeos, dossier y puntos de dolor, sin precios</td><td>Área comercial</td><td>Carpeta de Drive por comercial</td></tr>
<tr><td>11</td><td>Sesión de producto de una hora</td><td>Área técnica</td><td>Grabada para los siguientes</td></tr></table>

<h2>C. De la empresa presentada a la firma</h2>
<table><tr><th>#</th><th>Paso</th><th>Quién</th><th>Se automatiza</th></tr>
<tr><td>12</td><td>El comercial habla con una empresa de su cartera y apunta qué le duele, con números</td><td>Comercial</td><td>—</td></tr>
<tr><td>13</td><td><b>Registra la empresa por correo antes de trabajarla</b>: nombre y contacto. El primero que registra se la queda, 12 meses</td><td>Comercial</td><td>Registro y respuesta en 5 días hábiles</td></tr>
<tr><td>14</td><td>Reunión con el cliente, grabada en vídeo. El comercial asiste: es su cliente</td><td>Área comercial + área técnica</td><td>Convocatoria y grabación</td></tr>
<tr><td>15</td><td>Estimación, presupuesto y contrato en 48 horas</td><td>Área técnica</td><td>Borrador desde la grabación</td></tr>
<tr><td>16</td><td>Envío al cliente de presupuesto y contrato</td><td>Área comercial</td><td>Envío y recordatorios</td></tr>
<tr><td>17</td><td>Firma del cliente</td><td>Cliente</td><td>Firma electrónica</td></tr></table>
<p>El comercial no da precio ni plazo, no firma y no cobra. El precio lo da siempre el técnico.</p>

<h2>D. Cobro y pago de la comisión</h2>
<table><tr><th>#</th><th>Paso</th><th>Quién</th><th>Se automatiza</th></tr>
<tr><td>18</td><td>Facturas al cliente: 40 % a la firma, 30 % en el hito, 30 % a la entrega</td><td>Área comercial</td><td>Facturas desde el contrato</td></tr>
<tr><td>19</td><td>Marcar el hito</td><td>Área técnica</td><td>Aviso al área comercial</td></tr>
<tr><td>20</td><td>Aviso al comercial de cada cobro, en 5 días hábiles</td><td>Área comercial</td><td>Aviso automático al entrar el cobro</td></tr>
<tr><td>21</td><td>El comercial envía su factura del 1 al 4 de cada mes</td><td>Comercial</td><td>Cruce de cada factura con lo cobrado</td></tr>
<tr><td>22</td><td>Pago el día 5: 30 % de las seis primeras facturas cobradas de ese cliente</td><td>Administración</td><td>Lote de transferencias</td></tr></table>
<div class="box"><p><b>Tecnicode:</b> el 30 % se calcula sobre el importe de la factura sin impuestos. <b>Velmek:</b> igual, descontando antes materiales y equipos. Solo se paga sobre dinero cobrado.</p></div>

<h2>E. Seguimiento</h2>
<ul>
<li>Llamada semanal de apoyo, voluntaria, de 20 minutos: se habla de empresas, no de horas.</li>
<li>Panel con tres números por comercial: empresas registradas, reuniones y propuestas enviadas.</li>
<li>Objetivo del área comercial: al menos 3 comerciales activos, 2 propuestas al mes y 1 cierre de cada 3 propuestas.</li>
</ul>
"""

# ───────────────────────────── 04 ANUNCIO Y CONTACTO ─────────────────────────────
ANUNCIO = """
<p>Todo sale desde la página de LinkedIn de cada empresa y se firma «El equipo de Tecnicode» o «El equipo de Velmek». Los textos están listos para copiar.</p>

<h2>1. Configuración de la oferta</h2>
<table>
<tr><td><b>Cargo</b></td><td>Agente comercial independiente (a comisión)</td></tr>
<tr><td><b>Lugar</b></td><td>En remoto</td></tr>
<tr><td><b>Tipo</b></td><td>Autónomo / colaboración mercantil</td></tr>
<tr><td><b>Candidaturas</b></td><td>Por LinkedIn</td></tr>
<tr><td><b>Aptitudes</b></td><td>Ventas B2B, desarrollo de negocio, negociación, captación de clientes</td></tr>
<tr><td><b>Pregunta 1</b></td><td>¿Estás dado de alta como autónomo? (obligatoria; respuesta ideal: Sí)</td></tr>
<tr><td><b>Pregunta 2</b></td><td>¿A cuántas empresas, agencias o despachos podrías llamar esta semana por su nombre? (respuesta ideal: 10)</td></tr>
<tr><td><b>Pregunta 3</b></td><td>¿Aceptarías trabajar solo a comisión, sin parte fija, a cambio del 30 %? (respuesta ideal: Sí)</td></tr>
</table>

<h2>2. Oferta de Tecnicode</h2>
<div class="msg"><b>Agente comercial independiente — software e inteligencia artificial para empresas</b>

Buscamos profesionales con cartera propia en un sector, que ya hablen cada semana con los dueños y directores de las empresas de ese sector.

Cómo se cobra, lo primero: el 30 % de las seis primeras facturas de cada cliente que presentes. En un proyecto de 12.000 € son 3.600 € para ti. Sin techo.

Es una colaboración mercantil: hace falta estar dado de alta como autónomo.

SOBRE TECNICODE
Desarrollamos software e inteligencia artificial para empresas: aplicaciones web y móviles, ERP y CRM a medida, agentes de IA, automatización de procesos e integraciones entre sistemas. Tenemos más de 80 aplicaciones ya construidas por sector, con vídeo y dossier, listas para enseñar.

QUÉ HACES TÚ
Presentas la solución a las empresas que ya conoces y nos las traes a una reunión. La parte técnica, el presupuesto y la entrega son nuestros.

QUÉ TE DAMOS
· 30 % de las seis primeras facturas de cada cliente, pagado cada mes sobre lo cobrado.
· Vídeos, dossier y puntos de dolor de tu sector, en español, inglés, alemán, francés y neerlandés.
· Presupuesto para tu cliente en 48 horas.
· Sin horario y sin exclusividad: puedes llevar otras marcas.

QUÉ BUSCAMOS
· Autónomo ya dado de alta.
· Experiencia vendiendo a empresas y trabajando a comisión.
· Agenda propia en un sector: automoción, construcción, logística, industria, banca, salud, retail o el tuyo.

CÓMO APLICAR
Responde a la segunda pregunta con un número. Es lo primero que miramos.

El equipo de Tecnicode</div>

<h2>3. Oferta de Velmek</h2>
<div class="msg"><b>Agente comercial independiente — ingeniería y automatización industrial</b>

Buscamos profesionales con cartera propia en la industria, que ya hablen cada semana con jefes de planta, de mantenimiento y de ingeniería.

Cómo se cobra, lo primero: el 30 % de las seis primeras facturas de cada cliente que presentes, calculado sobre la ingeniería y el desarrollo. Sin techo.

Es una colaboración mercantil: hace falta estar dado de alta como autónomo.

SOBRE VELMEK
Diseñamos y fabricamos soluciones de ingeniería industrial: HMI y SCADA, sistemas mecatrónicos, control industrial, equipos a medida e IIoT. Ingeniería industrial, electrónica y software en un mismo equipo.

QUÉ HACES TÚ
Presentas Velmek a las plantas y empresas industriales que ya conoces y nos las traes a una reunión. La visita técnica, el presupuesto y la entrega son nuestros.

QUÉ TE DAMOS
· 30 % de las seis primeras facturas de cada cliente, pagado cada mes sobre lo cobrado.
· Material comercial y demostraciones para enseñar.
· Presupuesto para tu cliente en 48 horas tras la visita técnica.
· Sin horario y sin exclusividad: puedes llevar otras marcas.

QUÉ BUSCAMOS
· Autónomo ya dado de alta.
· Experiencia vendiendo maquinaria, automatización o servicios técnicos a la industria.
· Agenda propia de plantas y empresas industriales.

CÓMO APLICAR
Responde a la segunda pregunta con un número. Es lo primero que miramos.

El equipo de Velmek</div>

<h2>4. Publicación corta para acompañar la oferta</h2>
<div class="msg">Estamos ampliando la red comercial de Tecnicode.

Buscamos agentes comerciales independientes con cartera propia en un sector. Tú presentas a las empresas que ya conoces; nosotros ponemos el software, el presupuesto y la entrega.

30 % de las seis primeras facturas de cada cliente. En remoto, sin horario y sin exclusividad.

La oferta completa está en el primer comentario.</div>
<p class="small">Para Velmek, el mismo texto cambiando «Tecnicode» por «Velmek», «en un sector» por «en la industria» y «el software» por «la ingeniería».</p>

<h2>5. Mensajes para contactar y escribir a los candidatos</h2>

<h3>Nota de invitación (200 caracteres)</h3>
<div class="msg">Hola, Marta. Buscamos agentes comerciales independientes con cartera en tu sector. 30 % de comisión, en remoto y sin exclusividad. Si te encaja, te cuento. El equipo de Tecnicode.</div>

<h3>Primer mensaje a quien se inscribe</h3>
<div class="msg">Hola, Marta. Gracias por inscribirte en la oferta de agente comercial de Tecnicode.

Las condiciones, desde el principio: 30 % de las seis primeras facturas de cada cliente que presentes, como autónomo, sin horario y sin exclusividad.

¿Tienes media hora esta semana para una videollamada? Dinos dos huecos que te vengan bien.

Y para ir con algo hecho: dinos tres empresas a las que podrías llamar la semana que viene por su nombre, y cuándo hablaste con ellas por última vez.

Un saludo,
El equipo de Tecnicode</div>

<h3>Confirmar la videollamada</h3>
<div class="msg">Hola, Marta. Confirmado: el jueves a las 12:00, por Google Meet. Te llega la invitación a tu correo. Serán 30 minutos; grabamos la llamada para no tomar notas.

Un saludo,
El equipo de Tecnicode</div>

<h3>Después de la entrevista: sí</h3>
<div class="msg">Hola, Marta. Nos gustó hablar contigo y queremos empezar.

Para preparar tu acuerdo necesitamos cuatro datos: nombre y apellidos como en tu documento, NIF, domicilio fiscal y confirmación de que estás de alta como autónomo.

En cuanto firmes, te enviamos el material de tu sector. Y una regla sencilla desde hoy: antes de hablar con una empresa, escríbenos su nombre y tu contacto en ella, y queda registrada como tuya durante 12 meses.

Un saludo,
El equipo de Tecnicode</div>

<h3>Después de la entrevista: no</h3>
<div class="msg">Hola, Marta. Gracias por tu tiempo y por contarnos tu trayectoria. En esta ocasión seguimos con perfiles con cartera en otros sectores. Guardamos tu contacto para futuras oportunidades.

Un saludo,
El equipo de Tecnicode</div>
"""

# ───────────────────────────── 05 CONTRATO MEDIACIÓN ─────────────────────────────
CONTRATO = """
<p>Entre <b>la Empresa</b>, titular de la marca indicada en la hoja de firma, y <b>el Mediador</b>, profesional autónomo cuyos datos figuran en la misma hoja, se acuerda lo siguiente.</p>

<div class="clause"><h3>1. Objeto</h3>
<p>El Mediador presenta a la Empresa clientes de su propia red de contactos interesados en los productos y servicios de la Empresa. Cada cliente presentado es un encargo independiente, que empieza con su registro y termina con el pago de la comisión de ese cliente.</p></div>

<div class="clause"><h3>2. Independencia</h3>
<p>El Mediador actúa con total independencia: organiza su tiempo y su actividad, no tiene horario, zona, objetivos ni exclusividad, puede colaborar con otras empresas y no está obligado a presentar un número mínimo de clientes ni a seguir presentándolos. La Empresa tampoco le concede exclusividad.</p></div>

<div class="clause"><h3>3. Registro del cliente</h3>
<p>Antes de presentar un cliente, el Mediador lo registra por correo electrónico indicando el nombre de la empresa y la persona de contacto. La Empresa responde en 5 días hábiles. Si ese cliente no estaba ya en la cartera de la Empresa ni registrado por otro mediador, queda registrado a nombre del Mediador durante 12 meses.</p></div>

<div class="clause"><h3>4. Lo que hace cada parte</h3>
<p>El Mediador presenta al cliente y facilita la primera reunión. La Empresa hace la reunión técnica, el presupuesto, el contrato, la entrega y el cobro. El Mediador no negocia en firme, no fija precios ni plazos, no firma en nombre de la Empresa y no cobra de los clientes.</p></div>

<div class="clause"><h3>5. Comisión</h3>
<p>Por cada cliente registrado que firme con la Empresa, el Mediador cobra una comisión única: <b>el 30 % de las seis primeras facturas que ese cliente pague a la Empresa</b>, calculado sobre el importe sin impuestos. En los proyectos que incluyen equipos o materiales, el 30 % se calcula sobre el importe de la factura una vez descontado su coste.</p>
<p>La comisión solo se genera sobre importes efectivamente cobrados. Si el cliente no paga una factura, no hay comisión sobre ella.</p></div>

<div class="clause"><h3>6. Pago</h3>
<p>La Empresa comunica cada cobro al Mediador en 5 días hábiles. El Mediador emite su factura entre los días 1 y 4 del mes siguiente y la Empresa la paga por transferencia el día 5.</p></div>

<div class="clause"><h3>7. Alcance de la comisión</h3>
<p>Con el pago de las seis primeras facturas queda retribuida por completo la presentación de ese cliente. Las facturas posteriores, las ampliaciones, el mantenimiento y cualquier otro ingreso que la Empresa obtenga de ese cliente no generan más comisión.</p></div>

<div class="clause"><h3>8. Naturaleza del acuerdo</h3>
<p>Este acuerdo es de mediación mercantil para operaciones concretas. No es un contrato de agencia ni una relación laboral: el Mediador no promueve operaciones de forma continuada ni estable por cuenta de la Empresa, y no la representa. La retribución de cada encargo es la comisión del punto 5, que incluye el valor de la clientela aportada. Al terminar cada encargo o este acuerdo, ninguna de las partes debe a la otra ninguna otra cantidad, compensación ni indemnización.</p></div>

<div class="clause"><h3>9. Impuestos y gastos</h3>
<p>El Mediador está dado de alta como autónomo y se ocupa de sus impuestos y cotizaciones. Los gastos de su actividad son suyos, salvo los que la Empresa apruebe antes por escrito.</p></div>

<div class="clause"><h3>10. Material y confidencialidad</h3>
<p>El material comercial que entrega la Empresa es de la Empresa y se usa solo para presentar sus productos. La información de la Empresa y de sus clientes es confidencial durante el acuerdo y los 2 años siguientes. Al terminar, el Mediador devuelve o borra el material.</p></div>

<div class="clause"><h3>11. Duración y fin</h3>
<p>Estas condiciones se aplican a cada cliente que el Mediador registre. Cualquiera de las partes puede darlas por terminadas en cualquier momento, por escrito. Los clientes registrados antes de esa fecha que firmen en los 3 meses siguientes generan su comisión con normalidad, y las comisiones de clientes ya firmados se siguen pagando hasta completar las seis facturas.</p></div>

<div class="clause"><h3>12. Ley aplicable</h3>
<p>Este acuerdo se rige por la legislación mercantil española. Para cualquier desacuerdo, las partes acuden primero a mediación y, si no hay acuerdo, a los juzgados del domicilio de la Empresa.</p></div>

<h2>Hoja de firma</h2>
<table>
<tr><td style="width:38%"><b>Empresa y marca</b></td><td>&nbsp;</td></tr>
<tr><td><b>Mediador: nombre y apellidos</b></td><td>&nbsp;</td></tr>
<tr><td><b>NIF</b></td><td>&nbsp;</td></tr>
<tr><td><b>Domicilio fiscal</b></td><td>&nbsp;</td></tr>
<tr><td><b>Correo para registrar clientes</b></td><td>&nbsp;</td></tr>
<tr><td><b>Fecha</b></td><td>&nbsp;</td></tr>
</table>
<div class="sign"><div>Por la Empresa</div><div>El Mediador</div></div>
"""

# ───────────────────────────── 06 RESUMEN ─────────────────────────────
RESUMEN = """
<h2>Tecnicode (software)</h2>
<table>
<tr><td style="width:30%"><b>Socios</b></td><td>Rafa 51 · Paula 19 · Christian 15 · Miguel 15</td></tr>
<tr><td><b>Quién manda</b></td><td>Cada uno en su área; el día a día entre los tres. Estrategia y proyectos: última palabra de Rafa. Lo comercial pasa por Rafa antes de salir (48 horas)</td></tr>
<tr><td><b>Venta</b></td><td>Solo si los cuatro quieren</td></tr>
<tr><td><b>Si entran inversores</b></td><td>Entre los cuatro nunca se baja del 20 % (Rafa, mínimo 10,2 %)</td></tr>
<tr><td><b>Participaciones</b></td><td>Se ganan en 4 años, con 1 de prueba. Quien se va bien, cobra lo ganado; quien se va mal, lo cede</td></tr>
<tr><td><b>Dinero</b></td><td>Dividendos solo si votan los cuatro; si no, el beneficio se queda en la empresa. Sueldos de 2.000 € cuando la facturación lo cubra</td></tr>
<tr><td><b>Proyectos nuevos</b></td><td>Se pueden desarrollar a éxito: se cobra solo si la empresa nueva nace</td></tr>
</table>

<h2>Velmek (hardware)</h2>
<table>
<tr><td style="width:30%"><b>Socios</b></td><td>José María 23,33 · Arín 23,33 · Rafa 23,33 · Christian 15 · Miguel 15</td></tr>
<tr><td><b>Quién manda</b></td><td>José María dirige. Lo importante lo firman José María y Rafa juntos. Lo comercial pasa por Rafa antes de salir</td></tr>
<tr><td><b>Venta</b></td><td>Se puede vender, con dos tercios a favor. Todos venden en las mismas condiciones</td></tr>
<tr><td><b>Participaciones</b></td><td>Se ganan en 4 años, con 1 de prueba. Christian y Miguel pueden salir y conservar lo ganado</td></tr>
<tr><td><b>Dinero</b></td><td>Primero se devuelven los materiales adelantados; después se reparte según participación</td></tr>
<tr><td><b>Tecnicode</b></td><td>Le factura el software y el trabajo comercial, a precio pactado</td></tr>
<tr><td><b>Arranque</b></td><td>Este pacto vale hasta el primer pedido; entonces se constituye la sociedad</td></tr>
</table>

<h2>Comerciales (igual en las dos)</h2>
<table>
<tr><td style="width:30%"><b>Quién los lleva</b></td><td>El área comercial</td></tr>
<tr><td><b>Cómo se captan</b></td><td>Oferta en LinkedIn → criba por tres preguntas → videollamada de 30 minutos → alta</td></tr>
<tr><td><b>Qué cobran</b></td><td>30 % de las seis primeras facturas de cada cliente que traen. En Velmek, sin contar materiales</td></tr>
<tr><td><b>Cuándo cobran</b></td><td>El día 5 de cada mes, solo sobre lo cobrado</td></tr>
<tr><td><b>Después</b></td><td>Sin comisiones mensuales, sin exclusividad y sin indemnización al terminar: es mediación por cliente, no agencia</td></tr>
<tr><td><b>Cómo venden</b></td><td>Registran la empresa por correo → reunión grabada con el área comercial y el técnico → presupuesto en 48 horas → firma → cobro 40 / 30 / 30</td></tr>
</table>

<h2>Documentos</h2>
<ol>
<li>Pacto de socios de Tecnicode</li>
<li>Pacto de socios de Velmek</li>
<li>Flujo de comerciales</li>
<li>Anuncio de LinkedIn y mensajes a candidatos</li>
<li>Acuerdo de mediación comercial</li>
</ol>
"""

page("01-pacto-socios-tecnicode", "Tecnicode · Pacto de socios · Borrador", "Tecnicode · Borrador",
     "Pacto de socios", "Las reglas entre los cuatro socios de la empresa de software: reparto, decisiones, dinero y salidas.",
     PACTO_TEC, logos=(TEC,), nsign=4)
page("02-pacto-socios-velmek", "Velmek · Pacto de socios · Borrador", "Velmek · Borrador",
     "Pacto de socios", "Las reglas entre los cinco socios de la empresa de ingeniería industrial: reparto, decisiones, dinero y salidas.",
     PACTO_VEL, logos=(VEL,), nsign=5)
page("03-flujo-comerciales", "Tecnicode y Velmek · Flujo de comerciales", "Tecnicode y Velmek",
     "Flujo de comerciales", "De la oferta en LinkedIn al pago de la comisión: 22 pasos, quién hace cada uno y qué se automatiza.",
     FLUJO)
page("04-anuncio-linkedin-y-mensajes", "Tecnicode y Velmek · Anuncio de LinkedIn y mensajes", "Tecnicode y Velmek",
     "Se busca comercial", "La oferta de LinkedIn de cada empresa y los mensajes para contactar y escribir a los candidatos.",
     ANUNCIO)
page("05-acuerdo-mediacion-comercial", "Acuerdo de mediación comercial", "Tecnicode y Velmek · Borrador",
     "Acuerdo de mediación comercial", "Condiciones para los profesionales independientes que presentan clientes a la empresa.",
     CONTRATO, nsign=2)
page("06-resumen-dos-empresas", "Tecnicode y Velmek · Resumen", "Tecnicode y Velmek",
     "Resumen de las dos empresas", "Lo esencial de los pactos de socios y de los comerciales, en una hoja por tema.",
     RESUMEN)


# ───────────────────────────── 07 ACUERDO PRIVADO RAFA–CHRISTIAN ─────────────────────────────
# Se guarda aparte, en ../privado/, para que no salga con los documentos que se comparten con los demás socios.
PRIVADO = """
<div class="box"><p>Acuerdo privado entre dos socios de Tecnicode. No forma parte del pacto de socios ni lo firman los demás. Borrador para revisarlo con la asesoría antes de firmarlo.</p></div>

<h2>1. Las partes</h2>
<p><b>Rafa</b>, titular del 51 % de las participaciones de Tecnicode, y <b>Christian</b>, titular del 15 %.</p>

<h2>2. Por qué existe este acuerdo</h2>
<p>Rafa y Christian empezaron juntos en Codeintime, al 50 %. En Tecnicode, Rafa mantiene el 51 % para dirigir la empresa, y con este acuerdo reconoce a Christian ese origen común en el caso de que la empresa se venda.</p>

<h2>3. Qué se reparte y cuándo</h2>
<ul>
<li>Si se vende Tecnicode entera o sus activos principales, lo que reciban Rafa y Christian por sus participaciones se suma y se reparte <b>60 % para Rafa y 40 % para Christian</b>.</li>
<li>Ejemplo: si la empresa se vende por 1.000.000 €, a los dos les corresponden juntos 660.000 € (el 66 %). De eso, Rafa recibe 396.000 € y Christian 264.000 €.</li>
<li>Si alguno de los dos quiere vender sus participaciones por separado, lo hablan antes de vender y dejan por escrito cómo se aplica este acuerdo.</li>
</ul>

<h2>4. Lo que no cambia</h2>
<ul>
<li><b>Los votos.</b> Rafa conserva el 51 % de los votos y la última palabra que le da el pacto de socios.</li>
<li><b>Los beneficios de cada año.</b> Dividendos y cualquier otro reparto anual van según las participaciones: 51 % Rafa y 15 % Christian. Este acuerdo solo se aplica a una venta.</li>
<li><b>El pacto de socios</b> de Tecnicode sigue igual para los cuatro socios.</li>
</ul>

<h2>5. Mientras Christian siga siendo socio</h2>
<p>El acuerdo vale mientras Christian siga siendo socio de Tecnicode. Si deja de serlo antes de la venta, el acuerdo se termina.</p>

<h2>6. Cómo se paga</h2>
<ul>
<li>Antes de cerrar una venta, la asesoría elige la forma de aplicar el reparto con menos coste fiscal para los dos: que Rafa transmita a Christian las participaciones necesarias antes de la venta, o que le pague la diferencia después.</li>
<li>Si es un pago, Rafa lo hace en los 30 días siguientes a cobrar la venta.</li>
<li>Cada uno paga sus propios impuestos.</li>
</ul>

<h2>7. Confidencialidad</h2>
<p>El acuerdo es confidencial entre Rafa y Christian, salvo que la ley o la revisión de una venta obliguen a enseñarlo.</p>

<h2>8. Duración y cambios</h2>
<p>El acuerdo no caduca. Solo se cambia por escrito y con la firma de los dos.</p>

<div class="sign"><div>Rafa</div><div>Christian</div></div>
"""

page("07-acuerdo-privado-rafa-christian", "Acuerdo privado Rafa y Christian · Borrador", "Tecnicode · Privado",
     "Acuerdo privado entre socios", "Reparto entre Rafa y Christian si algún día se vende Tecnicode.",
     PRIVADO, logos=(TEC,), nsign=2)
_priv = BASE.parent / "privado"
_priv.mkdir(exist_ok=True)
for _src in (HTML / "07-acuerdo-privado-rafa-christian.html", PDF / "07-acuerdo-privado-rafa-christian.pdf"):
    _src.replace(_priv / _src.name)
