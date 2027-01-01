---
description: Apunta horas a un proyecto desde una frase normal
argument-hint: <qué has hecho, cuánto y en qué proyecto>
---
Interpreta $ARGUMENTS («3 h con el catálogo de Morel», «ayer 5 horas en AQO, panel de aprobación»).
Busca el proyecto en `registro/presupuestos.yaml` de la carpeta de datos (ruta en config.local.yaml → datos)
y ejecuta `./empresa horas PRES-… <horas> --nota "<qué se hizo>"` (añade `--perfil middle` si el trabajo
es de perfil middle). Responde en una línea con las horas acumuladas frente a las previstas.
Si el sistema avisa de desvío, dilo en una segunda línea.
