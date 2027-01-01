"""Herramientas que se enseñan a los comerciales: de dónde salen sus vídeos, su dossier y su
documento de puntos de dolor, y en qué carpetas acaban según el sector. Lo usan montar_carpetas.py y generar_descripcion.py.

Los originales viven dentro de cada proyecto (índice en projects/codeintime/videos/DONDE-ESTAN-LOS-VIDEOS.md).
"""
import os

P = os.path.expanduser('~/projects')
C = f'{P}/codeintime'  # proyectos de Codeintime; Aktrion queda aparte en {P}/aktrion
BANCA = f'{C}/sectores/banca-seguros/banca/comercial/productos/dist'

# Carpeta -> (qué es, vídeo PC, vídeo móvil, dossier PDF)
TOOLS = {
    'Inspecheck': ('Inspecciones de calidad: checklists, fotos, defectos, informe al cliente e histórico',
                   f'{C}/sectores/construccion-inmobiliaria/inspecheck/videos/inspecheck-pc.mp4',
                   f'{C}/sectores/construccion-inmobiliaria/inspecheck/videos/inspecheck-movil.mp4',
                   f'{C}/sectores/construccion-inmobiliaria/inspecheck/comercial/Inspecheck-dossier-comercial.pdf'),
    'Inspecheck-Auto': ('Taller: entrada del coche, inspección, presupuesto que el cliente aprueba en el móvil y factura',
                        f'{P}/aktrion/videos/inspecheck-auto/inspecheck-auto-pc.mp4',
                        f'{P}/aktrion/videos/inspecheck-auto/inspecheck-auto-movil.mp4',
                        f'{P}/aktrion/comercial/inspecheck-auto/Inspecheck-Auto-dossier-comercial.pdf'),
    'Synchronex': ('RRHH: fichajes, cuadrantes, vacaciones y expedientes',
                   f'{P}/aktrion/videos/synchronex/synchronex-pc.mp4',
                   f'{P}/aktrion/videos/synchronex/synchronex-movil.mp4',
                   f'{P}/aktrion/comercial/synchronex/Synchronex-dossier-comercial.pdf'),
    'Contalia': ('Facturas automáticas: la IA lee la factura, la valida y la pasa a A3',
                 f'{C}/sectores/asesorias-contabilidad/aqo/videos/contalia-pc.mp4',
                 f'{C}/sectores/asesorias-contabilidad/aqo/videos/contalia-movil.mp4',
                 f'{C}/sectores/asesorias-contabilidad/aqo/comercial/Contalia-dossier-comercial.pdf'),
    'Sensobox': ('«Tu negocio sin Excels»: órdenes de producción, avance del taller, merma y tiempos',
                 f'{C}/sectores/industria-manufactura/sensobox/videos/sensobox-pc.mp4',
                 f'{C}/sectores/industria-manufactura/sensobox/videos/sensobox-movil.mp4',
                 f'{C}/sectores/industria-manufactura/sensobox/comercial/Sensobox-dossier-comercial.pdf'),
    'Formacion': ('Teleformación bonificable FUNDAE, con seguimiento y diploma',
                  f'{C}/sectores/educacion-formacion/conectian-formacion/videos/formacion-pc.mp4',
                  f'{C}/sectores/educacion-formacion/conectian-formacion/videos/formacion-movil.mp4',
                  f'{C}/sectores/educacion-formacion/conectian-formacion/comercial/Formacion-dossier-comercial.pdf'),
    'Cesto': ('Pedidos entre restaurantes y proveedores: catálogo, carrito, inventario y facturas',
              f'{C}/sectores/retail-comercio/cesto-ai/videos/cesto-pc.mp4',
              f'{C}/sectores/retail-comercio/cesto-ai/videos/cesto-movil.mp4',
              f'{C}/sectores/retail-comercio/cesto-ai/comercial/Cesto - Dossier comercial.pdf'),
    'Portal-Doc': ('Portal del paciente para clínicas: tratamiento, consultas y seguimiento',
                   f'{C}/sectores/salud-clinicas/portal-doc/videos/portal-doc-demo-clinica-pc.mp4',
                   f'{C}/sectores/salud-clinicas/portal-doc/videos/portal-doc-demo-paciente-movil.mp4',
                   f'{C}/sectores/salud-clinicas/portal-doc/comercial/Portal-Doc-dossier-comercial.pdf'),
    'Sentia': ('Acompañamiento psicológico entre sesiones, con resumen para la psicóloga',
               f'{C}/sectores/salud-clinicas/sentia/videos/sentia-pc.mp4',
               f'{C}/sectores/salud-clinicas/sentia/videos/sentia-movil.mp4',
               f'{C}/sectores/salud-clinicas/sentia/comercial/Sentia-dossier-comercial.pdf'),
    'Llamadas': ('Recepcionista telefónica con IA: atiende, pregunta y deja informe y transcripción',
                 f'{C}/sectores/salud-clinicas/llamadas/videos/llamadas-pc.mp4',
                 f'{C}/sectores/salud-clinicas/llamadas/videos/llamadas-movil.mp4',
                 f'{C}/sectores/salud-clinicas/llamadas/comercial/Llamadas-dossier-comercial.pdf'),
    'Archivo': ('Asistente interno que responde con los documentos de la empresa',
                *(nuevo if os.path.exists(nuevo) else viejo for nuevo, viejo in (
                    (f'{C}/sectores/transversal/cerebro/videos/archivo-pc.mp4', f'{C}/sectores/transversal/cerebro/videos/cerebro-pc.mp4'),
                    (f'{C}/sectores/transversal/cerebro/videos/archivo-movil.mp4', f'{C}/sectores/transversal/cerebro/videos/cerebro-movil.mp4'),
                    (f'{C}/sectores/transversal/cerebro/comercial/Archivo-dossier-comercial.pdf', f'{C}/sectores/transversal/cerebro/comercial/Cerebro-dossier-comercial.pdf')))),
    'Advisa': ('Banca: carteras, análisis y propuestas de inversión con informe en PDF',
               f'{C}/sectores/banca-seguros/banca/videos/advisa-pc.mp4', f'{C}/sectores/banca-seguros/banca/videos/advisa-movil.mp4', f'{BANCA}/Advisa - Dossier comercial.pdf'),
    'Test-MiFID': ('Banca: cuestionario MiFID II y perfil del cliente',
                   f'{C}/sectores/banca-seguros/banca/videos/mifid-pc.mp4', f'{C}/sectores/banca-seguros/banca/videos/mifid-movil.mp4', f'{BANCA}/Test MiFID - Dossier comercial.pdf'),
    'Informe-de-costes': ('Banca: informe ex post de costes MiFID II',
                          f'{C}/sectores/banca-seguros/banca/videos/costes-pc.mp4', f'{C}/sectores/banca-seguros/banca/videos/costes-movil.mp4', f'{BANCA}/Informe ex-post de costes - Dossier comercial.pdf'),
    'Compilo': ('Banca: boletas de suscripción rellenas solas',
                f'{C}/sectores/banca-seguros/banca/videos/compilo-pc.mp4', f'{C}/sectores/banca-seguros/banca/videos/compilo-movil.mp4', f'{BANCA}/Compilo - Dossier comercial.pdf'),
    'Fondia': ('Banca: datos de fondos (precios, riesgo, composición) por API',
               f'{C}/sectores/banca-seguros/banca/videos/fondia-pc.mp4', f'{C}/sectores/banca-seguros/banca/videos/fondia-movil.mp4', f'{BANCA}/Fondia - Dossier comercial.pdf'),
    'Enlace-Fiscal': ('Verifactu y factura electrónica entre empresas para el ERP de siempre, sin cambiar de programa',
                      f'{C}/sectores/transversal/enlace-fiscal/videos/enlace-fiscal-pc.mp4',
                      None,  # sin vídeo de móvil: herramienta de oficina (ver el LEEME de sus vídeos)
                      f'{C}/sectores/transversal/enlace-fiscal/comercial/Enlace-Fiscal-dossier-comercial.pdf'),
}

BANCA_HERR = ['Advisa', 'Test-MiFID', 'Informe-de-costes', 'Compilo', 'Fondia']

# Documento «Puntos de dolor» de cada herramienta (generar_puntos_dolor.py): junto a su dossier,
# en la carpeta comercial/ del proyecto (en banca, en productos/dist/ con los demás PDF).
DOLOR = {h: os.path.join(os.path.dirname(v[3]), f'{h}-puntos-de-dolor.pdf') for h, v in TOOLS.items()}
AUTO = {'Automoción', 'Concesionarios', 'Talleres'}

# Etiqueta de datos_sectores.MAPA -> carpetas de herramienta. Chatbots no tiene app propia:
# se enseñan Llamadas y Archivo como ejemplos de asistentes. Verifactu es un servicio sin demo.
ETIQUETA = {
    'RRHH': ['Synchronex'],
    '«Sin Excels»': ['Sensobox'],
    'Facturas automáticas': ['Contalia'],
    'Formación': ['Formacion'],
    'Plataforma de formación': ['Formacion'],
    'Cesto AI': ['Cesto'],
    'Banca': BANCA_HERR,
    'Chatbots': ['Llamadas'],
    'Asistente interno': ['Archivo'],
    'Verifactu': ['Enlace-Fiscal'],
}


# Sensobox enseña producción (órdenes, avance del taller, merma): solo encaja donde se fabrica.
# En el resto de sectores «Sin Excels» se vende como desarrollo a medida, sin vídeo que lo muestre.
SIN_EXCELS_DEMO = {'Industria e ingeniería', 'Pymes'}

def carpetas(sector, etiqueta):
    if etiqueta == '«Sin Excels»':
        return ['Sensobox'] if sector in SIN_EXCELS_DEMO else []
    if etiqueta == 'Inspecheck':
        if sector in ('Automoción', 'Logística y transporte'):  # logística: también Inspecheck Auto (revisión de la flota)
            return ['Inspecheck-Auto', 'Inspecheck']
        return ['Inspecheck-Auto'] if sector in AUTO else ['Inspecheck']
    return ETIQUETA[etiqueta]


# Sectores que no tiene ningún comercial pero sí tienen herramientas (para Todos-Sectores/)
SECTORES_EXTRA = {'Salud': ['Portal-Doc', 'Sentia', 'Llamadas']}

# Precio orientativo de cada herramienta (sin IVA). Sale de
# empresa/marketing/precios-orientativos-productos-oct-2026.md; lo usan generar_guia.py.
# Cada entrada: implantacion, cuota (mensual, con AWS y mantenimiento), coste (AWS + IA al mes).
# Hora extra fuera de la cuota: España 75 €/h (urgencias 110 €/h); Italia 85 €/h (urgencias 120 €/h).
PRECIOS = {
    'Inspecheck': dict(implantacion='12.000 € (piloto 2.500 €)', cuota='390 €/mes', horas='3 h', uso='—', italia='Igual', coste='≈ 41 €'),
    'Inspecheck-Auto': dict(implantacion='9.000 € (piloto 2.500 €)', cuota='290 €/mes', horas='2 h', uso='—', italia='Igual', coste='≈ 44 €'),
    'Synchronex': dict(implantacion='6.900 €', cuota='290 €/mes', horas='2 h', uso='—', italia='7.900 € de implantación', coste='≈ 60 €'),
    'Contalia': dict(implantacion='1.500 €', cuota='290 €/mes', horas='2 h', uso='1.000 facturas; extra 0,10 €', italia='2.900 € de implantación', coste='58-115 €'),
    'Sensobox': dict(implantacion='9.900 € (prueba 1.500 €)', cuota='290 €/mes', horas='2 h', uso='—', italia='Igual', coste='≈ 37 €'),
    'Formacion': dict(implantacion='6.900 €', cuota='390 €/mes', horas='2 h', uso='300 alumnos; extra 0,50 €', italia='—', coste='76-117 €'),
    'Cesto': dict(implantacion='18.000 €', cuota='590 €/mes', horas='4 h', uso='—', italia='Igual', coste='≈ 94 €'),
    'Portal-Doc': dict(implantacion='9.900 €', cuota='390 €/mes por clínica', horas='3 h', uso='—', italia='—', coste='≈ 61 €'),
    'Sentia': dict(implantacion='4.900 €', cuota='390 €/mes', horas='2 h', uso='100 pacientes; extra 2 €', italia='—', coste='105-138 €'),
    'Llamadas': dict(implantacion='4.900 €', cuota='490 €/mes', horas='2 h', uso='1.000 min; extra 0,30 €', italia='Minuto extra 0,25 €', coste='≈ 159 €'),
    'Archivo': dict(implantacion='6.900 €', cuota='390 €/mes', horas='2 h', uso='15 usuarios; extra 15 €/mes', italia='Igual', coste='106-166 €'),
    'Advisa': dict(implantacion='12.000 €', cuota='490 €/mes', horas='4 h', uso='10 asesores; extra 39 €/mes', italia='13.900 € de implantación', coste='≈ 64 €'),
    'Test-MiFID': dict(implantacion='3.900 € (incluido con Advisa)', cuota='190 €/mes', horas='1 h', uso='—', italia='Igual', coste='≈ 23 €'),
    'Informe-de-costes': dict(implantacion='4.900 €', cuota='290 €/mes', horas='2 h', uso='—', italia='Igual', coste='≈ 23 €'),
    'Compilo': dict(implantacion='2.900 € + 490 € por boleta', cuota='190 €/mes', horas='1 h', uso='5 modelos; extra 25 €/mes', italia='Igual', coste='≈ 23 €'),
    'Fondia': dict(implantacion='6.900 €', cuota='290 €/mes', horas='2 h', uso='—', italia='Igual', coste='≈ 40 €'),
    'Enlace-Fiscal': dict(implantacion='desde 4.000 € (diagnóstico 690 €, se descuenta)', cuota='desde 190 €/mes', horas='—', uso='—', italia='—', coste='—'),
}


# Versión del dossier según el mercado del comercial (si existe, sustituye a la normal en sus carpetas).
# Lorenzo vende en España e Italia; Manuel, en Ecuador (precios en USD).
def dossier_para(comercial, herr):
    pdf = TOOLS[herr][3]
    sufijo = {'Lorenzo-Morbiani': '-ES-IT', 'Manuel-Duenas': '-EC'}.get(comercial)
    if sufijo:
        variante = pdf[:-4] + sufijo + '.pdf'
        if os.path.exists(variante):
            return variante
    return pdf
