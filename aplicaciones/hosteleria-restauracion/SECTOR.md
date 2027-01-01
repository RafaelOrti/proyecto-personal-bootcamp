# Hostelería y restauración

Código: `/home/rafa/projects/codeintime/sectores/hosteleria-restauracion/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Comandix | **Retirada** | demo de Verifactu en hostelería |
| Higiena | **Retirada** | módulo APPCC de Trazalia para la industria alimentaria |
| Mesaya | **No construir** (descartada) | reservas copadas por CoverManager, TheFork, Zenchef |
| zirus | Fuera del estudio | sin cambios |

## Apps que ya tenemos
- zirus
- **Comandix** — **construida** (17-oct-2026). TPV con plano de sala, comandero móvil, pantalla de cocina por estaciones,
  escandallos y stock, caja con cierre Z, informes y Verifactu/TicketBAI (núcleo fiscal compartido). 5 idiomas.
  - Ruta: `/home/rafa/projects/codeintime/sectores/hosteleria-restauracion/comandix/` (repo privado `codeintimes/comandix`)
  - Arranque: `cd comandix/repo && docker compose up --build` → http://localhost:5140
  - Demo: Arrossos La Malva-rosa y Tasca Russafa. Acceso con PIN (Amparo 1111, propietaria) o `amparo@comandix.demo` / `comandix2026`;
    resto de usuarios en el README. Antes de grabar: `docker compose exec app php artisan comandix:servicio`.
  - API de integración de solo lectura `GET /api/integracion/carta` (token `INTEGRACION_TOKEN`) y `comandix:exportar-carta` para Higiena.
- **Higiena** — **construida** (17-oct-2026). APPCC por plantillas, tareas del día en el móvil, sondas con alertas, recepción con foto,
  incidencias, alérgenos leídos de Comandix con carta QR en 5 idiomas, plan contra el desperdicio (Ley 1/2025) e informe PDF para la inspección.
  - Ruta: `/home/rafa/projects/codeintime/sectores/hosteleria-restauracion/higiena/` (repo privado `codeintimes/higiena`)
  - Arranque: `cd higiena/repo && docker compose up --build` → http://localhost:5240
  - Demo: Arrossos La Malva-rosa (restaurante) y Obrador Dolç Russafa, 60 días. `vicent@higiena.demo` / `higiena2026` (titular: `amparo@higiena.demo`).
    Antes de grabar: `docker compose exec app npx tsx src/demo/directo.ts` (alerta de sonda en directo).

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Comandix** ✅ construida | TPV con comandero, pantalla de cocina y Verifactu | núcleo de Cajalia (MIT) | L |
| **Mesaya** | Reservas, carta QR y pago en mesa | tastyigniter/TastyIgniter (MIT) | M |
| **Higiena** ✅ construida | APPCC, alérgenos y plan contra el desperdicio (Ley 1/2025) | desde cero | S-M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/hosteleria-restauracion/<app>/comercial/`.
