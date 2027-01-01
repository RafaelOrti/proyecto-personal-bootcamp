# Conversiones de Google Ads por correo (cuenta 162-251-8917)

## Por qué

La web no lleva banner de cookies (decisión de Rafa, 10-sep-2026). Con el
consentimiento denegado permanente, Google Ads apenas atribuye conversiones: la
acción "Envío de formulario para clientes potenciales" (ID 7752181081) está en
estado **"Configuración errónea — nunca ha recibido datos"**, aunque la etiqueta
funciona y el ping sale (verificado el 13-sep-2026 en codeintime.com).

La solución es no depender de la cookie: **cada formulario enviado desde un
anuncio llega al correo con su gclid** y esos gclid se suben a Google Ads como
conversiones offline.

## Rutina semanal (lunes)

1. Abrir el correo de `info@codeintime.com` y buscar los formularios de la
   semana. Los que vienen de un anuncio llevan esta línea:

       ── Origen: anuncio de Google (gclid: Cj0KCQjw...)

2. Añadir a `leads.txt` una línea por **lead real** (alguien con quien merece la
   pena hablar), con el gclid y la fecha del correo:

       Cj0KCQjw1234567890abcdefg 2026-09-15 10:32:00

   No subir basura: enseña a Google a traer más basura.

3. Generar el CSV:

       python3 importar-conversiones.py

4. Subirlo en Google Ads → Herramientas → **Gestor de Datos** → Subir un archivo.
   (La antigua pantalla Objetivos → Conversiones → Subidas ahora redirige ahí.)

## Revisión de términos de búsqueda

**Cada dos días** mientras el volumen sea bajo (no una vez por semana): es
cuando más basura entra y cada impresión desperdiciada cuenta.

https://ads.google.com/aw/keywords/searchterms?ocid=8518373918

Lo que no encaje, a negativas. Las marcas de software van a la lista compartida
«Marcas software», que se aplica a las tres campañas; el resto, a la campaña.

Desde el 13-sep hay dos palabras clave en **concordancia amplia**
(`automatizar contabilidad` y `digitalización de facturas`) para ganar volumen.
Son las que más basura pueden traer: son la razón principal de revisar cada dos
días. Si en una semana no traen ni un clic con intención real, se pausan.

## Cuándo deja de hacer falta

Cuando se acumulen entre 15 y 30 conversiones importadas, la campaña puede pasar
de "Maximizar clics" a "Maximizar conversiones" y Google optimiza solo. Hasta
entonces, los leads se juzgan por los correos recibidos, no por el panel de Ads.

## Si el gclid no aparece en el correo

Lo pone `lib/google-ads.ts` en el repo `codeintime-web` (commit `2e32edd`):
`recordarOrigenAnuncio()` guarda gclid/gbraid/wbraid en sessionStorage y
`lineaOrigenAnuncio()` lo añade al mensaje. Si falta, la visita no venía de un
anuncio o el visitante navegó en otra pestaña.
