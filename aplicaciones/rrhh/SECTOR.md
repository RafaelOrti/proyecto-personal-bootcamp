# Recursos humanos

Código: `/home/rafa/projects/codeintime/sectores/rrhh/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Synchronex | **Paquete** | «Cumplimiento 50+» y asesorías laborales |
| Paritas | **Paquete** | «Cumplimiento 50+» |
| Recibí | **Paquete** | «Cumplimiento 50+», de regalo con Synchronex y Paritas |
| Talento (Seleccia) | **Empujar** (retomada el 2-nov-2026) | Suelta (8.500 € + 290 €/mes) o en «Cumplimiento 50+» (+4.000 € y +150 €/mes); argumento: ley de IA + integración con Synchronex, Paritas y Recibí |

## Apps que ya tenemos
- synchronex

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Paritas** | Registro retributivo, plan de igualdad y transparencia salarial | desde cero | M |
| **Recibí** | Portal de nóminas y documentos con acuse de recibo | módulo de Synchronex | S-M |
| **Talento** | Selección de personal y onboarding (nombre provisional) | desde cero en TS (+ reactive-resume, cal.diy, MIT) | M |

## Apps construidas
### Paritas — ✅ construida (17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/rrhh/paritas/` (repo privado `codeintimes/paritas`)
- Arranque: `cd repo && make dev` → web http://localhost:5160 · API 5161 (`make seed LANG=de` para la demo en otro idioma)
- Demo: Envasa Mediterránea, S.L. (València, 120 personas). Usuario `laura.ferrer@envasamed.es` (RRHH) · contraseña `Paritas2026!`
  (también consultora `marta.soler@igualdadlevante.es`, comisión `vicent.marti@envasamed.es`, empleada `carmen.navarro@envasamed.es`)

### Recibí — ✅ construida (17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/rrhh/recibi/` (repo privado `codeintimes/recibi`)
- Arranque: `cd repo && make dev` → web http://localhost:5170 · API 5171 (`make seed LANG=de` para la demo en otro idioma)
- Demo: asesoría Llevant Laboral con 3 empresas cliente (39 personas). Usuario `nuria.vidal@llevantlaboral.es` (asesoría) · contraseña `Recibi2026!`
  (también empresa `jaume.roig@fornderussafa.es`, empleada `lucia.martinez@fornderussafa.es`, empleado `pau.sanchis@transportsriberaalta.es`)

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/rrhh/<app>/comercial/`.

### Talento (Seleccia) — ✅ construida (3-nov-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/rrhh/talento/` (repo privado `Codeintimes-apps/talento`)
- Arranque: `cd repo && make dev` → web http://localhost:5470 · API 5471 · Postgres 5472 (`make seed LANG=de`, `make directo` para grabar)
- Demo: Vora Mar Grup Hostaler (València, la misma empresa de las bandas de Paritas). Usuario `marta@voramar.example` (RRHH) · contraseña `seleccia2026`
  (también responsable `javier@voramar.example`, entrevistadora `nuria@voramar.example`, ETT `ett@flexiplan.example`)
- Qué hace: ofertas en InfoJobs/Indeed/LinkedIn/Google con banda de Paritas, IA que ordena y explica con citas del CV (cero descartes
  automáticos), registro encadenado de decisiones humanas, explicación al candidato, firma móvil y alta en Synchronex, Paritas y Recibí.
- Material comercial: `~/empresa/aplicaciones/material-comercial/rrhh/Seleccia/`
