---
description: Panfleto, dossier o una página de venta generados desde empresa.yaml
argument-hint: <qué pieza y para qué sector o producto>
---
1. Lee el catálogo, los precios y el mantenimiento de `empresa.yaml` (empresa activa en config.local.yaml).
2. Escribe la pieza que pide $ARGUMENTS en HTML autónomo (A4, CSS dentro, sin recursos externos) en
   `archivo/material/<nombre>.html`. Solo mensajes en positivo: nada de avisos ni limitaciones.
3. Ejecuta `./empresa pdf archivo/material/<nombre>.html` (genera el PDF y lo sube a Drive).
4. Responde con la ruta del PDF en una línea.
