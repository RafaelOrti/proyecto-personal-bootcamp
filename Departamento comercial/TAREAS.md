# Tareas (15-oct-2026, 13:00)

## Prioritario para el jueves 15 (poco y en este orden)

1. **Fijar los cuatro números** (puntos 6 a 9). Decide Rafa; Christian acepta. Con la recomendación de cada uno, son diez minutos.
2. ~~Correo a Lorenzo~~ **Enviado el 15-oct a las 12:52** (el temporizador de las 8:00 falló: el portátil estaba apagado y al arrancar saltó sin red; se lanzó a mano).
3. ~~Correo a Pedro~~ **Enviado el 15-oct a las 12:52** (mismo fallo del temporizador, lanzado a mano).
4. ~~Contestar a Daniel~~ **Enviado el 15-oct a las 12:53**, con el punto 1 actualizado: 10 % del mantenimiento durante los 12 meses siguientes al primer pago.
5. ~~Mandar a Aleix su material~~ **Enviado el 15-oct entre las 12:55 y las 12:59** a aleixaracil.llo@gmail.com, por correo y no por WeTransfer (Rafa): siete envíos de menos de 20 MB, el primero con los nueve PDF y los otros seis con los vídeos sin voz (`Correo/programados/enviar_aleix_material.py`). Queda el punto 19: buzón en Zoho, bienvenida, tarjeta y contrato.
6. Las tres reuniones semanales: Manuel 12:00, Pedro 16:00, Lorenzo 17:00.
7. **Enviar a Christian el borrador con los tres contratos** (en Borradores de info@, asunto «Contratos de los comerciales para la revisión legal»). Rafa lo revisa y lo envía.

Aviso para próximos envíos programados: los temporizadores de systemd no sirven si el portátil está apagado a esa hora; al arrancar saltan antes de que haya red y fallan. Si se vuelve a programar algo, o se deja el portátil encendido o el servicio espera a `network-online.target` y reintenta.

Todo lo demás (abogada, Nuria, Rosa, SL, Miguel, tarjetas) espera a la semana que viene.

---

Una por una. Lo que ya está hecho no aparece.

## A. Correos a los comerciales (salen de info@, firmados por el equipo, Rafa los ve antes)

1. **Lorenzo: llamada con Cristina Vizcaino.** Su correo del 14-oct a las 17:50: formación, teleformación y Moodle; web para vender recursos, consultoría y cursos. Pide 30 minutos el jueves 22 o el viernes 23, de 9:00 a 13:00. Rafa (14-oct, noche): **jueves 22 de 12:00 a 13:00**, desde info@. Programado para el 15-oct a las 8:00 (ver prioridad 2).
2. **Lorenzo: gracias por la dirección (su correo del 13-oct nunca se contestó) y datos del contrato.** Va todo en el mismo correo que el punto 1, ya programado.
3. **Pedro: datos del contrato.** Programado para el 15-oct a las 8:00 desde `Correo/programados/`. (Su firma pone «Agente comercial», no «Desarrollo de negocio». Está bien.)
4. **Daniel van der Vlag: sus cinco preguntas del 14-oct y datos del contrato.** Borrador completo (números y datos) en `Correo/Respuesta-Daniel-14-oct.md`; el borrador 3 de `Datos-contrato-14-oct.md` queda sustituido. La respuesta a las preguntas se redacta cuando estén decididos los puntos 5 a 8. Lo que ya tiene respuesta: el cliente firma con Codeintime; factura en euros, ley española, sin IVA (art. 69), sin retención, con NIF, domicilio fiscal e IBAN; referencias caso por caso con permiso del cliente; sus clientes de U4RIA quedan separados por el registro por correo.

## B. Condiciones que hay que fijar (y que el contrato y los correos digan lo mismo)

Son cuatro números (el 6 y el 7 ya decididos el 14-oct). Daniel los ha preguntado por escrito y el contrato tiene que coincidir con lo que se le conteste. Los decide Rafa (Christian acepta lo que diga, 14-oct).

6. ~~**Plazo de registro de un cliente.**~~ Decidido: **12 meses** en todos los contratos (Rafa, 14-oct). Cambiado en `textos.py` (es/en) y contratos regenerados el 14-oct.
7. **Comisión sobre mantenimiento, suscripciones y ampliaciones.** Rafa (14-oct, noche): comisión sobre el mantenimiento de sus clientes durante 12 meses. Metido en el contrato como **10 % de las cuotas de mantenimiento o suscripción durante los doce meses siguientes al primer pago**; el 10 % es el que se barajaba, Rafa lo confirma. Ampliaciones: sin decidir.
8. **Pagos a plazos.** Hoy: el 30 % entero tras el primer pago del cliente (el 40 %). Si un cliente paga en plazos pequeños, decidir si se mantiene o se paga a medida que cobra la empresa.
9. **Gastos.** Hoy: solo los autorizados por escrito antes de producirse. Es lo que se dijo en las entrevistas («30 % más gastos» no está en el contrato).
10. **Miguel: el 25 %.** Definir sobre qué base (proyecto bruto, margen de la empresa o participación) y qué hace exactamente: reunir a los comerciales, recoger los trabajos, pasarlos a Christian, estar en reuniones y desarrollar si hace falta. Hacerle contrato de colaboración como a los demás. Ver la nota al final.

## C. Revisión legal (Christian con su prima abogada, Nuria, la dueña de Scala, y Rosa)

11. **Paquete para Christian → su prima.** Borrador hecho el 14-oct por la noche en Zoho (info@, carpeta Borradores, asunto «Contratos de los comerciales para la revisión legal», a christian.codehub@gmail.com) con los tres contratos de España adjuntos y la lista de lo que tiene que mirar su prima. **Rafa lo revisa y lo envía.** Quedan fuera: el de Manuel (se le ofrece en el correo), la lista de Scala, el contrato tipo de Miguel (punto 12) y las preguntas de estructura (punto 15).
12. **Contrato tipo de prestación de servicios para Miguel y programadores.** Hay una plantilla en `llc/plantillas/contrato-servicios-colaborador.md`, pero pone a Rafa como firmante y el EIN. Rehacerla como los de agentes: firma Andrea Donoso como Manager, sin EIN, factura sin IVA, pago desde cuenta de la LLC, sin horario ni exclusividad (riesgo de falso autónomo si se le marca jornada).
13. **Mensaje a Nuria.** Qué queremos: una SL española dentro del sistema con la LLC; que revisen los contratos con comerciales y con trabajadores; cómo montarlo para que esté todo en regla. Pedirle cita o presupuesto. Redactar.
14. ~~Correo a Rosa (Scala)~~ **Enviado el 15-oct a las 14:39** desde info@, sin firma, en el hilo de Rosa del 13-oct. Explica la estructura con la SL (vende y contrata a los comerciales; la LLC le factura cada mes; programadores y retribución de socios desde la LLC; otra marca para la SL), pide reunión con Nuria y ofrece pagar asesoría aparte. Las 22 preguntas van en el Word adjunto `Correo/programados/adjuntos/Preguntas-estructura-SL-LLC.docx`. Los cuatro contratos de agentes quedan en espera. **Pendiente: la respuesta de Scala.**

15. **Preguntas sobre la estructura SL + LLC**, para Nuria y Rosa, las mismas a las dos: quién factura al cliente final; quién contrata a comerciales y a trabajadores; cómo se factura entre la SL y la LLC y con qué IVA; si es operación vinculada y a qué precio; si la LLC pasa a tener sede de dirección efectiva o establecimiento permanente en España; la Ley 12/1992 (agencia) y la indemnización por clientela; laboral para Miguel y programadores (autónomo o empleado); protección de datos. En los correos no usar la palabra «tapadera»: describirlo como una SL que opera en España dentro del grupo.

## D. Contratos de agentes

16. **Cuando lleguen los datos (NIF, domicilio) y las decisiones del bloque B**, ponerlos en `textos.py` y regenerar con `python3 generar_contratos.py`.
17. **Cuando vuelvan de la revisión legal**, mandar los PDF a Rosa para la firma de Andrea Donoso; después a cada agente desde info@ para su firma; archivar firmados en `llc/colaboradores/`.

## E. Operativa

18. **Tarjetas de Pedro y Lorenzo**: imprenta y envío a Jaén y Barcelona. Las de Manuel las imprime él; pagarle cuando mande la factura a nombre de Codeintime LLC.
19. **Aleix Aracil**: si sigue, además del material (prioridad 5), buzón en Zoho, bienvenida, tarjeta (el PDF ya está) y contrato (añadirlo a `AGENTES`).
20. **Daniel Granell**: apuntar en `canal/comerciales/LEEME.md` cómo fue la reunión del 14-oct a las 12:00. Si entra: quitar el filtro en `AGENTES`, buzón en Zoho, bienvenida y contrato.
21. ~~LinkedIn a «Co-CEO»~~ Hecho (Rafa, 15-oct).
22. **Miguel con los comerciales**: cuando su acuerdo esté cerrado, presentarlo y que lleve él las reuniones semanales. Hasta entonces las lleva Rafa.

---

**Nota sobre el 25 % de Miguel.** La idea de que alguien lleve a los comerciales encaja: quita a Rafa de vender y de socializar. El número depende de la base. Si es el 25 % del proyecto bruto, sumado al 30 % del agente sale el 55 % antes de que Christian programe nada; con uno o dos proyectos medianos al año no queda margen. Si es el 25 % del margen de la empresa en cada proyecto que él coordine, es razonable y crece con lo que aporte. Si es participación en la empresa, es otra conversación y va con Nuria. En cualquier caso: por escrito, con periodo de prueba, y hablado con Christian antes de decírselo a Miguel.
