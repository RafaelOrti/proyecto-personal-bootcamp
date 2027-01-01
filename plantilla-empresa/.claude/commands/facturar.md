---
description: Factura un hito, una firma, una entrega o una factura suelta
argument-hint: <qué ha pasado, en lenguaje normal>
---
Interpreta $ARGUMENTS y lanza el comando que toca, sin preguntar si está claro:

- «X ha firmado» → `./empresa firmado PRES-…` (factura del 40 % y carpeta del cliente)
- «hito intermedio de X» → `./empresa hito PRES-… intermedio`
- «entregado X» → `./empresa hito PRES-… entrega` (arranca el mantenimiento)
- «X ha pagado F-…» → `./empresa cobrada F-…`
- Cualquier otra cosa (horas extra, trabajo suelto) → `./empresa factura --cliente … --concepto … --importe …`

Para saber el número de presupuesto o factura, busca el cliente en `archivo/registro/*.yaml`.
Responde en una línea con el número de la factura, el importe y la ruta del PDF.
