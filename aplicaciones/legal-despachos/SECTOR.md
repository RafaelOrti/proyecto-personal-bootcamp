# Despachos legales

Código: `/home/rafa/projects/codeintime/sectores/legal-despachos/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Sigilo | **Retirada** | módulo gratuito de «Cumplimiento 50+» |
| Pleitea | **Retirada** | demo; su motor de plazos queda como pieza |
| Escritia | **Paquete** | motor de plantillas de Arrendia, Cobria y Pliegia |

## Apps que ya tenemos
- Ninguna todavía.

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Sigilo** ✅ construida (17-oct) | Canal de denuncias Ley 2/2023, multiempresa | desde cero | M |
| **Pleitea** ✅ construida (19-oct) | Gestión de despacho: plazos procesales, LexNET, MASC | desde cero | L |
| **Escritia** ✅ construida (20-oct) | Escritos y contratos automáticos con firma | desde cero (docassemble MIT como referencia) + @signpdf + pdf-lib (MIT) | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Sigilo · construida (17-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/legal-despachos/sigilo/repo` · repo privado `codeintimes/sigilo`
- Arranque: `make dev` (web http://localhost:5120, API 5121, PostgreSQL 5122). Datos de demo en otro idioma: `make seed LANG=de`
- Usuario demo: `marta.llorca@ferrerllorca.es` / `Sigilo2026!` (Responsable del Sistema). Resto de roles en el README.
- Informante demo: http://localhost:5120/c/citricos-turia/seguimiento · código `K7QM-3XWA-9FHD-2PTN` · contraseña `Naranjas2026`
- Producto, marca y capturas: `sectores/legal-despachos/sigilo/{PRODUCTO.md,marca/,capturas/}`

## Pleitea · construida (19-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/legal-despachos/pleitea/repo` · repo privado `codeintimes/pleitea`
- Arranque: `make dev` (web http://localhost:5400, API 5401, PostgreSQL 5402, servicio fiscal 5403, Mailpit 5404). Demo en otro idioma: `make seed IDIOMA=de`. Antes de grabar: `make directo`
- Usuario demo: `joan.ferrer@ferrerllorca.es` / `Pleitea2026!` (socio). Resto de roles y clientes del portal en el README (`vicente.benlloch@correo.es`, portal).
- Qué hace: expedientes con conflicto de intereses, plazos procesales con el calendario judicial de los 36 partidos de la Comunitat y el nacional (día de gracia, LexNET por procurador o abogado), bandeja LexNET que crea el plazo al abrir, MASC de la LO 1/2025 con documento acreditativo, agenda con ICS, tiempos, provisiones y minutas Verifactu con retención de IRPF, portal del cliente con firma de la hoja de encargo. Cinco idiomas.
- Integraciones: KYC en **Diligens** al dar de alta el cliente (probado contra su API), casos de **Sigilo** a expediente sin copiar la denuncia, **API de plantillas** `/api/v1` para Escritia, núcleo fiscal para Verifactu.
- Producto, marca y capturas: `sectores/legal-despachos/pleitea/{PRODUCTO.md,marca/,capturas/}`

## Escritia · construida (20-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/legal-despachos/escritia/repo` · repo privado `codeintimes/escritia`
- Arranque: `make dev` (web http://localhost:5410, API 5411, PostgreSQL 5412, Mailpit 5414). Demo en otro idioma: `make seed IDIOMA=de`. Antes de grabar: `make directo`. Todo en Docker: `make up`
- Usuario demo: `joan.ferrer@ferrerllorca.es` / `Escritia2026!` (socio). También `lucia.peris@` (abogada), `carmen.soler@` (paralegal), `gerencia@talleresalbufera.es` (cliente final) y la inmobiliaria Finques Marítim (`neus.belda@finquesmaritim.es`). Lista completa en el README.
- Qué hace: biblioteca de 21 plantillas revisadas (monitorio con el modelo del CGPJ, verbal, MASC de la LO 1/2025, oferta vinculante, reconocimiento de deuda, hoja de encargo, NDA, despido, finiquito, arrendamientos con la LAU vigente, arras…) en castellano y valenciano y bilingües con inglés; editor sin programar e importación de las plantillas Word del despacho; cuestionario guiado con validaciones; relleno desde el expediente de Pleitea y desde facturas y contratos con IA, con el origen de cada dato; borradores con citas; PDF de escrito judicial y Word; firma simple y avanzada con evidencias y sello PAdES; envío certificado con justificante; autoservicio para el cliente final; panel de horas ahorradas. Cinco idiomas.
- Integraciones: **Pleitea** (expedientes, documentos con versiones y MASC con justificante; su API v1 se amplió para ello y para el alta de expedientes desde Cobria), **Cobria** y **Arrendia** por la API v1 de Escritia, **nucleo-ia** para leer documentos y redactar.
- Precio orientativo: implantación 3.500-6.500 € (conversión de 20-40 plantillas propias) + 180-390 €/mes; primer año 5.700-11.200 €.
- **27-oct (tanda 24d):** firma de **PDF externos** (Firmas › «Firmar un PDF» y `POST /api/v1/firmas`: varios firmantes en orden o en paralelo, certificado de evidencias, PAdES y verificación pública; Conformia ya la usa) y plantilla **`encargo_tratamiento`** (art. 28 RGPD y art. 33 LOPDGDD, modelo de la AEPD) para Verifica, Descuelga, Recadia, Retoma, Anamnia, Alfabetiza y Diligens (`docs/ENCARGO-TRATAMIENTO.md`).
- Producto, marca y capturas: `sectores/legal-despachos/escritia/{PRODUCTO.md,marca/,capturas/}`

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/legal-despachos/<app>/comercial/`.
