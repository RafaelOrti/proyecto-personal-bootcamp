# Logística y transporte

Código: `/home/rafa/projects/codeintime/sectores/logistica-transporte/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Rumbix | **Paquete** · editada | «Distribuidor sin teclear»: 14.000-20.000 € + 700-900 €/mes el paquete (Completo con Repone y Almacén 3D: 27.000-33.000 € + 1.100-1.300 €/mes); suelta 2.500 € + 290 €/mes |
| DocRuta | **Paquete** | incluida en «Distribuidor sin teclear» (precio único en la fila de Rumbix) |
| Estibo | **Paquete** | «Distribuidor sin teclear»; el Almacén 3D en la edición Completo. Demo con Distribuciones Hortanova (27-oct, `almacen@hortanova.es` / `Estibo2026`; guion `estibo/repo/docs/DEMO-DISTRIBUIDOR.md`) |
| Revisia | **Paquete** (propuesta del 27-dic, pendiente de decisión de Rafa) | acompaña a Rumbix en «Distribuidor sin teclear» como mantenimiento y coste de la flota; precio propuesto: 1.900 € + 190 €/mes hasta 15 vehículos (+6 €/vehículo/mes); dentro del paquete con Rumbix, +1.400 € y +150 €/mes |

## Apps que ya tenemos
- **DocRuta** — construida (17-oct-2026). DeCA electrónico y e-CMR con app del conductor (PWA), firmas en el móvil,
  incidencias con foto, prueba de entrega, portal público por QR, archivo y exportación; 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/logistica-transporte/docruta/` (repo privado `codeintimes/docruta`)
  - Arranque: `cd docruta/repo && docker compose up --build` → http://localhost:5110
  - Usuario demo: `trafico@transportesturia.es` / `DocRuta2026` (conductor: `vicente@transportesturia.es`; cliente: `expediciones@citricoslaribera.es`)

- **Estibo** — construida (18-oct-2026). Almacén logístico (WMS) multicliente para 3PL, distribuidores y e-commerce: mapa de
  ubicaciones con capacidad, recepción con escáner GS1-128 contra el pedido de compra y ubicación sugerida, stock por lote y
  caducidad con FIFO/FEFO, oleadas por zonas con ruta optimizada, verificación, embalaje con SSCC, expedición que crea el envío en
  DocRuta, inventarios cíclicos, reposición, facturación del servicio por cliente con VERI*FACTU, portal del cliente y modo PDA;
  conectores con Pedidia, Vitrinia, Cajalia y Lotea; 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/logistica-transporte/estibo/` (repo privado `codeintimes/estibo`)
  - Arranque: `cd estibo/repo && docker compose up --build` → http://localhost:5360
  - Usuario demo: `almacen@logisticaoliveral.es` / `Estibo2026` (PDA: `vicent@logisticaoliveral.es`; cliente: `ecommerce@modaturia.es`)
  - **Módulo Almacén 3D** — construido (23-oct-2026), pieza visual del paquete «Distribuidor sin teclear»: gemelo 3D de la nave
    generado desde las ubicaciones, en vivo (ocupación, cliente, ABC, caducidad, capacidad libre; preparadores, carretillas,
    camiones con la hora de Rumbix), IA de ubicación y de consolidación, caducidades que brillan, camión en rojo, búsqueda por
    SSCC, «¿y si…?», TV de nave. Menú Hoy → Almacén 3D (`/almacen3d`, TV en `/almacen3d/tv`); antes de grabar `make directo`;
    guion en `repo/docs/DEMO-ALMACEN-3D.md`. 3.000-6.000 € + 100-200 €/mes o dentro del paquete.

- **Rumbix** — construida (20-oct-2026). Rutas optimizadas y flota en directo para distribuidores, última milla y servicios
  técnicos: importación de pedidos (Excel/CSV, ERP, Pedidia, Vitrinia, Cajalia, Estibo) con geocodificador propio sobre
  OpenStreetMap y corrección en el mapa; optimización con VROOM + OSRM (ventanas horarias, kg/m³/palés, tiempos de servicio,
  varios vehículos y almacenes) y comparativa «a ojo» con el ahorro del día; publicación de cada ruta en DocRuta (app del
  conductor y prueba de entrega); seguimiento en directo con traccar (móvil del conductor o cualquier GPS), retrasos previstos
  y reoptimización durante el día; avisos por WhatsApp con la franja de llegada y enlace de seguimiento para el cliente final;
  informes de km planificados/reales, gasóleo, CO₂, puntualidad, coste por entrega y retorno (PDF); API de emisiones para
  Verdalia y de lanzaderas para Trayecta; 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/logistica-transporte/rumbix/` (repo privado `codeintimes/rumbix`)
  - Arranque: `cd rumbix/repo && docker compose up --build` → http://localhost:5350 (antes de grabar: `make directo`)
  - Usuario demo: `trafico@hortanova.es` / `Rumbix2026` (dirección: `direccion@hortanova.es`; conductor: `rosa@hortanova.es`; el cliente final solo tiene su enlace `/s/<token>`)
  - Precio orientativo: 2.500 € de implantación + 290 €/mes (primer año 5.980 €); la demo enseña unos 45.000 € de ahorro al año.

- **Cotizia** (encargo «Cotiza») — construida (28-oct-2026). Cotización de transporte con IA para operadores logísticos,
  transitarios y transportistas: bandeja de correo, WhatsApp, PDF, Excel y foto; la IA lee origen, destino, mercancía,
  palés, peso, volumen, ADR, fechas e Incoterm (subraya cada dato) y redacta la pregunta si falta algo; tarifas de
  proveedores, propias y pactadas (grupaje, completo, exprés, FCL, LCL) con gasóleo indexado, peajes, ADR, festivos,
  esperas, seguro e importación Excel; opciones económica/rápida/verde con margen y CO₂e, aviso CBAM, sugerencia de
  juntar envíos; oferta en PDF, correo o WhatsApp en 5 idiomas con aprobación por margen; seguimiento con recordatorios
  y acierto por cliente, ruta y comercial; al ganar, envíos a DocRuta (eCMR o DeCA). Panel con mapa de Europa animado.
  - Ruta: `/home/rafa/projects/codeintime/sectores/logistica-transporte/cotiza/` (repo privado `codeintimes/cotiza`)
  - Arranque: `cd cotiza/repo && make dev` → http://localhost:5890 (o `make up` → 5891; antes de grabar `make directo`)
  - Usuario demo: `comercial@malvarrosacargo.demo` / `Cotiza2026!` (dirección: `direccion@malvarrosacargo.demo`; compras: `compras@malvarrosacargo.demo`)
  - Precio orientativo: 10.000-14.000 € + 250 €/mes (demo 12.000 € + 250 €/mes). Guion en `repo/docs/DEMO.md`.

- **Revisia** (encargo «Fleet») — construida (27-dic-2026). Mantenimiento y coste de la flota, la pieza que acompaña a
  Rumbix (Rumbix dice dónde está cada vehículo; Revisia, cómo está y cuánto cuesta): cuadro de instrumentos con
  disponibilidad, coste por kilómetro y vencimientos; ITV, tacógrafo, seguro, tarjeta de transporte, ATP/ADR y carné, CAP
  y tarjeta de tacógrafo del conductor con aviso previo; mantenimiento preventivo por fecha o kilómetros, incidencias,
  órdenes de trabajo, recambios, pedidos y talleres; combustible y recarga con consumo real; revisión diaria del
  conductor en el móvil; lectura con IA de la factura del taller y del informe de la ITV; cuadro en directo para el
  monitor de la oficina; kilómetros desde el GPS de Rumbix; informes de coste y coste total de propiedad; 5 idiomas.
  Origen: «Fleet» de HeyPuter/everything (MIT), ver `flota/ORIGEN.md`.
  - Ruta: `/home/rafa/projects/codeintime/sectores/logistica-transporte/flota/` (repo privado `codeintimes/flota`)
  - Arranque: `cd flota/repo && make demo` → http://localhost:5920 (antes de grabar o enseñar el directo, `make directo`; `make up` con Docker)
  - Usuario demo: `marta.ferrer@friolevante.demo` / `Revisia2026!` (conductor: `paco.navarro@friolevante.demo`; botones de entrada por rol en la pantalla inicial)
  - Precio propuesto (sin decidir): 1.900 € + 190 €/mes hasta 15 vehículos; con Rumbix, +1.400 € y +150 €/mes. Guion en `repo/docs/DEMO.md`; ficha en `flota/PRODUCTO.md`.
  - Material: `material-comercial/logistica-transporte/Revisia/` (dossier 12 págs., puntos de dolor 3 págs., vídeo PC 2:25 sin y con voz).

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **DocRuta** ✅ construida | Documento de control electrónico (DeCA) y eCMR con app de conductor | desde cero | M |
| **Rumbix** ✅ construida | Rutas optimizadas y seguimiento GPS | traccar (Apache-2.0) + VROOM (BSD-2) + OSRM (BSD-2), web propia | M |
| **Cotizia** ✅ construida | Cotización de transporte con IA (segunda ronda, nº 12) | desde cero | S/M |
| **Estibo** ✅ construida | Gestión de almacén (WMS) ligera, multicliente 3PL, con PDA | desde cero (GreaterWMS solo como referencia) | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/logistica-transporte/<app>/comercial/`.
