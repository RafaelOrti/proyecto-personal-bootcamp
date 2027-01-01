# Google Ads — alta de la cuenta y encendido (guía clic a clic)

Fecha: 2026-09-04. Rafa pidió que Claude creara la cuenta. **No se puede desde fuera**: el alta
exige entrar con una cuenta de Google, pasar la verificación de identidad y meter una tarjeta.
Lo que sí está hecho es todo lo que viene después, para que el alta sean 15 minutos de clics.

Fuentes que unifica: `google-ads-plan.md` (30-ago, 600 €/mes) y `marketing/campana-captacion/05-google-ads.md`
(14-ago, solo facturas). Donde se contradecían, manda la versión más reciente y la realidad de la
web publicada.

## Antes de empezar: dos cosas que el propio plan dice

1. **La regla del plan** (`marketing/campana-captacion/00-PLAN.md`): Ads es la Fase 2 y se enciende solo si
   de las 5 reuniones compradas a un SDR sale ≥1 PoC. La Fase 1 no ha empezado (`06-seguimiento.md`
   está vacío). Crear la cuenta y dejarla lista no cuesta nada; **encenderla es saltarse esa regla**.
   Decisión tuya: se dejó por escrito para no renegociarla cansado.
2. **La campaña 2 (atención a clientes / ventas) no puede salir**: `codeintime.com/productos/ventas`
   da 404 (el producto está guardado como "futuro" en la web) y además no existe el agente.
   Así que va **una sola campaña de facturas con 20 €/día**, no dos de 10 €.

## Paso 1 · Crear la cuenta (10 min, solo tú)

1. Entra en `ads.google.com` con **info@codeintime.com** (o la cuenta de Google que quieras que sea
   dueña; luego se pueden añadir más usuarios).
2. Pulsa "Empezar ahora". Google te mete en un asistente de "campaña inteligente".
   **Abajo hay un enlace pequeño: "Cambiar a modo experto"** y después
   **"Crear una cuenta sin una campaña"**. Púlsalo. Si te lía, cierra y vuelve a entrar: el
   enlace sigue ahí.
3. Datos de la cuenta. **Tres cosas no se pueden cambiar después:**
   - País de facturación: **España** si vas a facturar con datos españoles (te pedirá NIF).
     Si Google rechaza los datos de la LLC, elige **Estados Unidos** con los datos de la LLC: no
     afecta a dónde salen los anuncios.
   - Zona horaria: **(GMT+01:00) Madrid**.
   - Moneda: **EUR**. Si con país Estados Unidos solo te ofrece USD, acéptalo y el presupuesto
     pasa a ser **23 $/día** en vez de 20 €.
4. Facturación → "Configurar facturación": tarjeta de la LLC, pago automático. Nada de umbral
   manual.
5. En "Facturación → Promociones" (o el aviso azul "Reclama tu crédito"): **crédito para
   anunciantes nuevos** (normalmente 400 € si gastas 400 € en los primeros 60 días). Actívalo.
6. Apunta el **ID de cliente** (arriba a la derecha, formato 123-456-7890). Me hace falta para
   el archivo de importación y para el Editor.

## Paso 2 · Crear la conversión "formulario enviado" (5 min, tú; el código ya está)

Sin esto se gasta a ciegas. La web ya tiene el código preparado: solo faltan dos identificadores.

1. Google Ads → **Objetivos → Conversiones → Resumen → "+ Nueva acción de conversión"**.
2. Elige **Sitio web** → escribe `codeintime.com` → analizar.
3. Abajo, **"Añadir una acción de conversión manualmente"**:
   - Objetivo: **Enviar formulario de cliente potencial**.
   - Nombre: `Formulario enviado`.
   - Valor: "No usar valor" (o 150 € si quieres una estimación; da igual al principio).
   - Recuento: **Una** (una persona que envía dos veces es un lead, no dos).
   - Ventana de clic: 30 días. Guardar.
4. En la pantalla siguiente ("Configura la etiqueta"), elige **"Instalar la etiqueta tú mismo"**
   y copia dos cosas del fragmento de evento:
   - `AW-XXXXXXXXXX` (el ID de la etiqueta de Google)
   - lo que hay después de la barra en `'send_to': 'AW-XXXXXXXXXX/AbCdEfGhIj'`
5. **Pégame esas dos cadenas en el chat.** Yo las meto en `apps/platform/lib/google-ads.ts`,
   despliego y compruebo en producción que la etiqueta carga y el envío del formulario dispara la
   conversión. Mientras estén vacías la web no carga nada de Google (ni cookies).

## Paso 3 · Montar la campaña (2 min con el Editor, 20 min a mano)

**Opción A · Google Ads Editor** (programa gratuito de Google, `ads.google.com/intl/es/home/tools/ads-editor/`):
1. Instala el Editor, entra con la misma cuenta y añade la cuenta nueva.
2. Cuenta → **Importar → Desde archivo** → `marketing/google-ads-importar.csv`.
3. El Editor te enseña el mapeo de columnas; están con los nombres estándar en inglés, debería
   reconocerlas solas. Si alguna sale como "Omitir", asígnala a mano (los nombres son literales:
   Campaign, Ad Group, Keyword, Headline 1…).
4. Revisa la vista previa → Finalizar → **Publicar**. La campaña se sube **en pausa**.
5. Lo que el CSV no lleva (3 clics en la web de Ads, campaña "Facturas · Búsqueda" → Configuración):
   - Ubicación: **España**, opción "Presencia: personas que están en la ubicación" (no "interés").
   - Idioma: **español**.
   - Redes: **desmarcar** "Partners de búsqueda" y "Red de Display".
   - Programación: **lunes a viernes, 8:00-20:00**.

**Opción B · a mano**, copiando de la tabla de abajo (todo cabe en los límites: títulos ≤30,
descripciones ≤90).

### Campaña "Facturas · Búsqueda"

| Ajuste | Valor |
|---|---|
| Tipo | Búsqueda, **sin** objetivo guiado ("crear campaña sin orientación de objetivo") |
| Redes | Solo Búsqueda de Google (Partners y Display desmarcados) |
| Ubicación / idioma | España (presencia) / español |
| Presupuesto | **20 €/día** (~600 €/mes) |
| Puja | Maximizar clics, **CPC máximo 2,50 €**. A las ~15 conversiones: Maximizar conversiones |
| Programación | Lunes-viernes 8:00-20:00 |
| Extensiones | Enlaces de sitio: Facturas (/productos/facturas), Servicios (/servicios), Proyectos (/proyectos), Sobre nosotros (/sobre-nosotros). Texto destacado: "Precio cerrado", "Demo de 20 minutos", "Ingenieros en Valencia", "Sin permanencia". **Sin extensión de llamada**: la conversación empieza por escrito. |

### Grupo 1 · Facturas → `https://codeintime.com/productos/facturas`

Palabras clave (concordancia de frase):
```
"automatizar facturas"
"contabilizar facturas automáticamente"
"programa para leer facturas"
"extraer datos de facturas"
"digitalizar facturas gestoría"
"ocr facturas empresa"
"digitalizar facturas proveedor"
"programa para contabilizar facturas"
"leer facturas automáticamente"
"automatizar contabilidad pyme"
"pasar facturas a la gestoría"
```

Anuncio adaptable (Google combina; ruta visible `codeintime.com/facturas/ia`):
- Títulos: Tus facturas se leen solas · De foto de ticket a asiento · Listas para tu gestoría ·
  Automatiza tus facturas con IA · 2 semanas · 1.500 € cerrado · Si no funciona, no lo pagas ·
  Demo con tus facturas reales · Ingenieros en Valencia · ¿Una tarde al mes en facturas? ·
  Sin picar nada a mano · Funcionando en 2 semanas · IA que ya funciona en pymes
- Descripciones:
  1. Un agente lee facturas y tickets y los deja listos para tu gestoría. Precio cerrado.
  2. Te lo enseñamos funcionando con tus propias facturas en una llamada de 20 minutos.
  3. Email, WhatsApp, PDF o papel escaneado. Si no funciona con las tuyas, no se cobra.
  4. Facturas y tickets listos para tu gestoría, sin picar nada a mano. Ingenieros en Valencia.

### Grupo 2 · Automatización IA general → `https://codeintime.com/productos`

```
"automatizar procesos con ia"
"inteligencia artificial para empresas"
"automatización pymes"
"empresa automatización ia valencia"
"consultoría inteligencia artificial pyme"
"software a medida valencia"
```

- Títulos: Automatiza procesos con IA · IA a medida para pymes · Presupuesto cerrado y plazo ·
  Ingenieros en Valencia · Empieza por un solo proceso · Funcionando en 2 semanas ·
  Demo de 20 minutos, sin humo · Con tus datos reales · Software a medida, sin humo
- Descripciones:
  1. Automatizamos un proceso de tu empresa con IA, con tus datos reales. 1.500 € cerrado.
  2. Llamada de 20 minutos y te damos precio cerrado. El presupuesto no cuesta nada.
  3. Facturas, pedidos, partes, informes: lo que hoy se pica a mano, se hace solo.
  4. Ingenieros en Valencia. Sin permanencia y con el precio cerrado antes de empezar.

### Palabras negativas (nivel campaña, concordancia amplia)

```
gratis, gratuito, curso, cursos, master, empleo, trabajo, sueldo, plantilla, excel gratis,
como hacer, que es, como funciona, manual, tutorial, pdf, ejemplos, tfg, tfm, opiniones,
alternativas, chatgpt gratis, descargar, open source
```

Se quitó del anuncio C antiguo la cifra "142 facturas al mes": no hay dato que la respalde.

## Paso 4 · Encender y revisar

- **Encender solo cuando** la conversión esté verificada en producción (lo compruebo yo) y tú
  hayas decidido saltarte, o no, la regla de la Fase 1.
- Lunes, 20 min (Dani): Palabras clave → Términos de búsqueda → lo que no encaje, a negativas.
  Anotar gasto/clics/formularios en `marketing/campana-captacion/06-seguimiento.md`. No tocar pujas ni
  anuncios los primeros 15 días.
- Semáforo a las 4 y 12 semanas: CPC medio < 3 € bien, > 5 € revisar palabras. Formularios ≥ 4/mes
  bien; 0-1 es problema de landing. **< 2 conversaciones serias en 12 semanas → apagar.**
- Pausar del 15 de diciembre al 8 de enero.

## Pendiente que conviene resolver antes de encender

- **Aviso de cookies.** La web no tiene banner de consentimiento y la etiqueta de Google Ads pone
  cookies de terceros. Para una campaña en España lo correcto es un banner mínimo (aceptar /
  rechazar) que solo cargue la etiqueta si se acepta. Lo puedo hacer en una hora cuando digas;
  sin él, la conversión igualmente funciona, pero es un riesgo legal pequeño con la AEPD.
- `marketing/campana-captacion/05-google-ads.md` y `00-PLAN.md` siguen diciendo Vercel/`main`: la web
  está en Amplify y se despliega con push a `prod` (ver `TRASPASO-WEB.md` del repo).
