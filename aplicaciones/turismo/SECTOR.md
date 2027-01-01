# Turismo y alojamientos

Código: `/home/rafa/projects/codeintime/sectores/turismo/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Recepta | **Retirada** | regalo en el paquete inmobiliario para agencias con VUT |
| Excursia | **No construir** (descartada) | Turitop, Bookeo, FareHarbor |
| Alojo | **No construir** (descartada) | PMS saturado (Avaibook, Smoobu, Amenitiz) |

## Apps que ya tenemos
- Ninguna todavía.

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Recepta** ✅ construida (17-oct) | Check-in online con envío automático a SES.HOSPEDAJES | desde cero + ses-hospedajes-node + mrz + tesseract.js (MIT/Apache-2.0) | M |
| **Excursia** | Reservas de actividades y experiencias | calcom/cal.diy (MIT) | M |
| **Alojo** | Gestión de alquiler turístico y casas rurales con sincronización de calendarios | desde cero + node-ical + ical-generator | L |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Recepta · construida (17-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/turismo/recepta/repo` · repo privado `codeintimes/recepta`
- Arranque: `make dev` (web http://localhost:5150, API 5151, PostgreSQL 5152). Datos de demo en otro idioma: `make seed LANG=de`
- Usuario demo: `amparo.ferrer@levantestays.es` / `Recepta2026!` (gestor). Recepción del hotel y gestora de apartamentos en el README.
- Check-in del huésped demo: http://localhost:5150/c/demo-es-rafal (con tasa turística de Baleares) y http://localhost:5150/c/demo-les-rotes
- SES.HOSPEDAJES: simulador integrado del servicio oficial (v3.1.2) o entorno de pruebas pre-ses.mir.es; producción bloqueada.
- Producto, marca y capturas: `sectores/turismo/recepta/{PRODUCTO.md,marca/,capturas/}`

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/turismo/<app>/comercial/`.
