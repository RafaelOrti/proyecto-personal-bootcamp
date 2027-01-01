#!/usr/bin/env python3
"""Word: demandas del dossier de Iván y respuesta del correo de info@ (10-dic-2026).
Uso: python3 word.py salida.docx"""
import sys, docx
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# (qué piden, qué piden exactamente, cuesta desarrollar, mantenimiento)
SI = [
    ("Usuarios por departamento",
     "Un usuario por persona en Comercial, Gestión, Producción, Hostelería, Financiero, Marketing, Contabilidad y Dirección, con acceso a Eventos y Contabilidad según el departamento (Gestión y Contabilidad sin Panel).",
     "Poco · 3/10", "No"),
    ("Alta del evento y avisos",
     "Comercial da de alta el evento con los datos básicos y salta un aviso a Gestión; Gestión asigna departamentos y cada uno recibe aviso con su responsable.",
     "Poco · 3/10", "Sí, poco · correos de aviso 1-3 €/mes"),
    ("Expediente por evento",
     "Un expediente único por evento con código, cliente, recinto, fechas de montaje y desmontaje, contrato, importe, IVA, responsables, documentos y estado.",
     "Poco · 3/10", "Sí, poco · almacenamiento de documentos 1-5 €/mes"),
    ("Aprobación del presupuesto",
     "Producción envía el presupuesto del evento y no puede contratar hasta que lo apruebe Dirección o Financiero; queda registrado quién y cuándo.",
     "Medio · 4/10", "No"),
    ("Presupuesto frente a gasto real",
     "Cada factura se asigna a su evento y partida; se compara con lo presupuestado y avisa de las desviaciones.",
     "Medio · 5/10", "No"),
    ("Cuenta de resultados por evento",
     "Ingresos, barras, facturas de proveedores, personal y costes de Producción y Hostelería de cada evento, con margen previsto y real.",
     "Poco · 3/10", "No"),
    ("Almacén, barras y panel general",
     "Entradas, salidas, devoluciones, mermas e inventario; pedidos; barras y recaudaciones; panel con los indicadores de los eventos.",
     "Medio · 4/10", "No"),
]
NO = [
    ("Circuito de autorizaciones de Dirección",
     "Dirección aprueba todos los presupuestos comerciales y anuales, gastos fuera de presupuesto, todos los pagos a proveedores, precios de barras, licitaciones, inversiones y financiación, con registro de usuario, fecha, importe y versión.",
     "Medio · 6/10", "No · se configura una vez y no cambia"),
    ("Tareas por departamento",
     "Gestión asigna tareas con responsable y plazo; cada tarea tiene estado, avisos y se mide su cumplimiento.",
     "Medio · 5/10", "Sí, poco · correos de aviso 1-3 €/mes"),
    ("Paneles por departamento",
     "Un panel de control propio para cada departamento; para Comercial, el de la maqueta que mandó Iván en otro correo (fuera del dossier).",
     "Medio · 5/10", "No"),
    ("Herramienta de Comercial (CRM)",
     "Clientes y oportunidades con origen y estado; presupuestos sin crear evento; «Ofertas presentadas» con versiones y estados; botón «Convertir en evento»; motivo de pérdida y tasa de conversión; listado de cachés.",
     "Medio-alto · 6/10", "Sí, horas · se usa a diario y pedirán cambios"),
    ("Herramienta de Marketing",
     "Calendario de publicaciones, gestión de redes sociales, campañas en redes y buscadores con inversión y conversiones, y registro de contactos.",
     "Alto · 8/10", "Sí, alto · las conexiones con Meta y Google cambian; 100-300 €/mes en horas"),
    ("Herramienta de Financiero",
     "Previsión de tesorería (cobros, pagos, nóminas, impuestos, préstamos, saldo), financiación (préstamos, pólizas, leasing) y presupuesto anual por departamento. Sin conexión con el banco: los extractos se suben a mano.",
     "Medio · 5/10", "No · sin conexión con el banco"),
    ("Licitaciones y repositorio documental",
     "Licitaciones con plazos, requisitos y documentación; biblioteca de empresa en 9 categorías (escrituras, AEAT, seguros, laboral, proveedores, vehículos, equipos, licitaciones, procedimientos).",
     "Poco · 3/10", "Sí, poco · almacenamiento 1-5 €/mes"),
    ("Comprometido y comparativo de ofertas",
     "Ver lo comprometido en pedidos y contratos antes de que llegue la factura; pedir y comparar presupuestos de varios proveedores.",
     "Medio · 5/10", "No"),
    ("Facturas de venta, cobros y conciliación",
     "Emitir facturas a clientes desde el programa con autorización de Comercial y Dirección; seguir los cobros; conciliar con el banco.",
     "Alto · 7/10", "Sí, alto · Verifactu y normativa de facturación"),
    ("TPV de Hostelería",
     "Las ventas de cada barra pasan solas del TPV al programa; Hostelería valida el cierre de cada barra.",
     "Alto · 8/10", "Sí, alto · depende de la API del proveedor del TPV"),
    ("Firma electrónica",
     "Firmar contratos de artistas, ayuntamientos y proveedores con DocuSign o similar desde el expediente.",
     "Poco · 3/10", "No · no depende de DocuSign ni de nadie"),
]
FALTA = [
    ("Encuesta de satisfacción",
     "Al terminar el evento, tarea automática a Comercial para enviar una encuesta al cliente; respuestas ligadas al evento y al cliente; valoración media y motivos.",
     "Medio · 4/10", "Sí, poco · correos y formulario público 1-3 €/mes"),
    ("Promoción y resultados de Marketing",
     "Plan de marketing por evento y medir su impacto (ventas de TicketVip); contactos pasados a Comercial, clientes conseguidos, coste por contacto y rentabilidad de campañas.",
     "Medio · 4/10", "Sí, poco · depende de que TicketVip mantenga su API"),
    ("Control del presupuesto por departamento",
     "Seguimiento mensual del presupuesto de cada departamento, alerta al acercarse al límite; cada responsable ve su presupuesto, comprometido, gasto y saldo.",
     "Medio · 5/10", "No"),
    ("Fichajes y personal",
     "Fichajes del personal y de equipos de carga y descarga (Producción); fichajes de camareros y taquilleros (Hostelería).",
     "Medio · 5/10", "No · se hace una vez, sin coste mensual"),
    ("Contratos, PRL y cursos",
     "Contratos, formación de PRL y cursos de camareros, taquilleros y auxiliares (Hostelería).",
     "Poco · 2/10", "Sí, poco · almacenamiento de documentos"),
    ("Hoja de ruta",
     "Hoja de ruta del evento para Producción y Hostelería.",
     "Poco · 3/10", "No"),
    ("Bandeja central de facturas",
     "Todas las facturas (correo, PDF, escáner, foto) entran a una bandeja; sin duplicados; reparto automático a las bandejas de Comercial, Producción o Marketing.",
     "Medio-alto · 6/10", "Sí, poco · buzón de correo 1-5 €/mes"),
    ("Lectura OCR con IA",
     "Leer proveedor, CIF, número, fechas, bases, impuestos y total de cada factura; corregir a mano; avisar de duplicados.",
     "Alto · 7/10", "Sí · IA 0,01-0,03 € por factura (500 facturas/mes = 5-15 €/mes)"),
    ("Bandejas de validación",
     "Cada responsable valida, devuelve, corrige el evento o divide la factura entre eventos, con usuario, fecha y motivo.",
     "Medio · 4/10", "No"),
    ("Códigos y reglas de clasificación",
     "Códigos tipo AQO-COM-001 en la ficha del proveedor, referencia única por pedido, orden de prioridad configurable y opción «sin evento / gasto de estructura».",
     "Medio · 4/10", "No · los configuran ellos a mano"),
    ("Impuestos y AEAT",
     "Liquidaciones de IVA, retenciones de IRPF, Impuesto sobre Sociedades y declaraciones a la AEAT.",
     "Muy alto · 9/10", "Sí, alto · la normativa cambia cada año (lo hace A3)"),
    ("Cierre contable",
     "Cierre mensual y anual con revisión de saldos, impuestos, ingresos de TPV e informe mensual.",
     "Alto · 7/10", "Sí, horas · ligado a A3"),
    ("Tipología y plantillas",
     "Gestión elige el tipo de evento (Gran Formato, Cultural, Intermediación, Oasis) y el programa muestra solo los campos y tareas de esa plantilla.",
     "Poco · 3/10", "No"),
    ("Calendario compartido",
     "Un calendario común que cada departamento ve según sus permisos.",
     "Poco · 3/10", "No"),
    ("Permisos por acción",
     "Permisos separados de consultar, crear, editar, validar, autorizar, exportar y administrar, no solo por módulo.",
     "Medio · 5/10", "No · se configura una vez y no se toca"),
    ("Historial de cambios",
     "Guardar quién cambió qué y cuándo, con versiones, en todos los datos importantes.",
     "Medio · 4/10", "No"),
    ("Incidencias",
     "Registro de incidencias en Comercial, Producción y Hostelería, ligado al evento.",
     "Poco · 3/10", "No"),
    ("Pedido base de Hostelería",
     "Al activar Hostelería, el programa propone un pedido de bebidas y material según el aforo del evento.",
     "Medio · 5/10", "No"),
    ("Cierre administrativo",
     "Comprobar que el expediente tiene toda la documentación antes de cerrarlo y listado de eventos terminados.",
     "Poco · 2/10", "No"),
    ("Duda 1 · Códigos F01-F09",
     "El dossier numera los procesos de Financiero de F01 a F09 (tesorería, liquidez, presupuestos, análisis de eventos, rentabilidad, desviaciones, financiación, informes a Dirección y previsiones). Preguntan si esa numeración será la definitiva.",
     "Nada · 1/10", "No"),
    ("Duda 2 · Tesorería",
     "Financiero planifica y controla la tesorería, pero el apartado 11.8 pone también una pantalla de tesorería en Contabilidad. Falta decidir qué pantallas y qué acciones son de cada uno.",
     "Nada · 1/10", "No"),
    ("Duda 3 · Permisos de Dirección",
     "Se describe qué autoriza y supervisa Dirección, pero no a qué módulos entra ni qué puede crear, editar o borrar.",
     "Nada · 1/10", "No"),
    ("Duda 4 · Costes y turnos de taquilla",
     "Si los taquilleros van en Hostelería o en Comercial (esto sí lo preguntamos), falta saber cómo se separan sus costes, turnos y responsabilidades.",
     "Poco · 2/10", "No"),
    ("Duda 5 · Cierre único",
     "Producción cierra su parte (7.5) y Hostelería controla ventas y almacén, pero no hay un formulario final común para dar el evento por cerrado entre los dos.",
     "Poco · 2/10", "No"),
]
FUERA = [
    ("Certificado digital y FACe",
     "Tener el certificado digital de la empresa en el programa para firmar contratos y subir facturas a FACe (lo pidió Miguel el 10 de diciembre, aparte del dossier).",
     "Alto · 7/10", "Sí · guardar el certificado de forma segura 1-5 €/mes y cambios de FACe"),
]


# Recomendación: ceder bastante, sin subir el mantenimiento
REC = {
 "Expediente por evento": "Limitado: incluye 200 MB de almacenamiento por evento, solo PDF e imágenes comprimidas. A partir de ahí se cobrará aparte.",
 "Circuito de autorizaciones de Dirección": "Sí, ceder. Es el mismo mecanismo que la aprobación del presupuesto; sin coste mensual.",
 "Tareas por departamento": "Sí, ceder. Sin coste mensual.",
 "Paneles por departamento": "Sí, ceder: un panel cerrado por departamento, no rediseños sin fin.",
 "Herramienta de Comercial (CRM)": "No, por tres motivos:\n1. Es un producto entero, no una adaptación: clientes, oportunidades, ofertas con versiones, estados y conversión son el núcleo de un CRM y hacerlo bien son semanas de trabajo.\n2. Mantenimiento: Comercial lo usa a diario y genera peticiones de cambio continuas (campos, estados, informes).\n3. Ya existen CRM hechos (HubSpot, Pipedrive, Zoho CRM), desde gratis hasta unos 15 € por usuario al mes, que lo resuelven mejor.\nAlternativa: presupuestarlo como ampliación, o usar un CRM del mercado y que la oferta ganada dé de alta el evento.",
 "Herramienta de Marketing": "No, por tres motivos:\n1. Mantenimiento: conectar con Meta, Instagram, TikTok y Google obliga a seguir sus cambios, que llegan varias veces al año; 100-300 €/mes en horas.\n2. Ya existen herramientas hechas para esto (Meta Business Suite, Google Ads, Metricool) que lo hacen mejor y más barato.\n3. No está en el contrato firmado.\nAlternativa: registro de contactos y calendario de publicaciones a mano dentro del programa.",
 "Herramienta de Financiero": "No, por tres motivos:\n1. Es una herramienta nueva, no una adaptación: tesorería, financiación y presupuestos anuales por departamento son un módulo financiero completo.\n2. Datos que el programa no tiene: nóminas, seguros sociales, impuestos, préstamos y saldos vienen de A3, la gestoría y los bancos; sin conexión habría que cargarlos a mano cada mes.\n3. Riesgo: una previsión de tesorería que no cuadra con el banco lleva a decisiones equivocadas; es peor que no tenerla.\nAlternativa: presupuestarlo como ampliación. Mientras, el programa ya da la liquidez de los eventos.",
 "Licitaciones y repositorio documental": "Limitado: incluye 5 GB de almacenamiento en total para licitaciones y repositorio, solo PDF e imágenes comprimidas. A partir de ahí se cobrará aparte.",
 "Comprometido y comparativo de ofertas": "Sí, ceder. Sin coste mensual.",
 "Facturas de venta, cobros y conciliación": "No, por tres motivos:\n1. Normativa: emitir facturas obliga a cumplir Verifactu y la normativa de facturación, que cambia; un error es una sanción para AQO.\n2. Ya lo hace A3, que está homologado para ello.\n3. Conciliación bancaria: exige importar los extractos de cada banco, cada uno con su formato, y cuadrar movimiento a movimiento; es otro producto.\nAlternativa: ver en el programa los cobros pendientes y los eventos pendientes de facturar.",
 "TPV de Hostelería": "No conectar, por tres motivos:\n1. Dependencia: cada TPV tiene su propia conexión; si el proveedor la cambia o la cobra, se rompe y el arreglo es nuestro.\n2. Mantenimiento: hay que vigilar la conexión en cada evento, en tiempo real.\n3. No está en el contrato firmado (sí el control de recaudaciones de barras).\nAlternativa: importar el cierre de cada barra con el Excel que saca el TPV.",
 "Firma electrónica": "Limitado: un panel de firma propio, sin DocuSign.\nCómo funciona: cada persona autorizada (por ejemplo Nemesio o Tania) sube una vez la imagen de su firma. Al subir o generar un contrato en PDF, pulsa «Firmar» y el programa pone su firma, la fecha y un código de verificación. Queda registrado quién firmó, cuándo y qué documento; si después alguien cambia el PDF, se detecta.\nLimitaciones:\n1. Solo vale para contratos con privados (artistas, proveedores): es una firma electrónica simple, válida si las dos partes la aceptan.\n2. No vale para ayuntamientos ni Administración, que piden firma con certificado digital: esos se siguen firmando con Autofirma.\n3. Solo firma AQO: la otra parte firma por su cuenta y se sube el PDF firmado.\n4. Solo firman los usuarios autorizados y la imagen de la firma no se puede descargar.\n5. Quien sube su firma es responsable de su uso y de los documentos que firme con ella.",
 "Encuesta de satisfacción": "Limitado: el programa genera el enlace de la encuesta y Comercial lo envía desde su propio correo. Así no hay envíos nuestros ni coste mensual.",
 "Promoción y resultados de Marketing": "Limitado: solo leer de la API de TicketVip las ventas de cada evento y mostrarlas. Nada más.",
 "Control del presupuesto por departamento": "Sí, ceder. Sin coste mensual.",
 "Fichajes y personal": "Sí. Está en el contrato firmado (Módulo 1: control de fichajes, personal y nóminas).",
 "Contratos, PRL y cursos": "Limitado: solo adjuntar los documentos en la ficha de cada trabajador. Incluye 20 MB por trabajador, solo PDF e imágenes comprimidas. A partir de ahí se cobrará aparte.",
 "Hoja de ruta": "Sí. Está en el contrato firmado (Módulo 1: hojas de ruta y coordinación de oficios).",
 "Bandeja central de facturas": "Sí. Ya es parte de lo contratado.",
 "Lectura OCR con IA": "Sí. Ya es parte de lo contratado; el coste de IA es bajo.",
 "Bandejas de validación": "Sí. Ya es parte de lo contratado.",
 "Códigos y reglas de clasificación": "Limitado: solo código de pedido y proveedor habitual, sin reglas automáticas. Los códigos de cada proveedor los configuran ellos a mano en su ficha. Lo que no se clasifique se queda en la bandeja central para que lo asignen a mano.",
 "Impuestos y AEAT": "No, por tres motivos:\n1. Ya lo hace A3, que está hecho y homologado para esto.\n2. Riesgo: un error en una declaración es una sanción de Hacienda para AQO.\n3. Mantenimiento: la normativa y los modelos cambian cada año.\nEl programa sí marcará en cada factura el IVA y la retención y lo pasará a A3.",
 "Cierre contable": "No, por dos motivos:\n1. Ya lo hace A3: el cierre se hace sobre la contabilidad oficial, que está en A3.\n2. Tener la contabilidad en dos sitios hace que no cuadren.\nEl programa sí da la información de cada evento para el cierre (cuenta de resultados por evento).",
 "Tipología y plantillas": "Sí, ceder.",
 "Calendario compartido": "Sí, ceder.",
 "Permisos por acción": "Sí, con los 7 niveles: se configuran una vez al principio y no se tocan más, así que no hay mantenimiento. Solo costaría si más adelante se añaden pantallas nuevas, y eso se presupuesta aparte.",
 "Historial de cambios": "Sí, ceder.",
 "Incidencias": "Sí, ceder.",
 "Pedido base de Hostelería": "Sí, ceder.",
 "Cierre administrativo": "Sí, ceder.",
 "Duda 1 · Códigos F01-F09": "Sí, ceder. Es solo una etiqueta en cada proceso; se usa la que digan.",
 "Duda 2 · Tesorería": "Sí, ceder. Una sola pantalla de tesorería: Financiero la edita y Contabilidad la consulta.",
 "Duda 3 · Permisos de Dirección": "Sí, ceder. Dirección como administración, con acceso a todo (ya lo dijimos en el correo).",
 "Duda 4 · Costes y turnos de taquilla": "Sí, ceder. Taquilleros como personal del evento con su propio centro de coste; turnos con los fichajes ya contratados.",
 "Duda 5 · Cierre único": "Sí, ceder. Un checklist final común; el contrato ya incluye el checklist de comprobación de evento.",
 "Certificado digital y FACe": ("No, por cuatro motivos:\n"
   "1. Riesgo: guardar el certificado en nuestro servidor es guardar la llave de la empresa. Si alguien la consigue, por un fallo, un empleado o un ataque, puede firmar en nombre de AQO, ver su Hacienda o presentar cosas. Y la responsabilidad sería nuestra, por custodiarlo.\n"
   "2. Depende de algo que no hacemos: para subir una factura a FACe primero hay que emitirla en formato Facturae, y las facturas de venta las sigue emitiendo A3 (Verifactu). Sin emitir facturas, no hay nada que subir.\n"
   "3. Quién firma: el certificado es del representante legal. Si queda en el programa para que firme cualquier empleado, se firma en su nombre sin que lo vea cada vez.\n"
   "4. Mantenimiento: el certificado caduca cada 2 a 4 años y hay que renovarlo y volver a cargarlo, y FACe cambia sus requisitos.\n"
   "Alternativa: el programa prepara el contrato en PDF y lo firman con Autofirma en su ordenador; las facturas a ayuntamientos se suben a FACe desde A3 o desde la web de FACe."),
}

# Texto literal de la versión anterior (columna «Qué piden»)
H3="Herramientas de Comercial (clientes, oportunidades, presupuestos comerciales, conversión), de Marketing (campañas, redes, contactos) y de Financiero (tesorería, financiación, presupuestos anuales)."
H7="Facturas de venta y cobros, conciliación bancaria, conexión con el TPV de Hostelería y firma electrónica."
FI="Fichajes y personal (contratos, PRL, cursos) de Producción y Hostelería; hoja de ruta."
BA="Bandeja central de facturas, lectura OCR y bandejas de validación por departamento."
LIT = {
 "Usuarios por departamento": "Usuarios por departamento (Comercial, Gestión, Producción, Hostelería, Financiero, Marketing, Contabilidad y Dirección), con su acceso a Eventos y a Contabilidad.",
 "Alta del evento y avisos": "Alta del evento desde Comercial con aviso a Gestión, y aviso a cada departamento cuando se le asigna un evento.",
 "Expediente por evento": "Expediente por evento, con sus datos, contratos y documentos.",
 "Aprobación del presupuesto": "Aprobación del presupuesto antes de contratar: Producción lo envía y Dirección o Financiero lo aprueba.",
 "Presupuesto frente a gasto real": "Presupuesto frente a gasto real: cada factura a su evento y partida, con aviso de desviaciones.",
 "Cuenta de resultados por evento": "Cuenta de resultados por evento (facturas, barras, personal, costes de Producción y Hostelería).",
 "Almacén, barras y panel general": "Almacén, pedidos, barras y recaudaciones, y panel general con los indicadores de los eventos.",
 "Circuito de autorizaciones de Dirección": "Circuito completo de autorizaciones de Dirección: gastos extraordinarios, pagos, precios, licitaciones, inversiones y financiación.",
 "Tareas por departamento": "Gestión de tareas por departamento, con plazos, estados e indicadores de cumplimiento.",
 "Paneles por departamento": "Paneles de control propios de cada departamento (y el panel Comercial que Iván mandó en otro correo, fuera del dossier).",
 "Herramienta de Comercial (CRM)": H3, "Herramienta de Marketing": H3, "Herramienta de Financiero": H3,
 "Licitaciones y repositorio documental": "Licitaciones y repositorio documental de empresa (escrituras, seguros, vehículos, procedimientos).",
 "Comprometido y comparativo de ofertas": "Control de lo comprometido (pedidos y contratos antes de la factura) y comparativo de ofertas de proveedores.",
 "Facturas de venta, cobros y conciliación": H7, "TPV de Hostelería": H7,
 "Firma electrónica": "Firma electrónica de contratos (tipo DocuSign).",
 "Encuesta de satisfacción": "Encuesta de satisfacción al cliente tras cada evento.",
 "Promoción y resultados de Marketing": "Promoción de eventos (ventas de TicketVip) y análisis de resultados de Marketing.",
 "Control del presupuesto por departamento": "Control del presupuesto por departamento, con alertas.",
 "Fichajes y personal": FI, "Contratos, PRL y cursos": FI, "Hoja de ruta": FI,
 "Bandeja central de facturas": BA, "Lectura OCR con IA": BA, "Bandejas de validación": BA,
 "Códigos y reglas de clasificación": "Códigos de imputación del proveedor y reglas de clasificación de facturas.",
 "Impuestos y AEAT": "Impuestos y declaraciones a la AEAT (IVA, IRPF, Sociedades).",
 "Cierre contable": "Cierre contable mensual y anual, con su informe.",
 "Tipología y plantillas": "Tipología del evento con plantillas.",
 "Calendario compartido": "Calendario compartido con acceso según los permisos de cada departamento.",
 "Permisos por acción": "Permisos por acción (consultar, crear, editar, validar, autorizar, exportar), no solo por módulo.",
 "Historial de cambios": "Historial de cambios y versiones de cada dato (quién, cuándo, qué cambió).",
 "Incidencias": "Registro de incidencias en Comercial, Producción y Hostelería.",
 "Pedido base de Hostelería": "Pedido base automático de Hostelería según el aforo del evento.",
 "Cierre administrativo": "Cierre administrativo del evento con listado de eventos terminados.",
 **{k: "Las 5 dudas del apartado 16 que no preguntamos: códigos F01-F09, tesorería (Financiero o Contabilidad), permisos de Dirección, costes y turnos de taquilla, cierre único de Producción y Hostelería." for k in ["Duda 1 · Códigos F01-F09","Duda 2 · Tesorería","Duda 3 · Permisos de Dirección","Duda 4 · Costes y turnos de taquilla","Duda 5 · Cierre único"]},
 "Certificado digital y FACe": "Certificado digital de la empresa para firmar contratos y subir facturas a FACe (Miguel, 10 de diciembre).",
}

import re as _re
_NUM = {1: "un motivo", 2: "dos motivos", 3: "tres motivos", 4: "cuatro motivos", 5: "cinco motivos", 6: "seis motivos"}
def limpiar(rec):
    lineas = rec.split("\n")
    lineas = [l for l in lineas if not _re.match(r"^\d+\. No está en el contrato firmado", l)]
    n = 0; out = []
    for l in lineas:
        m = _re.match(r"^\d+\. (.*)$", l)
        if m:
            n += 1; out.append(f"{n}. {m.group(1)}")
        else:
            out.append(l)
    if n:
        out[0] = _re.sub(r"por (un|dos|tres|cuatro) motivos?", "por " + _NUM[n], out[0])
    return "\n".join(out)

import os as _os
PRES = _os.environ.get("PRESENTAR") == "1"
_REP = [
 ("AQO · Lo que piden y lo que les dijimos en el correo", "AQO Producciones · Alcance de la plataforma"),
 ("Qué piden exactamente", "Detalle"), ("¿Lo recomiendo?", "Propuesta"),
 ("Sí (ya acordado).", "Incluido."),
 ("Sí, con los 7 niveles: se configuran una vez al principio y no se tocan más, así que no hay mantenimiento. Solo costaría si más adelante se añaden pantallas nuevas, y eso se presupuesta aparte.",
  "Incluido, con los 7 niveles: se configuran una vez al principio y quedan fijos. Las pantallas nuevas que se añadan más adelante se presupuestan aparte."),
 ("Sí. Ya es parte de lo contratado; el coste de IA es bajo.", "Incluido."),
 ("Sí. Ya es parte de lo contratado.", "Incluido."),
 ("Sí. Está en el contrato firmado (", "Incluido ("),
 ("Sí, ceder: un panel cerrado por departamento, no rediseños sin fin.", "Incluido: un panel por departamento, con el diseño cerrado al inicio."),
 ("Sí, ceder. Es solo una etiqueta en cada proceso; se usa la que digan.", "Incluido. Se usa como etiqueta de cada proceso, con la codificación que AQO confirme."),
 ("Sí, ceder. Es el mismo mecanismo que la aprobación del presupuesto; sin coste mensual.", "Incluido."),
 ("Sí, ceder. Sin coste mensual.", "Incluido."),
 ("Sí, ceder.", "Incluido."), ("Sí, ceder:", "Incluido:"),
 (" (ya lo dijimos en el correo)", ""),
 ("Limitado:", "Incluido con límites:"),
 ("Así no hay envíos nuestros ni coste mensual.", "Así los correos salen desde la cuenta de AQO."),
 ("Los códigos de cada proveedor los configuran ellos a mano en su ficha.", "Los códigos de cada proveedor los configura AQO en su ficha."),
 ("para que lo asignen a mano", "para asignarlo a mano"),
 ("No conectar, por", "Fuera de alcance la conexión directa, por"),
 ("No, por", "Fuera de alcance, por"),
 (", desde gratis hasta unos 15 € por usuario al mes, que lo resuelven mejor", ", a un coste muy bajo, que lo resuelven mejor"),
 ("; 100-300 €/mes en horas", "; el coste de mantenimiento sería muy alto"),
 ("se rompe y el arreglo es nuestro", "se rompe y hay que rehacerla"),
 ("guardar el certificado en nuestro servidor", "guardar el certificado en el servidor de la plataforma"),
 (" Y la responsabilidad sería nuestra, por custodiarlo.", " Custodiarlo exige medidas de seguridad muy costosas."),
 ("Depende de algo que no hacemos", "Depende de la emisión de facturas"),
 ("(y el panel Comercial que Iván mandó en otro correo, fuera del dossier)", "(incluido el panel Comercial propuesto por AQO)"),
 ("el de la maqueta que mandó Iván en otro correo (fuera del dossier)", "el de la maqueta propuesta por AQO"),
 ("Las 5 dudas del apartado 16 que no preguntamos:", "Puntos pendientes del apartado 16:"),
 (" (esto sí lo preguntamos),", ","),
 ("(lo pidió Miguel el 10 de diciembre, aparte del dossier)", "(petición de Miguel del 10 de diciembre)"),
]
def P(t):
    if not PRES: return t
    for a, b in _REP: t = t.replace(a, b)
    if t == "Qué piden": t = "Petición"
    if t.startswith("Sí. "): t = "Incluido. " + t[4:]
    return t

# Correo de Eva (Contabilidad), 11-dic-2026
EVA = [
    ("Eva · Tickets", "Registrar los tickets que llegan por correo.", "", ""),
    ("Eva · Gastos sin IVA", "Registrar gastos sin IVA y otros servicios.", "", ""),
    ("Eva · Nóminas", "Registrar las nóminas.", "", ""),
    ("Eva · Abonos", "Que los abonos sigan su proceso de registro, igual que las facturas.", "", ""),
    ("Eva · Cuentas contables", "No tener que decirnos la cuenta contable de cada documento o proceso cada vez que surja.", "", ""),
    ("Eva · Impuestos y tasas", "Contabilizar impuestos y tasas desde la aplicación.", "", ""),
    ("Eva · Pagos y otra documentación", "Registrar pagos que aún no están registrados y gestionar la otra documentación que llega por correo (administrativa y contable).", "", ""),
    ("Eva · Contabilidad completa", "«Ir construyendo una herramienta que recoja nuestra forma de trabajar y contemple las distintas necesidades del departamento», registrando desde la aplicación «lo que no es una factura y nómina».", "", ""),
    ("Eva · Varias empresas", "Trabajar AQO y UNIVERSION (y OASIS diferenciado; Mabel lleva otras empresas y tiene que verlo todo), con informes de Financiero unificados de AQO y UNIVERSION por evento.", "", ""),
    ("Eva · Cuentas de retenciones", "Unificar las cuentas de retenciones de todas las empresas, con traspaso de saldos y anulación de las cuentas anteriores.", "", ""),
    ("Eva · Préstamos y leasing", "Intereses de préstamos y gastos de pólizas por banco; cuadros de Triodos y Caixa Leasing.", "", ""),
]
LIT.update({k[0]: k[0].replace("Eva · ", "") for k in EVA})
REC.update({
 "Eva · Tickets": "Sí. Está en el contrato firmado (Módulo 2: procesamiento, lectura y clasificación de tickets y albaranes).",
 "Eva · Gastos sin IVA": "Sí. Se leen y clasifican como gasto por partida y tipo, con IVA cero, y pasan a A3.",
 "Eva · Nóminas": "Sí. Está en el contrato firmado (Módulo 1: control de fichajes, personal y nóminas).",
 "Eva · Abonos": "Limitado: los abonos de mercancía por evento ya están en el almacén; las facturas rectificativas de proveedores se leen y clasifican como una factura más y pasan a A3, donde se contabilizan.",
 "Eva · Cuentas contables": "Limitado: Eva configura ella misma en la aplicación su tabla de cuentas por tipo de documento y por proveedor. El programa precarga esa cuenta y lo pasa a A3. Así no hay que indicarlas caso a caso.",
 "Eva · Impuestos y tasas": "No, por dos motivos:\n1. Contabilizar y liquidar impuestos es trabajo de A3: la aplicación clasifica el IVA y la retención de cada documento, y la tasa como gasto, y lo pasa a A3.\n2. Un error en un impuesto es una sanción para AQO, y la normativa cambia cada año.",
 "Eva · Pagos y otra documentación": "No, por dos motivos:\n1. Los pagos se registran y concilian en A3 y en el banco; la aplicación solo calcula los periodos medios de cobro y pago.\n2. La aplicación identifica qué correos no son facturas y los guarda con sus adjuntos, pero su gestión administrativa sigue en manos de cada departamento.",
 "Eva · Contabilidad completa": "No, por tres motivos:\n1. En realidad sería rehacer A3: un programa de contabilidad completo (asientos de todo tipo, plan contable, impuestos, cierres, cuentas anuales) es un producto entero, no una adaptación.\n2. A3 es un programa comercial que se paga por suscripción, mantenido por equipos enteros y actualizado cada año con la normativa. Replicarlo tendría un coste de desarrollo y de mantenimiento muy superior al de todo el proyecto.\n3. AQO ya tiene A3 y su asesoría: lo útil es que la aplicación prepare y precargue la información, y A3 contabilice.\nAlternativa: la aplicación recoge, lee, clasifica y valida; A3 sigue siendo el programa de contabilidad.",
 "Eva · Varias empresas": "No, por dos motivos:\n1. La plataforma está planteada para AQO Producciones; cada empresa más multiplica la configuración, los permisos, las cuentas y la conexión con A3.\n2. Un informe unificado AQO y UNIVERSION exige criterios comunes de centros de coste y cuentas entre empresas, que hoy no existen.\nAlternativa: presupuestarlo como ampliación una vez esté funcionando AQO.",
 "Eva · Cuentas de retenciones": "No, por un motivo:\n1. Es una decisión contable de los gerentes y su asesoría, y el traspaso de saldos se hace en A3. La aplicación usará las cuentas que decidan.",
 "Eva · Préstamos y leasing": "No, por un motivo:\n1. Los intereses y gastos de pólizas se contabilizan en A3; el seguimiento de préstamos y financiación es parte de la herramienta de Financiero, que se presupuesta aparte.",
})

d = docx.Document()
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(8.5)
sec = d.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
sec.left_margin = sec.right_margin = Cm(1.6); sec.top_margin = sec.bottom_margin = Cm(1.5)

h = d.add_paragraph(); r = h.add_run(P("AQO · Lo que piden y lo que les dijimos en el correo")); r.bold = True; r.font.size = Pt(15)
d.add_paragraph("Respuesta al «Dossier de organización y protocolo funcional» del 9 de diciembre de 2026. Verde: incluido. Amarillo: incluido con límites. Rojo: fuera de alcance, con su motivo y una alternativa." if PRES else "Dossier de Iván del 9 de diciembre de 2026 y correo enviado desde info@ el 10 de diciembre. "
                "Coste de desarrollo de 0 a 10 (0 = nada que programar, 10 = proyecto propio). "
                "Mantenimiento: lo que cuesta al mes además del servidor actual.")

def shade(c, col):
    p = c._tc.get_or_add_tcPr(); s = OxmlElement('w:shd')
    s.set(qn('w:val'), 'clear'); s.set(qn('w:fill'), col); p.append(s)

ANCHOS = [Cm(5.0), Cm(7.0), Cm(7.0), Cm(7.5)]
CAB = ("Qué piden", "Qué piden exactamente", "Notas", "¿Lo recomiendo?")

def bloque(tit, items, resp, col):
    p = d.add_paragraph(); r = p.add_run(tit); r.bold = True; r.font.size = Pt(12)
    t = d.add_table(rows=1, cols=4); t.style = 'Table Grid'
    for i, x in enumerate(CAB):
        c = t.rows[0].cells[i]; c.text = ""
        rr = c.paragraphs[0].add_run(P(x)); rr.bold = True; shade(c, 'D9DEE8')
    prev, prevcell = None, None
    for nombre, exacto, dev, mant in items:
        row = t.add_row().cells
        txt = LIT[nombre]
        if txt == prev:
            prevcell = prevcell.merge(row[0])
        else:
            row[0].text = ""; row[0].paragraphs[0].add_run(P(txt)).bold = True
            if txt in (H3, H7, LIT["Impuestos y AEAT"], LIT["Cierre contable"], LIT["Certificado digital y FACe"]): shade(row[0], 'F4B6B0')
            prev, prevcell = txt, row[0]
        row[1].text = ""
        p1 = row[1].paragraphs[0]
        for k, linea in enumerate(P(exacto).split("\n")):
            if k: p1.add_run().add_break()
            p1.add_run(linea)
        row[2].text = ""
        rec = limpiar(REC.get(nombre, "Sí (ya acordado)."))
        row[3].text = ""
        para = row[3].paragraphs[0]
        for k, linea in enumerate(P(rec).split("\n")):
            if k: para.add_run().add_break()
            para.add_run(linea)
        if rec.startswith("No"): shade(row[3], 'F4B6B0')
        elif rec.startswith("Limitado"): shade(row[3], 'FFE97A')
        elif rec.startswith("Sí"): shade(row[3], 'C6E9C9')
    for row in t.rows:
        for i, w in enumerate(ANCHOS): row.cells[i].width = w
    d.add_paragraph()

CONTA = {"Presupuesto frente a gasto real", "Firma electrónica", "Facturas de venta, cobros y conciliación", "TPV de Hostelería",
         "Bandeja central de facturas", "Lectura OCR con IA", "Bandejas de validación",
         "Códigos y reglas de clasificación", "Impuestos y AEAT", "Cierre contable", "Certificado digital y FACe"}

def seccion(titulo, filtro):
    sel = [x for x in SI + NO + FALTA + FUERA if filtro(x[0])]
    def orden(x):
        r = REC.get(x[0], "Sí")
        rojo = LIT[x[0]] in (H3, H7, LIT["Impuestos y AEAT"], LIT["Cierre contable"], LIT["Certificado digital y FACe"])
        return (0 if r.startswith("Sí") else 1 if r.startswith("Limitado") else 2, rojo, x[0] in ("Impuestos y AEAT", "Cierre contable"))
    sel.sort(key=orden)
    bloque(titulo, sel, "", "FFFFFF")

seccion("MÓDULO 1 · GENERAL (GESTIÓN DE EVENTOS)", lambda nom: nom not in CONTA)
d.add_page_break()
seccion("MÓDULO 2 · CONTABILIDAD", lambda nom: nom in CONTA)
d.add_page_break()
p = d.add_paragraph(); r = p.add_run("CORREO DE CONTABILIDAD (EVA, 11 DE DICIEMBRE DE 2026)"); r.bold = True; r.font.size = Pt(14)
d.add_paragraph("Eva pregunta cómo se registran en la aplicación los abonos, tickets, impuestos, tasas, pagos, gastos sin IVA y otra documentación, «lo que no es una factura y nómina», y plantea trabajar varias empresas (AQO, UNIVERSION, OASIS) con informes unificados. "
                "Lo que describe es, en la práctica, rehacer A3 dentro de la aplicación. La aplicación recoge, lee, clasifica y prepara la información; la contabilidad sigue en A3.")
_orig = list(EVA)
def _ord(x):
    r = REC.get(x[0], "Sí")
    return 0 if r.startswith("Sí") else 1 if r.startswith("Limitado") else 2
_orig.sort(key=_ord)
bloque("", _orig, "", "FFFFFF")
d.save(sys.argv[1])
