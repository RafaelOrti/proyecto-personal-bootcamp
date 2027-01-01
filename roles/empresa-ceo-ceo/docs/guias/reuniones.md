# Grabación de reuniones

## Lo normal: Google Meet con licencia (Miguel, Christian y el CEO)

1. Las reuniones con clientes se convocan desde Google Calendar con enlace de Meet, desde la cuenta con
   licencia Business Standard.
2. En la consola de Google Workspace (Aplicaciones → Meet → Grabación) deja la grabación y la
   transcripción permitidas y, en cada evento de Calendar, «Grabar automáticamente». Meet avisa a todos
   los asistentes de que se graba.
3. Vídeo y transcripción quedan en «Meet Recordings» de tu Drive. Comparte esa carpeta con la cuenta de la
   empresa y pon su nombre en `config.local.yaml` → `nube.grabaciones`. Cada noche la herramienta la baja
   a `reuniones/`, desde donde `/presupuesto` la lee.

Añade a la invitación: «Esta reunión se graba para preparar la propuesta».

## Llamadas fuera de Meet (Zoom, Teams, teléfono)

`./empresa grabar "cliente"` graba micrófono y altavoces en el propio equipo y la transcribe gratis
(`./install.sh --reuniones` una vez). Opcional: `reuniones` en `config.local.yaml` con el enlace .ics del
calendario la lanza sola en cada reunión (`./install.sh` crea el servicio).
