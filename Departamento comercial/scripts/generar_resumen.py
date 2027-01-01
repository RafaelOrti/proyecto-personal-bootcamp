"""Genera Resumen-<carpeta>.pdf (una hoja) en la carpeta de cada comercial.

Uso: python3 generar_resumen.py
Los datos salen de empresa/canal/comerciales/ (preparación, CV, entrevistas) y de
Herramientas-por-comercial.md. Si cambia algo, se edita aquí y se vuelve a ejecutar.
"""
import html, os, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)  # Comerciales/ (los scripts viven en Comerciales/scripts/)

C = [
    dict(
        carpeta='Lorenzo-Morbiani', nombre='Lorenzo Morbiani', valor='bueno',
        lugar='Barcelona · autónomo · solo comisión (30 %)',
        sectores=['Automoción', 'Mudanzas', 'Retail'],
        perfil=[
            'Más de 5 años vendiendo software (SaaS, AdTech, MarTech) a empresas, de la prospección al cierre.',
            'Abre mercados desde cero: en Garritz montó el mercado español y cerró unos 500.000 € el primer año.',
            'Vende proyectos de 5.000 a 50.000 € a directores de marketing y de medios.',
            'Italiano nativo, español e inglés profesional; catalán y francés. Podría abrir Italia.',
        ],
        atencion=['Inspecheck', 'RRHH', '«Sin Excels»', 'Facturas automáticas', 'Chatbots', 'Cesto AI'],
        atencion_nota='Inspecheck para automoción y también para mudanzas (estado de los muebles antes y después, con fotos y firma: menos reclamaciones por daños); RRHH para automoción; «sin Excels» y chatbots para mudanzas (llevan todo en Excel y presupuestan por teléfono); Cesto y «sin Excels» para retail. En la entrevista apuntó Excel y facturas (contabilidad): «sin Excels» y facturas automáticas en sus tres sectores.',
        trabajar=[
            'Sabe de tecnología: puede llevar la primera conversación técnica; nosotros confirmamos alcance y precio en 48 h.',
            'Dijo que puede llamar a 100 empresas esta semana.',
            'Sigue en Garritz: hay que ver cuántas horas le quedan.',
            'Pide contrato de freelance. Quiere un fijo más adelante: tras 2-3 meses de prueba, si funciona.',
        ],
        entrevista=['Sectores que nombró: automoción, retail y mudanzas (pierden mucho tiempo y lo llevan en Excel); ve que el software sirve en cualquier industria.', 'El dolor que busca: empresas que pierden tiempo y capacidad operativa.', 'Herramientas con las que prospecta: Salesforce, Odoo, Apollo y LinkedIn Sales Navigator.', 'Productos que podría vender (apuntes a mano): Arrow e Inspecheck.'],
        estado='Entrevistado el 1-oct. Mensaje de segunda reunión con el CTO enviado el 2-oct.',
    ),
    dict(
        carpeta='Pedro-Latorre', nombre='Pedro Latorre Madrid', valor='bueno',
        lugar='Jaén (Andalucía) · autónomo · solo comisión (30 %)',
        sectores=['Industria', 'Ingeniería', 'Construcción y reformas', 'Alquiladoras de maquinaria', 'Contabilidad'],
        perfil=[
            'Más de 12 años de comercial: seguros, elevadores industriales, maquinaria de construcción e ingeniería en EE. UU.',
            'Objetivos de 0,7 a 2 M€ al año. Monta redes de distribuidores (España y EE. UU.).',
            'Agente comercial colegiado y certificado ICEX. Presenta a directivos e inversores.',
            'Inglés C1. Red en EE. UU. (Houston Hispanic Chamber).',
        ],
        atencion=['Inspecheck', 'RRHH', '«Sin Excels»', 'Facturas automáticas', 'Verifactu'],
        atencion_nota='Inspecheck para alquiladoras, industria y obra (calidad, seguridad y repasos de entrega); RRHH para el fichaje en obra; «sin Excels» para reformas con pocos recursos; facturas automáticas y Verifactu para los economistas y sus clientes.',
        trabajar=[
            'El que mejor encaja con el modelo de socios: el Colegio de Economistas es un canal del 20/10 que deriva clientes.',
            'Contacto diario con alquiladoras (empresas con cientos de máquinas en la calle: mantenimiento y geolocalización).',
            'Vende producto técnico y hace visitas: él abre la puerta y detecta la necesidad; solución y precio, nosotros.',
            'Dijo 7 empresas: pocas, pero reales. Pendiente: tres nombres y quién decide, y su contacto en el Colegio.',
        ],
        entrevista=['Zona: Andalucía. Viaja mucho y trabaja persona a persona: su fuerte es la relación.', 'Redes: Colegio de Agentes Comerciales y Colegio de Economistas; acceso a mucha gente con contacto en sus sectores.', 'Sectores: ingeniería, construcción y maquinaria. Producto que ve claro: Inspecheck.', 'Reporta su cartera de forma profesional, en el formato que le pidamos. El software es campo nuevo para él.', 'Le haría falta material que hable de imagen operativa y financiera: qué problemas resuelve en una empresa.'],
        estado='Entrevistado el 2-oct. Segunda reunión con el CTO el lunes 5-oct por la tarde.',
    ),
    dict(
        carpeta='Daniel-Granell', nombre='Daniel Granell Otero', valor='medio',
        lugar='A Coruña · autónomo · solo comisión (30 %)',
        sectores=['Banca', 'Gestorías y asesorías', 'Pymes', 'Formación'],
        perfil=[
            '30 años en banca; casi diez como comercial de empresas en Unicaja (cartera de pymes de A Coruña).',
            'Sabe de contabilidad, fiscalidad y mercantil; asesor financiero MiFID II.',
            'Desde 2022 es docente de administración y finanzas. Lleva dos representaciones pequeñas a comisión.',
            'Nunca ha vendido software; informática básica.',
        ],
        atencion=['Plataforma de formación', 'Banca', 'Facturas automáticas', 'Verifactu'],
        atencion_nota='Su valor está en el producto de banca y en dar cursos a empresarios (Verifactu, por ejemplo) para captar clientes. A las gestorías les puede explicar Verifactu sin ayuda.',
        trabajar=[
            'Cara a cara: coche y polígonos, combinado con teléfono. Prefiere la visita al correo.',
            'Serio y honrado, no promete lo que no sabe. Quiere creer en el producto antes de venderlo.',
            'Necesita formación a fondo antes de sentarse con un empresario. No dio nombres (dijo 40 empresas).',
            'Se le habló de un papel de asesor de banca «remunerado» y de pagar eventos: cerrarlo antes con Christian.',
        ],
        entrevista=['Apuntes a mano: banca; necesita formación (informática básica); quiere creer en el producto antes de venderlo.', 'Le entusiasma dar cursos a otros: formar a empresarios como forma de captar clientes.', 'Vende cara a cara (coche y polígonos) más teléfono. Zona: A Coruña, Lugo y Asturias.'],
        estado='Entrevistado el 2-oct. Segunda reunión con el CTO a partir del 12-oct (está de viaje la semana del 5).',
    ),
    dict(
        carpeta='Manuel-Duenas', nombre='Manuel Dueñas', valor='medio',
        lugar='Ecuador (Quito, 7 h menos) · autónomo · solo comisión (30 %)',
        sectores=['Telecos', 'Distribuidores', 'Contabilidad', 'Banca'],
        perfil=[
            'Más de 10 años vendiendo en Ecuador: jefe de ventas en Xtrim, supervisor en Claro, ejecutivo en Franz Viegener.',
            'Lleva equipos de ventas y CRM (Odoo); reportes y KPIs en Excel y Power BI.',
            'Viene de telecos con atención al cliente masiva: sabe qué empresas tienen ese problema.',
        ],
        atencion=['Chatbots', '«Sin Excels»', 'Inspecheck', 'Facturas automáticas', 'Banca'],
        atencion_nota='Chatbots para telecos; «sin Excels» e Inspecheck para distribuidores (flota y recepción de mercancía); Inspecheck también para los técnicos instaladores de telecos; facturas automáticas para contabilidad. Verifactu no aplica fuera de España.',
        trabajar=[
            'Él detecta el problema de la empresa; la solución y el precio los ponemos nosotros en 48 h.',
            'Dijo 50 empresas. Puede montar una red de vendedores y cobrar el 10 % de lo que cierren.',
            'Lejos para Christian y para cobrar. En la entrevista no convenció del todo.',
            'Pago: W-8BEN una vez, factura con su RUC, dólares por Meru.',
        ],
        entrevista=['Se define por la comunicación y el análisis de datos; dice ser bueno en prospección.', 'Sectores que nombró: telecomunicaciones, distribuidores, contabilidad y banca.', 'Ve oportunidad en la automatización y la IA en Ecuador. Lo suyo es la parte comercial, no la tecnológica: quiere ayuda con lo que él no puede hacer.'],
        estado='Entrevistado el 30-sep. Propuesta de segunda reunión con el CTO (5, 6 u 8-oct, 18:00 España).',
    ),
    dict(
        carpeta='Aleix-Aracil', nombre='Aleix Aracil', valor='bajo',
        lugar='Villena (Alicante) · no es autónomo · acepta solo comisión',
        sectores=['Concesionarios', 'Talleres'],
        perfil=[
            'Ejecutivo de ventas en Jaguar Land Rover desde 2026: venta presencial de ticket alto, a particulares.',
            'Grado medio de Electromecánica de Vehículos y prácticas en taller: conoce el taller por dentro.',
            'Grado superior en Comercio Internacional. Valenciano y castellano nativos, inglés B1.',
        ],
        atencion=['Inspecheck', 'RRHH', 'Chatbots'],
        atencion_nota='Inspecheck para la inspección de vehículos, RRHH para los turnos de taller y chatbots para citas y avisos a clientes.',
        trabajar=[
            'Muy junior y sin cartera: su valor es la puerta de los concesionarios y talleres que conozca.',
            'El salto de vender a particulares a vender a empresas es la duda. Dijo 5 empresas.',
            'Tendría que darse de alta como autónomo o facturar por cooperativa.',
        ],
        estado='Sin entrevistar: lunes 5-oct a las 18:00 (aún no ha aceptado la cita).',
    ),
    dict(
        carpeta='Daniel-van-der-Vlag', nombre='Daniel van der Vlag', valor='medio',
        lugar='Madrid · holandés · autónomo · solo comisión (30 %)',
        sectores=['Instalaciones y mantenimiento', 'Logística y transporte', 'Inmobiliarias'],
        perfil=[
            'Unos dos años vendiendo: atención y ventas en ADM (energía, 4 meses), Account Manager en HP (6 meses, cuotas y bonus).',
            'Ahora en Johnson Controls (mantenimiento de edificios y climatización) y como sales lead para Países Bajos en U4RIA (IA a medida para inmobiliarias y logística).',
            'FP de Facility Management y grado en Retail Management (Groningen).',
            'Neerlandés nativo, inglés excelente, alemán y español buenos. Podría abrir Países Bajos y Bélgica.',
        ],
        atencion=['Inspecheck', 'RRHH', '«Sin Excels»', 'Facturas automáticas', 'Chatbots'],
        atencion_nota='Sectores provisionales, sacados del CV. Inspecheck y RRHH para instalaciones y mantenimiento (su terreno en Johnson Controls); «sin Excels» y chatbots para logística; inmobiliarias solo si aclara lo de U4RIA.',
        trabajar=[
            'U4RIA vende lo mismo que nosotros: aclarar a quién lleva cada cliente y si tiene exclusividad.',
            'Dijo 600 empresas esta semana: irreal para llamadas. Preguntar de dónde sale la lista y pedir cinco nombres.',
            'Lleva tres cosas a la vez (Johnson Controls, U4RIA y coaching): ver cuántas horas reales le quedan.',
            'Fechas del CV que se solapan y ninguna etapa de más de seis meses. Probar su español en la entrevista.',
            'Si vende fuera de España, necesita los vídeos con subtítulos y los dossieres en inglés.',
        ],
        estado='Sin entrevistar: miércoles 7-oct a las 19:00 por Google Meet (invitación enviada a daanvandervlag@gmail.com).',
    ),
]


from datos_sectores import MAPA

COLOR = {'bueno': ('#0f7b4a', '#e3f4ea'), 'medio': ('#9a6a00', '#fbf1d9'), 'bajo': ('#b23a2e', '#f9e4e1')}

CSS = """
@page { size: A4; margin: 14mm 15mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans', 'DejaVu Sans', sans-serif; font-size: 9.9pt; color: #1d2733; margin: 0; line-height: 1.34; }
header { border-bottom: 2.5px solid #0E72B2; padding-bottom: 7px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: flex-end; }
h1 { font-size: 22pt; margin: 0; color: #0E72B2; font-weight: 600; }
.sub { color: #5b6875; margin-top: 2px; }
.valor { font-weight: 700; font-size: 10pt; padding: 4px 12px; border-radius: 999px; text-transform: uppercase; letter-spacing: .06em; }
h2 { font-size: 10pt; text-transform: uppercase; letter-spacing: .08em; color: #0E72B2; margin: 11px 0 5px; }
.bloques { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.bloque { border: 1.3px solid #cfdae4; border-radius: 6px; overflow: hidden; break-inside: avoid; }
.bloque .tit { background: #0E72B2; color: #fff; font-weight: 600; font-size: 10.5pt; padding: 4px 10px; }
.bloque ul { padding: 5px 10px 4px 24px; font-size: 9.2pt; }
.bloque li { margin-bottom: 2px; }
.chips { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 5px; }
.chip { border: 1.3px solid #0E72B2; color: #0E72B2; font-weight: 600; padding: 2px 10px; border-radius: 999px; font-size: 9.5pt; }
ul { margin: 0; padding-left: 17px; }
li { margin-bottom: 3px; }
p { margin: 0; }
.estado { margin-top: 16px; background: #eef4f9; border-left: 4px solid #0E72B2; padding: 8px 12px; }
footer { margin-top: 14px; color: #8a96a2; font-size: 8pt; }
"""

def e(t): return html.escape(t)

def pagina(c):
    fg, bg = COLOR[c['valor']]
    lis = lambda xs: '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<header><div><h1>{e(c['nombre'])}</h1><div class="sub">{e(c['lugar'])}</div></div>
<span class="valor" style="color:{fg};background:{bg}">{e(c['valor'])}</span></header>
<h2>Sectores y qué herramientas venderle en cada uno</h2>
<div class="bloques">{''.join(f'<div class="bloque"><div class="tit">{e(sec)}</div><ul>' + ''.join(f'<li><b>{e(h)}</b>: {e(u)}</li>' for h, u in hs) + '</ul></div>' for sec, hs in MAPA[c['carpeta']])}</div>
<p style="margin-top:5px;color:#5b6875;font-size:9pt">Además se le enseñan todas las demás herramientas.</p>
<h2>Perfil</h2>{lis(c['perfil'])}
<h2>Cómo trabajar con él</h2>{lis(c['trabajar'])}
""" + (f"<h2>De la entrevista (apuntes de Rafa)</h2>{lis(c['entrevista'])}" if c.get('entrevista') else '') + f"""
<div class="estado"><b>Estado:</b> {e(c['estado'])}</div>
<footer>Uso interno de Codeintime · Trato común: 30 % de cada proyecto, cobrado con el primer pago del 40 % del cliente; 10 % de lo que cierren los socios que traiga · 2-oct-2026</footer>
</body></html>"""

with tempfile.TemporaryDirectory() as tmp:
    for c in C:
        src = os.path.join(tmp, c['carpeta'] + '.html')
        with open(src, 'w') as f: f.write(pagina(c))
        out = os.path.join(BASE, 'Agentes', c['carpeta'], f"Resumen-{c['carpeta']}.pdf")
        subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={out}', 'file://' + src], check=True, capture_output=True)
        print('OK', out)
