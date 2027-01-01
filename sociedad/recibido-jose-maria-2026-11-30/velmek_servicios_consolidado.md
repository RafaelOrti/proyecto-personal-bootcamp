# Velmek — Servicios: documento consolidado
> Actualizado: 29 de noviembre de 2026 (v4, con las correcciones de Rafael y el reparto 70/30) · Reúne en un solo documento el catálogo de servicios, el texto para la web, la revisión de velmek.com y las decisiones de estructura.
> Documentos de detalle: `claude/catalogo_servicios.md` · `claude/servicios_web.md` · `claude/revision_web.md` · `claude/estructura_societaria.md`

**Índice**
- **Parte A — Servicios** (lo trabajado y decidido)
  1. Quiénes somos y posicionamiento
  2. Empresa, equipo y responsables
  3. Los 4 frentes
  4. Cómo trabajamos y cómo vendemos
  5. Condiciones comerciales
  6. Sectores y clientes
  7. Casos
  8. Lo que no ofrecemos
- **Parte B — Web, decisiones y plan**
  9. Discrepancias entre la web y los servicios
  10. Decisiones pendientes y propuesta para cada una
  11. Plan para resolverlo

---

# PARTE A — SERVICIOS

## 1. Quiénes somos y posicionamiento

**Velmek** es una empresa de desarrollo tecnológico con un **equipo multidisciplinar**: ingeniería mecánica y mecatrónica, electrónica, sensórica e instrumentación, automatización y control de procesos, y software industrial y web. Abordamos un proyecto completo: **analizamos, concebimos, diseñamos, prototipamos, fabricamos, ponemos en marcha y damos soporte.**

- **Frase principal:** *"Creamos tu tecnología."*
- **Tratamiento al cliente:** de tú.
- **Regla comercial:** el cliente tiene que entender en diez segundos qué hacemos → **4 frentes**, con el resto como capacidades dentro.
- **Diferencial:** no somos una integradora de PLC. Resolvemos **procesos difíciles y críticos** y **equipos que no existen en catálogo**, abordando **el lazo completo**: medida fiable, actuador adecuado y algoritmo de control a la altura del proceso.

**Por qué Velmek**
- **Visión integral:** todas las disciplinas en el mismo equipo.
- **El lazo completo:** atacamos el problema donde está, no donde es más fácil.
- **Innovación demostrada:** nuestro equipo es **inventor de tecnología patentada** en medida y control de procesos. *Interno: la P201930341 tiene al CEO como inventor y probablemente es titularidad de AgroFresh. Nunca se presenta como "patente de Velmek".*
- **Sin ataduras:** desarrollo a medida o adaptado, estándares abiertos (OPC UA, Modbus, MQTT), documentación completa.
- **Tus datos son tuyos.**
- **Trato directo** con quien diseña la solución.

## 2. Empresa, equipo y responsables

**Sociedad:** se constituye **la SL ya**, con **5 socios cofundadores**. **La SL factura y firma** desde el primer proyecto (sustituye a la fase como autónomo). Aportación de capital **proporcional a la participación**. Legal y fiscal: **gestoría y abogado**. Subvenciones: **consultora especializada, preferiblemente a éxito**.

| Persona | Participación | Cargo | Foco |
|---|---|---|---|
| José María Pérez | 23,33 % | **CEO** · cofundador | Dirección, concepto y arquitectura de soluciones, medida y control, diagnóstico, dirección de proyectos; interlocutor con gestoría y abogado |
| Rafael Oriol | 23,33 % | **CSO** · cofundador | Estrategia, montar la estructura y desarrollo de negocio. No programa; no lleva finanzas, legal ni subvenciones; no atiende soporte |
| Garin Escorcia | 23,33 % | **CTO** · cofundador | Diseño mecánico, eléctrico y electrónico, CAD (Fusion 360), prototipos, montaje y pruebas, expediente CE |
| Christian Moltó | 15 % | **Head of Software** · cofundador | HMI/SCADA, plataforma de datos, conectores ERP/CRM |
| Miguel Ángel Cócera | 15 % | **Director Comercial** · cofundador | Captación, ofertas, CRM, marketing, contratos de soporte |

**Situación actual:** los 5 mantienen su empleo.

**Decisiones reservadas (pacto de socios):** las decisiones importantes de dinero, personas y estrategia necesitan el **acuerdo del CEO y el CSO**; si no se ponen de acuerdo, se vota en junta. Las de **socios y estructura** se votan siempre en junta. **Las mayorías se cuentan por capital:**
- **más del 50 %** (cualquier combinación de 3 socios): deuda por debajo de 20.000 €, beneficios, presupuesto, contratación;
- **al menos el 75 %** (cualquier combinación de 4 socios): deuda por encima de 20.000 €, inversiones por encima de 10.000 €, avales, sueldos de socios, administradores, líneas de negocio, propiedad intelectual, capital y estatutos;
- **100 %**: venta de la empresa, socios nuevos y fusión.

Detalle en `estructura_societaria.md`, Sección 4. *Ojo:* los tres socios del 23,33 % suman 70 %, por encima de los dos tercios que la ley pide para algunas decisiones; por eso el 75 % debe quedar fijado en estatutos y pacto (abogado).

## 3. Los 4 frentes

| Frente | Mensaje al cliente | Capacidades | Responsables |
|---|---|---|---|
| **1. Equipos y sistemas a medida** | Diseñamos, construimos y ponemos en marcha el equipo que tu proceso necesita, también cuando no existe en ningún catálogo. | Equipos a medida · Sistemas mecatrónicos (ingeniería o llave en mano) · Prototipos, bancos de ensayo y equipos de laboratorio | CEO + CTO |
| **2. Automatización y control de procesos** | Automatizamos y controlamos procesos complejos y críticos, donde un error sale caro. Si tu proceso sigue en manual, oscila o depende del laboratorio, lo resolvemos. | Control de procesos difíciles y críticos · Retrofit · Programación de PLC | CEO + CTO |
| **3. Software industrial, datos e IA** | Pantallas que el operario entiende, datos que llegan a quien decide e IA que funciona sobre tus datos reales. | HMI y SCADA a medida · IIoT, datos y conectividad · IA aplicada | Head of Software + CEO + CTO |
| **4. Diagnóstico y soporte** | Antes de invertir, descubre qué falla y cuánto cuesta arreglarlo. Y después de la puesta en marcha, seguimos a tu lado. | Diagnóstico, viabilidad, auditorías · Ingeniería de la propiedad · Soporte y mantenimiento | Diagnóstico: CEO · Soporte: CTO + CEO (equipos y procesos), Head of Software (software) · Contratos: Director Comercial |

### 3.1 Frente 1 — Equipos y sistemas a medida
**Equipos a medida** (el núcleo del negocio), con el **riesgo controlado por fases**:
- **Equipos:** medida y análisis en línea, dosificación y mezcla, tratamiento en proceso, máquinas especiales, bancos de ensayo, equipos piloto y de laboratorio.
- **Clientes:** usuario industrial (llave en mano), empresa sin I+D (por fases), fabricante o distribuidor (desarrollo + series o royalty), **laboratorios y centros de investigación**.
- **Fases:**
  0. Definición
  1. Viabilidad
  2. Prototipo (a menudo en subfases: diseño, construcción y ensayos)
  3. Ingeniería de detalle y evaluación de riesgos
  4. Fabricación y pruebas en taller (FAT)
  5. Puesta en marcha en planta (SAT)
  6. Cierre con expediente técnico y marcado CE

  Cada fase termina con una decisión de seguir o no.
- **Marcado CE y seguridad de máquinas:** los equipos propios llevan marcado CE, lo que **obliga a evaluar la seguridad**. Lo hace un **experto externo** y **su coste va en cada oferta**. Atención al **Reglamento (UE) 2023/1230**, aplicable desde enero de 2027.
- **Fabricación:** subcontratada a talleres; Velmek diseña, monta, prueba y pone en marcha.
- **Propiedad intelectual:** el equipo es del cliente; el diseño y el know-how, de Velmek. Exclusividad con sobrecoste. No se reproducen invenciones patentadas por terceros sin licencia.

**Sistemas mecatrónicos** *(preliminar)*: mecanismos y sistemas donde se cruzan mecánica, actuación, sensórica y control. Dos modalidades:
- **ingeniería**, para que el cliente fabrique;
- **llave en mano**, con el sistema fabricado, montado, probado y en marcha.

Herramienta: Fusion 360.

### 3.2 Frente 2 — Automatización y control de procesos
**Control de procesos difíciles y críticos:**
- **Para quién:** dosificación imprecisa, dependencia del laboratorio, lazos que oscilan o se dejan en manual, procesos que consumen de más.
- **Experiencia:** pH, cloro, ácido peracético, fungicidas, temperatura, mezclas y dosificación con sólidos en suspensión.
- **Método:**
  1. Diagnóstico con datos
  2. Asegurar la medida
  3. Asegurar el actuador
  4. Diseñar el algoritmo de control
  5. Implementación
  6. Validación antes/después
- **Qué se contrata:** diagnóstico → mejora del control (o equipo nuevo) → seguimiento.
- **Sectores:** lista abierta de 13.

**Retrofit** *(preliminar)*:
- **Alcance:** PLC, accionamientos, instrumentación, mejora del control, HMI, conectividad y documentación, conservando lo que funciona.
- **Método:** preparación y pruebas en taller para que la parada sea corta.
- **Seguridad de máquinas:** no la ofrecemos como servicio propio. Si el retrofit afecta a la seguridad o puede ser una "modificación sustancial", entra el experto externo y su coste va en la oferta. Si no, se deja por escrito que no se tocan las funciones de seguridad.

**Programación de PLC:** dentro del retrofit y de los equipos a medida.

### 3.3 Frente 3 — Software industrial, datos e IA
**HMI y SCADA a medida:**
- **Servicios:** HMI de máquina, SCADA de línea o planta, supervisión remota, migración de sistemas obsoletos y rediseño de pantallas y alarmas (ISA-101, ISA-18.2).
- **Plataforma:** desarrollo sobre una plataforma propia que se construirá de forma incremental. Hasta que exista, se habla de "desarrollo a medida o adaptado".
- **Alojamiento:** en planta y en la nube; la operación nunca depende de internet.
- **Plataformas comerciales (WinCC, Ignition…): a hablar con el equipo.** El CSO propone ofrecer programación de distintas marcas por la demanda que hay; hoy nadie del equipo las domina.

**IIoT, datos y conectividad:**
- **Servicios:** conexión de máquinas de cualquier marca y antigüedad, telemetría, cuadros de mando (OEE, consumos, mermas, paradas), integración con ERP y trazabilidad.
- **Principios:** **piloto antes de desplegar** y los **datos son del cliente**.

**IA aplicada (servicio activo):**
- **Servicios:** sensores virtuales, detección de anomalías y derivas, mantenimiento predictivo, optimización de procesos e IA en el borde. La visión artificial está por valorar.
- **Regla:** solo lo que el equipo sabe entregar, siempre con un **estudio de viabilidad previo** sobre los datos del cliente.

### 3.4 Frente 4 — Diagnóstico y soporte
**Diagnóstico y consultoría.** Es la puerta de entrada. Regla: el "qué" es gratis y el "cómo" se cobra.

| Nivel | Qué es | Precio |
|---|---|---|
| 0. Primera conversación técnica | 1–2 h, remota o presencial en un radio de 100 km | **Gratuita** |
| 1. Diagnóstico técnico | 1–3 días en planta | 450 €/día × días; **descontable** si se contrata el proyecto en 3 meses |
| 2. Estudio de viabilidad | 1–4 semanas | Precio cerrado |
| 3. Auditoría de modernización | Línea o planta completa | Precio cerrado |
| 4. Ingeniería de la propiedad | Especificación, pliego, comparativa, supervisión, recepción | Tarifa diaria o por fase |
| 5. Consultoría continua | Recurrente | Tarifa diaria o bolsa de horas |

Regla de independencia: si hacemos la ingeniería de la propiedad de un proyecto, no nos presentamos como proveedor en él.

**Soporte y mantenimiento:**
- **Cobro:** **desde el primer día**, sin primer año gratis. La garantía cubre los fallos nuestros y el soporte se contrata aparte.
- **Servicios:** soporte remoto y presencial, preventivo con informe de cada visita, correctivo, actualizaciones, mejoras, repuestos y garantía ampliada.
- **Calibraciones:** **no las hacemos, las proponemos**.
- **Quién atiende:** CTO y CEO (equipos y procesos), Head of Software (software) y Director Comercial (contratos). El CSO no atiende soporte.

## 4. Cómo trabajamos y cómo vendemos

**Escalera de venta:** conversación gratuita → diagnóstico → viabilidad → prototipo → llave en mano → contrato de soporte. Cada paso termina con un resultado y una decisión. El cliente nunca compromete un presupuesto grande sin saber que la solución es viable.

## 5. Condiciones comerciales (internas, no publicar)

| Concepto | Decidido |
|---|---|
| Tarifa de referencia | **450 €/día**. Según la revisión de mercado del CSO, está en la parte alta de lo que cobran los consultores senior de automatización por su cuenta (300–450 €/día); adecuada como empresa para empezar. **Se subirá tras los primeros proyectos** |
| Pagos | **Nunca adelantamos material.** **Al pedido: 100 % del material + la parte de ingeniería que corresponda**; el resto tras FAT y SAT. Escrito así en cada oferta |
| Seguridad de máquinas (equipos propios) | Coste del experto externo incluido en cada oferta |
| Garantía | **12 meses** desde el acta de aceptación, por capas: equipo físico, funcionalidad según especificación, software, componentes comerciales (garantía del fabricante) y prototipos sin garantía industrial. Límite de responsabilidad: importe del contrato; sin daños indirectos. *Redacción final: abogado* |
| Soporte: niveles | **Básico 5 %**, **Estándar 10 %**, **Premium 15 %** del valor del proyecto al año, **cobrados desde el primer día**. Premium aún no se ofrece |
| Soporte: tiempos | Remoto: 2 días laborables (Básico) / 1 día laborable (Estándar). Presencial: según disponibilidad, objetivo de 5 días laborables |
| Fuera de contrato | **60 €/h** remoto (mínimo 1 h) · **450 €/día** presencial · desplazamiento fuera de 100 km aparte |
| HMI/SCADA y datos | Precio cerrado + licencia de uso o cuota mensual/anual |
| Propiedad del software | La base reutilizable es de Velmek (licencia de uso); lo específico de la planta, del cliente |

## 6. Sectores y clientes

**Cualquier sector**, con la prospección empezando por los **menos regulados** (propuesta pendiente de validar):

| Prioridad | Sectores |
|---|---|
| 1. Entrada | Postcosecha y agro, fertirrigación, manufactura (superficies, plásticos, cerámica, textil), fabricantes de maquinaria, aguas industriales, climatización, logística |
| 2. Después | Alimentación con contacto directo, agua potable, piscinas, acuicultura |
| 3. Más adelante | Química (ATEX) y farma (GMP) |

**Tipos de cliente:** industria, empresas sin I+D, fabricantes y distribuidores, laboratorios y centros de investigación.

## 7. Casos

| # | Caso | Estado |
|---|---|---|
| 1 | Medida y control de tratamientos postcosecha (tecnología patentada) | Experiencia del equipo en AgroFresh: contar sin datos confidenciales |
| 2 | Climatización híbrida para entorno industrial | Falta ficha |
| 3 | Dosificador de precisión con caudal variable y sólidos en suspensión | Falta ficha |
| 4 | Banco de pruebas sensorizado para testeo de paneles adiabáticos | Falta ficha |
| 5 | HPLC portátil | Falta ficha |
| 6? | Fotorreactor PhotoSpinner (Garin) | A confirmar titular y permiso |

Cada ficha necesita: **reto → solución → resultado (con cifra) → qué se puede publicar**.

## 8. Lo que no ofrecemos
- Marcado CE como servicio a terceros (solo el de los equipos propios)
- **Seguridad de máquinas como servicio independiente** a terceros (sí se evalúa en los equipos propios, con experto externo)
- **Gemelo digital y puesta en marcha virtual**
- **Calibraciones** (se proponen; las hace un laboratorio o servicio especializado)
- Programación de plataformas SCADA comerciales *(por ahora; a hablar con el equipo)*
- Memorias de I+D, gestión de subvenciones y consultoría de patentabilidad (las subvenciones, a través de una consultora)
- Webs y apps genéricas, salvo como complemento de un proyecto industrial (recomendado)

---

# PARTE B — WEB, DECISIONES Y PLAN

> La web se leyó con una herramienta que resume el contenido; algún detalle puede no ser exacto. **Los 3 proyectos y el resto de cambios de la web se tratarán con todo el equipo.**

## 9. Discrepancias entre la web y los servicios

### 9.1 Críticas: corregir antes de difundir la web
| # | En la web | Problema | Cómo resolverlo |
|---|---|---|---|
| 1 | 3 proyectos: encajadora en Valencia, célula de visión en Navarra, IIoT en Castellón | Parecen **inventados**: sin cliente y con códigos ficticios. Es publicidad engañosa | Retirarlos y poner los casos reales del punto 7 |
| 2 | Patente de postcosecha | Hay que evitar que parezca de Velmek | "Nuestro equipo es inventor de tecnología patentada…" |
| 3 | Dos CEO; un solo fundador destacado | Contradice los cargos acordados | José María CEO; Rafael **CSO**; Garin CTO; Christian Head of Software; Miguel Ángel Director Comercial; **los cinco cofundadores** |
| 4 | `contacto@tudominio.com`, `+34 900 000 000`, "nave 0", `[correo]` del equipo | Datos de prueba | Correo, teléfono, dirección y horario reales |
| 5 | FAQ con marcadores entre corchetes | Incompleta | Respuestas propuestas en el punto 9.4 |
| 6 | PCB de muestra y widget "Eje X1" | Ejemplos | Sustituir por trabajo real o marcarlos como demostración |
| 7 | Aviso legal, privacidad y cookies | Sin datos reales | A nombre de **la SL** (punto 9.5) |
| 8 | Seguridad de máquinas como servicio y "Nivel 4: Simulación" (gemelo digital) | No se ofrecen | Quitarlos; se puede decir que los equipos se entregan con marcado CE |
| 9 | Fotos del equipo | Rafael prefiere no salir con foto | Consentimiento por escrito de cada socio: foto, solo nombre o no aparecer |

### 9.2 De contenido y posicionamiento
| Tema | Web | Servicios (Parte A) |
|---|---|---|
| Lema | "Hacemos que las máquinas hagan su trabajo" | "Creamos tu tecnología" |
| Servicios | 8 servicios | **4 frentes** (punto 3) |
| Posicionamiento | Integradora de maquinaria (PLC, cuadros, retrofit) | Desarrollo tecnológico + procesos difíciles + lazo completo; retrofit y PLC dentro del frente 2 |
| SCADA | Cita WinCC, Ignition y TwinCAT HMI | A hablar con el equipo; hasta entonces, no anunciarlas |
| Marcas | Siemens, Beckhoff, Omron, SEW, Festo, Schneider, Cognex, Keyence | Solo las que el equipo domine |
| Sectores | Dos listas distintas; farma y automoción | Una lista; prioridad a los menos regulados |
| IA | Servicio activo | Servicio activo ✅ (con viabilidad previa) |
| Código | "Programa con código fuente" | Base reutilizable con licencia de uso |

### 9.3 Lo que falta en la web
- Página de servicios con los **4 frentes** (texto en `claude/servicios_web.md`)
- **Diagnóstico** (con ingeniería de la propiedad) y **control de procesos difíciles y críticos**
- **Método por fases** y riesgo controlado
- **Casos reales**
- **Laboratorios y centros de investigación**
- "Tus datos son tuyos" y estándares abiertos como compromiso
- Capacidades en electrónica, sensórica e instrumentación
- Garantía de 12 meses (si se confirma publicarla)
- Integración con ERP y trazabilidad

### 9.4 Respuestas propuestas para la FAQ
| Pregunta | Respuesta |
|---|---|
| Plazo | "Un diagnóstico, 1–3 días; un estudio de viabilidad, 1–4 semanas. Para un equipo a medida o un retrofit te damos el plazo en la oferta, confirmado con proveedores." |
| Garantía | "12 meses desde la puesta en marcha: defectos de fabricación y montaje, cumplimiento de la especificación y errores de software. Los componentes comerciales, con la garantía de su fabricante." |
| Código y documentación | "Te entregamos esquemas, planos, manuales y el programa de tu equipo. El software reutilizable, con licencia de uso." *(pendiente de decidir)* |
| Parada en retrofit | "Lo preparamos y probamos todo en taller para que la parada sea mínima, y la planificamos contigo." |
| Marcas | Solo las que domine el equipo |
| Zona | "Toda España, península e islas, con puesta en marcha en tu planta." |
| Marcado CE | "Nuestros equipos se entregan con marcado CE y su documentación." |

### 9.5 Aviso legal y protección de datos
- **Titular:** la **SL** es la titular de la web y la responsable de los datos. No hace falta publicar datos personales de ningún socio.
- **Aviso legal (LSSI art. 10):** denominación social, CIF, domicilio social, correo y datos registrales.
- **Política de privacidad (RGPD art. 13)** y **política de cookies** (banner si hay analítica o servicios de terceros).
- **Obligaciones prácticas:**
  - casilla de privacidad sin marcar en el formulario;
  - contratos de encargado con el hosting, el correo y el proveedor del formulario;
  - registro de actividades de tratamiento;
  - consentimiento escrito de los socios que salgan en la web.
- **Mientras la SL no esté inscrita:** no difundir la web con formularios activos, o ajustar los textos provisionalmente con la gestoría.

## 10. Decisiones pendientes y propuesta para cada una

| # | Decisión | Propuesta | Quién |
|---|---|---|---|
| D1 | **Lema** de la web | "Creamos tu tecnología"; "Hacemos que las máquinas hagan su trabajo" puede quedar como subtítulo de retrofit | Los 5 |
| D2 | **Programación de SCADA de marcas comerciales** | Propuesta del CSO: ofrecerla por la demanda. Hace falta un colaborador externo, formar a alguien o contratar, y valorar licencias | Los 5 (a hablar) |
| D3 | **Marcas** de PLC y accionamientos | Listar solo aquellas con experiencia real | CTO |
| D4 | **Propiedad del código** | Entregar el programa específico del equipo; la base reutilizable, con licencia de uso | CEO + Head of Software |
| D5 | **Precio de la mejora del control** | Precio cerrado: 450 €/día × días estimados + materiales (al 100 % al pedido) | CEO |
| D6 | **Propiedad del diseño en mecatrónica** (producto del cliente) | Cesión con sobrecoste; lo genérico sigue siendo de Velmek | CEO + CTO |
| D7 | **Mínimo anual de soporte** | Orientativo: ~500 € Básico / ~1.000 € Estándar (sin contrastar con el mercado) | CEO + Director Comercial |
| D8 | **Garantía en la web** | Publicar "12 meses de garantía" | Los 5 |
| D9 | **PCB y visión artificial** | PCB dentro del frente 1; visión artificial dentro de IA, cuando haya un caso | CTO |
| D10 | **Experto en seguridad de máquinas** | Buscarlo ya; fijar cómo se presupuesta en las ofertas | CTO |
| D11 | **Retrofit y marcado CE** | Analizar la "modificación sustancial" en cada diagnóstico con el experto | CTO |
| D12 | **Prioridad de sectores** | Validar la tabla del punto 6 | Los 5 |
| D13 | **Arquitectura y tecnología de la plataforma** HMI/SCADA y datos | Opción híbrida por defecto; "la operación nunca depende de internet" | Head of Software |
| D14 | **Primer caso de IA** | Buscar un primer piloto con un cliente de datos | CEO + Head of Software |
| D15 | **I+D y subvenciones para laboratorios** | A través de la consultora de subvenciones | CEO (elegir consultora) |
| D16 | **Constitución de la SL** | Constituir ya con el reparto 70/30; antes, consultar con la gestoría Seguridad Social de administradores, capital y costes; cada socio revisa su contrato laboral | CEO + gestoría |

## 11. Plan para resolverlo

**Paso 1 — Ya: empresa y web**
1. **Gestoría y abogado:** constitución de la SL (reparto 70/30, capital proporcional), alta de administradores, estatutos y pacto de socios con las decisiones reservadas y las mayorías por capital.
2. Cada socio revisa su contrato laboral (exclusividad, no competencia).
3. En la web: retirar los 3 proyectos de ejemplo, corregir cargos y patente, quitar la seguridad de máquinas como servicio y el gemelo digital, y poner datos de contacto reales. *A tratar con el equipo.*
4. Buscar el **experto en seguridad de máquinas** y la **consultora de subvenciones**.

**Paso 2 — Reunión de socios (1–2 h)**
- Decidir D1, D2, D8 y D12, y validar los 4 frentes. Llevar este documento como orden del día.

**Paso 3 — Contenido**
1. Fichas de los casos 1–5 (+ PhotoSpinner): cada responsable aporta reto, solución, resultado y permiso; yo las redacto.
2. Actualizar la web con el texto de `servicios_web.md` y las decisiones de la reunión.
3. Textos legales a nombre de la SL, revisados por la gestoría o el abogado.

**Paso 4 — Cerrar lo interno**
- Precios y condiciones (D5–D7), retrofit y CE (D10–D11), plataforma (D13), IA (D14).
- Abogado: condiciones de garantía, cláusula de pagos (material al pedido), contrato tipo de soporte y limitación de responsabilidad.
