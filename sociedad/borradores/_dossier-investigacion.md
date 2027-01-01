# Dossier de investigación: comerciales, anuncio, contrato y pactos de socios

Hecho el 15-nov-2026. Solo recoge lo ya escrito o decidido; no propone nada nuevo.
Leyenda: **[FIRME]** decisión de Rafa · **[PROPUESTA]** planteado, sin cerrar · **[CONTRADICCIÓN]** cambia entre fechas (manda lo más reciente) · **[HUECO]** no hay nada escrito.

Fuentes: `~/empresa` (rutas relativas a esa carpeta), memoria (`~/.claude/projects/-home-rafa/memory/`), transcripciones (`~/.claude/projects/-home-rafa/<id>.jsonl`, se cita fecha e id corto) y los grupos de WhatsApp «Empresa software» y «Empresa ingeniería industrial» (base local del puente, solo lectura).
Aviso: las transcripciones anteriores al 16-oct-2026 ya no existen. Todo lo de septiembre y primera mitad de octubre (anuncio, entrevistas, contratos) solo está en los archivos de `~/empresa`.

## 0. Lo que pidió Rafa hoy y la cronología que lo explica

Petición literal (15-nov, 13:52, sesión 54bf3c5e): «crea ambos borradores bsucando toda la info que aputnamso que yo quiero en ambos y luego ahzme un resumen para las dos emrpesas, el flujo de los ocmerciales cero que ya lo hicimos en mensajes de agentesa anterioes crear anuncioo de linekdin muy especificio que estara por ahi contactarlo luego escribirles etc haz un pdf con eso tb crea flujo que sirva apr alo desfotware y hardaware crea tb en contrato ocn lso comerciale steniendo en cuenta que ene l contrato ponga que no pueden reclaamra hasta un añao de sueldo».

Tareas que él mismo puso ese día en los dos grupos (11:41 y 11:49): «definir por escrito el flujo de comerciales para automatizarlo», «crear anuncios de se busca comercial en linkedin», «captar los primeros comerciales», «crear contrato comerciales» (en ambos grupos) y «crear contrato de socios» (en Negocio). En hardware, además: «definir los servicios y productos que vamos a ofrecer».

Cronología mínima:

| Fecha | Qué pasó | Dónde |
|---|---|---|
| 20/21-sep | Plan de fichar comercial, anuncio y oferta de LinkedIn | `marketing/comercial-canal-busqueda.md`, `anuncio-linkedin-*.txt`, `comercial-plan-sin-apoyo.md` |
| 23-sep a 9-oct | Mensajes a candidatos, entrevistas, clasificación | `marketing/comercial-entrevistas.md`, `canal/comerciales/LEEME.md` |
| 9 y 14-oct | Contratos de agencia redactados (4), revisados contra Scala | `canal/comerciales/contratos/` |
| 13/15-oct | Bienvenida, buzones, material, tarjetas | `Departamento comercial/` |
| 16-oct | **Se para España**: correos de aplazamiento a Pedro, Lorenzo y Daniel; Aleix fuera por no ser autónomo. Solo sigue Manuel (Ecuador) | `Departamento comercial/Correo/Aplazamiento-mercado-espanol-16-oct.md` |
| 17 a 29-oct | Plan de empresa, roles (Miguel lleva comerciales), app «empresa como código» | `sociedad/`, `plantilla-empresa/` |
| 9-nov | Scala avisa de la indemnización de los comerciales; Rafa elige «pago único por cliente» | sesión 5283060d |
| 11 a 15-nov | Dos empresas nuevas (Tecnicode, Velmek); Carlos Manuel trae Ecuador | memoria, WhatsApp |

---

## 1. Flujo de comerciales ya definido

### 1.1 Captación (sept-oct 2026, hecho por Rafa solo)

Fuente: `marketing/comercial-plan-sin-apoyo.md` (21-sep) y `marketing/comercial-canal-busqueda.md` §4-5 (20-sep).

1. Oferta de empleo en LinkedIn con dos preguntas de selección (texto en el punto 2).
2. Publicación normal en LinkedIn a las 8:30, sin enlaces dentro; el enlace a la oferta va en un comentario propio.
3. Mensaje a 20 contactos propios pidiendo nombres («No busco que lo hagas tú…»). Plantilla en el punto 1.6.
4. Búsqueda activa: buscador de LinkedIn `agente comercial` → Personas → España; 15-20 solicitudes al día con nota de 200 caracteres.
5. Colegio Oficial de Agentes Comerciales (bolsa de trabajo; versión corta del anuncio en `comercial-canal-busqueda.md` §7). Se consideraba el mejor sitio: «ahí están los que cobran a comisión por oficio».
6. InfoJobs solo si lo anterior falla (100-200 €). No pagar LinkedIn Ads ni promocionar la oferta.
7. Candidaturas al buzón info@ (Zoho). LinkedIn pausa la oferta gratuita entre 10 y 30 candidaturas.

Resultado real: 12 solicitudes; entraron Pedro Latorre, Lorenzo Morbiani, Manuel Dueñas (Ecuador), Daniel van der Vlag y, a ratos, Daniel Granell y Aleix Aracil (`canal/comerciales/LEEME.md`).

### 1.2 Criba y criterios de selección

- **Pregunta que decide** [FIRME]: «¿A cuántas empresas, agencias o despachos podrías llamar esta semana por su nombre?» y, antes de la llamada, «dime tres nombres concretos y cuándo hablaste con ellos por última vez». «Quien tiene cartera contesta con números; el que no, con adjetivos» (`comercial-entrevistas.md` §2).
- Segunda pregunta del formulario: «¿Eliges la opción A (30 %, sin fijo) o la B (fijo y 15 %)?».
- Columnas con las que se clasificó a todos (`canal/comerciales/LEEME.md`): ¿autónomo?, empresas que puede llamar esta semana, ¿acepta el 30 % sin fijo?
- Requisitos: autónomo ya dado de alta (Aleix se cayó el 16-oct por no serlo), experiencia vendiendo a empresas, agenda propia, experiencia a comisión.
- Banderas rojas (`comercial-entrevistas.md` §5): pide exclusividad de zona o producto, negocia fijo al alza en la primera llamada, quiere formación larga antes de llamar, habla de estrategia en vez de dar nombres, promete puerta fría.
- Por debajo de la línea: quien no nombra empresas, no es autónomo, vende a particulares o sería «su cuarta marca».
- Ficha por candidato: `canal/comerciales/generar_ficha.py <carpeta>/datos.py` genera `Preparacion-*.pdf` (ficha, qué ofrecerle, preguntas, cómo se le paga, banderas rojas) y `Apuntes-*.docx`.

### 1.3 Entrevista

- Videollamada de 30 minutos por Google Meet, grabada; «tú hablas 10». Guion de 7 preguntas en `comercial-entrevistas.md` §3-4.
- Regla inicial: no decidir en la llamada («te escribo mañana»).
- [CONTRADICCIÓN] 2-oct: segunda reunión con el CTO para todos. **9-oct (manda): sin segunda entrevista**; si convence, se le propone empezar en la misma llamada y entra en la reunión de arranque de la semana siguiente (`canal/comerciales/LEEME.md`).
- Prueba: al principio «dos semanas, dos reuniones»; a Lorenzo se le dijo «dos o tres meses de prueba sin fijo». El contrato recogió 3 meses iniciales.

### 1.4 Onboarding (lo que se hizo el 13-15 oct)

Fuente: `Departamento comercial/Correo/Correos-bienvenida.md`, `PENDIENTE-martes-13-oct.md`, `TAREAS.md`.

1. Buzón propio en Zoho (`nombre.apellido@codeintime.com`, Mail Lite) con contraseña provisional y firma. Aviso: nada de envíos masivos, Zoho bloquea el dominio entero.
2. Material por WeTransfer o adjunto grande (ver 1.5).
3. Contrato «en cuanto esté»; mientras tanto, «si hablas con alguna empresa, avísame por correo con el nombre, para que quede registrada como tuya».
4. Tarjetas de visita (`Departamento comercial/Tarjetas/tarjetas-comerciales.html` y `PDF-imprenta/`); a Ecuador las imprime él y pasa factura.
5. Petición de datos para el contrato: nombre como en el DNI, NIF/NIE, domicilio fiscal, confirmación de alta de autónomo (`Correo/Datos-contrato-14-oct.md`).
6. Formación de todos los productos con el CTO y reunión semanal (decisión del 2-oct). Qué enseñar a cada uno: `canal/comerciales/Herramientas-por-comercial.md` («a todos se les enseña todo»).
7. Todos los correos salen de info@, firmados «El equipo de Codeintime», y Rafa los ve antes.

En la app (`plantilla-empresa/empresa.yaml`, flujo «altas»): necesidad → aprobación → anuncio y filtro desde plantilla → contrato desde plantilla con firma electrónica → accesos → onboarding con manual del rol → productivo en la primera semana → revisión a 3 meses («sigue o sale»). Rol «Comercial a comisión»: comandos `lead`, `leads`, `panel`, `web`; ve solo lo suyo, sin márgenes (`roles/empresa-comerciales-ari/LEEME-COMERCIALES.md`, `docs/guias/roles.md`).

### 1.5 Material que se les da

Fuente: `Departamento comercial/LEEME.md`.

- `Agentes/<Comercial>/`: `Descripcion-*.pdf` (quién es, sectores, herramientas), `Como-vender-*.pdf` (proceso, ficha por sector y por herramienta), `Resumen-*.pdf` (interno, no se envía).
- `Todos/<Idioma>/<herramienta>/` en es/en/de/fr/it: vídeo PC y móvil, con y sin voz (Polly), dossier comercial y «puntos de dolor».
- **Sin precios** en los PDF desde el 13-oct [FIRME]: «No des cifras: el precio lo da Christian, el CTO, en la reunión».
- Material solo en positivo, sin avisos ni emojis (memoria `feedback_docs_comerciales_positivos.md`); para clientes grandes, estética de gran empresa y sin precios (`feedback_folletos_nivel_empresa.md`).
- Catálogo nuevo: `aplicaciones/material-comercial/` (82 apps); el 15-nov se estaba subiendo al Drive de la cuenta nueva.
- Scripts: `Departamento comercial/scripts/` (`montar_carpetas.py`, `generar_como_vender.py`, `generar_descripcion.py`, `generar_puntos_dolor.py`).

### 1.6 Plantillas de mensajes ya escritas

| Para qué | Dónde |
|---|---|
| Favor a 20 contactos y nota de conexión de 200 caracteres | `marketing/comercial-plan-sin-apoyo.md` (final) |
| Primer mensaje a inscritos (correo y chat de LinkedIn), nota de 300 caracteres | `marketing/comercial-entrevistas.md` §9 y §9 bis |
| Texto tipo «comisión pura 30 %» con regla de registro | ídem §9 ter |
| Citar a entrevista (grupo A acepta 30 %, grupo B quiere fijo), versión en inglés | ídem §9 quater |
| Candidato no autónomo (plataforma tipo Meru) | ídem (Mihaela, Almudena) |
| Guion Ecuador | ídem §9 quinquies |
| Condiciones por correo que hacen de contrato | `llc/contratar-freelance-conversaciones.md` |
| Bienvenida, datos de contrato, aplazamiento, «no» amable | `Departamento comercial/Correo/` |
| Segunda reunión | `canal/comerciales/<nombre>/Mensaje-segunda-reunion.md` |

Nota de conexión literal: «Hola [nombre], busco agente comercial autónomo para vender proyectos de software a empresas. 30 % de comisión, en remoto. Si te interesa o conoces a alguien, te cuento. Rafael, Codeintime.» (Hoy no puede llevar el nombre de Rafa: ver 2.3.)

### 1.7 Cómo venden

Fuente: `generar_como_vender.py` (función `metodo`) y `comercial-entrevistas.md` («descubrimiento, no catálogo», 25-sep).

1. El comercial abre la puerta con su cartera. No lleva tarifas.
2. Apunta el dolor con números (seis preguntas escritas; las dos clave: cuánto ahorraría al mes y quién decide).
3. **Registra la empresa por correo antes de trabajarla** [FIRME]: nombre de empresa y contacto. «El primero que registra un nombre, se lo queda».
4. Propone una llamada de 20 minutos; él asiste («es tu cliente»).
5. Primera reunión **Miguel + Christian, grabada en vídeo** [FIRME, 27/29-oct]. La IA saca del vídeo presupuesto, contrato y mantenimiento.
6. **Christian estima y genera presupuesto y contrato; Miguel los envía** junto con todas las facturas [FIRME, memoria `project_flujo_empresa_roles.md`: Rafa se enfadó cuando se mezcló].
7. Precio cerrado en 48 horas. El comercial no da precio, plazo ni promete funciones; no firma ni cobra.
8. Cliente firma y paga 40 %; después 30 % en hito (lo marca Christian) y 30 % a la entrega [FIRME].
9. El comercial sigue cerca del cliente.

Reglas: correo de empresa, correos uno a uno, nunca PDF en el primer correo, si dicen que no no se insiste, WhatsApp para lo urgente.
Seguimiento: reunión semanal de 20-30 minutos, mismo día y hora, planteada como apoyo y hablando de empresas, nunca de horas. [CONTRADICCIÓN] El anuncio decía «sin reuniones de seguimiento»; en el contrato se escribió «con la periodicidad que acuerden… de común acuerdo» para que no parezca control laboral. Regla de corte: dos semanas sin ninguna ficha, se para.

### 1.8 Cobro de la comisión

1. Cliente paga a la empresa. 2. La empresa lo comunica al comercial en 5 días hábiles. 3. El comercial factura (NIF, domicilio fiscal, IBAN). 4. Pago por transferencia en 15 días. En la app: facturas de comerciales los días 1-4, el sistema cruza cada comisión con lo cobrado, liquidación el día 5 con CSV de transferencias; «solo se reparte lo cobrado», sin aprobaciones ni dos llaves (Rafa, 29-oct).

### 1.9 Quién hace qué

| Persona | Papel | Estado |
|---|---|---|
| **Miguel** | Buscar, fichar, formar y dirigir comerciales; apartar a quien no trae; primera llamada; enviar presupuesto, contrato y facturas; preparar el contrato de cada comercial desde la plantilla; comprobar sus facturas antes del día 5; LinkedIn y anuncio (reparto del 15-nov). KPI: ≥ 3 comerciales activos, ≥ 2 propuestas al mes, cierre 1 de 3 | [FIRME] desde 17-oct (`sociedad/html/04-rol-miguel.html`); responsable comercial de las dos empresas (WhatsApp industrial, 3-nov) |
| **Christian** | Reunión de alcance, estimación, presupuesto y contrato, formación de producto, marca el hito | [FIRME] |
| **Rafa** | Estructura, material de venta, precios y márgenes. No vende ni se reúne. En oct llevaba él las reuniones semanales «hasta que el acuerdo de Miguel esté cerrado» | [FIRME] |
| **Paula** | Administradora prevista; pagos | [PROPUESTA], falta su sí |

Rafa, WhatsApp software 13-nov: «y podemos tener 10 comerciales perfectamente». Rafa, 27-oct (sesión 9eae92e4): «Quizás deberíamos incluso plantearnos comerciales que vayan a sueldo en el futuro y que no vayan a porcentaje» [PROPUESTA suelta].

---

## 2. Anuncio de LinkedIn y perfil

### 2.1 Textos que existen

- `marketing/anuncio-linkedin-comercial.txt`: publicación normal («Desde Codeintime estamos ampliando el equipo…»).
- `marketing/anuncio-linkedin-oferta-empleo.txt`: oferta de empleo completa, con configuración (cargo «Agente comercial autónomo - software para pymes», en remoto, España, contrato por obra, candidaturas por correo, aptitudes) y descripción con opciones A/B.
- `marketing/comercial-canal-busqueda.md` §6 y §7: primera versión (Comunidad Valenciana, gestorías y agencias) y versión corta para el Colegio.
- No hay ningún anuncio escrito para Tecnicode ni para Velmek, ni para hardware. [HUECO]

### 2.2 Perfil «muy específico» que quedó escrito

- Autónomo ya de alta, colaboración mercantil, no nómina; dicho en la primera línea «para no hacerte perder el tiempo».
- «Agenda propia y trato ya establecido con empresas, agencias o despachos… acostumbrado a acompañar una decisión de compra, no a hacer prospección en frío».
- Ha vendido servicios tecnológicos o software a empresas; sin perfil técnico.
- Experiencia a comisión.
- «No encaja si buscas un sueldo fijo, nunca has trabajado a comisión, o esperas que te demos una lista de teléfonos».
- Aplicar contestando con un número a la pregunta de selección.
- Encargo según `marketing/estrategia-crecimiento-oct-2026.md` §4: «no es un vendedor de clientes finales, es un reclutador de socios» (agencias, gestorías, prescriptores).
- Lo que funcionó después: comerciales con sector propio (automoción, construcción y alquiladoras, telecos en Ecuador, banca) e idiomas (Daniel van der Vlag: neerlandés, inglés, alemán). Las apps están en ES/EN/NL/DE/FR.
- País: el anuncio decía toda España (21-sep). El 16-oct se aplazó España y el único comercial activo es de Ecuador; el equipo habló de «empezar a trabajar en Latinoamérica» (14-nov). No hay decisión escrita sobre el país del anuncio nuevo. [HUECO]

### 2.3 Lo que el anuncio viejo dice y hoy ya no vale

| Anuncio viejo | Decisión posterior |
|---|---|
| «personal propio en Valencia y Alicante», «desde cualquier punto de España», Verifactu | 3-nov [FIRME]: nada de Valencia, España como sede ni Verifactu; sede Miami Beach, equipo «en remoto» (`project_codeintime_web_sin_espana.md`). El 3-nov se le dijo que cerrara o editara ese anuncio |
| Firmado «Rafael Orti», su correo y su móvil; «La oferta completa está publicada en mi perfil» | 2-nov [FIRME]: nunca su nombre ni su teléfono; firma «El equipo de…» (`feedback_firma_sin_nombre.md`). Está cerrando su perfil de LinkedIn; la empresa necesita página propia (tarea «crear linkedin») |
| Opción B: 700 €/mes tres meses + 15 % | 25-sep: se empieza solo con comisión pura. Nadie entró con la opción B |
| 300 € por canal + 10 % durante dos años | El contrato del 14-oct lo cambió a 20 % canal + 10 % agente; el 9-nov, sin recurrentes |
| «Sin reuniones de seguimiento», «sin reportes» | Hubo reunión semanal desde el 30-sep |
| Proyectos de 10.000-15.000 € | 23-oct: paquetes de más de 10.000 €, solo empresa privada (`aplicaciones/VENDIBILIDAD*.md`) |
| Marca Codeintime | 9-nov, Rafa: «convendría crear una nueva marca. Y todo nuevo». Software = Tecnicode |

Scala (13-oct): presentarse en anuncio y entrevistas como «Co-CEO, nunca el dueño».

---

## 3. Condiciones para comerciales

### 3.1 Evolución (manda la última fila)

| Fecha | Condiciones | Fuente |
|---|---|---|
| 20-sep | 700 €/mes ×3 recuperables; 15 % venta directa + 10 % cuotas primer año; 10 % proyecto grande; 300 € por canal + 10 % 24 meses | `comercial-canal-busqueda.md` §2 |
| 23-sep | Plantilla «mediación»: 10 % de lo cobrado, mínimo 250 €, 12 meses | `llc/plantillas/contrato-comercial-comision.md` (superada) |
| 25-sep | **30 % sin fijo**, «cobrado cuando cobremos nosotros»; mantenimiento fuera; registro 60 días | `comercial-entrevistas.md` §9 ter |
| 14-oct | Contrato de agencia: 30 % del presupuesto aceptado, devengo con el primer pago; 10 % de mantenimiento 12 meses; registro 12 meses; canal 20+10 | `canal/comerciales/contratos/` |
| 27/29-oct | App: 30 % dentro de todos los precios; se paga del primer 40 %; «el mantenimiento no lleva comisión» | `plantilla-empresa/empresa.yaml` |
| **9-nov** | **Sin agentes. Pago único por cliente: «el 30 % de las 6 primeras facturas», sin exclusividad, sin comisiones después** | sesión 5283060d |

### 3.2 Punto por punto

- **Porcentaje: 30 %** [FIRME, constante desde el 25-sep]. Rafa, 27-oct: «tienes que contar en los comerciales cada proyecto les pagmos el 30% por lo tanto hayq ue contemplarlo en todo». En la app: precio mínimo = coste ÷ (1 − 30 % − 40 % de margen).
- **Base y momento** [CONTRADICCIÓN]:
  - Contrato 14-oct: 30 % del presupuesto aceptado, entero, 15 días después del primer pago (40 %); si el proyecto se cancela se recalcula sobre lo cobrado y el agente devuelve la diferencia en 30 días.
  - Rafa, 29-oct (sesión 0406c6b3): «el cliente hace el primer pago del 40%… y del 30% se le paga al comercial».
  - Memoria del flujo (29-oct): «De cada cobro, 30 % a los comerciales a comisión». `empresa.yaml` tiene las dos frases (líneas 171 y 194).
  - Respuesta a Daniel (15-oct): si paga en plazos pequeños, la comisión va en la misma proporción que cada cobro.
  - 9-nov (manda): 30 % de las 6 primeras facturas cobradas, con tope.
  - Común a todas: **solo sobre dinero efectivamente cobrado, sin impuestos**.
- **Mantenimiento y recurrentes** [CONTRADICCIÓN]: fuera (25-sep) → 10 % durante 12 meses (Rafa, 14-oct noche; «el porcentaje es el que se barajaba, no confirmado por él») → sin comisión (app, 27-oct) → Rafa, 9-nov: «mejor cobrar un pago único por cada cliente traído, ¿no? Sin comisiones mensuales después ni nada». **Manda: sin recurrentes.**
- **Ampliaciones de sus clientes**: sin decidir (`TAREAS.md` punto 7). A Daniel se le escribió «30 % mientras la empresa siga registrada a su nombre».
- **Fijo**: ninguno [FIRME]. Excepción hablada con Herman: 1.000 € si da resultados en tres meses. El anticipo, si lo hubiera, «adelanto a cuenta de comisiones, nunca un sueldo».
- **Gastos**: a su cargo salvo autorización previa por escrito. El «30 % más gastos» de las entrevistas no entró en el contrato; pendiente con Christian.
- **Registro del cliente**: por correo, con empresa y contacto, antes de trabajarlo; respuesta en 5 días hábiles; **12 meses** [FIRME, Rafa 14-oct] renovables si sigue trabajándolo; cubre la empresa entera. Antes: 60 días y 6 meses.
- **Canal**: si trae a una gestoría, agencia o colegio que derive clientes, 20 % para el canal y 10 % para él (contrato 14-oct). Para socios que solo presentan: 10 % con mínimo de 250 € (`canal/socios/hoja-socios.md`, `marketing/precios-oficiales.md` §4).
- **Exclusividad**: ninguna, para ninguna de las partes [FIRME]. Solo: no ofrecer a sus clientes aportados servicios de terceros que compitan con lo propuesto.
- **Autónomos**: obligatorio [FIRME]; responde de sus impuestos y cotizaciones. No autónomos: darse de alta o plataforma de facturación, con su coste.
- **Sin poder de firma** [FIRME]: no negocia en firme, no firma, no fija precios ni cobra; se presenta como «Agente comercial independiente». (La firma del correo de bienvenida ponía «Desarrollo de negocio · Codeintime»: incoherencia menor.)
- **Duración y salida** (contrato 14-oct): 3 meses iniciales y luego indefinido; preaviso de un mes el primer año; sin preaviso por incumplimiento grave; **cola de 3 meses** de comisiones tras terminar; devuelve o borra el material. El correo de condiciones del 30-sep decía 15 días de aviso.
- **Confidencialidad**: durante el contrato y 2 años después (la plantilla vieja decía 3).
- **Ley y juzgados** [CONTRADICCIÓN]: el contrato dice ley española y juzgados del domicilio del agente (Valencia en el de Ecuador). Rafa dijo el 14-oct que «es internacional y no se rige por la ley española» (`Correo/Respuesta-Daniel-14-oct.md`); no se cambió.
- **Fiscal (con la LLC)**: factura sin IVA (art. 69 LIVA) y sin retención; pago en euros desde cuenta de la empresa. Si contrata una SL española, esto cambia (IVA y retención): no está escrito. [HUECO]
- **Ecuador**: contrato de colaboración (no Ley 12/1992), RUC, moneda a acordar, un mes de preaviso.

### 3.3 «No pueden reclamar hasta un año de sueldo»: qué quería decir

Se refiere a la **indemnización por clientela** del agente comercial (art. 28 de la Ley 12/1992): al terminar puede reclamar hasta la media anual de sus comisiones de los últimos cinco años. Rafa lo llama «un año de sueldo» o «el año de comisiones». Quiere que el contrato esté hecho de forma que el comercial **no pueda reclamarla**.

Citas literales, sesión 5283060d, 9-nov-2026:

- 21:22, Rafa: «Que los comerciales a comisión, si son agentes, tienen derecho a iniciación a terminar. Pero si van a porcentaje de beneficio, no tienen ninguna indemnización al terminar.» («iniciación» = indemnización, dictado.)
- 21:24, Rafa: «Explícame los comerciales a comisión, eso no lo entiendo, lo del año de comisiones y tal, ¿cómo qué cojones? Si en su contrato es un contrato con la SL de que solamente van a trabajar mientras esté en funcionamiento y que van a llevar 70% de cada esto y ya está, nada de indemnización ni mierdas.» (El «70 %» parece error de dictado por 30 %.)
- 21:25, respuesta que recibió: «la ley dice que ese derecho no se puede quitar por contrato. Si ponéis una cláusula que diga "el comercial renuncia a cualquier indemnización", esa cláusula no vale». Tres caminos para que no sea agente: socio o partícipe, **pago único por cliente traído (mediación puntual)** o empleado.
- 21:31, Rafa: «mejor cobrar un pago único por cada cliente traído, ¿no? Sin comisiones mensuales después ni nada.»
- 21:32, fórmula que se le dio y él adoptó: «Por cada cliente presentado que firme, el mediador cobra el 30 % de las 6 primeras facturas cobradas, con un máximo de X €. No hay exclusividad ni obligación de presentar más clientes. El mediador no negocia ni firma en nombre de la empresa.» Con la advertencia: que sea de verdad puntual, sin exclusividad, sin obligación de seguir trayendo clientes, cada cliente un acuerdo separado.
- 22:08 y 22:16, resumen que quedó: «Los comerciales: pago único por cliente, el 30 % de las 6 primeras facturas, sin exclusividad. Nada de agentes.» «Esto hay que montarlo con el asesor antes de firmar al primer comercial.»

Estado: [FIRME en la intención] (que no puedan reclamar) y [PROPUESTA aceptada en conversación] en la fórmula; el tope «X €» no está fijado y no consta que lo haya visto un abogado.

El mismo aviso ya estaba escrito antes, cuatro veces:
- `comercial-canal-busqueda.md` §3 (20-sep): «hasta una anualidad de la comisión media. Se acota pactando duración determinada y dejando por escrito que la comisión… ya retribuye la aportación de clientela. Esto lo tiene que ver un abogado».
- `llc/plantillas/contrato-comercial-comision.md` (23-sep): cláusula undécima «mediación mercantil y no agencia», con el aviso «no es magia… un juez puede recalificarlo».
- `canal/comerciales/contratos/LEEME.md` y `Revision-Scala-2026-10-14.md`: el contrato del 14-oct **es de agencia** y dice expresamente Ley 12/1992; «llamarlo mediación no cambiaría lo que un juez vería».
- Scala, 9-nov: «indemnización de comerciales» como punto ciego (`sociedad/ESTRUCTURA-GRUPO-2026-11-05.md`, Pendiente).

Consecuencia para quien redacte: el contrato vigente de `canal/comerciales/contratos/textos.py` choca de frente con lo que Rafa quiere (es agencia, continuado, indefinido, con 10 % de mantenimiento y cita la Ley 12/1992). La plantilla del 23-sep se parece más en la forma, pero está superada en firmante y EIN.

---

## 4. Borradores existentes

| Documento | Ruta | Resumen y estado |
|---|---|---|
| Contrato de agencia comercial (es/en) y variante Ecuador | `canal/comerciales/contratos/textos.py` + `generar_contratos.py`; PDF y DOCX de Pedro, Lorenzo, Daniel vdV y Manuel | 13 cláusulas. Contrata Codeintime LLC, firma la Manager (Andrea Donoso), sin EIN, sin Rafa. **Nunca enviado ni firmado**; en espera desde el 15-oct. Versión anterior en `textos.py.bak-2026-10-14` |
| Comprobación contra Scala | `canal/comerciales/contratos/Revision-Scala-2026-10-14.md` | 14 puntos de Scala y cómo se cumplen; lo que sigue abierto |
| Plantilla «colaboración comercial a comisión» (mediación) | `llc/plantillas/contrato-comercial-comision.md` | 10 % de lo cobrado, registro previo, 15 días de preaviso, cláusula de mediación. Marcada «Superada (14-oct)» |
| Contrato de servicios para colaboradores | `llc/plantillas/contrato-servicios-colaborador.md` | Para programadores y formadores. Pone a Rafa como firmante y el EIN: hay que rehacerlo (`TAREAS.md` punto 12) |
| Correo de condiciones que hace de contrato | `llc/contratar-freelance-conversaciones.md` | 5 puntos; vía que aceptó la asesoría el 29-sep |
| Paquete para revisión legal | Borrador en Zoho (info@), «Contratos de los comerciales para la revisión legal», para la prima abogada de Christian | No consta enviado |
| Preguntas SL + LLC para Scala | `Departamento comercial/Correo/programados/adjuntos/Preguntas-estructura-SL-LLC.docx` | 22 preguntas; incluye agencia e indemnización |
| Acuerdo de socios que presentan clientes | `canal/socios/hoja-socios.md` | Hoja de una cara; «acuerdo sencillo de una página» mencionado, no redactado |
| Pacto de socios | No existe como documento | Solo listas de puntos (ver 5). Oferta del 13-nov de preparar un borrador, sin hacer |
| NDA | No hay plantilla propia | Solo referencias: NDA firmado con LIS Data; Scala ofrecía NDA y contrato tipo entre sociedades en su sesión de 2.500 € |
| Plan de empresa (oct) | `sociedad/pdf/00…05`, `alternativa-cuatro-socios/`, `alternativa-tres/` | Superados en reparto, útiles por las cláusulas de pacto |
| Modelo de empresa | `plantilla-empresa/empresa.yaml` | `pacto_socios`, flujo de altas y bajas, comisiones, liquidación |

`llc/colaboradores/` está vacía: no hay ningún contrato firmado con nadie.

---

## 5. Pactos de socios: lo que no está en los dos documentos que ya tienes

### 5.1 Cláusulas escritas en las versiones de octubre (reparto superado; cláusulas reutilizables) [PROPUESTA]

De `sociedad/html/00-plan-general.html`, `alternativa-cuatro-socios/html/00-plan-general.html` y `empresa.yaml`:

- Consolidación en 4 años con mínimo de 1: «quien se va antes del primer año no se lleva participación; después, la parte proporcional al tiempo trabajado».
- **Salida buena** (preaviso de 3 meses y traspaso hecho): cobra lo consolidado al valor que fije la gestoría con el último cierre, pagado en un máximo de 24 meses. **Salida mala** (abandona el rol, compite o incumple): lo cede a valor nominal.
- Dedicación: dos meses seguidos sin cumplir el rol, sin ausencia pactada, se trata como salida.
- Ausencias: hasta 2 meses se cobra completo; del 3.º al 6.º la retribución pasa a quien cubre; más de 6 meses, relevo. Sustituto nombrado por rol (el de Miguel, «el comercial con más cartera activa»).
- No competencia: mientras se es socio y 12 meses después, no ofrecer por fuera los mismos servicios a los clientes de la empresa.
- Propiedad: código, diseños, contratos y cartera son de la empresa.
- Empate: decide el socio responsable del área más afectada.
- Materias reservadas: nombrar o cesar al CEO, ampliar capital, vender, uso del fondo.
- Sueldos por fase: 1.000 → 1.500 → 2.000 €, nadie por encima de 2.000 €.
- Firmar el pacto «antes de facturar el primer euro» y revisarlo un abogado.

### 5.2 Decisiones y recomendaciones de noviembre

Software (Tecnicode/Codeintime):
- Rafa, 5-nov (sesión 0b903747): «debería tener yo el 51 sí que me gustaría firmar en el tema de la de software que se hace lo que yo digo». Y: «Y si por contrato les pusiera que yo soy el que decido en todo». Respuesta: un pacto es un contrato entre firmantes, da derecho a reclamar daños, no a mandar en la junta; lo que da control son el 51 %, los estatutos y el voto plural.
- Umbrales explicados: más de 50 decide lo ordinario; dos tercios para fusión, excluir socios o suprimir la preferencia (ahí necesita a uno más).
- Rafa, 13-nov (sesión dce8d8e9): «yo sea todo lo que viene siendo el negocio, yo soy el responsable y luego cada uno responsable en su área. Por ejemplo, Cristian en la tecnología y Miguel en la de comercial.»
- **Administrador** [CONTRADICCIÓN, sin cerrar]: 5-nov Paula administradora con sueldo; 9-nov se barajó administrador externo y 34/33/33 (descartado); 11-nov «se espera a Paula: SL propia con Paula administradora»; 13-nov se le recomendó administrador único él mismo. Pendiente del sí de Paula.
- Si Paula administra y Christian lleva el día a día: poder notarial a Christian, seguro de administradores (300-600 €/año) y gestoría con responsabilidad profesional por escrito (11-nov, sesión 4a0819a7).
- **LLC a nombre de Miguel** (aceptada el 11-nov): hace falta un papel firmado que diga que es de todos en 51/19/15/15 y qué pasa si Miguel se va; nombre de la LLC distinto de la marca (Rafa, WhatsApp 13-nov).
- Reserva para un CEO dentro del 49 (5-nov): quedó sin sitio con el 51/19/15/15. [HUECO]
- Rafa en el grupo (10-nov): «al final esta es nuestra empresa asi que podeis cmabiar lo que querais tb», «que vosotros 2 seais mis socios principales».
- Antes del 11-nov Christian creía que iba «a medias» (se le prometió); el 11-nov aceptó el 15 %.

Hardware (Velmek):
- Capital: sugeridas 300 participaciones (70/70/70/45/45) para cuadrar el 23,33 exacto (4-nov).
- Voto: primero se propuso que Christian y Miguel no votaran; después (4-nov, manda) que **mantengan el voto** y haya **pacto de sindicación de voto** con Rafa, por escrito y transparente con José María (Rafa + C + M = 53,33 %).
- Administradores mancomunados Rafa + José María. José María CEO, Arín (Garin) CTO.
- José María y Arín son autónomos: «ellos pagan el autonomo y pagan los materiales» (Rafa, WhatsApp 3-nov). Arín tiene equipo de fabricación de su instituto «pero solo puedo usarlo yo».
- Reuniones: directiva Rafa + José María los martes 15:45; socios de ingeniería 16:00; socios de software 17:00.
- Un socio del grupo industrial (por el contexto, José María) escribió el 13-nov que en su empresa actual van a trabajar trazabilidad y que «me ofrecería con Velmek pero todavía no quiero enseñar mis cartas»: posible conflicto de interés, sin tratar.

Comunes:
- Puntos ciegos de Scala (9-nov): doble tributación, cláusula de cesión en los contratos de clientes, indemnización de comerciales, acuerdo escrito del CRM, pacto de salida.
- Líneas rojas ya habladas (`sociedad/CONTEXTO.md`): no dar porcentajes en papel que no se respetan; todo declarado.
- Contrato de Aktrion de Rafa (exclusividad / no competencia): sin revisar.

---

## 6. Software frente a hardware

No hay condiciones de comerciales escritas para hardware. Lo que existe:

| Tema | Software | Hardware |
|---|---|---|
| Responsable | Miguel | Miguel también (Rafa, 3-nov: «Miguel va a ser quien va a llevar toda la parte de comercial») |
| Quién vende | Comerciales a comisión | `ESTRUCTURA-GRUPO`: la industrial «contrata el software y el comercial a Codeintime». Choca con poner contrato y anuncio propios en el grupo de hardware (15-nov). [CONTRADICCIÓN sin resolver] |
| Flujo | Definido (punto 1) | Rafa, 15-nov: un solo flujo «que sirva» para las dos |
| Producto y precios | Catálogo de 82 apps con material | Sin definir. Servicios apuntados por José María (11-nov): HMI/SCADA, sistemas mecatrónicos, control industrial, equipos a medida; se añadió IIoT en la web de muestra |
| Material | Vídeos, dossieres, puntos de dolor | Solo web de muestra con 3D (bulabs.vercel.app) y logo |
| Comisión | 30 % | Nada escrito. El 30 % está calculado sobre margen de software (coste × 3,33); en hardware hay materiales. [HUECO] |
| Cobro | 40/30/30 | Nada escrito |
| Primeros clientes | Carlos Manuel (Ecuador) | Tarea «contactar con los primeros clientes»; un socio del grupo de software dijo el 10-nov que probablemente salgan clientes finales por un contacto suyo |
| Marca y correo | Tecnicode; «comprar el dominio» sigue pendiente en la lista del 15-nov | Velmek; «comprar dominio» tachado el 15-nov |

Idea común (WhatsApp, 10-nov): con hardware y software «nos puede entrar un cliente casi de cualquier cosa», así que un mismo comercial podría traer de las dos; no está escrito cómo se reparte.

---

## 7. Lo que falta decidir antes de redactar

1. Qué entidad firma con los comerciales en cada empresa (SL propia, LLC de Miguel…). Cambia IVA, retención y ley.
2. Fórmula final de pago: 30 % de las 6 primeras facturas (9-nov) o 30 % del proyecto con el primer pago (14-oct), y el tope en euros.
3. Mediación puntual o agencia: lo primero es lo que quiere Rafa; el contrato del 14-oct es lo segundo.
4. Comisión en hardware y sobre qué base (con o sin materiales).
5. País e idioma del anuncio y qué marca lo publica.
6. Administrador de Tecnicode y respuesta de Paula.
7. Mínimo de Rafa tras dilución (10,2 o 10,5 %).
