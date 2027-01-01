# Google Ads — plan y anuncios redactados

Presupuesto: **600 €/mes × 3 meses**. Corte si en 3 meses no hay 2 conversaciones cualificadas.
Las campañas apuntan a las landings de producto que ya existen en la web (rama `prod`, pendientes de deploy):
`/productos/facturas` · `/productos/ventas` · `/productos/control-negocio` · `/productos/rrhh`

## Estructura (empezar con 2 campañas, no 4)

Con 600 €/mes, repartir en 4 campañas deja a cada una sin datos. Se empieza con las dos de mayor
intención de compra y las otras dos se activan solo si sobra presupuesto o una de las primeras falla.

| Campaña | Landing | Presupuesto |
|---|---|---|
| 1 · Facturas | /productos/facturas | 10 €/día (~300 €/mes) |
| 2 · Atención a clientes (IA/WhatsApp) | /productos/ventas | 10 €/día (~300 €/mes) |
| 3 · Control de negocio | /productos/control-negocio | pausada al inicio |
| 4 · RRHH/fichajes | /productos/rrhh | pausada al inicio |

Configuración común: **solo Red de Búsqueda** (desactivar Display y partners de búsqueda),
España, español, lunes-viernes 8:00-20:00, puja "Maximizar clics" con límite de CPC 2,50 €
(cambiar a "Maximizar conversiones" cuando haya ~15 conversiones registradas).

## Campaña 1 · Facturas

**Keywords** (concordancia de frase):
- "automatizar facturas"
- "contabilizar facturas automáticamente"
- "programa para leer facturas"
- "extraer datos de facturas"
- "digitalizar facturas gestoría"
- "ocr facturas empresa"

**Anuncio (RSA)** — titulares (máx. 30 caracteres):
1. Tus facturas se leen solas
2. De foto de ticket a asiento
3. Listas para tu gestoría
4. 1.500 € · en 2 semanas
5. Demo con tus facturas reales
6. Hecho por ingenieros en España

Descripciones (máx. 90 caracteres):
1. Un agente lee facturas y tickets y los deja listos para tu gestoría. Precio cerrado.
2. Te lo enseñamos funcionando con tus propias facturas en una llamada de 20 minutos.
3. Email, WhatsApp, PDF o papel escaneado. Si no funciona con las tuyas, no se cobra.

## Campaña 2 · Atención a clientes

**Keywords** (concordancia de frase):
- "chatbot whatsapp empresa"
- "responder clientes automáticamente"
- "agente ia atención al cliente"
- "chatbot para mi negocio"
- "automatizar respuestas whatsapp"

**Anuncio (RSA)** — titulares:
1. Ningún cliente sin respuesta
2. Tu WhatsApp responde solo
3. Avisa cuando quieren comprar
4. Presupuesto cerrado y plazo
5. A medida para tu negocio
6. Ingenieros en Valencia

Descripciones:
1. Un agente atiende web, WhatsApp y correo, hace seguimiento y te avisa al detectar compra.
2. No es un chatbot de catálogo: se construye sobre tus canales y tu forma de vender.
3. Llamada de 20 minutos y te damos precio cerrado. El presupuesto no cuesta nada.

## Palabras negativas (añadir a las dos campañas)

gratis, curso, cursos, empleo, trabajo, sueldo, plantilla, excel gratis, como hacer,
manual, tutorial, gratuito, opiniones, alternativas, open source

## Pasos de configuración (una tarde)

1. Crear cuenta en ads.google.com con info@codeintime.com. En facturación, país España con
   los datos que uséis para facturar; si la LLC da guerra con el NIF, se configura como
   país Estados Unidos y tarjeta — Google lo permite y no afecta a dónde se muestran los anuncios.
2. **Saltarse la "campaña inteligente"** que Google intenta colar al crear la cuenta:
   crear directamente una campaña de Búsqueda en modo experto.
3. Instalar la etiqueta de Google (gtag) en la web y crear una conversión "envío de formulario"
   — Claude añade el evento al formulario de las landings cuando toque. **No encender campañas
   sin medir conversiones: sería gastar a ciegas.**
4. Crear las 2 campañas con lo de arriba (15 min cada una copiando este documento).
5. Revisión semanal de 15 min: pausar keywords sin clics, añadir negativas de los términos
   de búsqueda basura que aparezcan.

## Calendario y criterio

- **Encender ~15 de septiembre** (tras deploy de las landings + conversiones instaladas).
- Pausar del 15 de diciembre al 8 de enero (B2B muerto).
- Decisión al 15 de diciembre: si hubo ≥2 conversaciones comerciales reales → renovar 3 meses
  (enero-febrero es el 2º mejor periodo del año). Si no → apagar y mover el dinero a SDR.
