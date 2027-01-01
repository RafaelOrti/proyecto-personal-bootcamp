# Contexto: Nomoredev

## 1. Qué es este proyecto

Nomoredev es un proyecto/negocio nuevo de Rafa y su equipo, en fase muy inicial (grupo de WhatsApp creado el 23 de junio de 2026, 86 mensajes en 9 días). Por el contenido de las conversaciones, parece estar orientado a herramientas/producto para desarrollo asistido por IA (agentes de código, automatización, "departamento IT" con IA).

Elementos concretos que lo definen:
- **Dominio**: nomoredev.com, ya comprado y con landing page publicada (visible en https://nomoredev.com/ desde el 29/06/2026).
- **GitHub org**: `promptemployes` (https://github.com/orgs/promptemployes/projects/3), donde se gestiona el trabajo en un tablero tipo kanban ("todas als cards creadas").
- **LinkedIn**: página de empresa creada en https://www.linkedin.com/company/nomoredev
- **Naming**: el nombre "Nomoredev" fue resultado de un proceso de brainstorming de dominios (ver sección 2).
- **Landing page**: en desarrollo activo por uno de los miembros del equipo.

No hay en los mensajes una descripción explícita y detallada de qué hace el producto exactamente, pero se infiere que gira en torno a un "departamento IT" o servicio/herramienta de desarrollo potenciado por IA (agentes, automatización de código, generación de diseños), dirigido a empresas.

## 2. Historial: cómo surgió y qué se ha decidido

- **23/06/2026**: Rafa crea el grupo de WhatsApp para el proyecto.
- **24/06/2026**: Rafa comparte un post de LinkedIn (Adrián Ramírez Delrío) sobre "ponytail" como idea a incorporar. Un miembro del equipo (identificado en el chat como "Nomoredev") responde con una propuesta de arquitectura de "4 capas" para un pipeline de IA, combinando cuatro herramientas de terceros:
  - **Ponytail** (filtrado ideológico/frena al agente antes de codificar) — github.com/DietrichGebert/ponytail
  - **code-review-graph** (analiza el AST y el "blast radius" del cambio) — code-review-graph.com
  - **LeanCTX** (comprime/limpia el contexto de archivos) — leanctx.com
  - **Token Optimizer** (higiene de historial de sesión) — github.com/alexgreensh/token-optimizer
  Esto se plantea como algo a "probar" y evaluar, no como decisión cerrada.
- **25/06/2026**: Día clave de decisiones:
  - Se organiza el tablero de GitHub (promptemployes) con todas las tarjetas creadas; se pide al equipo aceptar la invitación al repo y a uno de los miembros (@182978693087306) migrar el repo a la nueva org.
  - Reunión presencial fijada para las 16:00 de ese mismo día.
  - Sesión de brainstorming de nombres de dominio, probados uno a uno por Rafa (usando Claude para buscarlos): escuadrai.com, prompemployes.com (comentado como "muy masónico"), squadum.com, departek.com, getdepartech.com, departechs.com, departum.com, forjable.com, nocodedept.com, **nomoredev.com** (elegido: "esta ultima esta guay muy agresiva pero esta guay", con acuerdo del equipo: "mola tmb") y relevoit.com (propuesto después, ya no adoptado).
  - Rafa comparte una imagen (probablemente de precio/compra del dominio); el equipo comenta que es caro, Rafa responde que en realidad está barato comparado con precios de miles de euros.
  - Se apunta una idea de producto: que la herramienta ofrezca sugerir y comprar un dominio directamente a través de ellos.
- **26/06/2026**: El miembro encargado de la landing informa que está trabajando en ella y que la mostrará al día siguiente.
- **29/06/2026**: Se comparte (por documento) un avance de la landing. Feedback de Rafa: falta una portada con vídeos, y propone usar colores llamativos y memorables ("apostar por el impacto", "un nombre y diseño que se te quede"), aunque valora bien la estructura general. El responsable de diseño explica que de momento usó colores "sencillos y formales" y pide que le pasen una paleta si tienen una propuesta; ese mismo día se confirma que la landing ya está publicada en nomoredev.com y se crea la página de LinkedIn de la empresa.
- **30/06/2026 – 02/07/2026**: Trabajo en curso (ver sección 3), sin más cambios de nombre/dominio/diseño reportados.

## 3. Estado actual (últimos mensajes)

- El equipo sigue iterando la landing (colores, portada con vídeos) y evaluando si integrar o clonar una función de "elegir entre varios diseños generados" (a partir de un vídeo compartido el 30/06), posiblemente usando Gemini para generarlos.
- Uno de los miembros del equipo (identificado como "Nomoredev" en el chat) reporta el 01/07 que ha limpiado el tablero kanban de GitHub y ha estado haciendo pruebas con el nuevo modelo Sonnet para la app, con buen resultado general ("funca guay"), pero señala que en tareas de diseño ("Claude design") lo nota menos creativo que Opus; queda pendiente ver si se puede mejorar guiando mejor el prompt.
- Se compartieron credenciales de acceso de prueba (admin@nomoredev.com) en el chat el 01/07/2026 para que el equipo pudiera entrar a probar la app.
- Rafa avisó de una reunión importante fijada para el 02/07 a las 16:00 ("Chicos mañana es importante que estéis a las 4", mensaje del 01/07).
- El 02/07 (hoy, últimos mensajes del historial), Rafa comparte un documento y dos perfiles de LinkedIn (tescudero y arnoldschiemann) sin que el chat aclare el motivo — podrían ser contactos, candidatos o referencias relacionadas con la reunión del empresario (ver sección 4), pero el texto no lo especifica.

## 4. Ideas de negocio mencionadas

- **Reunión con un empresario** (30/06/2026): Rafa se reúne con un empresario dueño de una empresa de ~200 empleados que ofrece empleados latinoamericanos a empresas de EEUU y Europa. Rafa le propone ofrecer el producto de Nomoredev a través de sus programadores (posible canal de distribución/partnership).
- **Consejo de nicho y pricing** (del mismo empresario, recogido por Rafa): hay que "ennicharse", ir a por un sector muy específico, y conseguir que el cliente pague aunque sean solo 50€/mes. La lógica: una vez que el cliente ya ha pagado y dado de alta la tarjeta (quedando registrado como proveedor), es mucho más fácil subirle el precio después sin fricción.
- **Función de compra de dominios**: idea de que la herramienta ofrezca sugerir un dominio y permitir comprarlo directamente a través de Nomoredev.
- **Automatización de ideas de producto vía IA**: idea de usar Claude con un cron para leer varios canales de YouTube, analizar vídeos nuevos sobre tecnología, proponer ideas de mejora del propio producto y crear automáticamente tarjetas (cards) en el tablero de GitHub.
- **Generación de múltiples diseños**: integrar (con Gemini) o clonar una función vista en un vídeo, que ofrece varias opciones de diseño para que el usuario elija.
- **Contexto completo de empresa**: idea de dar a la herramienta contexto total de la empresa, tanto a nivel de "conexión" como de "departamento IT" (mensaje del 25/06, algo impreciso en el texto original).

## 5. Herramientas/tecnologías mencionadas

- **Claude** (usado por Rafa para buscar/evaluar nombres de dominio; usado también dentro del propio producto).
- **Sonnet** (nuevo modelo probado para la app) y **Opus** (usado como referencia de comparación, especialmente en tareas de diseño/"Claude design").
- **Gemini** (propuesto como posible integración para generación de diseños).
- **GitHub** (org `promptemployes`, tablero de proyecto/kanban, gestión de repos).
- **Ponytail** — github.com/DietrichGebert/ponytail
- **code-review-graph** — code-review-graph.com
- **LeanCTX** — leanctx.com
- **Token Optimizer** — github.com/alexgreensh/token-optimizer

(Estas cuatro últimas se plantearon como herramientas externas a evaluar/integrar en un pipeline de agentes de IA, no está confirmado en el chat si finalmente se adoptaron.)

## 6. Personas que participan

- **Rafa** (aparece como "Me" en el chat) — impulsor del proyecto, lleva el naming, la reunión con el empresario y la organización del tablero de GitHub.
- **Remitente "Nomoredev"** — aparece como emisor de varios mensajes del grupo (propuesta de arquitectura de 4 capas, avisos sobre la landing, reporte de pruebas con Sonnet, aviso de no poder entrar a una reunión). El chat no asocia este remitente a un nombre propio; probablemente corresponde a un contacto guardado con el nombre del propio grupo/empresa en el WhatsApp de Rafa. No se puede identificar con certeza quién es.
- **@77854905790718** — mencionado dos veces: una vez pidiéndole que revise algo para "su ui ux" (24/06), y otra vez etiquetado en un mensaje sobre estar "en reu" (29/06). Posiblemente la persona encargada del diseño/UI-UX, pero no hay un nombre asociado en el texto.
- **@182978693087306** — mencionado una vez, pidiéndole que migre el repo a la nueva org de GitHub (25/06). No hay nombre asociado en el texto.

## Fuente

Toda la información de este documento procede de: `/home/rafa/personal/nomoredev/whatsapp/mensajes-nomoredev.md` (exportación de WhatsApp del grupo "Nomoredev", 86 mensajes, del 23/06/2026 al 02/07/2026).
