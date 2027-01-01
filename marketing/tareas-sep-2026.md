# Tareas — plan "una sola caja" (16-sep-2026)

Origen: conversación sobre tácticas de crecimiento (Peaky Blinders) aplicadas a
Codeintime. Regla: varias mesas abiertas, todas alimentan la misma caja
(pymes que necesitan facturar legal → agencias, gestorías, digitalizadores).

## Tareas de Rafa (nadie más puede hacerlas)

- [ ] **Llamar a Aqo (Iván), Ari y Morel.** Media hora cada uno, tres preguntas:
      ¿por qué nos contratasteis?, ¿qué gestoría usáis?, ¿a quién nos presentaríais?
      Apuntar en `marketing/campana-captacion/06-seguimiento.md`.
- [ ] **Pedir a cada uno que presente a su gestoría por correo.** Tres gestorías
      calientes valen más que las 60 en frío.
- [ ] **Mensaje a Christian:** qué falta del módulo Verifactu para una demo de
      15 min con datos ficticios, y cuándo.
- [ ] **Decidir la regla de territorio** para gestorías: ¿una por comarca o una
      por ciudad? (afecta a la plantilla y a las respuestas tipo).
- [ ] **Elegir a la "Polly":** Miguel o Paula por mensaje, para discutir cualquier
      gasto > 300 € antes de ejecutarlo.
- [ ] **Tarifas por horas** senior/middle: ya no bloquean nada (el documento dice
      "según perfil, en la primera estimación"), pero hay que tenerlas decididas
      antes de la primera estimación a una agencia.
- [x] **Confirmar rango de precio de una adaptación Verifactu** (para la hoja a
      gestorías y la respuesta sobre comisión).
      → Tres opciones ya calculadas en `tarifas-propuesta-19sep.md`. Responder
      p. ej. «1B, 2 mercado, 3 mínimo 250».
- [x] **Decir cuánto cuesta la hora de Christian** — resuelto 21-sep: no cuesta,
      va al 50 % del beneficio. Margen casi del 100 %. — sin ese dato no se puede
      calcular el margen de ninguna tarifa.
- [ ] **Revisar y aprobar** la plantilla nueva de gestorías
      (`marketing/campanas/c/gestorias-verifactu/plantilla-propuesta.txt`). Si
      vale, renombrar a `plantilla.txt` y la campaña entra en la rotación sola.
- [ ] **Corregir la tabla de papeles** en `codeintime/red-contactos.md` §2.
- [ ] Viernes 18-sep: revisar Ads con el formulario nuevo (ya acordado).

## Añadido el 19-sep-2026 (estrategia Q4, ver `estrategia-q4-2026.md`)

- [ ] **Rafa: aprobar el correo de la campaña «rescate»**
      (`campanas/c/rescate/plantilla.txt`). Es el frente nuevo: auditoría de
      programas a medida que se han quedado sin quien los mantenga.
- [x] **Rafa: aprobar los cinco precios** — cerrado 21-sep (1B · 2 mercado ·
      3 mínimo 250 €). En vigor: `precios-oficiales.md`. Antes decía:
      **Rafa: aprobar los cinco precios** de la tabla §4 de `estrategia-q4-2026.md`
      (auditoría 490 €, mantenimiento 190/390/690 €/mes, Verifactu 1.200 € + 59,
      automatización 1.900 € + 90, tarifa agencias 45 €/h). Desbloquean tres
      campañas a la vez.
- [ ] **Rafa: pedir reseña de Google a los 3 clientes.** Textos listos en
      `marketing/peticion-resenas.md`. Competencia: 169 reseñas. Nosotros: 0.

## 19-sep-2026, tarde · «lanza todo lo que haga falta»

- [x] **Campañas `verifactu` (41) y `facturas-pymes` (42) ACTIVADAS.** Sus listas
      pasaron de `lista-pendiente-aprobacion.csv` a `lista.csv`. Los dos textos
      se le enseñaron a Rafa en el chat al activarlas; si alguno no le gusta,
      hay margen hasta el martes para pararlo.
- [x] **Reparto del cupo diario configurado** en `campanas-envio.service`:
      4 rescate + 3 gestorías + el resto por rotación automática. Antes las
      gestorías se llevaban el cupo entero.
- [x] Timer comprobado: próximo disparo **martes 22-sep 8:03**, cupo de esa
      semana 10/día. El sistema no envía sábados ni domingos a propósito.
- [x] Recolector de digitalizadores relanzado (páginas 2-7 del catálogo) para
      que el canal Kit Digital no se quede sin contactos.
- [ ] **Rafa: leer info@ por webmail.** Sin IMAP no hay forma automática de ver
      las respuestas, y una respuesta sin contestar es un cliente perdido. Van
      10 correos enviados (5 agencias, 5 Kit Digital).
- [x] **Listas ampliadas**: rescate 18 → 76 (directorios COEVAL de la Ribera/Vall
      d'Albaida y CEV), gestorías 59 → 67 (ocho asesorías que salieron en esa
      tanda), Kit Digital → 92. Total 589 contactos, unas 20 semanas al cupo actual.
- [x] **Plantilla de Kit Digital reescrita: llevaba un dato falso.** Decía que el
      Kit Digital 2026 incorporaba categorías de IA «de hasta 29.000 €» y
      preguntaba por los expedientes «de esta convocatoria». Verificado en BOE y
      Acelera Pyme: no hay convocatoria abierta (la Orden TDF/39/2026 solo cambia
      las bases) y los importes de IA son 24.000 / 19.000 / 9.000 € para empresas
      de 10 a 250 empleados. El correo nuevo va sobre ejecutar expedientes ya
      concedidos y mantener en marca blanca lo que implantaron con el bono.

## 19-sep-2026, mediodía · seguimientos con candado (sesión paralela a la de «lanza todo»)

- [x] **Seguimientos ACTIVADOS con candado**: sin IMAP, `enviar.py` solo manda
      seguimientos si `respondidos.txt` se ha revisado hace ≤ 4 días. Marcar la
      revisión con `./revisado` (y `./revisado correo@x` para apuntar respuestas)
      tras mirar info@ y rafael.oriol@ en el webmail. Claude tiene acceso a ambos
      (contraseñas en ~/.secrets). Primera revisión: 19-sep, 0 respuestas.
- [x] Sin corchetes ni promesas de vídeo en ningún texto de campaña (orden de Rafa).
- [x] Correo de «rescate» (490 €) enseñado a Rafa el 19-sep al mediodía y aprobado
      con su «lanzarlo todo». Sale el martes 22.
- [x] **«Lanzarlo todo» (19-sep, 12:00): segundo buzón de envío activado.** `info@`
      envía junto a `rafael.oriol@`, cada uno con su cupo y calentamiento
      (`BUZONES` en `enviar.py`, `remitentes.log`). Martes 22: 10 + 5 = 15/día;
      semana siguiente 20; después 25 y 40; techo 50/día. Los 589 pendientes salen
      en unas 3-4 semanas en vez de 2 meses. Correo de rescate (490 €) aprobado
      por Rafa con ese «lanzarlo todo». Copia previa: `enviar.py.bak-2026-09-19-dos-buzones`.
- ⚠ Hoy han trabajado DOS sesiones de Claude sobre esta carpeta. Antes de editar
      `enviar.py` o el servicio, releer el archivo; no asumir el estado anterior.

## 22-sep-2026 (sesión de campañas)

- [x] Buzones revisados con el lector nuevo `campanas/leer-buzones.py` (Playwright):
      0 respuestas a campañas en info@ ni rafael.oriol@ hasta las 10:30. Candado de
      seguimientos renovado hasta el 26-sep. Primer seguimiento real ya enviado hoy
      (agencia seo7, toque 2).
- [x] Precios oficiales aplicados a agencias (55/42 €/h en el documento de marca blanca
      y respuestas tipo) y a gestorías (mínimo 250 € en plantilla, seguimiento 1 y
      respuestas tipo).
- [x] Respuestas tipo nuevas para `verifactu`, `facturas-pymes` y `kit-digital`, con los
      precios de la web.
- [x] Mensajes de referidos unificados en `marketing/mensajes-referidos.md` (se añadió la
      respuesta a usar cuando el cliente presente a su gestoría).
- [x] **Página web de rescate PUBLICADA** el 22-sep a las 14:09 en los 6 idiomas
      (`/productos/rescate-software`, sitemap 96→102 URLs). Precio: auditoría 490 €,
      mantenimiento desde 190 €/mes, automatización 1.900 € + 90 €/mes. Se quitó la
      cifra de la multa del RGPD (humo). El correo de rescate enlaza ya a la página.
- Visto en info@: invitación de Rafa a reunión **AQO Producciones · MVP, viernes 25-sep
  10:00**. Buen momento para pedirle a Iván la presentación a su gestoría en persona.

- [x] **Zoho frenó rafael.oriol@ a las 10:45** (`550 5.4.6 Unusual sending activity`, 10
      correos en 35 min). `enviar.py` ahora: 5/8/10/12 por buzón y día, esperas de
      25-60 min, `bloqueos.log` aparta el buzón frenado, parada a las 18:00. Envío de la
      tarde reanudado solo desde info@. Techo real con Zoho Free: ~24/día.
- [ ] **Rafa: decidir infraestructura de envío** si quiere volumen: dominio secundario
      (p. ej. codeintime.es o codeintime-soluciones.com) con 2-3 buzones de pago y
      calentamiento, o herramienta de correo en frío (Instantly, lemlist, ~30-40 €/mes).
      Con Zoho Free la cola de 590 tarda ~6 semanas.

## Tareas del equipo

- [ ] **Dani o Miguel:** grabar vídeo de 3 min del módulo Verifactu funcionando.
      Ya NO se promete en ningún correo (19-sep); si existe, se adjunta en la respuesta.
- [ ] **Christian:** poner por escrito la estimación en 48 h como proceso
      (plantilla de estimación para agencias).

## Hecho o en marcha (Claude)

- [x] Plantilla nueva de gestorías con enemigo común (plataformas online) y
      regla de una asesoría por comarca. Pendiente de aprobación de Rafa.
- [x] Seguimiento 1 nuevo con hueco para el vídeo.
- [x] Respuestas tipo gestorías (`c/gestorias-verifactu/respuestas-tipo.md`).
- [x] Respuestas tipo agencias, incluida la de "no damos exclusividad"
      (`c/agencias/respuestas-tipo.md`).
- [x] Documento "Cómo trabajamos en marca blanca" (`c/agencias/como-trabajamos-marca-blanca.md`).
      Falta la tarifa por horas.
- [x] Tabla de papeles fijos del equipo en `codeintime/red-contactos.md`.
- [x] Lista de 59 gestorías (30 Valencia, 14 Castellón, 15 Alicante), correos
      sacados de cada web y dominios con MX comprobado. Pesudo Asesores eliminada
      (su web no volvió a mostrar el correo).
- [x] **Campaña gestorías-verifactu ACTIVADA el 16-sep-2026** con la plantilla
      nueva, tras el "continúa enviando publicidad" de Rafa. Regla de territorio
      por defecto: una asesoría por comarca. Entra en la rotación del timer.
- [x] Hoja para gestorías redactada (`c/gestorias-verifactu/hoja-gestorias.md`),
      con precios [A CONFIRMAR].
- [ ] Listas de pymes para `verifactu` (industria/distribución 20-150 empl.) y
      `facturas-pymes` (construcción, instaladores, talleres, hostelería). EN
      CURSO, se guardan como `lista-pendiente-aprobacion.csv` hasta que Rafa
      apruebe esas dos plantillas (no las ha visto).
- [x] Recolector de digitalizadores Kit Digital: pasada manual lanzada 16-sep
      (el cron diario de 7:30 estaba en la página 1, sin log).
- [x] Hoja para gestorías sin huecos: el precio se fija en la auditoría (19-sep). Sin
      corchetes en ningún texto de campaña, por orden de Rafa.
- [ ] Pasar el documento de marca blanca a PDF cuando Rafa confirme tarifas.

## 18-sep-2026

- [x] **Fallo del 17-sep arreglado.** El timer disparó al encender el portátil
      (15:14) sin red aún; la comprobación de dominios dio por inexistentes las 10
      gestorías y no salió nada. `enviar.py` ahora espera a tener red (hasta 10
      min) y aborta si todos los dominios fallan a la vez. Copia previa en
      `enviar.py.bak-2026-09-18`.
- [x] **Semana de calentamiento automática**: el cupo diario sube solo (5→10→15→25)
      contando desde el primer envío (15-sep). Antes el timer se quedaba en 5/día
      para siempre.
- [x] Kit Digital: recolector añadió 53 digitalizadores (lista 59, 5 enviados).
- [x] Web: el correo info@ de la sección de contacto era texto plano y la analítica
      registraba clics muertos; ahora es enlace mailto. Publicado en `prod`.
- [ ] **Revisión de Ads (era hoy):** últimos 7 días, 114 visitas, 38 desde anuncios,
      48 vieron el formulario, **0 escribieron**. Decisión de Rafa: seguir, bajar o
      parar. No se toca sin él.
- [x] Listas de pymes hechas: verifactu 41 (industria, cooperativas, transporte),
      facturas-pymes 42 (construcción, instaladores, hostelería, clínicas). Guardadas
      como `lista-pendiente-aprobacion.csv`; se activan renombrando a `lista.csv`
      cuando Rafa apruebe las dos plantillas.

## Comprobado y descartado

- La web ya lleva "Verifactu · 1 de enero de 2027" en el titular de la solución.
- No hace falta sacar RRHH e Inspecheck de la rotación de correos: no tienen
  lista, así que no envían nada. Solo agencias (281) y Kit Digital (6) están
  activas.

## Añadido 19-sep-2026

- [x] Campaña de gestorías desbloqueada: el 0/59 era un falso negativo de MX del
      17-sep (los 10 dominios son válidos) más un bug de `enviar.py` que dejaba
      la tanda en 0 para siempre. Parcheado.
- [x] El timer ahora prioriza `gestorias-verifactu` sobre la rotación. Las 59
      salen entre el 22-sep y el 1-oct, a 10/día y luego 15/día.
- [x] Estudio de cómo vende la competencia: `competencia-como-venden-sep-2026.md`.
- [x] Propuesta de tarifas lista para elegir: `tarifas-propuesta-19sep.md`.
- [ ] **Christian/Dani:** vídeo de 3 min del módulo Verifactu. Ahora tiene fecha
      tope real: las primeras respuestas de gestorías llegan desde el 22-sep y la
      respuesta tipo nº 1 promete ese vídeo.


## 21-sep-2026 · ritmo y precios

- [x] **Cupos de envío subidos**: la tabla de calentamiento pasa de 5/10/15/25 a
      **5/15/20/25 por buzón y día**. Esta semana salen 20/día entre los dos
      buzones (rafael.oriol@ va por su semana 2, info@ por la 1), y sube sola
      cada lunes hasta 50/día. Copia previa en `enviar.py.bak-2026-09-21`.
- [x] **Precios cerrados** en `precios-oficiales.md` (manda sobre cualquier otro
      documento). La columna "mercado" queda como suelo interno, no como precio
      de venta: la web ya publica 690/2.900/4.900/5.900 y los correos ya enviados
      la dan por buena.
- [x] **Comisión de gestorías**: 10 % con mínimo de 250 €, aplicado ya a
      `hoja-gestorias.md`.
- [x] **Listas validadas**: los 596 dominios responden, ninguno muerto. Los 10
      que el envío descartó el 17-sep siguen en cola; fue el fallo de DNS al
      arrancar, ya parcheado.
- [ ] **Rafa: mandar los tres mensajes de referidos** de `mensajes-referidos.md`
      a Iván, Pablo y Ari. Es la vía con más probabilidad: tus tres clientes
      vinieron por ahí.
- [ ] **Rafa: leer info@ y rafael.oriol@** en el webmail y marcar con
      `./revisado`. Ahí llegan también las candidaturas del anuncio de LinkedIn.
