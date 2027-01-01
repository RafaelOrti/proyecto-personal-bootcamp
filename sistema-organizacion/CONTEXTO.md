# Sistema de organización personal (inspirado en Nate Gentile)

## Origen

Vídeo: "Cómo Organizarte mejor que el 99% usando Tecnología" (Nate Gentile), https://www.youtube.com/watch?v=WM3RFbNxfog. Transcripción completa en `transcripcion-video-nate-gentile.txt`.

## Qué hace él

Nate Gentile (YouTuber de tecnología, ~2.5M subs, exprogramador) construyó su propio ecosistema de organización porque probó Notion, Jira, Slack, Trello y ninguna encajaba con su flujo real:

1. **App de gestión de proyectos hecha a medida**: 4 tipos de proyecto (reels, moding, anuncios/prerolls, vídeos de canal). Cada tipo tiene una plantilla con ~5 fases (ideación, conseguir material, vender sponsor, pruebas técnicas, grabar, edición, motion graphics). Al crear un proyecto nuevo se instancian todas las tareas de esa plantilla. Al iniciar una fase, las tareas aparecen en un kanban y se asignan al equipo.
2. **CRM de captación** para la parte comercial (patrocinios: producto gratis, reels patrocinados, prerolls — nunca vídeos dedicados a una marca).
3. **La pieza clave para nosotros — una IA conectada a toda su infraestructura**:
   - Cada lunes hace "el plan de los lunes" con la IA: ella le recuerda qué tenía que haber sacado la semana pasada, él confirma qué se hizo y qué no, y la IA **reorganiza automáticamente** la cola de la semana según lo real (no lo planeado) y respetando deadlines duros (p. ej. un vídeo atado a una acción de marketing con fecha límite no se puede mover).
   - Un segundo sistema (una automatización, no un chat) revisa las tareas **dos veces al día** y le escribe por chat recordándole lo pendiente — clave porque él mismo reconoce que se dispersa en "misiones secundarias" (posible TDAH no diagnosticado, se obsesiona con temas nuevos y abandona el plan).

Su organización personal (horarios, cuándo llega, cuándo curra) es completamente caótica a propósito — compensa el caos personal con un sistema externo muy estructurado.

## Lo que Rafa quiere construir

Un sistema equivalente usando la infraestructura que ya tenemos conectada en esta sesión de Claude Code:

- **Fuente de tareas**: GitHub Projects — org `conectian` (proyecto "CONECTIAN") y org `nomoredevz` (proyectos "nomoredev" y "General"). Filtrar por issues asignados al usuario de GitHub de Rafa.
- **Fuente de reuniones/deadlines**: Google Calendar (cuenta personal, ya conectada vía MCP `google-calendar`).
- **Fuente de correo**: Gmail — 3 cuentas conectadas vía MCP (`gmail-personal`, `gmail-codeintime`, `gmail-aicompany`). Pendiente: correo de trabajo Aktrion en Microsoft 365/Outlook + Teams, bloqueado por aprobación de conector pendiente en claude.ai (Rafa es admin de la org, tiene que aprobarlo él mismo desde la configuración de la organización).
- **Diario/histórico**: guardar cada revisión (diaria y semanal) en archivos de log para poder analizar el progreso semanalmente — qué se dijo que se iba a hacer vs. qué se hizo realmente.
- **Chequeo automático**: en vez de una app propia, usar rutinas programadas (cron / scheduled routines de Claude Code) que hagan de "IA conectada a la infraestructura" — revisión diaria + una revisión más profunda semanal tipo "plan de los lunes".

## Estado

Fase de diseño, aún no implementado. Próximo paso: decidir mecanismo de entrega de los avisos (¿mensaje de WhatsApp a sí mismo? ¿nota en un archivo? ¿notificación del sistema?) y crear el cron job correspondiente.
