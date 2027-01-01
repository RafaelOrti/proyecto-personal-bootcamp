# Educación y formación

Código: `/home/rafa/projects/codeintime/sectores/educacion-formacion/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Credifor | **Paquete** | con Conectian Formación y el servicio Alfabetiza |
| Clasea | **No construir** (descartada) | SaaS de academias a 19-30 €/mes |
| Pupitre | **No construir** (descartada) | apps colegio-familia gratuitas |
| conectian-formacion | Pieza | base del curso FUNDAE de Alfabetiza |
| cloneteacher | Fuera del estudio | sin cambios |
| **Admisiones 24/7** | **Empujar** (segunda ronda, 27-oct) | directo al director de admisiones de grupos privados de FP superior, escuelas de negocio y universidades privadas: 12.000 € + 300 €/mes (1 sede), +2.000 € y +100 €/mes por sede, techo 20.000 € + 600 €/mes |

## Apps que ya tenemos
- conectian-formacion — plataforma FUNDAE
- cloneteacher

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Credifor** ✅ construida (17-oct) | Gestión del crédito FUNDAE, complemento de Conectian | desde cero | M |
| **Clasea** | Gestión de academias | yungifez/skuul (MIT) | M |
| **Pupitre** | Comunicación colegio-familia | desde cero | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Credifor · construida (17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/educacion-formacion/credifor/` (código en `repo/`, repo privado `codeintimes/credifor`)
- Arranque: `cd repo && make dev` → web http://localhost:5220 · API 5221 · PostgreSQL 5222 (Docker `credifor-db`)
- Demo «en directo» o en otro idioma: `make seed` / `make seed LANG=de` (es, en, fr, de, it)
- Usuario demo: `joan.ribes@llevantformacio.es` (técnico) · contraseña `Credifor2026!` (también dirección, control de calidad y empresa cliente: ver README)
- Demo: consultora Llevant Formació i Consultoria (València) con 15 empresas clientes, 30 grupos y un grupo importado de Conectian Formación

## Admisiones 24/7 · construida (27-oct-2026)
Asesor de admisiones con IA 24/7 (WhatsApp, chat web, correo y voz en 6 idiomas): responde con el catálogo real de programas,
becas, financiación y fechas (verificador de cifras), cualifica (programa, estudios y acceso, inicio, pago), agenda la
entrevista con el asesor, sigue al alumno hasta la matrícula y mide el embudo por programa, campaña (coste por matrícula), sede
y país. Variante de Zaguán, como app propia (el dominio de admisiones no encaja como modo de un CRM inmobiliario).
- Ruta: `/home/rafa/projects/codeintime/sectores/educacion-formacion/admisiones/` (código en `repo/`, repo privado `codeintimes/admisiones`)
- Arranque: `cd repo && make dev` → web http://localhost:5880 · API 5881 · PostgreSQL 5882 (Docker `admisiones-db`); `make directo` antes de grabar
- Usuario demo: `elena.sanz@nexocampus.es` / `Admisiones2026!` (dirección; también 4 asesores de Madrid y Valencia, botones en el acceso)
- Demo: Nexo Campus, FP de grado superior y escuela de negocios en Valencia y Madrid, 12 programas. Momento «guau»: a las 2:00
  escribe una alumna de Bogotá; la IA le da precio, beca y financiación, le agenda la videollamada y al día siguiente el embudo
  muestra la matrícula. Guion: `repo/docs/DEMO-admisiones.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/educacion-formacion/<app>/comercial/`.
