# Lo que dice Scala Value y cómo lo cumple el contrato

Hecho el 14-oct-2026 leyendo todo lo que Rosa Valle (SCALA VALUE, hello@scalavalue.com) ha escrito a
codeintime.dev@gmail.com e info@: el manual de buenas prácticas (edición 2026, transcrito en
`llc/manual-buenas-practicas-llc.md`), el hilo del 23 al 29 de septiembre y las tres respuestas del
13-oct-2026 a las preguntas de Rafa del 9-oct. Los contratos se regeneran con `python3 generar_contratos.py`.

Aviso de Scala, textual: «Este servicio no incluye revisión legal de contratos». Lo de abajo es cumplimiento
de lo que ellos piden, no una revisión jurídica.

## Lo que dicen los correos

| # | Lo que dice Scala (fecha) | Cómo está en el contrato | Estado |
|---|---|---|---|
| 1 | Quien firma por la LLC es el **manager americano**, nunca Rafa (24-sep, 25-sep, 13-oct) | La Empresa comparece «representada por Dña. Andrea Donoso, en su condición de Manager», que es quien ya firmó por la LLC el presupuesto de Aqo (CT-2026-062), el NDA con LIS Data y el contrato con Nova. El bloque de firma lleva su nombre y la firma en blanco. Rafa no aparece en ningún sitio | Cumple |
| 2 | La representante puede firmar **si el contrato del servicio de manager está en vigor y no se han agotado los 6 contratos anuales** (13-oct) | No depende del texto | **Rafa: mirar el contrato de manager y contar las firmas de 2026**. Con estos cuatro, van cuatro |
| 3 | Enviarlos **«perfectamente cumplimentados»** (13-oct) | Dirección completa de Pedro, Lorenzo y Manuel (la que dieron el 13-oct). Falta el NIF de los tres de España, el RUC de Manuel y la dirección de Daniel van der Vlag; mientras falten, el contrato dice que los pondrán en cada factura | **Pedir los datos y regenerar** |
| 4 | Las condiciones y comunicaciones salen del **correo de la LLC**, no firmadas por Rafa (25-sep) | Cláusula 12.5: las comunicaciones van por correo a las direcciones del contrato; la de la Empresa es info@codeintime.com | Cumple. Los correos a los comerciales van firmados «El equipo de Codeintime» |
| 5 | El autónomo factura a la LLC **sin IVA** y declara el ingreso él; la LLC no hace nada más (25-sep, 13-oct) | Cláusula 7.2: factura sin IVA (art. 69 de la Ley 37/1992), sin retención; cláusula 3.4: el Agente responde de sus impuestos | Cumple |
| 6 | Da igual desde qué banco se pague, pero **la cuenta tiene que ser de la LLC**; en el contrato no se nombra la entidad, solo los datos de cuenta (13-oct) | Cláusula 7.3: pago «desde una cuenta a nombre de Codeintime LLC». No se nombra Revolut. El IBAN del Agente va en su factura (7.2) | Cumple |
| 7 | Nunca pagar desde la LLC a una cuenta personal de Rafa (25-sep) | No aplica al contrato | Regla de operativa |
| 8 | Ecuador: el contrato es opcional, da tranquilidad a las dos partes; para la LLC nada especial, los impuestos son cosa del que cobra (13-oct) | Contrato de colaboración para Manuel con RUC, sin IVA español y con los impuestos de Ecuador a su cargo (7.2) | Cumple |
| 9 | Rafa es **Co-CEO, nunca el dueño**; que la versión coincida si alguien pregunta (13-oct) | El contrato no nombra a Rafa ni dice quién es el propietario | Cumple. Pendiente: LinkedIn a «Co-CEO» (Rosa lo pidió el 13-oct) |
| 10 | Reunión semanal con los comerciales: «nada que comentar» (13-oct) | Cláusula 8.4: el Agente informa con la periodicidad que acuerden y las reuniones son de común acuerdo. Redactado así para que no parezca control laboral | Cumple |
| 11 | Número de teléfono virtual a nombre de la empresa: práctica habitual, recomiendan Numero (13-oct) | No aplica al contrato | Pendiente de decidir |
| 12 | Anuncio en LinkedIn y entrevistas presentándose como CEO: correcto; de ahora en adelante, Co-CEO (13-oct) | No aplica al contrato | Hecho en la respuesta a Daniel van der Vlag del 14-oct |
| 13 | Si no hay contrato, que haya correos con las condiciones no firmados por Rafa (25-sep) | Hay contrato. Los correos de bienvenida del 13-oct ya recogen las condiciones y salieron de info@ | Cumple |
| 14 | El W-8BEN no hace falta para un autónomo español (23-sep, por la respuesta de Rosa: factura, transferencia y nada más) | El contrato no lo exige | Cumple |

## Lo que dice el manual (solo lo que toca a un contrato)

| Manual | Cómo está | Estado |
|---|---|---|
| 01.6 Misma denominación, dirección y actividad en facturas, contratos y banca | CODEINTIME LLC, 407 Lincoln Road, Suite 708, Miami Beach; actividad: desarrollo de software e IA. Igual que en el SS-4 y en la web | Cumple |
| 01.7 Correo corporativo | info@codeintime.com en el contrato; cada agente con su buzón @codeintime.com (cláusula 8.1) | Cumple |
| 05.2 El EIN es información sensible: no va en cada documento comercial | El contrato no lleva el EIN. (La plantilla antigua de `llc/plantillas/` sí lo llevaba: no usarla) | Cumple |
| 04.3 y 05.6 Respaldar cada pago con factura y contrato, y guardarlos juntos | Cláusula 7.2 exige factura por cada comisión | Regla de operativa: archivar contrato firmado y facturas en `llc/colaboradores/` |
| 04.5 Pagar desde la compañía | Cláusula 7.3 | Cumple |
| 07 Tarjetas de empresa a colaboradores con límites | No se les da tarjeta | No aplica |
| 12 Línea roja: no declarar una condición o identificador que no se tiene | El contrato no atribuye a la LLC NIF español, IVA ni establecimiento en España | Cumple |

## Lo que Scala no cubre y sigue abierto

- **Revisión legal**: Scala no la hace. La Ley 12/1992 da al agente una indemnización por clientela al terminar
  (art. 28) que no se puede quitar por contrato. El contrato es de agencia porque lo que hacen es promover de forma
  continuada; llamarlo «mediación» no cambiaría lo que un juez vería. Si algún día se termina con un agente que ha
  traído muchos clientes, consultar a un abogado antes.
- **Los tres puntos pendientes con Christian**: gastos del «30 % más gastos» (hoy solo los autorizados por escrito),
  el 10 % del primer año sobre ampliaciones y las cuotas de mantenimiento (hoy fuera: el contrato habla del
  presupuesto aceptado del proyecto).
- **Sede de dirección efectiva en España**: la pregunta de `llc/como-contratar.md` sigue sin hacerse a Scala.

## Para poder enviarlos

1. Pedir a Pedro, Lorenzo y Daniel van der Vlag su NIF y su domicilio fiscal (Daniel, también la dirección); a
   Manuel, el RUC. Desde info@, firmado por el equipo.
2. Poner los datos en `AGENTES` (`textos.py`) y ejecutar `python3 generar_contratos.py`.
3. Comprobar el contrato de manager con Scala y el cupo de firmas.
4. Enviar los PDF a Rosa (hello@scalavalue.com) desde codeintime.dev@gmail.com, que es el hilo abierto.
5. Cuando vuelvan firmados por el Manager, mandárselos a cada agente desde info@ para su firma y archivar en
   `llc/colaboradores/`.
