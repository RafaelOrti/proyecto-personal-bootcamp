#!/usr/bin/env python3
"""Cruce del dossier de Iván (9-dic-2026) con el correo de info@ (10-dic-2026, 16:41).
Genera cruce.html; el PDF se imprime con Chrome headless."""
import html, pathlib

DENTRO, APARTE, MIXTO, NO, PREG = "dentro", "aparte", "mixto", "no", "preg"
ETIQ = {
    DENTRO: "Dentro de lo contratado",
    APARTE: "Aparte (presupuesto nuevo)",
    MIXTO: "Una parte dentro, otra aparte",
    NO: "No está en el correo",
    PREG: "En el correo como pregunta",
}

# (apartado, estado en el correo, nota del correo, qué piden, complejidad 0-10, mantenimiento)
FILAS = [
    ("Parte general", None),
    ("1. Finalidad y principios", DENTRO, "Expediente por evento.",
     "Dato introducido una sola vez y visible para los departamentos autorizados; un expediente por evento; trazabilidad de usuario, fecha, cambios, versiones y autorizaciones; ingresos y gastos por evento, departamento y naturaleza.",
     4, "Bajo · 0 € extra, servidor actual"),
    ("2. Accesos y permisos", MIXTO, "Usuarios por departamento, sí. Permisos finos (lectura, alta, edición, validación, exportación…), no se mencionan.",
     "Acceso de cada departamento a Eventos y Contabilidad, y permisos separados de lectura, alta, edición, validación, autorización, exportación y administración.",
     5, "Medio · horas: cada pantalla nueva se prueba con cada permiso"),
    ("3. Repositorio documental", APARTE, "",
     "Biblioteca de empresa en 9 categorías: escrituras y poderes, AEAT, seguros, laboral, contratos marco, vehículos (ITV), equipos, licitaciones y procedimientos.",
     3, "Bajo · almacenamiento de archivos 1-5 €/mes"),
    ("4. Flujo general del evento", MIXTO, "Alta desde Comercial y avisos, dentro. Tareas con plazos y estados, aparte.",
     "Comercial agenda y avisa a Gestión; Gestión abre expediente, código, tareas, responsables y plazos con aviso a cada uno; Producción no contrata sin aprobación; Hostelería con pedido base según aforo; luego Financiero, Marketing y Contabilidad.",
     6, "Medio · envío de avisos por correo ~1-3 €/mes y ajustes continuos"),

    ("5 · Comercial", None),
    ("5. Apartados del módulo", APARTE, "Herramientas de Comercial y panel Comercial.",
     "Calendario, presupuestos de eventos pequeños, ingresos, documentos, clientes, incidencias, propuestas emitidas y estados de las ofertas.",
     6, "Medio · uso diario, peticiones de cambio"),
    ("5.1. Ficha de oportunidad", APARTE, "Clientes y oportunidades.",
     "Cliente, origen (ayuntamiento, privada, licitación), evento, recinto, fechas, servicios, importe con cachés, costes y margen, responsable, estado y si necesita marketing.",
     5, "Medio · es un CRM"),
    ("5.3. Elaboración de presupuestos", APARTE, "Presupuestos comerciales. El umbral se pregunta en el correo.",
     "Bajo el umbral de gran formato, Comercial calcula y prepara; por encima, Financiero revisa y Dirección autoriza. Ninguna oferta sale sin autorización.",
     5, "Bajo · 0 € extra"),
    ("5.4. Ofertas y conversión en evento", APARTE, "Conversión.",
     "Ofertas con código y versiones, estados, motivo de pérdida, tasa de conversión y botón «Convertir en evento» que pasa todo a la agenda.",
     5, "Bajo · 0 € extra"),
    ("5.5. Autorizaciones comerciales", APARTE, "Circuito de autorizaciones.",
     "Registro de presupuesto, versión, importe, margen, solicitante, autorizador y fecha; estados de autorización y seguimiento comercial (llamadas, reuniones, respuesta).",
     5, "Bajo · 0 € extra"),
    ("5.6. Encuesta de satisfacción", NO, "",
     "Tras cada evento, encuesta automática al cliente; respuestas ligadas a evento y cliente; valoración media y motivos.",
     4, "Bajo · correos a clientes y formulario público ~1-3 €/mes"),
    ("5.7. Obligaciones periódicas", NO, "No es software: forma de trabajar.",
     "Rutina diaria, semanal y mensual del departamento.",
     0, "Nulo"),

    ("6 · Gestión", None),
    ("Tipología y plantillas", NO, "Encaja en el expediente contratado.",
     "Tipología obligatoria al abrir el evento (Gran Formato, Cultural, Intermediación, Oasis) y plantilla con sus campos y tareas.",
     3, "Bajo · 0 € extra"),
    ("6.1. Funciones de Gestión", MIXTO, "Alta y expediente, dentro. Licitaciones y firma electrónica, aparte.",
     "Alta con código; licitaciones (plazos, requisitos); contratos de artistas y ayuntamientos firmados por DocuSign; archivo; control de plazos; cierre administrativo.",
     6, "Medio · licencia de firma (DocuSign 25-60 €/mes)"),
    ("6.2. Información obligatoria", MIXTO, "Expediente, dentro. Integración DocuSign, aparte.",
     "Código, tipo, cliente, recinto, fechas de montaje y desmontaje, contrato, importe, IVA, calendario de facturación, responsables, documentos y estado.",
     3, "Bajo · salvo la firma electrónica"),
    ("6.3. Requisitos de Gestión", DENTRO, "Expediente y avisos.",
     "No activar el expediente sin la información obligatoria; documentación ordenada; avisos; control de plazos e incidencias; verificar antes del cierre.",
     3, "Bajo · 0 € extra"),

    ("7 · Producción", None),
    ("7.1. Apartados del módulo", MIXTO, "Almacén y pedidos, dentro. Comparativo de ofertas, aparte. Fichajes y hoja de ruta no se mencionan.",
     "Calendario, presupuesto y gastos, hoja de ruta, documentos, proveedores, incidencias, comparativo de ofertas, almacén, facturas y fichajes del personal (también carga y descarga).",
     6, "Medio · fichajes en el móvil de mucha gente"),
    ("7.2. Ciclo de trabajo", DENTRO, "Aprobación del presupuesto y gasto real.",
     "Recibir expediente, planificar, presupuesto interno, contratar proveedores, asignar personal, controlar montaje, registrar gastos, liquidar y cerrar.",
     4, "Bajo · 0 € extra"),
    ("7.3. Planificación y contratación", MIXTO, "Presupuesto, dentro. Comparar ofertas de proveedores, aparte.",
     "Necesidades técnicas, personal, materiales y coste previsto; pedir y comparar presupuestos de proveedores; formalizar y adjuntar contratos.",
     5, "Bajo · 0 € extra"),
    ("7.4. Coordinación y ejecución", NO, "Encaja en el expediente contratado.",
     "Horarios de carga, montaje y desmontaje; durante el evento, horarios reales, servicios prestados, gastos extraordinarios y cambios.",
     4, "Bajo · 0 € extra"),
    ("7.5. Cierre operativo", DENTRO, "Presupuesto frente a gasto real.",
     "Confirmar servicios, costes reales y desviaciones, validar proveedores, adjuntar partes y cerrar su parte.",
     3, "Bajo · 0 € extra"),
    ("7.6. Regla de control económico", MIXTO, "Presupuesto aprobado, dentro. Gastos extraordinarios, aparte.",
     "Producción contrata dentro del presupuesto aprobado; lo no previsto o una desviación lo autoriza Dirección.",
     4, "Bajo · 0 € extra"),

    ("8 · Hostelería", None),
    ("8.1. Apartados del módulo", MIXTO, "Almacén, barras y recaudaciones, dentro. Comparativo, aparte. Personal (PRL, cursos, fichajes) no se menciona.",
     "Calendario, barras, personal (fichajes, contratos, PRL, cursos), hoja de ruta, incidencias, almacén (bebidas, TPV, datáfonos, carpas), proveedores, costes frente a ventas por copa y recaudaciones.",
     6, "Medio · 0 € extra, muchas pantallas"),
    ("8.2. Planificación del servicio", DENTRO, "Barras.",
     "Barras, asistentes, productos, camareros y taquilleros, turnos, equipos y previsión de ventas y costes.",
     4, "Bajo · 0 € extra"),
    ("8.3. Personal, compras y proveedores", MIXTO, "Pedidos, dentro. Contratación de personal no se menciona.",
     "Contratar camareros y taquilleros; pedir precios, elegir proveedor, pedidos, albaranes y costes del evento.",
     5, "Bajo · 0 € extra"),
    ("8.4. Almacén y existencias", DENTRO, "Almacén.",
     "Entradas, salidas por evento, devoluciones, mermas, inventario y consumo por evento.",
     4, "Bajo · 0 € extra"),

    ("9 · Financiero", None),
    ("9.1. Procesos F01 a F09", APARTE, "Herramientas de Financiero.",
     "Tesorería, liquidez, presupuestos, grandes eventos, rentabilidad, desviaciones, financiación, informes a Dirección y previsiones.",
     7, "Medio · horas de ajuste"),
    ("9.2. Tesorería y liquidez", APARTE, "Previsión de tesorería.",
     "Previsión con cobros, pagos, nóminas, impuestos, gastos generales, préstamos y saldo bancario.",
     7, "Medio-alto · conexión bancaria 50-150 €/mes, o extractos a mano (0 €)"),
    ("9.3. Financiación", APARTE, "Financiación.",
     "Ofertas de bancos, préstamos, pólizas, leasing y confirming; comparativa para Dirección; vencimientos.",
     4, "Bajo · 0 € extra"),
    ("9.4. Presupuestos departamentales", APARTE, "Presupuestos anuales.",
     "Presupuesto anual por departamento con sus partidas.",
     5, "Bajo · se carga una vez al año"),
    ("9.5. Control por departamento", NO, "El correo solo cubre desviaciones por evento.",
     "Seguimiento mensual por departamento, alerta al acercarse al límite, cada responsable ve su comprometido, gasto y saldo.",
     5, "Bajo · 0 € extra"),
    ("9.6. Rentabilidad de eventos", DENTRO, "Cuenta de resultados por evento.",
     "Ingresos y costes por evento; margen previsto y real; antes, durante y después.",
     3, "Bajo · 0 € extra"),
    ("9.7. Rentabilidad global", DENTRO, "Panel general.",
     "Por evento, cliente, tipo, municipio y departamento; margen medio; eventos con pérdidas.",
     4, "Bajo · 0 € extra"),
    ("9.8. Previsión de facturación", APARTE, "Depende del CRM de Comercial.",
     "Eventos contratados, presupuestos, oportunidades con probabilidad y calendario de facturación.",
     4, "Bajo · 0 € extra"),

    ("10 · Marketing", None),
    ("M01. Redes sociales", APARTE, "Redes.",
     "Calendario de publicaciones, perfiles, fotos y vídeos, mensajes, alcance e informes.",
     8, "Alto · las API de Meta, TikTok y Google cambian a menudo; 100-300 €/mes en horas"),
    ("M02. Campañas publicitarias", APARTE, "Campañas.",
     "Campañas en redes y buscadores, públicos, inversión, conversiones y coste de captación.",
     8, "Alto · mismas API; 100-300 €/mes en horas"),
    ("M03. Comunicación corporativa", NO, "No es software: tarea del departamento.",
     "Imagen, prensa, presentaciones, web e identidad.", 0, "Nulo"),
    ("M04. Diseño y creatividad", NO, "No es software: tarea del departamento.",
     "Carteles, material gráfico y audiovisual, agencias.", 0, "Nulo"),
    ("M05. Promoción de eventos", NO, "",
     "Plan de marketing por evento, públicos, canales, campañas y medir impacto (ventas de TicketVip).",
     6, "Medio · conexión con TicketVip si tiene API"),
    ("M06. Captación de contactos", APARTE, "Contactos.",
     "Contactos de redes, web, formularios, ferias y recomendaciones.",
     4, "Bajo · formularios ~0-5 €/mes"),
    ("M07. Análisis de resultados", NO, "",
     "Contactos pasados a Comercial, clientes conseguidos, facturación atribuida, coste por contacto y rentabilidad de campañas.",
     5, "Bajo · 0 € extra"),
    ("M08. Presupuesto de Marketing", APARTE, "Presupuestos anuales.",
     "Presupuesto anual, inversión publicitaria, gastos y autorización de lo que se salga.",
     4, "Bajo · 0 € extra"),

    ("11 · Contabilidad", None),
    ("11.1. Procesos CT01 a CT10", MIXTO, "Facturas recibidas, dentro. Emisión, cobros y conciliación, aparte.",
     "Facturas recibidas y emitidas, ingresos, gastos, cobros y pagos, impuestos, conciliación, cierre, información por evento y archivo.",
     8, "Alto · normativa y conexión con A3"),
    ("11.2. Facturas recibidas", DENTRO, "Cada factura a su evento y partida.",
     "Cada departamento asigna evento y centro de coste antes de Contabilidad; reparto entre eventos; costes de evento separados de los de estructura.",
     5, "Bajo · 0 € extra"),
    ("11.2.1. Bandeja central", NO, "No se cita, pero es parte del módulo de Contabilidad contratado.",
     "Una sola bandeja (correo, PDF, foto) sin duplicados; reparto automático a las bandejas de Comercial, Producción y Marketing.",
     6, "Medio · buzón de correo ~1-5 €/mes"),
    ("11.2.2. Panel de facturas", DENTRO, "Panel general.",
     "Contadores por estado (pendientes, validadas, contabilizadas, pagadas), filtros, importes y días por bandeja.",
     3, "Bajo · 0 € extra"),
    ("11.2.3. Lectura OCR con IA", NO, "No se cita, pero es parte del módulo de Contabilidad contratado.",
     "Leer proveedor, CIF, número, fechas, bases, impuestos y total; guardar el original; corregir a mano; avisar de duplicados.",
     7, "IA · 0,01-0,03 € por factura; con 500 facturas/mes, 5-15 €/mes"),
    ("11.2.4. Códigos de imputación", NO, "",
     "Códigos tipo AQO-COM-001 que el proveedor pone en su factura; referencia única por pedido; catálogo que AQO cambia sin informático.",
     5, "Bajo · 0 € extra"),
    ("11.2.5. Reglas de clasificación", NO, "",
     "Prioridades configurables (pedido, código de evento, proveedor, contrato); opción «gasto de estructura».",
     6, "Medio · los casos raros llegan a soporte"),
    ("11.2.6. Bandejas de validación", NO, "No se cita, pero es parte del módulo de Contabilidad contratado.",
     "Validar, devolver, corregir evento, pedir documentación o dividir la factura, con usuario, fecha y motivo.",
     4, "Bajo · 0 € extra"),
    ("11.2.7. Contabilización y pagos", MIXTO, "Contabilizar, dentro. Pagos y su autorización, aparte.",
     "Eva revisa y contabiliza; actualiza el gasto del evento; vencimientos, orden de pago y autorización de Dirección para todos los pagos.",
     8, "Alto · conexión con A3, se rompe con sus actualizaciones"),
    ("11.2.8. Estados y trazabilidad", NO, "Encaja en lo contratado.",
     "Doce estados con historial, quién tiene la tarea, avisos por plazo y bloqueo si falta proveedor, validación o centro de coste.",
     4, "Bajo · 0 € extra"),
    ("11.3. Facturas a clientes", APARTE, "Facturas de venta.",
     "Emitir desde el ERP la factura ligada a cliente y evento, con vencimiento.",
     7, "Alto · Verifactu y normativa de facturación"),
    ("11.4. Registro de ingresos", APARTE, "Facturas de venta y TPV.",
     "Aviso para facturar al terminar el evento con autorización; ventas de barras por TPV que pasan solas al ERP.",
     8, "Alto · API del TPV, depende del proveedor"),
    ("11.5. Clasificación de gastos", DENTRO, "Factura a evento y partida.",
     "Cada gasto por departamento, evento, naturaleza y centro de coste.",
     3, "Bajo · 0 € extra"),
    ("11.6. Cobros y pagos", APARTE, "Cobros y conciliación bancaria.",
     "Pagos: vencimiento, orden, autorización y conciliación. Cobros: movimiento bancario y estado.",
     7, "Medio-alto · conexión bancaria 50-150 €/mes"),
    ("11.7. Fiscal y cierre", MIXTO, "Conciliación, aparte. IVA, IRPF, Sociedades y AEAT no se mencionan.",
     "Liquidaciones de IVA, IRPF y Sociedades, declaraciones a la AEAT, conciliación completa y cierre mensual.",
     9, "Alto · cambia la normativa cada año (lo suele hacer A3)"),
    ("11.8. Cuadro de tesorería", APARTE, "Previsión de tesorería.",
     "Saldo bancario, cobros y pagos previstos, saldo a 30, 60 y 90 días.",
     6, "Medio · depende de la conexión bancaria"),

    ("12 y 13 · Dirección y autorizaciones", None),
    ("12.1. Sistema de autorizaciones", MIXTO, "Aprobación del presupuesto de Producción, dentro. Circuito completo, aparte.",
     "Dirección aprueba presupuestos, gastos extraordinarios, todos los pagos, precios de Hostelería, licitaciones, inversiones y financiación, con registro.",
     6, "Medio · las reglas de quién aprueba cambian"),
    ("12.2. Supervisión", MIXTO, "Panel general, dentro. Tareas pendientes, aparte.",
     "Tareas pendientes, incidencias, desviaciones, eventos con pérdidas y estado de expedientes.",
     4, "Bajo · 0 € extra"),
    ("13.1. Principio de autorización", MIXTO, "Igual que el 12.1.",
     "Todas las autorizaciones de Dirección centralizadas en el ERP.", 6, "Medio"),
    ("13.2. Control del gasto por evento", MIXTO, "Presupuesto frente a gasto, dentro. Comprometido, aparte.",
     "Presupuesto aprobado, comprometido, facturas recibidas, gasto realizado y saldo.",
     5, "Bajo · 0 € extra"),
    ("13.3. Separación de funciones", DENTRO, "Usuarios por departamento.",
     "Departamentos generan gasto, Contabilidad registra, Financiero analiza, Dirección decide.",
     2, "Bajo · 0 € extra"),

    ("14 a 16 · Indicadores, requisitos y pendientes", None),
    ("14.1. Indicadores de Gestión", MIXTO, "Panel general, dentro. Licitaciones, aparte.",
     "Eventos registrados, expedientes completos, documentación pendiente, plazos incumplidos, licitaciones.",
     4, "Bajo · 0 € extra"),
    ("14.2. Indicadores de Comercial", APARTE, "Panel Comercial.",
     "Clientes nuevos, oportunidades, importes, conversión, margen, motivos de pérdida.",
     4, "Bajo · 0 € extra"),
    ("14.3. Indicadores de Hostelería", DENTRO, "Barras y recaudaciones.",
     "Ventas de barras, coste de mercancía, personal, mermas y resultado.", 3, "Bajo · 0 € extra"),
    ("14.4. Contabilidad por evento", DENTRO, "Cuenta de resultados por evento.",
     "Facturación, barras, proveedores, personal y resultado de cada evento.", 3, "Bajo · 0 € extra"),
    ("14.5. Visión global de Dirección", APARTE, "Paneles por departamento.",
     "Facturación y previsión, EBITDA, tesorería, deuda, cartera comercial y previsto frente a real.",
     6, "Bajo · 0 € extra"),
    ("15. Requisitos transversales", MIXTO, "Resumen de todo lo anterior.",
     "Calendario por permisos, expediente, tareas y avisos, documentos, autorizaciones, TPV, facturas pendientes, cuadros, alertas y firma tipo DocuSign.",
     8, "Alto · TPV y firma electrónica"),
    ("16. Puntos pendientes", PREG, "Recoge 4 de las 9 dudas. Faltan: códigos F01-F09, tesorería y cierre único de Producción y Hostelería.",
     "Nueve dudas que ellos dejan abiertas: permisos, taquilleros, umbral de gran formato, códigos F01-F09, Gestión en Contabilidad, tesorería, cierre único.",
     0, "Nulo"),

    ("Fuera del dossier", None),
    ("Maqueta del panel Comercial (correo de Iván, 10-dic)", APARTE, "Panel Comercial.",
     "Panel de control para el departamento Comercial según el PDF que adjuntó.", 4, "Bajo · 0 € extra"),
    ("Certificado digital y FACe (Miguel, 10-dic)", NO, "Llegó después del correo.",
     "Certificado de la empresa en la aplicación para firmar contratos y subir facturas a FACe.",
     7, "Alto · custodia segura del certificado (KMS ~1-5 €/mes) y cambios de FACe"),
]

def color_compl(n):
    if n <= 3: return "c-baja"
    if n <= 6: return "c-media"
    return "c-alta"

filas_html, cuenta = [], {k: 0 for k in ETIQ}
for f in FILAS:
    if f[1] is None:
        filas_html.append(f'<tr class="grupo"><td colspan="5">{html.escape(f[0])}</td></tr>')
        continue
    ap, est, nota, pide, comp, mant = f
    cuenta[est] += 1
    nota_html = f'<div class="nota">{html.escape(nota)}</div>' if nota else ""
    filas_html.append(
        f'<tr><td class="ap">{html.escape(ap)}</td>'
        f'<td><span class="est {est}">{ETIQ[est]}</span>{nota_html}</td>'
        f'<td>{html.escape(pide)}</td>'
        f'<td class="num"><span class="comp {color_compl(comp)}">{comp}</span></td>'
        f'<td>{html.escape(mant)}</td></tr>')

total = sum(cuenta.values())
resumen = " · ".join(f"{ETIQ[k]}: <b>{v}</b>" for k, v in cuenta.items())

doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>AQO · Dossier frente al correo de info@</title>
<style>
@page {{ size: A4 landscape; margin: 12mm 11mm 13mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: 'Helvetica Neue', Arial, sans-serif; color:#1b2433; font-size:8.6pt; margin:0; }}
h1 {{ font-size:15pt; color:#14284b; margin:0 0 2mm; }}
.sub {{ color:#4a5568; margin:0 0 3mm; line-height:1.4; }}
.caja {{ border-left:3px solid #c8602a; background:#f6f7f9; padding:2.5mm 4mm; margin:0 0 4mm; line-height:1.45; }}
.caja b {{ color:#14284b; }}
.caja ul {{ margin:1mm 0 0; padding-left:5mm; }}
table {{ width:100%; border-collapse:collapse; }}
thead th {{ background:#14284b; color:#fff; text-align:left; padding:2mm; font-size:8pt; }}
thead {{ display:table-header-group; }}
td {{ border-bottom:1px solid #dde2ea; padding:1.6mm 2mm; vertical-align:top; line-height:1.35; }}
tr {{ page-break-inside:avoid; }}
tr.grupo td {{ background:#e8ecf3; color:#14284b; font-weight:700; font-size:9pt; padding:1.8mm 2mm; }}
.ap {{ font-weight:600; width:14%; }}
td:nth-child(2) {{ width:21%; }} td:nth-child(3) {{ width:38%; }} td:nth-child(4) {{ width:7%; text-align:center; }} td:nth-child(5) {{ width:20%; }}
.est {{ display:inline-block; font-weight:700; font-size:7.8pt; padding:0.4mm 1.6mm; border-radius:2px; }}
.est.dentro {{ background:#dcefe1; color:#1d5c32; }}
.est.aparte {{ background:#fde9d9; color:#8a3d12; }}
.est.mixto {{ background:#fff4cc; color:#6b5300; }}
.est.no {{ background:#f3d6d6; color:#8b1c1c; }}
.est.preg {{ background:#dde6f5; color:#1f3d73; }}
.nota {{ color:#4a5568; font-size:7.8pt; margin-top:0.8mm; }}
.comp {{ display:inline-block; min-width:7mm; font-weight:700; font-size:10pt; padding:0.3mm 1mm; border-radius:2px; }}
.c-baja {{ color:#1d5c32; }} .c-media {{ color:#8a6d00; }} .c-alta {{ color:#a12a12; }}
.pie {{ margin-top:3mm; color:#4a5568; font-size:7.6pt; line-height:1.4; }}
</style></head><body>
<h1>AQO Producciones · Dossier de Iván frente al correo de info@</h1>
<p class="sub">Dossier «Organización y protocolo funcional» (9-dic-2026) cruzado con el correo enviado desde info@ el 10-dic-2026 a las 16:41 («Re: RE: Flujo de trabajo Aqo producciones»). Uso interno.</p>
<div class="caja">
<b>¿Recoge el correo todos los puntos del dossier?</b> No del todo. Lo resume en 14 frases (7 dentro y 7 aparte) y cubre la mayor parte, pero estos puntos <b>no aparecen</b> ni dentro ni aparte:
<ul>
<li>Encuesta de satisfacción (5.6), promoción de eventos con TicketVip (M05) y análisis de resultados de Marketing (M07).</li>
<li>Control del presupuesto por departamento (9.5): el correo solo habla de desviaciones por evento.</li>
<li>Fichajes y personal (PRL, cursos, contratos) de Producción y Hostelería; hoja de ruta; coordinación durante el evento (7.4).</li>
<li>Bandeja central, OCR y bandejas de validación de facturas (11.2.1, 11.2.3, 11.2.6): son del módulo de Contabilidad ya contratado, pero el correo no lo dice.</li>
<li>Códigos de imputación del proveedor y reglas de clasificación (11.2.4 y 11.2.5).</li>
<li>Impuestos y AEAT (IVA, IRPF, Sociedades) del 11.7.</li>
<li>Tipología del evento con plantillas (Gestión).</li>
<li>Certificado digital y FACe que pidió Miguel (llegó después del correo).</li>
</ul>
<div style="margin-top:1.5mm">{total} puntos · {resumen}</div>
</div>
<table>
<thead><tr><th>Apartado del dossier</th><th>¿Está en el correo?</th><th>Qué piden exactamente</th><th>Complejidad (0-10)</th><th>Coste de mantenimiento</th></tr></thead>
<tbody>
{''.join(filas_html)}
</tbody></table>
<p class="pie"><b>Complejidad:</b> cuánto costaría hacerlo desde cero (0 = no es software; 10 = proyecto propio con normativa o integraciones externas). <b>Mantenimiento:</b> coste mensual aproximado además del servidor actual (IA, servicios externos, licencias) y, cuando no hay coste en euros, lo que obliga a dedicar horas. Cifras orientativas, a revisar con Christian.</p>
</body></html>"""

out = pathlib.Path(__file__).with_name("cruce.html")
out.write_text(doc, encoding="utf-8")
print(out, total, cuenta)
