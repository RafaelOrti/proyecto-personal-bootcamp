# Automoción

Código: `/home/rafa/projects/codeintime/sectores/automocion/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Ocasia | Editada (solo vía Aleix) | 149-249 €/mes sin implantación; si no cierra uno antes del 21-ene-2027, pasa a Retirada |
| Boxa | **Retirada** | demo y módulo de Ocasia; suelta solo si Aleix cierra un taller |
| Odómetra | **No construir** (descartada) | SaaS de 8-30 €/vehículo; Rumbix ya lleva traccar |
| inspecheck-auto | Pieza | peritaje de entrada de Ocasia |
| **Postventa llena** (Retoma, sector automoción) | **Empujar** (segunda ronda, 27-oct) | al director de posventa del grupo: 12.000 € hasta 4 instalaciones (+1.500 € por instalación, tope 20.000 €) + 350 €/mes + 50 €/mes por instalación |

## Apps que ya tenemos
- inspecheck-auto — talleres y campas, gemelo digital 3D (también se vende en logística)

## Apps construidas
- **Boxa** — ✅ construida (17-oct-2026). Gestión de taller con Verifactu: matrícula por foto, orden de reparación y
  resguardo (RD 1457/1986), presupuesto aprobado por enlace con firma, inspección digital con fotos y vídeo, tablero
  y fichajes, recambios con referencias cruzadas y pedidos, cita online, recordatorios ITV/revisión e informes. 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/automocion/boxa/` (código en `repo/`, repo privado `codeintimes/boxa`)
  - Arranque: `cd repo && make dev` → http://localhost:5181 (o `make up` → http://localhost:5180)
  - Usuario demo: `jefe@boxa.demo` / `boxa2026` (también recepción y 4 mecánicos; botones en la pantalla de acceso)
  - API externa v1 para otras apps (20-oct): Ocasia le pide aquí las órdenes de preparación y lee su coste.
- **Ocasia** — ✅ construida (20-oct-2026). Stock y venta de vehículos de ocasión para compraventas y concesionarios multimarca
  (5-150 coches): ficha con fotos, peritaje de Inspecheck Auto y distintivo DGT, tasación con referencias de mercado y oferta máxima,
  gastos y margen real (REBU o régimen general), días en stock con precio sugerido y aviso de ITP, preparación en Boxa, publicación en
  coches.net, Wallapop, milanuncios, AutoScout24 y mobile.de, CRM de leads con respuesta por WhatsApp en el idioma del comprador y
  agenda de pruebas, venta con señal, contrato con garantía, financiación, coche de cambio, factura VERI*FACTU y trámites para la
  gestoría, diligencia debida en Diligens, paneles. IA: anuncios en 5 idiomas, fotos mejoradas y WhatsApp. 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/automocion/ocasia/` (código en `repo/`, repo privado `codeintimes/ocasia`)
  - Arranque: `cd repo && make dev` → http://localhost:5380 (o `make up`, todo en Docker); `make directo` antes de grabar
  - Puertos: bloque 5380-5389 (web 5380, API 5381, PostgreSQL 5382, fiscal 5383, Mailpit 5384/5385) · capturas en `ocasia/capturas/`
  - Usuario demo: `gerencia@ocasia.demo` / `ocasia2026` (también vendedor, taller y admin; botones en la pantalla de acceso)
  - Precio orientativo: 149-249 €/mes sin implantación (precio del 21-oct-2026)

- **Postventa llena** — ✅ construida (27-oct-2026) como **sector «automoción» de Retoma** (`salud-clinicas/retoma`, repo
  `codeintimes/retoma`): campañas por WhatsApp y voz con IA de revisión por km o fecha, ITV, presupuesto de taller pendiente
  (3, 10 y 30 días), neumáticos y campaña técnica; cita en la agenda de **Boxa** (su API pública de cita online) o del
  concesionario (CSV del DMS); panel de euros recuperados por concesionario y por campaña.
  - Arranque: `cd salud-clinicas/retoma/repo && make dev` → http://localhost:5630 (API 5631, PostgreSQL 5632); con Boxa en
    marcha (`make dev` aquí, 5181) la cita de València va a su agenda
  - Usuario demo: `posventa@grupolevantemotor.demo` / `retoma2026` (director de posventa; también `taller.valencia@grupolevantemotor.demo`)
  - Demo: Grupo Levante Motor, 4 concesionarios multimarca de la Comunitat. Momento «guau»: el presupuesto de frenos de 640 €
    de Carlos lleva 10 días parado; la IA le llama, le resuelve la duda y le da cita; pasa a aceptado y el contador de euros
    recuperados sube. Guion: `salud-clinicas/retoma/repo/docs/DEMO-postventa.md`.

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Boxa** | Gestión de taller con Verifactu | desde cero + piezas de Inspecheck Auto + cal.diy + fast-alpr (MIT) | M-L |
| **Odómetra** | Mantenimiento y costes de flota | hargata/lubelog (MIT) | S-M |
| **Ocasia** | Stock y venta de vehículos de ocasión | desde cero + Inspecheck Auto | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/automocion/<app>/comercial/`.
