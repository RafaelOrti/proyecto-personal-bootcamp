"""Genera Como-vender-<carpeta>.pdf en la carpeta de cada comercial.

Uso: python3 generar_como_vender.py
Es el dossier de venta: cómo vendemos, y producto a producto qué es, a quién, qué
preguntar, qué decir, cómo se demuestra, precio y objeciones. Cada comercial lo
recibe con sus productos de especial atención primero.
Fuentes: empresa/marketing/precios-oficiales.md (manda sobre todo lo demás),
empresa/marketing/campanas/c/*/respuestas-tipo.md, inspecheck-correos.md, los textos
de producto de codeintime-web y empresa/canal/comerciales/Herramientas-por-comercial.md.
"""
import html, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)  # Comerciales/ (los scripts viven en Comerciales/scripts/)
sys.path.insert(0, AQUI)
import copy
from datos_sectores import MAPA as _MAPA, SECTORES as _SECTORES, HERRAMIENTA as _HERRAMIENTA

# El Cómo vender no lleva ningún importe nuestro (decisión del 13-oct-2026): el precio
# lo da Christian, el CTO, en la reunión. datos_sectores.py lo comparten otros
# generadores, así que aquí se sustituyen solo las frases con importes, en una copia.
def _cambia(texto, viejo, nuevo):
    assert viejo in texto, f'No encuentro en datos_sectores.py: {viejo!r}'
    return texto.replace(viejo, nuevo)

MAPA = copy.deepcopy(_MAPA)
MAPA['Daniel-Granell'] = [(sec, [(h, _cambia(u, ' (mínimo 250 €)', '') if 'mínimo 250 €' in u else u) for h, u in hs])
                          for sec, hs in MAPA['Daniel-Granell']]
SECTORES = copy.deepcopy(_SECTORES)
SECTORES['Gestorías y asesorías']['compra'] = _cambia(SECTORES['Gestorías y asesorías']['compra'], ', mínimo 250 € por cliente', '')
HERRAMIENTA = copy.deepcopy(_HERRAMIENTA)
for _k, _viejo, _nuevo in [
        ('arrow', ' Proyecto grande (9.000-18.000 €).', ' Proyecto grande.'),
        ('facturas', '1.500 € cerrados, funcionando', 'precio cerrado, funcionando'),
        ('excels', 'Proyectos de 5.000 a 15.000 €, los que más nos interesan.', 'Proyectos medianos, los que más nos interesan.'),
        ('verifactu', 'Auditoría de 690 € → paquete de 2.900 a 5.900 €', 'Auditoría técnica → paquete de adaptación'),
        ('rescate', 'Auditoría de 490 €', 'Auditoría a precio cerrado'),
        ('chatbots', 'prueba de dos semanas por 1.500 €', 'prueba de dos semanas')]:
    HERRAMIENTA[_k]['venta'] = _cambia(HERRAMIENTA[_k]['venta'], _viejo, _nuevo)

# ---------------------------------------------------------------- productos
# Cada producto: nombre, que_es, quien (a quién y quién decide), senales (cómo
# saber que lo necesita), abrir (pregunta para abrir), decir (argumentos),
# demo, precio, objeciones [(objeción, respuesta)], ojo (avisos), ley (gancho
# legal, solo España).
P = {}

P['arrow'] = dict(
    nombre='Inspecheck — inspecciones y control de calidad',
    que_es='Sistema de inspecciones: el inspector registra desde el móvil o la tableta las piezas o equipos revisados (conformes, no conformes, retrabajados), el defecto de un catálogo que configura la empresa, la foto y las horas. El informe para el cliente sale solo. Lleva años funcionando en planta en control de calidad industrial: no es un prototipo.',
    quien=['Proveedores de automoción, metal y plástico que fabrican piezas para otros y tienen retrabajo (donde más rinde: casi nadie más modela el retrabajo).',
           'Alquiladoras de maquinaria: revisión de cada máquina a la salida y a la vuelta, con fotos y daños.',
           'Concesionarios y talleres: inspección de vehículos a la entrada, peritaje de usados, entrega.',
           'Agroalimentario (control por lotes) e instalaciones y mantenimiento (extintores, PCI, ascensores, climatización).',
           'Mudanzas y guardamuebles: estado de cada mueble antes de cargar y al entregar, con fotos y firma del cliente. Corta de raíz las reclamaciones por daños.',
           'Construcción y promotoras: control de calidad de obra, revisiones de seguridad y repasos de entrega de vivienda (postventa).',
           'Telecos e instaladores: checklist y fotos de cada instalación (fibra, antenas, alarmas) antes de cerrar la orden.',
           'Retail y hostelería: auditorías de tienda, checklists de apertura y cierre, y autocontrol sanitario (APPCC: temperaturas, limpieza).',
           'Flotas: revisión de furgonetas y camiones al salir y al volver.',
           'Quién decide: el responsable o director de calidad tiene el problema; el gerente firma después. No empieces por informática ni por compras.'],
    senales=['Los partes de inspección se rellenan en papel o en Excel y alguien los pasa después.',
             'Alguien dedica dos o tres días al mes a montar el informe que pide el cliente.',
             'Cuando hay una reclamación, encontrar el registro de una pieza, un lote o una máquina cuesta horas.',
             'Las horas de retrabajo no se miden, así que no se facturan.'],
    abrir=['«¿Cómo lleváis hoy las inspecciones, en papel o en Excel?»',
           '«¿Cuánto tarda en salir el informe para el cliente desde que termina la inspección?»',
           '«Cuando un cliente reclama una pieza, ¿cuánto tardáis en encontrar quién la revisó y qué se vio?»'],
    decir=['El inspector trabaja igual que ahora, pero en el móvil: ni papel ni transcribir después.',
           'El catálogo de defectos y los checklists los configura la empresa: es su forma de trabajar, no la nuestra.',
           'El informe para el cliente se genera solo: esas jornadas al mes vuelven a producción.',
           'Trazabilidad completa: quién inspeccionó, cuándo, qué vio y con qué foto. En una auditoría o una reclamación es un clic.',
           'Funciona sin cobertura y sincroniza al recuperarla (naves, sótanos, cuartos técnicos).',
           'Es un sistema probado durante años en planta, no algo que vamos a empezar a hacer.'],
    demo='Demostración de 20 minutos con sus propios catálogos de defectos cargados. Lo ideal es un piloto en un centro o una línea durante cuatro semanas con sus defectos reales.',
    precio=['No des cifras: el precio lo da Christian, el CTO, en la reunión, según centros, usuarios y alcance.',
            'Se empieza por un piloto de cuatro semanas en un centro o una línea, con sus defectos reales y a precio cerrado.',
            'Después, la instalación completa y un mantenimiento mensual.'],
    objeciones=[('«Ya tenemos un ERP o un programa de calidad.»', 'Inspecheck no lo sustituye: recoge la inspección donde se hace, en planta y en el móvil, y le pasa los datos. Lo que se quita es el papel y la transcripción.'),
                ('«Nuestros inspectores no saben de tecnología.»', 'Es más fácil que el papel: eligen el defecto de una lista, hacen la foto y listo. En el piloto lo usan desde el primer día.'),
                ('«Es caro.»', 'Haz la cuenta con ellos: días al mes montando informes, más el retrabajo que no se factura. El piloto sirve justo para medirlo con sus datos antes de comprometerse.'),
                ('«Lo hacemos bien en Excel.»', 'Pregunta cuánto se tarda en montar el informe mensual y en encontrar un registro antiguo. Si la respuesta es «poco», no insistas.')],
    ojo=['Todavía no se puede cerrar ninguna venta de este producto sin el visto bueno de Rafa: estamos cerrando el acuerdo que nos permite venderlo. Abre conversaciones y pásalas.',
         'Un solo sector por tanda de correos: el dolor, el vocabulario y el ejemplo cambian.',
         'No regales el piloto: lo gratis no se usa. Como mucho, a mitad de precio a cambio de un caso de éxito con nombre y cifras, y siempre decidido por Rafa.'],
    ley=None,
)

P['rrhh'] = dict(
    nombre='RRHH · Synchronex — fichajes, turnos y vacaciones',
    que_es='Aplicación de personal y control horario: fichajes desde el móvil (con geolocalización opcional), cuadrantes por turnos, vacaciones y ausencias que se piden y aprueban desde la app, expediente de cada trabajador y registro de jornada listo para la asesoría o la Inspección de Trabajo. Se adapta al convenio y a los centros de la empresa.',
    quien=['Empresas con plantilla en varios centros: tiendas, delegaciones, almacenes, con responsables distintos y una sola nómina.',
           'Turnos rotativos: hostelería, limpieza, logística, industria, talleres.',
           'Personal en obra o en ruta: construcción, instalaciones, transporte, mudanzas.',
           'Quien ya probó una app genérica (Factorial, Sesame, Woffu…) y no le encajaba con su convenio o sus turnos.',
           'Quién decide: el gerente o el responsable de personal. En empresas pequeñas, el propio dueño.'],
    senales=['Las vacaciones van en un Excel, los fichajes en otro sitio y las solicitudes por correo o WhatsApp.',
             'Cuando la asesoría o la Inspección piden la jornada de un periodo, se reconstruye a mano.',
             'Los cuadrantes de turnos se hacen cada semana a mano y cambian sin control.',
             'La gente en obra o en ruta no puede fichar donde trabaja.'],
    abrir=['«¿Cómo fichan hoy vuestros trabajadores, y cómo pedís las vacaciones?»',
           '«Si mañana viene la Inspección y pide la jornada de los últimos seis meses, ¿cuánto tardáis en sacarla?»',
           '«¿Probasteis alguna aplicación de fichaje? ¿Qué no os encajaba?»'],
    decir=['Fichajes, vacaciones y expediente en una sola pantalla: el responsable aprueba desde el móvil y todo queda registrado.',
           'Lo que las apps de catálogo no cubren: cuadrantes por turnos, partes de trabajo, control de formaciones o de equipos de protección.',
           'Avisa al responsable de olvidos de fichaje, excesos de jornada y descansos no cumplidos, antes de que sean un problema.',
           'Adaptada a su convenio: horas complementarias, descansos, festivos locales, jornadas irregulares.',
           'El registro se exporta en el formato que pide su asesoría laboral o la Inspección.'],
    demo='Demostración de 20 minutos de Synchronex. Antes, pregúntale cuántos centros, turnos y trabajadores tiene: con eso la demo va a su caso.',
    precio=['No des cifras: el precio lo da Christian, el CTO, en la reunión, según lo que tenga que cubrir: centros, turnos, convenio y conexión con la nómina o la asesoría.',
            'Presupuesto cerrado por escrito en 24-48 horas desde que nos cuentas el caso; no cambia durante el proyecto.',
            'Mantenimiento mensual, sin permanencia.'],
    objeciones=[('«Ya fichamos con una app.»', 'Pregunta si cubre sus turnos, su convenio y a la gente en obra o en ruta. Si sí, no les hacemos falta. Si no, ahí está la venta.'),
                ('«Una app de catálogo cuesta muy poco por trabajador.»', 'Si les encaja, que la usen. Esto es para cuando no encaja: convenio raro, turnos que cambian, partes de trabajo. Ahí el coste real es el Excel paralelo que mantienen.'),
                ('«Lo llevamos en papel y nunca ha pasado nada.»', 'El registro de jornada es obligatorio desde 2019, la sanción va de 751 a 7.500 €, y viene el fichaje digital obligatorio. Mejor hacerlo con calma que deprisa.')],
    ojo=['Lo que ya funciona y se ve en los vídeos: fichaje desde el móvil (con pausas y cliente), solicitud de vacaciones, cuadrante de fichajes y ausencias, expediente del trabajador, avisos de caducidades e incidencias y exportación del registro de jornada. Lo que se hace a medida para cada cliente (no lo vendas como ya hecho): la aprobación de vacaciones desde la app, los avisos automáticos al responsable y la planificación de turnos.',
         'Enseña Synchronex. No enseñes ni menciones ningún otro sistema de RRHH.',
         'No vendemos nóminas: conectamos con la nómina o con la asesoría que ya tienen.'],
    ley='Registro de jornada obligatorio desde 2019 (art. 34.9 del Estatuto de los Trabajadores), conservado cuatro años. No llevarlo es infracción grave: de 751 a 7.500 €. El registro horario digital (electrónico, inalterable y consultable en remoto por la Inspección) está en tramitación para finales de 2026 o 2027.',
)

P['facturas'] = dict(
    nombre='Facturas automáticas · Contalia AI',
    que_es='Un agente de IA lee las facturas y tickets de proveedor como llegan hoy (correo, foto de WhatsApp, PDF, papel escaneado): saca proveedor, número, fecha, base, IVA y total, comprueba que cuadran, detecta duplicados, clasifica por proveedor y tipo de gasto y deja el asiento listo para el programa de contabilidad (A3 y similares) o para la gestoría. Lo que no ve claro lo marca para revisar en un minuto. Es el único producto con precio cerrado publicado y que se enseña funcionando.',
    quien=['Pymes con muchas facturas de proveedor al mes y sin un departamento de administración que las absorba.',
           'Distribución, construcción y talleres: muchos proveedores, albaranes y facturas por correo, WhatsApp y papel.',
           'Hostelería y comercio: tickets de gasolina, dietas y gastos sueltos que se pierden.',
           'Gestorías y asesorías: reciben de sus clientes las facturas ya leídas, clasificadas y cuadradas.',
           'Quién decide: el gerente o el responsable de administración; en una gestoría, el titular del despacho.'],
    senales=['Una persona dedica días al mes a teclear facturas.',
             'La gestoría se queja de que le llegan tarde, incompletas o mal.',
             'Se pierden tickets y facturas, y con ellos IVA que no se deduce.'],
    abrir=['«¿Cuántas facturas de proveedor os llegan al mes y quién las mete?»',
           '«¿Cómo le llegan las facturas a vuestra gestoría, y cuánto se tarda en cerrar el mes?»'],
    decir=['No cambian su forma de trabajar: reenvían las facturas al agente como les llegan hoy.',
           'No sustituye su programa de contabilidad: lo alimenta. Lo que se ahorra es el teclado.',
           'Lo dudoso no se lo inventa: lo marca para revisar. El resto va solo.',
           'La gestoría recibe menos trabajo y menos errores. Es un argumento para que la propia gestoría lo recomiende.',
           'Ejemplo real: a una empresa de eventos le montamos que las facturas se leen solas y se cargan en A3, que un audio de WhatsApp se convierta en presupuesto y quitar los Excels.'],
    demo='Demostración de 20 minutos con dos o tres facturas suyas en directo: ve qué sale con sus propios documentos.',
    precio=['Precio cerrado, funcionando en 2 semanas: la mitad al empezar y la mitad al entregar. La cifra la da Christian, el CTO, en la reunión.',
            'Garantía: si no queda funcionando con sus facturas reales, la segunda mitad no se paga.',
            'Mantenimiento opcional, mensual y sin permanencia. El consumo de IA, aparte y al coste.'],
    objeciones=[('«Ya tenemos programa de contabilidad (Sage, A3, Holded…).»', 'No lo sustituye, lo alimenta: deja el asiento preparado para su programa o su gestoría. Pregunta cuál usan y te confirmamos cómo se conecta.'),
                ('«¿Y la gestoría qué dice?»', 'La gestoría recibe las facturas ya clasificadas y comprobadas: menos trabajo y menos errores. Si quieren, hablamos también con ella.'),
                ('«Es caro» / «ahora no».', 'Cuenta rápida: horas al mes tecleando facturas por lo que cuesta esa persona. Christian le hace esa cuenta en la reunión con el precio delante: si no le compensa, se lo decimos; si le compensa, se paga solo en el primer año.'),
                ('«¿Y la seguridad de los datos?»', 'Servidores en la Unión Europea, los datos no se usan para entrenar ningún modelo, y firmamos el contrato de encargado del tratamiento del RGPD. También puede ir en su propio servidor.')],
    ojo=['Con volúmenes muy pequeños (pocas facturas al mes) no compensa: dilo tú antes que ellos. Nos interesa la confianza, no esa venta.'],
    ley='Ley Crea y Crece (Ley 18/2022, art. 12): la factura electrónica entre empresas será obligatoria también para recibirlas, e informar de su estado y de la fecha de pago: desde octubre de 2027 para las que facturan más de 8 millones y desde octubre de 2028 para el resto. Sanción de hasta 10.000 €.',
)

P['excels'] = dict(
    nombre='«Tu negocio sin Excels»',
    que_es='Aplicación a medida que sustituye los Excels sueltos: ventas y TPV, compras, existencias, clientes y cobros en una sola base de datos, con un panel de dirección que se actualiza solo (margen real, cobros pendientes, existencias, por tienda o delegación). Avisa de lo que se sale de lo normal y se conecta con lo que ya usan: banco, gestoría, tienda online, programa de facturación.',
    quien=['Pymes que se gestionan con Excels que solo entiende quien los hizo.',
           'Comercios y hostelería con varios locales: TPV, caja y almacén unificados.',
           'Distribución, talleres, reformas, mudanzas y pymes industriales cuyas compras, existencias y facturación no hablan entre sí.',
           'Direcciones que quieren el margen real y los cobros pendientes el lunes, no a fin de mes.',
           'Quién decide: el dueño o el gerente. Es una decisión de dirección, no técnica.'],
    senales=['«Eso lo lleva Fulano en su Excel.» Si Fulano se va, se pierde.',
             'Para saber cómo va el mes hay que cruzar tres hojas a mano.',
             'Los presupuestos se hacen por teléfono y se pasan a mano (típico en mudanzas y reformas).',
             'Se descubre que falta material cuando ya hace falta.'],
    abrir=['«¿Con qué gestionáis el día a día: pedidos, almacén, cobros? ¿Programa o Excels?»',
           '«Si te pregunto ahora mismo el margen real de este mes, ¿cuánto tardas en saberlo?»',
           '«¿Qué Excel os daría más miedo perder?»'],
    decir=['Una sola base de datos: cada venta descuenta existencias, genera la factura y actualiza la caja sin teclear dos veces.',
           'Importamos sus Excels: no se pierde nada.',
           'Se hace por fases, empezando por el proceso que más duele. No hay que parar la empresa.',
           'El mensaje no es «podrás despedir a gente»: es «podrás atender a más clientes con la misma gente».',
           'Panel de dirección: cada lunes la semana cerrada sin que nadie cuadre hojas.'],
    demo='Llamada de 20 minutos con Rafa o el CTO para entender de dónde salen los datos. Se enseñan ejemplos de paneles y aplicaciones parecidas; no hay una app de catálogo, se construye para ellos.',
    precio=['Presupuesto cerrado según de dónde haya que sacar los datos y en qué estado están: lo da Christian, el CTO, tras la llamada de 20 minutos.',
            'Son proyectos medianos, por fases: el tamaño que más nos interesa.',
            'Puede empezar por una prueba de concepto de 2 semanas sobre un proceso real, a precio cerrado.',
            'Mantenimiento mensual opcional.'],
    objeciones=[('«Ya hay programas de gestión baratos (Holded, Odoo…).»', 'Si uno le encaja, perfecto. Esto es para cuando ninguno se adapta a cómo trabajan y acaban con el programa más tres Excels al lado.'),
                ('«No tengo tiempo para un proyecto así.»', 'Por eso va por fases y empieza por lo que más duele. Su tiempo es una reunión para contarnos cómo trabajan y probar lo que entregamos.'),
                ('«¿Y si os pasa algo? Me quedo colgado.»', 'El código se entrega documentado para que cualquiera pueda continuarlo, nosotros incluidos o no. Y los datos son suyos.')],
    ojo=['No prometas plazos ni precio: depende de los datos, y eso lo ve el equipo técnico.'],
    ley='Ley Crea y Crece: desde octubre de 2028 la pyme deberá emitir y recibir facturas electrónicas, y desde octubre de 2029 informar a Hacienda de cuándo paga a cada proveedor. Eso exige tener ventas, compras y cobros en un sistema, no en Excels.',
)

P['verifactu'] = dict(
    nombre='Adaptación a Verifactu',
    que_es='Adaptamos el programa de facturación propio del cliente (ERP a medida, TPV, programa con base de datos propia) al reglamento Verifactu sin cambiar de sistema: registro de cada factura con huella encadenada, código QR y leyenda VERI*FACTU en la factura, envío a la AEAT, registro de eventos, documentación técnica y declaración responsable. Siguen facturando igual.',
    quien=['Empresas con ERP o facturación hecha a medida hace años, que funciona y que nadie quiere tirar.',
           'Comercios y hostelería con TPV propio (los tickets también entran).',
           'Grupos con varias empresas o series de facturación.',
           'Gestorías, asesorías y colegios profesionales (economistas, por ejemplo) que tienen clientes así: son canal, no cliente.',
           'Quién decide: el gerente o el financiero; muchas veces lo trae la gestoría.'],
    senales=['Facturan con un programa a medida o un TPV antiguo y el proveedor no ha dicho nada de Verifactu.',
             'Facturan con Excel o Access: dejan de valer en 2027.',
             'No saben si su programa cumple.'],
    abrir=['«¿Con qué programa facturáis? ¿Es comercial o está hecho a medida?»',
           '«¿Os ha dicho vuestro proveedor cuándo os adapta a Verifactu, y por escrito?»'],
    decir=['No hace falta tirar su sistema ni sus datos: se le añade el módulo y siguen facturando igual.',
           'Se prueba contra el entorno de pruebas de la AEAT con sus facturas reales hasta que todo se acepta.',
           'Mantenimiento normativo: cuando la AEAT cambie las especificaciones (lo hará), lo actualizamos nosotros.',
           'Hay fecha legal: quien audite ahora elige fecha; quien espere a diciembre coge la que quede.'],
    demo='Llamada de 20 minutos para ver cómo facturan hoy. Se enseña el panel del módulo con un ejemplo.',
    precio=['No des cifras: el precio lo da Christian, el CTO, en la reunión.',
            'Se empieza por una auditoría técnica a precio cerrado, que se descuenta del proyecto. Termina con el paquete que necesitan, precio cerrado y fecha.',
            'Hay tres paquetes: conector estándar (programa sin TPV, una empresa), ERP a medida con un flujo de facturación, y completo (ERP y TPV, varias empresas o series).',
            'Mantenimiento normativo mensual según paquete, sin permanencia.',
            'Gestorías que nos deriven clientes: 10 % de cada adaptación.'],
    objeciones=[('«Nuestro proveedor ya nos va a actualizar.»', 'Perfecto, entonces no nos necesitan. Un consejo: que les dé la fecha por escrito y que incluya el registro de eventos y la declaración responsable. La sanción es de 50.000 € por ejercicio. Y no insistas.'),
                ('«Todavía queda mucho para 2027.»', 'Hay que probar contra la AEAT y firmar una declaración responsable, y los equipos que hacemos esto nos vamos a llenar. La auditoría no compromete a nada más.'),
                ('«Usamos un programa comercial (A3, Sage, Holded…).»', 'Entonces se lo actualiza su fabricante: no nos necesitan. Guarda el contacto por si hay otro sistema propio.'),
                ('«¿Cuánto cuesta?» sin más datos.', 'No des cifras: explica que hay tres paquetes y pregunta con qué facturan, que con eso se sabe en qué caso están. El precio lo da Christian en la reunión.')],
    ojo=['Hay un importe mínimo por proyecto de adaptación que no se rebaja, venga de donde venga: lo aplica Christian al dar el precio.',
         'Las gestorías son el mejor canal: un despacho tiene decenas de clientes con este problema.'],
    ley='Verifactu (Ley 11/2021 y Real Decreto 1007/2023): desde el 1 de enero de 2027 para sociedades y el 1 de julio de 2027 para el resto, todo sistema de facturación, también los hechos a medida y los TPV, debe generar registros encadenados, QR y poder enviarlos a la AEAT. Facturar con un sistema que no cumpla: 50.000 € por ejercicio.',
)

P['rescate'] = dict(
    nombre='Rescate de software',
    que_es='Para empresas que dependen cada día de un programa a medida (gestión, almacén, partes, facturación) que se quedó sin quien lo mantenga. Auditoría a precio cerrado: en una semana, un informe con el inventario, el estado del código y de las copias, los riesgos por gravedad, lo que cuesta mantenerlo y lo que costaría sustituirlo, y un plan de tres pasos. Después, si quieren, lo mantenemos, lo adaptamos o lo sustituimos.',
    quien=['Quien lo programó ya no trabaja con ellos y nadie más ha tocado el código.',
           'El proveedor cerró, se jubiló o lo absorbió un grupo y ahora todo va por un portal de tickets.',
           'Cada cambio tarda semanas y nadie sabe por qué.',
           'Tienen que adaptarlo a Verifactu y no saben quién lo hará.',
           'Quién decide: el gerente; suele saber muy bien qué programa le quita el sueño.'],
    senales=['«El programa lo hizo un chaval que ya no está.»',
             'Nadie sabe dónde está el código ni si las copias de seguridad restauran.',
             'Las contraseñas las tiene el antiguo proveedor.'],
    abrir=['«¿Tenéis algún programa hecho a medida del que dependáis cada día? ¿Quién os lo mantiene?»',
           '«Si mañana se parase, ¿a quién llamaríais?»'],
    decir=['El informe es suyo y sin ataduras: vale igual si siguen con su proveedor actual.',
           'Muchos clientes lo usan para hablar con su proveedor con datos delante.',
           'Antes de rehacer nada, hay que saber qué hace el sistema viejo: casi la mitad de los proyectos que se rehacen de cero se van de presupuesto por no saberlo.',
           'Somos pocos a propósito: el que escribe el código es el que habla con ellos.'],
    demo='No hay demo: se enseña un informe de ejemplo y se explica qué necesitamos (acceso de lectura y media hora con quien use el sistema).',
    precio=['No des cifras: el precio lo da Christian, el CTO, en la reunión.',
            'Auditoría a precio cerrado, informe en 5 días laborables. Si después nos encargan el trabajo, se descuenta.',
            'Después de la auditoría: mantenimiento mensual según tamaño, sin permanencia, o automatización de un proceso concreto.',
            'Sustitución o adaptación: presupuesto cerrado a partir del informe.'],
    objeciones=[('«No tengo el código, lo tiene mi proveedor.»', 'Es lo más habitual y es uno de los puntos del informe: se audita lo accesible y le decimos qué reclamar y con qué base.'),
                ('«Ya tengo a alguien que me lo lleva.»', 'No venimos a sustituirle. El informe le dice si lo que paga se corresponde con lo que recibe.'),
                ('«Funciona bien, no necesito nada.»', 'Entonces que no toque nada. Solo tres preguntas: ¿alguien ha comprobado que las copias restauran?, ¿cumplirá Verifactu en 2027?, ¿quién tiene hoy las contraseñas?'),
                ('«Es caro.»', 'En consultoras el mismo diagnóstico suele costar bastante más. Y cambiar de proveedor sin información cuesta entre la mitad y el 80 % de lo que costó hacerlo.')],
    ojo=['Nunca hables mal del proveedor anterior: lo eligió el cliente y criticarlo le obliga a defenderlo.'],
    ley='RGPD, art. 32: la empresa debe poder restaurar sus datos tras un incidente y comprobarlo con regularidad. La responsabilidad es suya, no del proveedor que ya no está. Si el programa factura, además Verifactu desde 2027.',
)

P['chatbots'] = dict(
    nombre='Chatbots y asistentes de IA',
    que_es='Un agente atiende a quien escribe por la web, WhatsApp o correo: responde las preguntas de siempre (precios, plazos, zonas, estado de un pedido), hace el seguimiento de quien no contestó y avisa cuando alguien está listo para comprar. También asistentes internos: por ejemplo, el comercial manda un audio de WhatsApp desde la calle y sale el presupuesto hecho.',
    quien=['Negocios que atienden por WhatsApp a todas horas: talleres, concesionarios, mudanzas, clínicas, servicios.',
           'Telecos y empresas con atención al cliente masiva: muchas consultas repetidas.',
           'Equipos comerciales pequeños que no dan abasto con el seguimiento.',
           'Empresas con comerciales en la calle que presupuestan a mano.',
           'Quién decide: el gerente, o el responsable comercial o de atención al cliente.'],
    senales=['Se pierden ventas por tardar en contestar: el cliente pregunta a tres y compra al primero.',
             'La misma pregunta llega veinte veces al día.',
             'Los presupuestos se hacen por teléfono y se pasan a limpio por la noche.'],
    abrir=['«¿Por dónde os escriben los clientes, y cuánto tardáis en contestar?»',
           '«¿Cuántas consultas al día son siempre la misma pregunta?»',
           '«¿Cómo hace hoy un presupuesto vuestro comercial cuando está con el cliente?»'],
    decir=['Responde en segundos, en el tono de la empresa, y pasa a una persona cuando hace falta.',
           'Todas las conversaciones en un solo sitio, vengan de la web, WhatsApp o correo.',
           'Seguimiento automático de quien no contestó, sin que nadie tenga que acordarse.',
           'Informe semanal de consultas, tiempos de respuesta y oportunidades.',
           'Otra vez: no es para despedir a nadie, es para atender a más clientes con el mismo equipo.'],
    demo='Llamada de 20 minutos para ver sus canales y sus preguntas frecuentes, con ejemplos de lo que hemos montado (el del audio de WhatsApp que se convierte en presupuesto funciona muy bien).',
    precio=['Presupuesto cerrado según lo que atienda y los canales: lo da Christian, el CTO, tras la llamada, que no tiene coste.',
            'Puede empezar por una prueba de concepto de 2 semanas sobre un caso real, a precio cerrado.',
            'Mantenimiento mensual opcional. El consumo de IA, aparte y al coste.'],
    objeciones=[('«Los chatbots responden fatal.»', 'Los genéricos sí. Este se entrena con sus respuestas reales y, lo que no sabe, lo pasa a una persona en vez de inventárselo.'),
                ('«Mis clientes quieren hablar con una persona.»', 'Y la tendrán para lo importante. El agente quita lo repetitivo, que es lo que hoy hace que la persona tarde en contestar.'),
                ('«Ya tenemos WhatsApp Business con respuestas rápidas.»', 'Sirve para saludar. Esto entiende la pregunta, consulta los datos de la empresa y hace el seguimiento solo.')],
    ojo=['No es un producto de catálogo con precio de tarifa: no des cifras; se construye sobre sus canales.'],
    ley=None,
)

P['portaldoc'] = dict(
    nombre='Herramienta para clínicas · Portal Doc',
    que_es='App para el paciente (iOS y Android) y panel web para la clínica. Cada tratamiento se convierte en un recorrido por etapas (consulta, pruebas, diagnóstico, presupuesto, tratamiento, seguimiento): el paciente sabe en todo momento qué pasa, a quién le toca y cuál es el siguiente paso, y puede consultar de forma guiada. La clínica actualiza el estado en un clic y recibe menos llamadas y WhatsApps.',
    quien=['Clínicas y consultas con tratamientos largos o de varios pasos: dental, fertilidad, estética, fisioterapia, traumatología, cirugía.',
           'Clínicas cuya recepción se pasa el día contestando «¿cuándo me toca?».',
           'Quién decide: el director médico o el gerente de la clínica.'],
    senales=['Recepción saturada de llamadas de estado.',
             'WhatsApps de pacientes en móviles personales del equipo.',
             'Seguimiento de pacientes en Excel, papel o memoria.'],
    abrir=['«¿Cuántas llamadas al día recibe recepción solo para preguntar en qué punto está un tratamiento?»',
           '«¿Por dónde os escriben los pacientes entre cita y cita?»'],
    decir=['El paciente deja de vivir en la incertidumbre: «¿qué está pasando?» respondido antes de que lo pregunte.',
           'La clínica define cada tratamiento una vez, como plantilla, y lo reutiliza.',
           'Bandeja de consultas priorizada por urgencia, en lugar de WhatsApps sin orden.',
           'Informes de dónde se atascan los pacientes.'],
    demo='Tienes en la carpeta Portal-Doc/ el dossier y dos vídeos: la clínica en el ordenador y el paciente en el móvil.',
    precio=['Precio a medida según la clínica: lo da Rafa.'],
    objeciones=[('«Ya tenemos programa de gestión de la clínica.»', 'No lo sustituye: es la capa que ve el paciente. El programa de gestión sigue siendo el de la clínica.'),
                ('«Nuestros pacientes son mayores.»', 'La app está pensada para leerse de un vistazo: qué pasa ahora, qué viene y un botón grande para preguntar.')],
    ojo=['Antes de enseñarlo a un cliente, confírmalo con Rafa.'],
    ley=None,
)

P['cesto'] = dict(
    nombre='Cesto AI · pedidos B2B para hostelería (ejemplo)',
    que_es='Plataforma que conecta a restaurantes con sus proveedores: el restaurante pide a todos desde un solo carrito, el proveedor confirma, prepara y entrega desde su panel, y la factura con IVA, los mensajes EDI y el inventario se generan solos. Con análisis de compras y ventas al día.',
    quien=['Sirve como ejemplo para retail, distribución y hostelería: demuestra lo que sabemos hacer con pedidos, catálogo, inventario y facturación.',
           'Distribuidores que reciben pedidos por teléfono y WhatsApp.',
           'Grupos de restauración con varios proveedores.'],
    senales=['Pedidos por teléfono, mensajes y correo, sin estado a la vista.',
             'Albaranes y facturas en papel que se teclean después.',
             'El stock se revisa a ojo.'],
    abrir=['«¿Cómo os llegan hoy los pedidos de vuestros clientes, y cómo sabéis en qué estado está cada uno?»'],
    decir=['Un pedido de principio a fin sin teclear nada dos veces.',
           'Lo que se ve aquí se puede hacer a medida para su negocio: es la prueba de que lo hemos hecho ya.'],
    demo='Tienes en la carpeta Cesto/ el dossier de 8 páginas y los vídeos (demo completa, restaurante, proveedor, administración y móvil).',
    precio=['No se vende Cesto: se vende un desarrollo a medida parecido, con presupuesto cerrado.'],
    objeciones=[],
    ojo=['Cesto es el proyecto de un cliente: se enseña como ejemplo de lo que hacemos, nunca como producto nuestro ni a la venta.',
         'Enseña solo las pantallas con datos reales: paneles, proveedores, catálogo, carrito, pedidos e inventario.'],
    ley=None,
)

P['formacion'] = dict(
    nombre='Plataforma de formación (bonificable por FUNDAE)',
    que_es='Plataforma de teleformación: catálogo de cursos, reproductor con seguimiento del tiempo de cada alumno, exámenes, diplomas, pagos online y la documentación que necesita la gestoría para bonificar el curso por FUNDAE. Las empresas compran plazas para sus trabajadores y la plataforma genera el pack documental.',
    quien=['Academias, formadores y consultores que dan cursos a empresas y quieren hacerlo online.',
           'Asociaciones empresariales y colegios profesionales con formación para sus socios.',
           'Empresas que forman a su plantilla y quieren aprovechar el crédito de FUNDAE.',
           'Quién decide: el director de la academia o el responsable de formación.'],
    senales=['Dan cursos presenciales que podrían ser online.',
             'Pierden horas justificando la formación bonificada a mano.',
             'Las empresas no gastan su crédito de formación porque el papeleo les echa para atrás.'],
    abrir=['«¿Dais formación a empresas? ¿La bonificáis por FUNDAE?»',
           '«¿Cuánto tiempo os lleva justificar un curso bonificado?»'],
    decir=['Seguimiento del alumno pensado para FUNDAE: se considera apto con el 75 % del curso hecho y la prueba final superada.',
           'Pack documental automático para la gestoría.',
           'Además, los cursos son una forma de captar clientes: un curso de Verifactu para empresarios abre la puerta a vender la adaptación.'],
    demo='Demostración de la plataforma con el CTO.',
    precio=['A medida según el caso: lo damos tras la llamada.'],
    objeciones=[('«Ya usamos Moodle.»', 'Moodle sirve para dar el curso; aquí está además el seguimiento y la documentación de FUNDAE, que es lo que se hace a mano.')],
    ojo=['La bonificación la aplica la gestoría en el aplicativo de FUNDAE; la plataforma le da los documentos, no la tramita.'],
    ley=None,
)

P['banca'] = dict(
    nombre='Banca y asesoramiento financiero',
    que_es='Herramientas para gestión de carteras y asesoramiento financiero: seguimiento de carteras de clientes, informes y apoyo al asesor. Es un producto a medio hacer que se está definiendo.',
    quien=['Asesorías financieras, gestores de patrimonio y EAF.',
           'Despachos, gestorías y asesorías que asesoran a clientes en inversión.',
           'Quién decide: el socio director o el responsable de asesoramiento.'],
    senales=['Las carteras se siguen en Excel.',
             'Los informes para el cliente se montan a mano cada trimestre.',
             'Cumplir con MiFID II les cuesta horas de papeleo.'],
    abrir=['«¿Cómo seguís hoy las carteras de vuestros clientes y cómo les preparáis los informes?»'],
    decir=['Conocemos el sector: hemos trabajado en desarrollos para gestión de carteras.',
           'Buscamos clientes que nos ayuden a definir el producto: entran pronto y con condiciones de primeros clientes.'],
    demo='De momento no hay demo cerrada: se habla con el CTO para ver qué necesitan.',
    precio=['A definir. No des cifras.'],
    objeciones=[],
    ojo=['Es un producto en construcción: detecta interés y qué necesitan, pero no prometas funciones ni fechas.',
         'Enseña solo lo que te enseñemos nosotros en la formación.'],
    ley=None,
)

# --------------------------------------------------------------- comerciales
C = [
    dict(carpeta='Lorenzo-Morbiani', nombre='Lorenzo', el='él', sectores='automoción, mudanzas y retail',
         foco=['arrow', 'rrhh', 'excels', 'facturas', 'chatbots', 'cesto'], resto=['verifactu', 'rescate', 'portaldoc'],
         notas={'facturas': 'En automoción, mudanzas y retail: empresas con muchas facturas de proveedores (piezas, gasoil, talleres, mercancía). Se leen solas, se validan y pasan a contabilidad. Lo apuntaste en la entrevista: es la puerta de entrada más fácil (proyecto pequeño, a precio cerrado y en dos semanas).',
                'arrow': 'En automoción: inspección de vehículos en concesionarios y talleres, y control de calidad en proveedores de piezas. En mudanzas: parte del estado de cada mueble antes de cargar y al entregar, con fotos y firma del cliente (menos reclamaciones por daños y pruebas para el seguro), y revisión de los camiones. En retail: auditorías de tienda y checklists de apertura y cierre.',
                'excels': 'Lo apuntaste en la entrevista. En talleres y concesionarios: stock de recambios, presupuestos y trabajos que van en Excel fuera del programa de la marca. En mudanzas: lo llevan casi todo en Excel y presupuestan por teléfono. En retail: TPV, almacén y caja de varios locales.',
                'chatbots': 'En mudanzas: el cliente pide presupuesto a tres empresas y contrata la que contesta primero.',
                'cesto': 'En retail y distribución, como ejemplo de lo que sabemos hacer.'},
         espana=True),
    dict(carpeta='Pedro-Latorre', nombre='Pedro', el='él', sectores='industria, construcción, alquiladoras de maquinaria y contabilidad',
         foco=['arrow', 'rrhh', 'excels', 'facturas', 'verifactu'], resto=['rescate', 'chatbots', 'portaldoc'],
         notas={'arrow': 'En alquiladoras: revisión de cada máquina a la salida y a la vuelta, con fotos, daños y mantenimiento. En industria: control de calidad y retrabajo. En construcción e ingeniería: control de calidad de obra, revisiones de seguridad y repasos de entrega de vivienda.',
                'rrhh': 'En construcción: fichaje en obra con geolocalización y partes de trabajo desde el móvil.',
                'excels': 'En reformas: hay listas de espera y recursos muy limitados; ordenar obras, materiales y cuadrillas es atender a más clientes.',
                'facturas': 'Para los despachos de contabilidad (y el Colegio de Economistas) y sus clientes: menos teclear facturas en el despacho.',
                'verifactu': 'El Colegio de Economistas es un canal perfecto: cada colegiado tiene clientes con programas propios. A ese canal se le ofrece el 20 % y tú te llevas el 10 %.'},
         espana=True),
    dict(carpeta='Daniel-Granell', nombre='Daniel', el='él', sectores='banca, gestorías y asesorías, pymes y formación',
         foco=['formacion', 'banca', 'facturas', 'verifactu'], resto=['rrhh', 'excels', 'rescate', 'chatbots', 'arrow', 'portaldoc'],
         notas={'formacion': 'Tu fuerte: dar cursos a empresarios (Verifactu, por ejemplo) como forma de captar clientes, y llevar la plataforma a academias y formadores.',
                'banca': 'Tu experiencia en banca nos sirve para definir el producto y para abrir puertas en asesorías y despachos.',
                'facturas': 'Gestorías y asesorías: reciben las facturas de sus clientes ya leídas. Habla su idioma: asientos, IVA, cierre de mes.',
                'arrow': 'En pymes gallegas de industria, conservas y agroalimentario: control de calidad por lotes y trazabilidad para auditorías.',
                'verifactu': 'Puedes explicar Verifactu a una gestoría sin ayuda. Cada gestoría que nos derive clientes cobra el 10 %.'},
         espana=True),
    dict(carpeta='Manuel-Duenas', nombre='Manuel', el='él', sectores='telecos, distribuidores, contabilidad y banca en Ecuador',
         foco=['chatbots', 'excels', 'arrow', 'facturas', 'banca'], resto=['rrhh', 'rescate', 'portaldoc'],
         notas={'chatbots': 'En telecos: atención al cliente masiva, la misma pregunta mil veces al día. Es lo que mejor conoces.',
                'excels': 'En distribuidores: pedidos, rutas, existencias y cobros en un solo sistema.',
                'arrow': 'En distribuidores: revisión de la flota y recepción de mercancía con fotos e incidencias. En telecos: checklist y fotos de cada instalación del técnico antes de cerrar la orden.',
                'facturas': 'En contabilidad: estudios contables que reciben facturas de muchos clientes.'},
         espana=False),
    dict(carpeta='Aleix-Aracil', nombre='Aleix', el='él', sectores='concesionarios y talleres de Alicante',
         foco=['arrow', 'rrhh', 'chatbots'], resto=['facturas', 'excels', 'verifactu', 'rescate', 'portaldoc'],
         notas={'arrow': 'Inspección del vehículo a la entrada del taller, peritaje de usados y entrega, con fotos y daños registrados.',
                'rrhh': 'Turnos de taller y fichajes de mecánicos.',
                'chatbots': 'Citas de taller, avisos de que el coche está listo y recordatorios de revisión por WhatsApp.'},
         espana=True),
    dict(carpeta='Daniel-van-der-Vlag', nombre='Daniel', el='él', sectores='instalaciones y mantenimiento, logística e inmobiliarias',
         foco=['arrow', 'rrhh', 'excels', 'chatbots', 'facturas'], resto=['rescate', 'verifactu', 'cesto', 'portaldoc'],
         notas={'arrow': 'En instalaciones y mantenimiento: revisiones preventivas y correctivas con checklist, fotos y firma del cliente, y el informe sale solo. En logística: revisión de la flota y recepción de mercancía. En inmobiliarias: estado del piso a la entrada y salida del inquilino.',
                'rrhh': 'En instalaciones y mantenimiento: técnicos en ruta que fichan donde trabajan y hacen el parte desde el móvil.',
                'excels': 'En instalaciones: contratos de mantenimiento, órdenes de trabajo y material. En logística: pedidos, rutas, existencias y cobros.',
                'chatbots': 'En logística: «¿dónde está mi pedido?». En inmobiliarias: contestar a los interesados a cualquier hora y agendar visitas.',
                'facturas': 'Empresas con muchas facturas de material, subcontratas, gasoil y peajes.'},
         espana=True),
]

# ------------------------------------------------------------------ html
CSS = """
@page { size: A4; margin: 16mm 16mm 16mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans', 'DejaVu Sans', sans-serif; font-size: 9.8pt; color: #1d2733; margin: 0; line-height: 1.42; }
.portada { height: 255mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }
.portada .eti { color: #0E72B2; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; font-size: 10pt; }
.portada h1 { font-size: 34pt; margin: 6px 0 4px; color: #0E72B2; line-height: 1.1; }
.portada .para { font-size: 14pt; color: #3b4855; margin-bottom: 26px; }
.portada .indice { border-top: 2px solid #0E72B2; padding-top: 12px; columns: 2; font-size: 10pt; }
.portada .indice div { margin-bottom: 4px; break-inside: avoid; }
.portada .pie { margin-top: 40px; color: #8a96a2; font-size: 8.5pt; }
h1.sec { font-size: 18pt; color: #0E72B2; margin: 0 0 4px; border-bottom: 2.5px solid #0E72B2; padding-bottom: 5px; }
.prod { page-break-before: always; }
.intro { margin-bottom: 14px; }
.intro + .prod { page-break-before: auto; }
.foco { display: inline-block; background: #0E72B2; color: #fff; font-size: 8pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; padding: 2px 9px; border-radius: 999px; margin-bottom: 6px; }
.nota { background: #eef4f9; border-left: 4px solid #0E72B2; padding: 7px 11px; margin: 8px 0; }
h2 { font-size: 9.5pt; text-transform: uppercase; letter-spacing: .08em; color: #0E72B2; margin: 12px 0 4px; break-after: avoid; }
ul, ol { margin: 0; padding-left: 17px; }
li { margin-bottom: 2.5px; }
p { margin: 0 0 6px; }
.precio { border: 1.5px solid #0E72B2; border-radius: 6px; padding: 7px 12px; break-inside: avoid; }
.obj { break-inside: avoid; margin-bottom: 6px; }
.obj b { display: block; }
.ojo { background: #fbf1d9; border-left: 4px solid #c58a00; padding: 7px 11px; margin-top: 10px; break-inside: avoid; }
.ley { background: #f3f5f7; padding: 7px 11px; margin-top: 8px; font-size: 9pt; break-inside: avoid; }
.cita { font-style: italic; border-left: 3px solid #b9cfe0; padding-left: 10px; margin: 6px 0; }
table { border-collapse: collapse; width: 100%; margin: 4px 0 8px; font-size: 9.2pt; }
td, th { border: 1px solid #cfdae4; padding: 4px 7px; text-align: left; vertical-align: top; }
th { background: #eaf3fa; }
.ficha th { width: 30%; }
.ficha { margin-top: 6px; }
.pasos li { margin-bottom: 5px; }
"""

def e(t): return html.escape(t)
def lis(xs, cls=''): return f'<ul class="{cls}">' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'

def metodo(c):
    pais = c['espana']
    zona = ('España' if pais else 'Ecuador y Latinoamérica')
    return f"""
<h1 class="sec">1. Cómo trabajamos contigo</h1>
<p>Tú tienes tu forma de vender. Esto es solo cómo funcionamos nosotros, para que sepas qué esperar en cada paso.</p>
<h2>Quiénes somos, en una frase</h2>
<p class="cita">«Somos Codeintime, una empresa de desarrollo de software e inteligencia artificial con equipo técnico en España. Hacemos herramientas a medida para el problema concreto de cada empresa: contabilidad, ventas, recursos humanos, inspecciones, procesos y chatbots. Nuestro sector principal es la automoción.»</p>
<h2>A quién vendemos</h2>
{lis(['Empresas medianas y pequeñas con un proceso que hoy se hace a mano, en papel o en Excel: facturas, fichajes, inspecciones, pedidos, atención por WhatsApp.',
      'Interlocutor: el dueño, el gerente o el responsable del área que sufre el problema (calidad, administración, personal). No el departamento de informática.',
      'No buscamos tickets pequeños en volumen ni vender programas de suscripción: preferimos pocos proyectos medianos a muchos pequeños. Un cliente bien atendido vale más que muchos a medias.',
      'No: autónomos sin equipo, startups que buscan un CTO, ni quien pida «una app como Uber».'])}
<h2>El proceso, paso a paso</h2>
<ol class="pasos">
<li><b>Tú abres la puerta</b> como mejor sepas. Si te sirven, cada herramienta tiene al final unas preguntas para detectar si hay problema.</li>
<li><b>Escucha y apunta el dolor con números:</b> cuántas facturas, cuántos trabajadores, cuántos centros, cuántas horas al mes. Sin números no hay precio.</li>
<li><b>Propón una llamada de 20 minutos</b> con Rafa o con el CTO. Tú vienes a la llamada: es tu cliente. Siempre que se pueda, la demostración con sus propios datos (sus facturas, sus defectos, sus turnos).</li>
<li><b>Precio cerrado en 48 horas.</b> Lo da Christian, el CTO, en la reunión, según el alcance. Tú no das precio ni plazo de ninguna herramienta.</li>
<li><b>El cliente firma y paga el 40 % al empezar.</b> En ese momento cobras tu comisión entera.</li>
<li><b>Sigue cerca del cliente</b> durante el proyecto: es la mejor fuente del siguiente cliente y de recomendaciones.</li>
</ol>
<h2>Lo que nos funciona con los clientes</h2>
{lis(['Hablar del problema y de lo que cuesta, no de tecnología: la IA es el cómo, no el qué.',
      'No «podrás despedir a gente», sino «podrás atender a más clientes con el mismo equipo».',
      'Si algo no le compensa, decírselo: da más confianza que cualquier argumento. Y nunca hablar mal de su proveedor actual.'])}
<h2>Tu comisión</h2>
<p>El 30 % de cada proyecto que cierres, sin fijo, cobrado entero con el primer pago del 40 % del cliente. Se calcula sobre el precio cerrado que da Christian, así que cuanto mayor es el proyecto, mayor es tu comisión.</p>
<p><b>Canales:</b> si traes a una gestoría, un colegio profesional, una agencia u otra persona que nos derive clientes, a ese canal le ofrecemos el 20 % de cada proyecto y tú te llevas el 10 % sin hacer nada más. Es la forma de multiplicar: una gestoría tiene decenas de clientes.</p>
<h2>Reglas</h2>
{lis(['Escribe desde tu correo de Codeintime y firma como «Agente comercial independiente».',
      'Correos uno a uno, nunca envíos masivos. Nunca adjuntes un PDF en el primer correo: va a spam. Primero la pregunta; el dossier, cuando contesten.',
      'Si alguien dice que no, una línea de agradecimiento y no se insiste nunca.',
      'No prometas funciones, plazos ni precios: el precio lo da Christian en la reunión.',
      'Reunión semanal de 30 minutos, siempre el mismo día. Antes, manda por correo la lista de empresas con las que has hablado y en qué punto está cada una.',
      'Para lo urgente, WhatsApp con Rafa.'])}
"""

def producto(k, c, es_foco):
    p = P[k]
    nota = c['notas'].get(k)
    out = f'<div class="prod">'
    if es_foco: out += '<span class="foco">Especial atención para ti</span>'
    out += f'<h1 class="sec">{e(p["nombre"])}</h1>'
    if nota: out += f'<div class="nota"><b>En tus sectores:</b> {e(nota)}</div>'
    h = HERRAMIENTA[k]
    out += ('<table class="ficha">'
            f'<tr><th>Tipo de herramienta</th><td>{e(h["tipo"])}</td></tr>'
            f'<tr><th>Tamaño de empresa</th><td>{e(h["tamano"])}</td></tr>'
            f'<tr><th>Cómo se vende</th><td>{e(h["venta"])}</td></tr></table>')
    out += f'<h2>Qué es</h2><p>{e(p["que_es"])}</p>'
    out += f'<h2>A quién se le vende</h2>{lis(p["quien"])}'
    out += f'<h2>Señales de que lo necesita</h2>{lis(p["senales"])}'
    out += f'<h2>Preguntas para detectar si lo necesita</h2>{lis(p["abrir"])}'
    out += f'<h2>Qué decir</h2>{lis(p["decir"])}'
    out += f'<h2>Cómo se demuestra</h2><p>{e(p["demo"])}</p>'
    out += f'<h2>Precio</h2><div class="precio">{lis(p["precio"])}</div>'
    if not c['espana'] and k not in ('chatbots', 'excels', 'cesto', 'portaldoc', 'formacion', 'banca', 'arrow'):
        out += '<p style="margin-top:6px"><i>Fuera de España, el precio lo fijan Christian y Rafa caso a caso.</i></p>'
    if p['objeciones']:
        out += '<h2>Objeciones y qué responder</h2>' + ''.join(f'<div class="obj"><b>{e(o)}</b>{e(r)}</div>' for o, r in p['objeciones'])
    if p['ley'] and c['espana']:
        out += f'<div class="ley"><b>Gancho legal (España):</b> {e(p["ley"])}</div>'
    if p['ley'] and not c['espana']:
        out += '<div class="ley">La normativa española no aplica en Ecuador: aquí el argumento es el ahorro de tiempo y de errores, no la ley.</div>'
    if p['ojo']:
        out += f'<div class="ojo"><b>Ojo</b>{lis(p["ojo"])}</div>'
    return out + '</div>'

def sectores(c):
    out = ''
    for n, (sec, hs) in enumerate(MAPA[c['carpeta']], 1):
        d = SECTORES[sec]
        out += f'<div class="prod"><span class="foco">Tu sector</span><h1 class="sec">2.{n} {e(sec)}</h1>'
        out += f'<h2>Cómo funciona el sector</h2>{lis(d["funciona"])}'
        out += ('<table class="ficha">'
                f'<tr><th>A qué tamaño de empresa ir</th><td>{e(d["tamano"])}</td></tr>'
                f'<tr><th>Quién decide</th><td>{e(d["decide"])}</td></tr>'
                f'<tr><th>Cómo compran</th><td>{e(d["compra"])}</td></tr>'
                f'<tr><th>Dónde encontrarlas</th><td>{e(d["donde"])}</td></tr></table>')
        out += '<h2>Qué herramientas venderles</h2><table><tr><th>Herramienta</th><th>Para qué en este sector</th></tr>'
        out += ''.join(f'<tr><td><b>{e(h)}</b></td><td>{e(u)}</td></tr>' for h, u in hs) + '</table>'
        out += '<p style="color:#5b6875;font-size:9pt">Las cifras de tamaño son orientativas. Cada herramienta tiene su ficha completa en la parte 3.</p></div>'
    return out

def pagina(c):
    orden = c['foco'] + c['resto']
    if not c['espana']:
        orden = [k for k in orden if k != 'verifactu']
    indice = ('<div><b>2. Tus sectores</b></div>' + ''.join(f'<div>&nbsp;&nbsp;{e(sec)}</div>' for sec, _ in MAPA[c['carpeta']])
              + '<div><b>3. Las herramientas</b></div>'
              + ''.join(f'<div>&nbsp;&nbsp;{"★ " if k in c["foco"] else ""}{e(P[k]["nombre"])}</div>' for k in orden))
    portada = f"""<div class="portada"><div class="eti">Codeintime · dossier de venta</div>
<h1>Cómo vender</h1><div class="para">Para {e(c['nombre'])}: {e(c['sectores'])}</div>
<div class="indice"><div><b>1. Cómo trabajamos contigo</b></div>{indice}</div>
<div class="pie">★ = productos en los que poner especial atención en tus sectores. Además se te enseñan todos los demás.<br>
Uso interno de Codeintime y sus agentes comerciales · 2-oct-2026.</div></div>"""
    cuerpo = metodo(c) + sectores(c) + '<div class="prod intro"><h1 class="sec">3. Las herramientas</h1><p>Una ficha por herramienta: qué tipo de herramienta es, a qué tamaño de empresa se vende, cómo se vende, precio y las dudas habituales del cliente. Las marcadas con ★ son las de especial atención en tus sectores.</p></div>' + ''.join(producto(k, c, k in c['foco']) for k in orden)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{portada}{cuerpo}</body></html>'

with tempfile.TemporaryDirectory() as tmp:
    for c in C:
        src = os.path.join(tmp, c['carpeta'] + '.html')
        with open(src, 'w') as f: f.write(pagina(c))
        out = os.path.join(BASE, 'Agentes', c['carpeta'], f"Como-vender-{c['carpeta']}.pdf")
        subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={out}', 'file://' + src], check=True, capture_output=True)
        print('OK', out)
