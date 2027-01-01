"""Genera la documentación de Formación de Daniel Granell en scripts/salida-formacion-daniel/.
montar_carpetas.py la pone en Agentes/Daniel-Granell/Herramientas/Formación/Documentación, en lugar del dossier y
los puntos de dolor genéricos de la plataforma (que llevan el precio y venden la plataforma a academias).

Petición de Rafa del 9-oct-2026: a Daniel no se le vende la herramienta. En formación somos socios de la misma
plataforma: un producto que llevamos juntos para vender cursos, de cualquier tipo (los suyos y los nuestros:
programación, tecnología, IA…). Se le presenta como su siguiente paso. Sin precios de la herramienta y sin FUNDAE
(se habla con él solo si le interesa). Mismo diseño que el dossier original, con capturas de la plataforma.

- Como-organizar-la-formacion.pdf: para Daniel. Cómo trabajamos la formación juntos.
- Formacion - Dossier comercial.pdf: para enseñar a las empresas. Su formación, en su aula online.
- Formacion - Puntos de dolor.pdf: para Daniel. Qué le duele a una empresa con la formación y qué curso le ofrece.

Uso: python3 generar_formacion_daniel.py && python3 montar_carpetas.py
Capturas: las del dossier original (projects/codeintime/sectores/educacion-formacion/conectian-formacion/comercial/img) y
img-formacion-daniel/seguimiento.jpg (recortada, sin las palabras FUNDAE).
"""
import pathlib, subprocess, tempfile

AQUI = pathlib.Path(__file__).resolve().parent
SALIDA = AQUI / 'salida-formacion-daniel'
IMG = pathlib.Path.home() / 'projects/codeintime/sectores/educacion-formacion/conectian-formacion/comercial/img'
PROPIAS = AQUI / 'img-formacion-daniel'
LOGO = AQUI.parents[1] / 'codeintime' / 'logo' / 'DEFINITIVO' / 'codeintime-logo-blanco.png'


def img(nombre):
    p = PROPIAS / nombre
    return (p if p.exists() else IMG / nombre).as_uri()


CSS = """
:root { --ink: #0A1622; --p: #0E72B2; --p2: #0A5A8C; --t1: #D3E8F7; --t2: #EEF6FC; --hi: #9FD6FB; --bg: #F3F6F9;
  --line: #E1E7EE; --muted: #566273;
  --dark-bg: radial-gradient(120% 75% at 100% 0%, #1f8fd8 0%, #0e72b2 30%, #10273b 72%, #0a1622 100%);
  --check: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230E72B2' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5L20 7'/%3E%3C/svg%3E");
  --check-hi: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%239FD6FB' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5L20 7'/%3E%3C/svg%3E"); }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #fff; }
body { font-family: Inter, 'Helvetica Neue', Arial, sans-serif; color: var(--ink); font-size: 10.5pt; line-height: 1.5;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, .display { font-family: 'Plus Jakarta Sans', Inter, sans-serif; letter-spacing: -0.02em; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; padding: 18mm 17mm 16mm; background: #fff; }
.page:last-child { page-break-after: auto; }
.page.soft { background: var(--bg); }
.page.dark { background: var(--dark-bg); color: #fff; }
.top { display: flex; justify-content: space-between; align-items: center; font-size: 8pt; color: var(--muted); text-transform: uppercase;
  letter-spacing: .12em; font-weight: 600; margin-bottom: 9mm; }
.top .brand { color: var(--ink); letter-spacing: 0; text-transform: none; font-family: 'Plus Jakarta Sans'; font-weight: 700; font-size: 10pt; }
.top .brand span { color: var(--muted); font-weight: 500; }
.foot { position: absolute; left: 17mm; right: 17mm; bottom: 9mm; display: flex; justify-content: space-between; font-size: 7.5pt; color: #94A3B0; }
.dark .foot, .dark .top { color: rgba(255,255,255,.55); }
.logo-img { height: 9mm; display: block; }
.eyebrow { display: inline-flex; align-items: center; font-size: 8pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase;
  color: var(--p); background: var(--t2); border: 1px solid var(--t1); padding: 4px 10px; border-radius: 99px; }
.dark .eyebrow { color: var(--hi); background: rgba(255,255,255,.07); border-color: rgba(255,255,255,.2); }
h2 { font-size: 25pt; line-height: 1.12; font-weight: 800; margin: 4mm 0 3mm; }
h2 em, h1 em { font-style: normal; color: var(--p); }
.dark h2 em, .dark h1 em { color: var(--hi); }
.lead { font-size: 12pt; color: var(--muted); max-width: 160mm; }
.dark .lead { color: rgba(255,255,255,.76); }
h3 { font-size: 13pt; font-weight: 700; margin-bottom: 1.5mm; }
p { margin-bottom: 2mm; }
.muted { color: var(--muted); }
.small { font-size: 9.2pt; }
.phone { position: relative; width: 62mm; aspect-ratio: 390 / 844; border-radius: 9mm; background: #0B1418; padding: 2.2mm;
  box-shadow: 0 18px 40px -12px rgba(11,20,48,.45), 0 0 0 .4mm #2A3B42 inset; flex: none; }
.phone .scr { width: 100%; height: 100%; background: #fff; border-radius: 7mm; overflow: hidden; padding-top: 6.5mm; }
.phone img { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
.phone::after { content: ''; position: absolute; top: 3.6mm; left: 50%; transform: translateX(-50%); width: 17mm; height: 4.6mm; border-radius: 3mm; background: #0B1418; }
.phone.sm { border-radius: 7.5mm; padding: 1.8mm; }
.phone.sm .scr { border-radius: 6mm; padding-top: 5.2mm; }
.phone.sm::after { width: 14mm; height: 3.8mm; top: 3mm; }
.browser { border-radius: 3mm; overflow: hidden; background: #fff; box-shadow: 0 20px 45px -18px rgba(11,20,48,.4), 0 0 0 .3mm var(--line); }
.browser .bar { height: 6.5mm; background: #EEF1F5; display: flex; align-items: center; gap: 1.6mm; padding: 0 3mm; border-bottom: .3mm solid var(--line); }
.browser .bar i { width: 2.2mm; height: 2.2mm; border-radius: 50%; background: #CBD2DC; display: block; }
.browser .bar span { margin-left: 3mm; font-size: 6.5pt; color: var(--muted); background: #fff; border-radius: 99px; padding: .4mm 4mm; }
.crop { overflow: hidden; }
.crop img { display: block; width: 100%; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }
.card { background: #fff; border: .3mm solid var(--line); border-radius: 4mm; padding: 5mm; }
.soft .card { box-shadow: 0 6px 18px -10px rgba(11,20,48,.18); }
.dark .card { background: rgba(255,255,255,.07); border-color: rgba(255,255,255,.14); }
.dark .card p { color: rgba(255,255,255,.78); }
.card.tint { background: var(--t2); border-color: var(--t1); }
.inv { background: var(--ink) !important; color: #fff; border-color: var(--ink) !important; }
.inv .muted, .inv p, .inv li { color: rgba(255,255,255,.82); }
.ico { width: 9mm; height: 9mm; border-radius: 2.6mm; background: var(--t2); color: var(--p); display: grid; place-items: center; margin-bottom: 3mm; flex: none; }
.ico svg { width: 5mm; height: 5mm; }
.inv .ico { background: rgba(255,255,255,.1); color: var(--hi); }
ul.check { list-style: none; }
ul.check li { position: relative; padding-left: 6mm; margin-bottom: 2mm; }
ul.check li::before { content: ''; position: absolute; left: 0; top: 1.3mm; width: 3.4mm; height: 3.4mm; border-radius: 50%; background: var(--t1) var(--check) center / 2.2mm no-repeat; }
.inv ul.check li::before, .dark ul.check li::before { background-color: rgba(255,255,255,.16); background-image: var(--check-hi); }
.feature { display: flex; gap: 3.5mm; margin-bottom: 4.5mm; }
.feature .n { flex: none; width: 7mm; height: 7mm; border-radius: 50%; background: var(--p); color: #fff; font-weight: 700; font-size: 9pt;
  display: grid; place-items: center; font-family: 'Plus Jakarta Sans'; }
.feature h3 { font-size: 11.5pt; margin-bottom: .8mm; }
.feature p { color: var(--muted); font-size: 9.6pt; margin: 0; }
.dark .feature p { color: rgba(255,255,255,.75); }
.chip { display: inline-flex; align-items: center; font-size: 8pt; font-weight: 600; padding: .8mm 2.6mm; border-radius: 99px; background: var(--t1); color: var(--p2); }
.quote { white-space: nowrap; font-family: 'Plus Jakarta Sans'; font-weight: 600; font-size: 12.5pt; line-height: 1.35; padding: 3.2mm 4.5mm;
  border-radius: 4mm 4mm 4mm 1mm; background: #fff; border: .3mm solid var(--line); box-shadow: 0 6px 16px -10px rgba(11,20,48,.25); display: inline-block; }
.caption { font-size: 8.3pt; color: var(--muted); margin-top: 2.5mm; line-height: 1.45; }
.caption b { color: var(--ink); font-weight: 600; }
.divider { height: .3mm; background: var(--line); margin: 6mm 0; }
.course h3 { font-size: 11.5pt; margin: 2.5mm 0 1mm; }
.course p { color: var(--muted); font-size: 9.2pt; margin: 0; }
"""

# Iconos (trazo, 24x24)
I = {
    'reloj': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'ojo': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'capas': '<path d="M12 2 2 7l10 5 10-5-10-5z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
    'gente': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    'sube': '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    'estrella': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
    'mega': '<path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>',
    'euro': '<path d="M17 6.5A7 7 0 1 0 17 17.5"/><path d="M4 10h9M4 14h9"/>',
    'libro': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14z"/><path d="M8 7h8M8 11h6"/>',
    'codigo': '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
    'chispa': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
    'tabla': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
    'factura': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>',
    'escudo': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
}


def ico(n):
    return f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg></div>'


def top(marca, seccion):
    return f'<div class="top"><span class="brand">{marca}</span><span>{seccion}</span></div>'


def foot(texto, n):
    return f'<div class="foot"><span>{texto}</span><span>{n}</span></div>'


def phone(nombre, cap, w=53):
    return (f'<div style="width:{w}mm; flex:none"><div class="phone sm" style="width:{w}mm"><div class="scr"><img src="{img(nombre)}" alt=""></div></div>'
            f'<p class="caption">{cap}</p></div>')


def browser(nombre, barra, alto):
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{barra}</span></div>'
            f'<div class="crop" style="height:{alto}mm"><img src="{img(nombre)}" alt=""></div></div>')


def portada(marca, eyebrow, titulo, lead, captura, barra, movil, pie_izq, pie_der):
    return f"""
<section class="page dark" style="padding-top:22mm">
  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16mm">
    <span class="display" style="font-size:17pt; font-weight:800">{marca}</span>
    <img class="logo-img" src="{LOGO.as_uri()}" alt="Codeintime">
  </div>
  <span class="eyebrow">{eyebrow}</span>
  <h1 style="font-size:32pt; line-height:1.07; font-weight:800; margin:5mm 0 5mm; max-width:172mm">{titulo}</h1>
  <p class="lead" style="max-width:155mm">{lead}</p>
  <div style="position:absolute; left:17mm; right:-30mm; bottom:20mm; height:104mm">
    <div style="position:absolute; left:0; top:6mm; width:150mm">{browser(captura, barra, 86)}</div>
    <div class="phone" style="position:absolute; left:126mm; top:0; width:48mm"><div class="scr"><img src="{img(movil)}" alt=""></div></div>
  </div>
  {foot(pie_izq, pie_der)}
</section>"""


# ------------------------------------------------------------------ Dossier (para las empresas)
MD = 'Daniel Granell <span>· Formación para empresas</span>'
FD = 'Daniel Granell · Formación para empresas · con Codeintime'
DOSSIER = portada(
    'Daniel Granell <span style="font-weight:500; color:#CDE3F3">Formación para empresas</span>',
    'Dossier para empresas', 'Formación para tu equipo, <em>en tu propia aula online.</em>',
    'Cursos prácticos de gestión, tecnología e inteligencia artificial, presenciales u online. Tu gente se forma cuando le '
    'viene bien, desde el móvil o el ordenador, y tú ves en todo momento quién ha hecho qué.',
    'seguimiento.jpg', 'Seguimiento del curso', 'm-leccion.png',
    'Funciona en el ordenador y en el móvil, sin instalar nada', '2026') + f"""
<section class="page soft">
  {top(MD, '01 · Lo que pasa hoy')}
  <span class="eyebrow">Lo que pasa hoy</span>
  <h2>Todos saben que tienen que formarse.<br><em>Casi nadie encuentra el momento.</em></h2>
  <p class="lead">La formación se queda siempre para más adelante: parar el trabajo cuesta más que el curso, cada tema
  necesita un proveedor distinto y, cuando por fin se hace, nadie sabe si ha servido.</p>
  <div style="position:relative; height:84mm; margin:9mm 0 6mm">
    <div class="quote" style="position:absolute; left:0; top:0">«No puedo sacar a medio equipo una mañana»</div>
    <div class="quote" style="position:absolute; left:96mm; top:13mm">«¿Quién ha terminado el curso?»</div>
    <div class="quote" style="position:absolute; left:8mm; top:27mm">«Para Excel uno, para la IA otro…»</div>
    <div class="quote" style="position:absolute; left:80mm; top:41mm">«Lo de Verifactu, ¿qué tengo que hacer?»</div>
    <div class="quote" style="position:absolute; left:0; top:55mm">«A cada nuevo hay que explicárselo todo»</div>
    <div class="quote" style="position:absolute; left:66mm; top:70mm">«¿La IA nos sirve de algo a nosotros?»</div>
  </div>
  <div class="grid3">
    <div class="card">{ico('reloj')}<h3>Sin tiempo</h3><p class="muted small">Sacar a la gente del puesto para un curso presencial casi nunca encaja.</p></div>
    <div class="card">{ico('capas')}<h3>Mil proveedores</h3><p class="muted small">Cada curso es buscar, comparar y coordinar con alguien nuevo.</p></div>
    <div class="card">{ico('ojo')}<h3>Sin saber si sirve</h3><p class="muted small">Se paga la formación, pero nadie comprueba quién la ha terminado.</p></div>
  </div>
  {foot(FD, 2)}
</section>

<section class="page">
  {top(MD, '02 · Los cursos')}
  <span class="eyebrow">Los cursos</span>
  <h2>Cualquier formación que necesite tu equipo,<br><em>con un solo interlocutor.</em></h2>
  <p class="lead">Los cursos de gestión los da Daniel Granell. Los técnicos, los programadores y especialistas en IA de
  Codeintime. Y si necesitas otra cosa, la preparamos a medida.</p>
  <div class="grid3" style="margin-top:8mm">
    <div class="card course">{ico('euro')}<span class="chip">Gestión</span><h3>Finanzas para la empresa</h3><p>Leer las cuentas, controlar la tesorería y preparar la reunión con el banco.</p></div>
    <div class="card course">{ico('factura')}<span class="chip">Gestión</span><h3>Contabilidad y fiscalidad</h3><p>Facturas, impuestos y plazos sin errores, y una relación más fácil con la gestoría.</p></div>
    <div class="card course">{ico('tabla')}<span class="chip">Gestión</span><h3>Ofimática</h3><p>Excel, Word y las herramientas de oficina, a fondo y con casos de tu empresa.</p></div>
    <div class="card course">{ico('chispa')}<span class="chip">Tecnología</span><h3>Trabajar con IA</h3><p>Escribir, analizar datos y automatizar presupuestos, facturas o informes.</p></div>
    <div class="card course">{ico('codigo')}<span class="chip">Tecnología</span><h3>Programación</h3><p>Desde lo básico hasta formación para equipos técnicos, con programadores en activo.</p></div>
    <div class="card course">{ico('escudo')}<span class="chip">Tecnología</span><h3>Verifactu</h3><p>Qué cambia en la facturación, a quién afecta y cómo adaptarse sin cambiar de programa.</p></div>
  </div>
  <div class="card inv" style="margin-top:7mm; display:flex; gap:6mm; align-items:center">
    {ico('libro')}
    <div><h3 style="font-size:12.5pt; margin-bottom:1mm">¿Necesitas otro curso?</h3>
    <p style="margin:0">Atención al cliente, ventas, los programas de tu empresa, ciberseguridad… Nos cuentas qué le falta a tu equipo y lo preparamos.</p></div>
  </div>
  {foot(FD, 3)}
</section>

<section class="page soft">
  {top(MD, '03 · El aula online')}
  <span class="eyebrow">El aula · móvil y ordenador</span>
  <h2>El curso, en el bolsillo.<br><em>Cuando le viene bien a cada uno.</em></h2>
  <p class="lead">Cada trabajador entra desde el navegador de su móvil o de su ordenador, sin instalar nada, y sigue
  justo donde lo dejó. Al terminar, prueba final y diploma al momento.</p>
  <div style="display:flex; justify-content:space-between; margin-top:8mm">
    {phone('m-panel.png', '<b>Su panel.</b> Cursos en marcha, diplomas y horas de formación acumuladas.')}
    {phone('m-leccion.png', '<b>Lecciones cortas en vídeo.</b> Para verlas en el descanso o en el tren.')}
    {phone('m-aprobado.png', '<b>¡Aprobado!</b> Prueba final corregida al momento y diploma listo.')}
  </div>
  <div class="grid3" style="margin-top:8mm">
    <div class="card"><h3 style="font-size:11pt">Vídeo, documentos y tests</h3><p class="muted small" style="margin:0">En cada lección, para aprender y comprobar lo aprendido.</p></div>
    <div class="card"><h3 style="font-size:11pt">Con el formador al lado</h3><p class="muted small" style="margin:0">El alumno pregunta desde la propia lección y recibe respuesta.</p></div>
    <div class="card"><h3 style="font-size:11pt">También presencial</h3><p class="muted small" style="margin:0">El aula complementa las sesiones en tu empresa cuando aportan.</p></div>
  </div>
  {foot(FD, 4)}
</section>

<section class="page">
  {top(MD, '04 · Para ti')}
  <span class="eyebrow">El seguimiento</span>
  <h2>Sabes quién ha hecho qué,<br><em>sin preguntar a nadie.</em></h2>
  <p class="lead">Por cada curso: alumnos, aprobados y tiempo dedicado. Por cada persona: avance, conexiones, horas y nota.</p>
  <div style="margin-top:6mm">{browser('seguimiento.jpg', 'Seguimiento del curso', 78)}</div>
  <div style="display:flex; gap:8mm; margin-top:7mm; align-items:flex-start">
    {phone('m-diploma-pdf.png', '<b>Diploma en PDF</b>, con horas lectivas y número de verificación.', 40)}
    <div style="flex:1; padding-top:1mm">
      <div class="feature"><span class="n">1</span><div><h3>Avance en directo</h3><p>Quién va al día, quién se ha quedado atrás y quién ya ha terminado.</p></div></div>
      <div class="feature"><span class="n">2</span><div><h3>Sin apuntar nada</h3><p>Conexiones y horas se registran solas mientras cada uno estudia.</p></div></div>
      <div class="feature"><span class="n">3</span><div><h3>Diplomas que se pueden comprobar</h3><p>Cualquiera puede verificar en el aula que un diploma es auténtico.</p></div></div>
      <div class="feature"><span class="n">4</span><div><h3>Tus datos, en Europa</h3><p>El aula y sus datos se alojan en servidores de la Unión Europea.</p></div></div>
    </div>
  </div>
  {foot(FD, 5)}
</section>

<section class="page dark">
  {top('<span style="color:#fff">Daniel Granell</span> <span style="color:rgba(255,255,255,.6)">· Formación para empresas</span>', '05 · Cómo empezamos')}
  <span class="eyebrow">Quién está detrás</span>
  <h2>La experiencia de la empresa<br><em>y la de la tecnología.</em></h2>
  <div class="grid2" style="margin-top:8mm">
    <div class="card"><h3>Daniel Granell</h3><p>Treinta años en banca, casi diez como comercial de empresas, y formador de finanzas,
    contabilidad y fiscalidad. Da los cursos de gestión y te acompaña de principio a fin.</p></div>
    <div class="card"><h3>Codeintime</h3><p>Empresa de desarrollo de software e inteligencia artificial con equipo técnico en
    España. Sus programadores y especialistas dan los cursos técnicos y mantienen el aula.</p></div>
  </div>
  <div class="divider" style="background:rgba(255,255,255,.15)"></div>
  <h3 style="font-size:15pt; margin-bottom:6mm">Cómo empezamos</h3>
  <div class="feature"><span class="n">1</span><div><h3>Una conversación</h3><p>Nos cuentas qué necesita tu equipo y cuánta gente se formaría.</p></div></div>
  <div class="feature"><span class="n">2</span><div><h3>Una propuesta a medida</h3><p>Cursos, formato (presencial u online), fechas y quién los da.</p></div></div>
  <div class="feature"><span class="n">3</span><div><h3>Tu equipo, formándose</h3><p>Cada uno entra en el aula con su usuario y tú sigues su avance desde el primer día.</p></div></div>
  <div class="card" style="margin-top:8mm; display:flex; justify-content:space-between; align-items:center">
    <div><h3 style="margin:0 0 1mm">Hablemos</h3><p style="margin:0">Daniel Granell · danielosky68@gmail.com · 607 665 074</p></div>
    <img class="logo-img" src="{LOGO.as_uri()}" alt="Codeintime">
  </div>
  {foot(FD, 6)}
</section>
"""

# ------------------------------------------------------------------ Cómo organizar la formación (para Daniel)
MO = 'Formación <span>· Daniel Granell y Codeintime</span>'
FO = 'Cómo organizamos la formación · Daniel Granell y Codeintime'
ORGANIZAR = portada(
    'Formación <span style="font-weight:500; color:#CDE3F3">Daniel Granell y Codeintime</span>',
    'Para Daniel', 'Tu plataforma de formación. <em>Tu siguiente paso.</em>',
    'Aquí no eres un comercial que vende una herramienta nuestra: somos socios de la misma plataforma. Es un producto que '
    'llevamos juntos para vender cursos. Tú buscas las empresas y das los cursos que quieras; nosotros mantenemos la '
    'plataforma y ponemos formadores para todo lo técnico.',
    'seguimiento.jpg', 'Tu plataforma · Seguimiento', 'm-panel.png',
    'Documento para Daniel Granell', 'Octubre de 2026') + f"""
<section class="page">
  {top(MO, '01 · Tu siguiente paso')}
  <span class="eyebrow">Tu siguiente paso</span>
  <h2>De dar cursos sueltos<br><em>a tener tu propia línea de formación.</em></h2>
  <p class="lead">Hoy das cursos cuando una academia o una empresa te llama. Con la plataforma eres tú quien ofrece la
  formación, a más empresas y con un catálogo mucho más amplio que el tuyo solo.</p>
  <div class="grid2" style="margin-top:8mm">
    <div class="card">{ico('gente')}<h3>Más clientes</h3><ul class="check small">
      <li>Tus cursos online llegan a empresas de toda España, no solo a las que puedes visitar.</li>
      <li>Cada empresa vuelve: gente nueva, programas nuevos, cursos nuevos cada año.</li>
      <li>Con nuestros cursos técnicos ofreces a cada empresa todo lo que necesita.</li></ul></div>
    <div class="card inv">{ico('sube')}<h3>Más ingresos con las mismas horas</h3><ul class="check small">
      <li>Un curso que grabas una vez se vende muchas veces, a cualquier hora.</li>
      <li>Dejas de depender de que te llamen: tú ofreces la formación.</li>
      <li>Cada curso es la puerta a proyectos, de los que también te llevas tu parte.</li></ul></div>
    <div class="card inv">{ico('estrella')}<h3>Tu imagen</h3><ul class="check small">
      <li>Te presentas como formador con plataforma propia, al nivel de una academia.</li>
      <li>Aula online, seguimiento de cada alumno y diplomas verificables: confianza para cualquier empresa.</li></ul></div>
    <div class="card">{ico('mega')}<h3>Publicidad y material</h3><ul class="check small">
      <li>Tienes ya el dossier para las empresas, los vídeos de la plataforma y los puntos de dolor.</li>
      <li>Cada curso con una empresa es un caso que puedes contar en el siguiente.</li></ul></div>
  </div>
  {foot(FO, 2)}
</section>

<section class="page soft">
  {top(MO, '02 · Qué cursos')}
  <span class="eyebrow">Qué cursos puedes ofrecer</span>
  <h2>Cualquiera.<br><em>Entre los dos, lo cubrimos todo.</em></h2>
  <p class="lead">No hay catálogo cerrado. Si una empresa necesita un curso, lo das tú o lo damos nosotros.</p>
  <div class="grid2" style="margin-top:8mm">
    <div class="card tint"><span class="chip">Los tuyos</span><h3 style="margin-top:3mm">Gestión y empresa</h3><ul class="check small" style="margin-top:3mm">
      <li>Finanzas, contabilidad y fiscalidad</li><li>Administración y gestión de la empresa</li>
      <li>Ofimática: Excel, Word, Office</li><li>Ventas, atención al cliente y habilidades comerciales</li>
      <li>Cualquier materia que domines o que te pidan y sepas dar</li></ul></div>
    <div class="card inv"><span class="chip" style="background:rgba(255,255,255,.1); color:var(--hi)">Los nuestros</span><h3 style="margin-top:3mm">Tecnología e IA</h3><ul class="check small" style="margin-top:3mm">
      <li>Programación, desde lo básico hasta equipos técnicos</li><li>Aprender a trabajar con IA: escribir, analizar, automatizar</li>
      <li>Tecnología para pymes: datos, ciberseguridad, la nube</li><li>Verifactu y facturación electrónica</li>
      <li>Uso de los programas y herramientas de cada empresa</li></ul></div>
  </div>
  <h3 style="font-size:14pt; margin:9mm 0 5mm">Quién hace qué</h3>
  <div class="grid2">
    <div class="card"><h3>Tú</h3><ul class="check small">
      <li>Buscas empresas, gestorías, asociaciones y colegios profesionales que quieran formar a su gente.</li>
      <li>Cierras cada curso: tema, fechas y número de alumnos.</li>
      <li>Das los cursos que sean tuyos, en presencial o en la plataforma.</li>
      <li>Detectas en cada curso qué empresas necesitan algo más.</li></ul></div>
    <div class="card"><h3>Codeintime</h3><ul class="check small">
      <li>La plataforma funcionando: aula online, seguimiento, exámenes y diplomas.</li>
      <li>Los formadores técnicos: programadores y especialistas en tecnología e IA.</li>
      <li>El contenido técnico y las demostraciones en directo.</li>
      <li>La propuesta de cada curso, en 48 horas desde que nos lo pasas.</li></ul></div>
  </div>
  {foot(FO, 3)}
</section>

<section class="page">
  {top(MO, '03 · Cómo funciona')}
  <span class="eyebrow">Paso a paso</span>
  <h2>Del interés de una empresa<br><em>al curso en marcha.</em></h2>
  <div style="display:flex; gap:9mm; margin-top:8mm; align-items:flex-start">
    <div style="flex:1">
      <div class="feature"><span class="n">1</span><div><h3>Encuentras la necesidad</h3><p>Una empresa quiere formar a su equipo en algo concreto.</p></div></div>
      <div class="feature"><span class="n">2</span><div><h3>Decidimos quién lo da</h3><p>Si es tuyo, lo preparas tú. Si es técnico, nos pasas el tema, los alumnos y la fecha.</p></div></div>
      <div class="feature"><span class="n">3</span><div><h3>Preparamos la propuesta</h3><p>Quién lo da, formato (presencial u online) y duración.</p></div></div>
      <div class="feature"><span class="n">4</span><div><h3>Se da el curso</h3><p>En la plataforma, con el seguimiento de cada alumno y su diploma.</p></div></div>
      <div class="feature"><span class="n">5</span><div><h3>Después, los proyectos</h3><p>A la empresa que lo pida se le ofrece una reunión para ver qué podría automatizar.</p></div></div>
    </div>
    {phone('m-prueba.png', '<b>Prueba final</b> corregida al momento: el alumno sabe su nota y la empresa también.', 50)}
  </div>
  <div class="grid2" style="margin-top:6mm">
    <div class="card inv">{ico('euro')}<h3>Lo que ganas</h3><p>El 30 % de cada trabajo que cierres: también de los cursos que demos
    nosotros y de los proyectos que salgan de ellos. Te lo pagamos entero con el primer pago del cliente.</p></div>
    <div class="card tint">{ico('chispa')}<h3>Por dónde empezar</h3><p>Un curso de Verifactu para empresarios o para los clientes de
    una gestoría: les obliga, se explica en una tarde y lleva directamente a adaptar su facturación.</p></div>
  </div>
  {foot(FO, 4)}
</section>
"""

# ------------------------------------------------------------------ Puntos de dolor (para Daniel)
DOLORES = [
    ('No hay tiempo para sacar a la gente del puesto', '«No puedo tener a medio equipo una mañana en un aula.»',
     'La formación se queda siempre para más adelante porque parar el trabajo cuesta más que el curso.',
     'Cada trabajador hace el curso online cuando le viene bien, desde el móvil o el ordenador. Lo presencial, solo cuando aporta.'),
    ('No saber si la formación ha servido', '«Mandamos a la gente a un curso y no sabemos ni si lo terminó.»',
     'La empresa paga la formación, pero nadie comprueba quién la ha hecho, cuánto tiempo le ha dedicado ni qué ha aprendido.',
     'En el aula se ve el avance, las horas y la nota de cada persona, y cada uno tiene su diploma al terminar.'),
    ('Un proveedor distinto para cada curso', '«Para Excel uno, para la IA otro y para contabilidad otro.»',
     'Cada formación es buscar, comparar y coordinar con alguien nuevo.',
     'Un solo interlocutor para cualquier curso: los tuyos y los técnicos de nuestros especialistas, en la misma aula.'),
    ('Formar otra vez a cada persona que entra', '«Cada vez que entra alguien nuevo, hay que explicárselo todo desde cero.»',
     'Las mismas explicaciones se repiten con cada incorporación y quitan horas a quien las da.',
     'El curso se graba una vez y cada persona nueva lo hace a su ritmo, con su seguimiento y su diploma.'),
    ('Verifactu y la IA: nadie se lo ha explicado', '«Sé que me afecta, pero no sé qué tengo que hacer.»',
     'El empresario tiene que adaptar su facturación a Verifactu y oye hablar de IA a diario, pero no tiene a quién preguntar sin que le intenten vender algo.',
     'Un curso corto y práctico, dado por especialistas, con ejemplos de su sector. Y quien después quiere aplicarlo, ya sabe a quién llamar.'),
    ('Las finanzas, en manos de la gestoría', '«Las cuentas me las lleva la gestoría; yo miro el banco.»',
     'Muchos empresarios de pyme deciden sin leer sus propios números y llegan a la reunión con el banco sin preparar.',
     'Tu curso de finanzas para la empresa: leer las cuentas, la tesorería y cómo negociar con el banco, explicado por alguien que ha estado treinta años al otro lado de la mesa.'),
]
PREGUNTAS = [
    '¿Cuánta formación dais al año a vuestro equipo? ¿Con quién?',
    '¿Qué le falta a vuestra gente: gestión, Verifactu, ofimática, programas, IA?',
    '¿Os resulta difícil sacar a la gente del puesto para formarla?',
    '¿Cómo formáis a las personas que entran nuevas?',
    '¿Quién decide la formación en la empresa?',
]
DONDE = [
    ('Pymes de 10 a 249 trabajadores', 'Tienen equipo que formar y nadie que se encargue de ello.'),
    ('Gestorías y asesorías', 'Pueden ofrecer tus cursos a sus clientes.'),
    ('Asociaciones y colegios profesionales', 'Formación para sus socios, con un catálogo propio.'),
    ('Polígonos y empresas con turnos', 'El aula online les evita sacar a la gente del puesto.'),
]

CSS_DOLOR = """
@page { size: A4; margin: 15mm 15mm 14mm; }
.hero { background: var(--dark-bg); color: #fff; border-radius: 5mm; padding: 8mm 10mm 7.5mm; margin-bottom: 5mm; }
.brandrow { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6mm; }
.tag { font-size: 7.4pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: rgba(255,255,255,.6); }
.hero h1 { font-size: 21pt; line-height: 1.12; font-weight: 800; margin: 3.5mm 0 3mm; }
.hero h1 em { color: var(--hi); font-style: normal; }
.hero .lead { font-size: 10.4pt; color: rgba(255,255,255,.78); }
.hero .eyebrow { color: var(--hi); background: rgba(255,255,255,.07); border-color: rgba(255,255,255,.2); }
.h2 { font-family: 'Plus Jakarta Sans'; font-size: 13.5pt; font-weight: 800; margin: 5.2mm 0 2.6mm; display: flex; align-items: center; gap: 2.5mm; break-after: avoid; }
.h2 .n { display: inline-grid; place-items: center; width: 6.5mm; height: 6.5mm; border-radius: 50%; background: var(--p); color: #fff; font: 700 8.5pt Inter, sans-serif; }
.h2 .sub { font: 500 8.6pt Inter, sans-serif; color: var(--muted); margin-left: auto; }
.dolor { border: .3mm solid var(--line); border-radius: 3.5mm; margin-bottom: 2.6mm; break-inside: avoid; overflow: hidden; }
.dolor .cab { display: flex; gap: 3mm; align-items: baseline; padding: 2.8mm 4mm 2.2mm; background: var(--t2); border-bottom: .3mm solid var(--line); }
.dolor .cab .k { flex: none; font: 800 9pt Inter, sans-serif; color: #fff; background: var(--p); border-radius: 1.6mm; padding: .4mm 1.8mm; }
.dolor .cab h3 { font-size: 10.6pt; margin: 0; }
.dolor .voz { font-style: italic; color: var(--p2); font-weight: 500; padding: 2.2mm 4mm 0; margin: 0; font-size: 9.3pt; }
.dolor .filas { display: grid; grid-template-columns: 1fr 1fr; gap: 0 5mm; padding: 1.8mm 4mm 2.6mm; }
.dolor .lbl { font-size: 6.9pt; font-weight: 800; text-transform: uppercase; letter-spacing: .12em; margin-bottom: .6mm; }
.dolor .pasa .lbl { color: #B42318; }
.dolor .ofreces .lbl { color: #15803D; }
.dolor p { font-size: 8.8pt; margin: 0; }
.box { border: .3mm solid var(--line); border-radius: 3.5mm; padding: 3.5mm 4mm; break-inside: avoid; }
ol.preg { padding-left: 5mm; } ol.preg li { margin-bottom: 1.4mm; font-size: 9.3pt; }
.donde h3 { font-size: 10pt; margin-bottom: .6mm; } .donde p { font-size: 8.8pt; color: var(--muted); margin: 0; }
"""


def puntos_dolor():
    bloques = ''.join(
        f'<div class="dolor"><div class="cab"><span class="k">{i}</span><h3>{t}</h3></div><p class="voz">{voz}</p>'
        f'<div class="filas"><div class="pasa"><div class="lbl">Lo que pasa</div><p>{pasa}</p></div>'
        f'<div class="ofreces"><div class="lbl">Qué le ofreces</div><p>{ofrece}</p></div></div></div>'
        for i, (t, voz, pasa, ofrece) in enumerate(DOLORES, 1))
    donde = ''.join(f'<div class="box donde"><h3>{t}</h3><p>{d}</p></div>' for t, d in DONDE)
    return f"""
<section class="hero"><div class="brandrow"><span class="display" style="font-size:13pt; font-weight:800">Formación
<span style="font-weight:500; color:#CDE3F3">Daniel Granell y Codeintime</span></span><span class="tag">Guía para Daniel</span></div>
<span class="eyebrow">Puntos de dolor</span>
<h1>Qué le duele a una empresa con la formación<br><em>y qué curso le ofreces.</em></h1>
<p class="lead">Para que vendas cursos, no la plataforma. La plataforma es el producto que llevamos juntos: el aula donde se
dan los cursos, los tuyos y los nuestros. A la empresa le hablas de lo que le pasa a su equipo.</p></section>
<div class="h2"><span class="n">1</span>Los 6 puntos de dolor<span class="sub">en sus palabras · lo que pasa · qué le ofreces</span></div>
{bloques}
<div class="h2"><span class="n">2</span>Dónde buscar</div>
<div class="grid2" style="gap:3mm">{donde}</div>
<div class="h2"><span class="n">3</span>Preguntas para abrir la conversación<span class="sub">primera reunión: pregunta y escucha</span></div>
<div class="box"><ol class="preg">{''.join(f'<li>{p}</li>' for p in PREGUNTAS)}</ol></div>
"""


FUENTES_WEB = ('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800'
               '&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">')
DOCS = {
    'Como-organizar-la-formacion.pdf': ('@page { size: A4; margin: 0; }', ORGANIZAR),
    'Formacion - Dossier comercial.pdf': ('@page { size: A4; margin: 0; }', DOSSIER),
    'Formacion - Puntos de dolor.pdf': (CSS_DOLOR, puntos_dolor()),
}

SALIDA.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for nombre, (pagina, cuerpo) in DOCS.items():
        src = pathlib.Path(tmp) / 'doc.html'
        src.write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8">{FUENTES_WEB}'
                       f'<style>{CSS}{pagina}</style></head><body>{cuerpo}</body></html>')
        out = SALIDA / nombre
        subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files',
                        '--virtual-time-budget=15000', f'--print-to-pdf={out}', src.as_uri()], check=True, capture_output=True)
        print('OK', out)
