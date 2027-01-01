"""Genera Comerciales/Guia-CTO.pdf: todo el material de los comerciales resumido para Christian.

Uso: python3 scripts/generar_guia.py
Qué hay en cada carpeta y PDF, cada comercial con sus sectores y productos, y una ficha por
herramienta: qué es, cómo se enseña, tecnología, dónde está el código, qué no hace y precio.
Precios: PRECIOS de herramientas.py (sale de empresa/marketing/precios-orientativos-productos-oct-2026.md).
"""
import html, os, subprocess, tempfile

from datos_sectores import MAPA
from herramientas import TOOLS, PRECIOS, carpetas

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)

fuente = open(os.path.join(AQUI, 'generar_resumen.py')).read()
ns = {'__file__': os.path.join(AQUI, 'generar_resumen.py')}
exec(fuente[:fuente.index('from datos_sectores import MAPA')], ns)
PERFIL = {c['carpeta']: c for c in ns['C']}

# Ficha técnica: (para quién, demo en 3 pasos, tecnología, código, qué no hace / avisos)
FICHA = {
    'Enlace-Fiscal': ('Industriales y distribuidores con ERP a medida o antiguo (AS/400, Access, Delphi, Clipper); gestorías como prescriptoras',
                      'Diagnóstico de 48 h con informe PDF → conexión del ERP con el mapeador → registro Verifactu con QR → factura electrónica B2B con estados → cartera de la gestoría',
                      'Fastify + React (Salt DS) + PostgreSQL + servicio fiscal PHP (nucleo-fiscal)', 'projects/codeintime/sectores/transversal/enlace-fiscal (repo codeintimes/enlace-fiscal)',
                      'El envío real a la AEAT se activa con el primer cliente, tras probar en su entorno de pruebas con su certificado. Productor de la declaración responsable por decidir (SL o LLC).'),
    'Inspecheck': ('Industria, alquiladoras, obra, mudanzas, tiendas, distribuidores',
                   'Inspector en el móvil: checklist, defecto con foto → cuadro de mando → informe al cliente en un clic',
                   'NestJS + Angular 20 + MongoDB', 'projects/codeintime/sectores/construccion-inmobiliaria/inspecheck',
                   'Informe Excel con etiquetas en inglés. Nunca decir Arrow ni Aktrion.'),
    'Inspecheck-Auto': ('Concesionarios y talleres',
                        'Entrada del coche → inspección con fotos → el cliente aprueba el presupuesto en el móvil → factura',
                        'NestJS + Angular + BullMQ (código de Aktrion, otra marca)', 'projects/codeintime/sectores/automocion/inspecheck-auto (copia de aktrion/arrowauto)',
                        'La factura solo suma bien con una línea. Nunca decir ArrowAuto ni Aktrion.'),
    'Synchronex': ('Empresas de 20-300 trabajadores con turnos, centros u obra',
                   'Fichaje desde el móvil → cuadrante del equipo → expediente y vacaciones',
                   'Node + React (monorepo pnpm, código de Aktrion, otra marca)', 'projects/codeintime/sectores/rrhh/synchronex (copia de aktrion/rrhh)',
                   'No aprueba vacaciones ni planifica turnos. Nunca decir Aktrion.'),
    'Contalia': ('Empresas con más de 100 facturas/mes y gestorías',
                 'La factura llega al buzón → la IA la lee y valida sumas, IVA y CIF → se aprueba y pasa a A3',
                 'NestJS + React + workers (A3, alertas) + LLM', 'projects/codeintime/sectores/asesorias-contabilidad/aqo',
                 'Es la app de Aqo con otra marca. Solo conecta con A3. En la demo la lectura iba precargada.'),
    'Sensobox': ('Pymes de 10-200 empleados que viven en Excel (producción, talleres)',
                 'La oficina crea la orden → el taller apunta avance desde el móvil → merma y tiempos salen solos',
                 'NestJS + React (CRA) + MongoDB; despliegue AWS documentado', 'projects/codeintime/sectores/industria-manufactura/sensobox',
                 'Base para «sin Excels»: cada cliente es un proyecto a medida por fases.'),
    'Formacion': ('Academias, formadores y empresas con crédito FUNDAE',
                  'Catálogo y compra → el alumno hace el curso en el móvil → seguimiento y pack FUNDAE para la gestoría',
                  'NestJS 11 + Prisma + PostgreSQL / React + Vite', 'projects/codeintime/sectores/educacion-formacion/conectian-formacion',
                  'La empresa no matricula sola a su plantilla; el pago es simulado. Lleva marca Conectian.'),
    'Cesto': ('Ejemplo para retail y hostelería',
              'El restaurante pide a varios proveedores en un carrito → el proveedor acepta, prepara y entrega → factura sola',
              'NestJS + Angular + PostgreSQL', 'projects/codeintime/sectores/retail-comercio/cesto-ai/codigo',
              'Es el proyecto de un cliente (Patrick Holm): se enseña como ejemplo de lo que hacemos.'),
    'Portal-Doc': ('Clínicas (dental, fisio, estética)',
                   'La clínica ve a quién toca responder → el paciente sigue su tratamiento en el móvil → informes',
                   'NestJS + Angular', 'projects/codeintime/sectores/salud-clinicas/portal-doc/repo',
                   'Proyecto con Marcel: confirmar con él antes de enseñarlo.'),
    'Sentia': ('Psicólogos y centros de salud mental',
               'El paciente escribe entre sesiones → la psicóloga recibe un resumen antes de la sesión',
               'FastAPI + PostgreSQL + Redis + Neo4j / Angular 20 + LLM', 'projects/codeintime/sectores/salud-clinicas/sentia',
               'No sustituye a la psicóloga. No repetir ISO 27001, HIPAA ni «+10.000 usuarios».'),
    'Llamadas': ('Clínicas',
                 'La IA coge el teléfono → informe con motivo, alergias y riesgo → la clínica lo confirma por la mañana',
                 'Next.js 16 + Convex + Vapi/LiveKit (voz) + Clerk', 'projects/codeintime/sectores/salud-clinicas/llamadas/llamadas',
                 'Aún no hace llamadas reales (faltan Vapi y Zadarma). Coste por minuto de voz.'),
    'Archivo': ('Asesorías y pymes con mucha documentación interna',
                'Pregunta del empleado → respuesta con sus fuentes → vista «Hoy» con plazos y acuerdos',
                'Python + LiteLLM (varios LLM) + PostgreSQL, en el servidor del cliente', 'projects/codeintime/sectores/transversal/cerebro',
                'Cada pregunta envía al LLM los trozos que usa: no prometer anonimización. Sin login por usuario.'),
    'Advisa': ('Asesores financieros (EAF), gestoras, family offices',
               'Cartera del cliente → análisis de rentabilidad y riesgo → propuesta e informe PDF con su marca',
               'Express + MongoDB + AngularJS', 'projects/codeintime/sectores/banca-seguros/banca/advisa',
               'Código de origen Allfunds: no dar acceso al código. Solo traducido de verdad al español.'),
    'Test-MiFID': ('Asesores y entidades sujetos a MiFID II',
                   'Cuestionario → perfil calculado → documento para firmar e histórico',
                   'Módulo de Advisa', 'projects/codeintime/sectores/banca-seguros/banca/advisa', 'Igual que Advisa.'),
    'Informe-de-costes': ('Asesores y entidades sujetos a MiFID II',
                          'Contrato → costes y gastos del año → informe ex post en PDF',
                          'Módulo de Advisa', 'projects/codeintime/sectores/banca-seguros/banca/advisa', 'Igual que Advisa.'),
    'Compilo': ('Distribuidores de fondos',
                'Datos de la suscripción → boleta de cada gestora rellena sola → lista para firmar',
                'Express + React (API)', 'projects/codeintime/sectores/banca-seguros/banca/compilo',
                'Solo tiene boletas italianas configuradas.'),
    'Fondia': ('Plataformas y asesores que necesitan datos de fondos',
               'Catálogo de fondos → precio, riesgo y composición → todo por API en JSON',
               'Express + MongoDB', 'projects/codeintime/sectores/banca-seguros/banca/fondia', 'Código de origen Allfunds.'),
}

CSS = """
@page { size: A4; margin: 13mm 14mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans', 'DejaVu Sans', sans-serif; font-size: 9pt; color: #1d2733; margin: 0; line-height: 1.36; }
h1 { font-size: 24pt; color: #0E72B2; margin: 0 0 2px; }
.sub { color: #5b6875; margin-bottom: 10px; }
h2 { font-size: 13pt; color: #0E72B2; border-bottom: 2px solid #0E72B2; padding-bottom: 3px; margin: 14px 0 7px; }
h2.salto { page-break-before: always; }
table { width: 100%; border-collapse: collapse; margin-bottom: 6px; }
th { background: #0E72B2; color: #fff; text-align: left; padding: 4px 6px; font-size: 8.6pt; }
td { padding: 3.5px 6px; border-bottom: 1px solid #e1e8ee; vertical-align: top; font-size: 8.6pt; }
tr { break-inside: avoid; }
.com { border: 1.2px solid #cfdae4; border-radius: 6px; padding: 6px 9px; margin-bottom: 7px; break-inside: avoid; }
.com b.n { color: #0E72B2; font-size: 10.5pt; }
.ficha { border: 1.2px solid #cfdae4; border-radius: 6px; margin-bottom: 7px; break-inside: avoid; }
.ficha .t { background: #eef4f9; padding: 4px 9px; font-weight: 700; color: #0E72B2; font-size: 10pt; display: flex; justify-content: space-between; }
.ficha .t span { color: #1d2733; font-weight: 600; font-size: 9pt; }
.ficha dl { display: grid; grid-template-columns: 24mm 1fr; margin: 0; padding: 4px 9px 5px; gap: 1px 6px; }
.ficha dt { color: #5b6875; font-weight: 600; }
.ficha dd { margin: 0; }
.nota { background: #fff7e6; border-left: 4px solid #d99a00; padding: 6px 10px; margin: 6px 0; }
"""


def e(t): return html.escape(str(t))


def precio_corto(h):
    p = PRECIOS.get(h)
    return f"{p['implantacion']} · {p['cuota']}" if p else 'Pendiente'


def documento():
    filas_archivos = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in [
        ('Guia-CTO.pdf', 'Este documento: todo resumido.'),
        ('Todos/<Idioma>/<herramienta>/', 'Todas las herramientas, una carpeta por idioma (Español, English, Deutsch, Français, Italiano): vídeo de PC, vídeo de móvil, dossier comercial en PDF (el que se enseña al cliente, con precio) y puntos de dolor.'),
        ('Todos-Sectores/<Sector>/<herramienta>/', 'Lo mismo que Todos/Español, ordenado por sector: entras en un sector y ves qué herramientas le vendemos.'),
        ('Agentes/<Comercial>/Descripcion-<nombre>.pdf', 'Una hoja: quién es, sus sectores y qué herramienta le toca en cada uno. Se le puede enseñar.'),
        ('Agentes/<Comercial>/Como-vender-<nombre>.pdf', 'Su manual (20-25 págs.): cómo trabajamos, ficha de cada sector y de cada herramienta, objeciones.'),
        ('Agentes/<Comercial>/Resumen-<nombre>.pdf', 'USO INTERNO: valoración y apuntes de la entrevista. No se le envía.'),
        ('Agentes/<Comercial>/<Sector>/<herramienta>/', 'Lo mismo que en Todos/Español, solo con las herramientas de ese sector.'),
        ('scripts/', 'Los scripts que generan todo lo anterior (ver LEEME.md).'),
    ])
    comerciales = ''
    for carpeta, sectores in MAPA.items():
        c = PERFIL[carpeta]
        lineas = []
        for sector, hs in sectores:
            hh = []
            for etiqueta, _ in hs:
                hh += carpetas(sector, etiqueta) or [etiqueta]
            lineas.append(f'<li><b>{e(sector)}</b>: {e(", ".join(dict.fromkeys(hh)))}</li>')
        comerciales += (f'<div class="com"><b class="n">{e(c["nombre"])}</b> · {e(c["lugar"])}'
                        f'<ul style="margin:3px 0 0;padding-left:16px">{"".join(lineas)}</ul></div>')
    tabla_precios = ''.join(
        f'<tr><td><b>{e(h)}</b></td><td>{e(PRECIOS[h]["implantacion"]) if h in PRECIOS else "—"}</td>'
        f'<td>{e(PRECIOS[h]["cuota"]) if h in PRECIOS else "—"}</td><td>{e(PRECIOS[h].get("horas", "—"))}</td><td>{e(PRECIOS[h].get("uso", "—"))}</td>'
        f'<td>{e(PRECIOS[h].get("italia", "—"))}</td><td>{e(PRECIOS[h].get("coste", "—")) if h in PRECIOS else "—"}</td></tr>'
        for h in TOOLS)
    fichas = ''.join(
        f'<div class="ficha"><div class="t">{e(h)}<span>{e(precio_corto(h))}</span></div><dl>'
        f'<dt>Qué es</dt><dd>{e(TOOLS[h][0])}</dd><dt>Para quién</dt><dd>{e(f[0])}</dd>'
        f'<dt>Demo</dt><dd>{e(f[1])}</dd><dt>Tecnología</dt><dd>{e(f[2])}</dd>'
        f'<dt>Código</dt><dd>{e(f[3])}</dd><dt>Ojo</dt><dd>{e(f[4])}</dd></dl></div>'
        for h, f in FICHA.items())
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Guía de comerciales y herramientas</h1>
<div class="sub">Codeintime · para Christian (CTO) · uso interno · octubre de 2026</div>
<p>Cinco comerciales autónomos, a comisión (30 % de cada proyecto, cobrado con el primer pago del cliente). Ellos abren la
puerta y detectan la necesidad; <b>la solución técnica, el alcance y el precio cerrado los ponemos nosotros</b>, normalmente en
una segunda reunión contigo. Esta guía es para que puedas explicar cada herramienta en esa reunión.</p>
<h2>Qué hay en la carpeta Comerciales</h2>
<table><tr><th style="width:34%">Archivo o carpeta</th><th>Qué es</th></tr>{filas_archivos}</table>
<h2>Comerciales, sectores y qué se les enseña</h2>{comerciales}
<div class="nota">Chatbots no tiene app propia: se enseñan Llamadas y Archivo como ejemplo. Verifactu se enseña con
Enlace Fiscal (Verifactu y factura electrónica para el ERP propio del cliente). Portal Doc y Sentia no son del sector de ningún comercial: están en Todos/Español.</div>
<h2>Precios orientativos (sin IVA)</h2>
<table><tr><th>Herramienta</th><th>Implantación</th><th>Cuota mensual</th><th>Horas incl.</th><th>Uso incluido</th><th>Italia</th><th>Coste AWS + IA/mes</th></tr>{tabla_precios}</table>
<p style="color:#5b6875">La cuota incluye alojamiento en AWS, copias, monitorización, actualizaciones y las horas de soporte indicadas. Hora extra: España 75 €/h (urgencias 110 €/h); Italia 85 €/h (urgencias 120 €/h). Lorenzo lleva en sus carpetas los dossieres con precios de España e Italia; Manuel, con precios de Ecuador en dólares. Detalle, competencia y
fuentes: empresa/marketing/precios-orientativos-productos-oct-2026.md. Ninguna venta se cierra sin el visto bueno de Rafa.</p>
<h2 class="salto">Ficha de cada herramienta</h2>{fichas}
</body></html>"""


with tempfile.TemporaryDirectory() as tmp:
    src = os.path.join(tmp, 'guia.html')
    with open(src, 'w') as f:
        f.write(documento())
    with open(os.path.join(BASE, 'Guia-CTO.html'), 'w') as f:
        f.write(documento())
    out = os.path.join(BASE, 'Guia-CTO.pdf')
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={out}', 'file://' + src], check=True, capture_output=True)
    print('OK', out)
