# Salud y clínicas

Código: `/home/rafa/projects/codeintime/sectores/salud-clinicas/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Retoma | **Empujar** (nº 5) · editada | «Clínica llena»; implantación 3.000-5.000 € + 300 €/mes. **Clínica llena «grupo»** (21c, 23-oct): panel consolidado del grupo (`#/grupo`), roles de grupo, alta y cuota por clínica (15.000-40.000 € el primer año para 3-13 clínicas); demo Grupo Dental Russafa (8 clínicas), usuario `direccion@grupodentalrussafa.demo` / `retoma2026` |
| Pacientia | **Paquete** (ancla) | «Clínica llena» con Portal Doc, Retoma y Anamnia; red de clínicas agregada en Informes y API `/api/v1/integracion/red` (21c) |
| Portal Doc | **Paquete** | «Clínica llena» |
| **Clínica llena «veterinaria»** (Pacientia + Retoma + Descuelga) | **Empujar** (segunda ronda, 27-oct) | grupos veterinarios privados: alta de 1.500 € por centro + 300-500 €/mes por centro |
| Llamadas | Pieza de paquete | «Clínica llena» |
| Anamnia | **Construida** (21-oct) como módulo de Pacientia | «Clínica llena»; extra 40-80 €/profesional/mes |
| sentia | Fuera del estudio | sin cambios |

## Apps que ya tenemos
- portal-doc — portal de documentación clínica (con Marcel)
- sentia
- llamadas — bot de llamadas

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Pacientia** ✅ construida (17-oct) | Agenda, historia clínica y facturación; incluye la cita online y los consentimientos con firma | medplum/medplum (Apache-2.0) + cal.diy (MIT) | L |
| **Retoma** ✅ construida (19-oct) | Agente de IA que recupera ingresos: seguimiento de presupuestos no aceptados, pacientes que no vinieron y revisiones vencidas, por WhatsApp y voz, y da la cita en Pacientia | propia, sobre el motor conversacional y nucleo-ia | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Cómo encajan (decisión del 17-oct)
- **Pacientia** es el programa de la clínica: agenda, historia clínica, facturación con Verifactu y mutuas. Incluye como módulos la cita online y los consentimientos con firma, que antes iban a ser Citalia y Firmaclin.
- **Portal Doc** es la app del paciente. Pacientia no tiene portal propio y se conecta a Portal Doc.
- **Llamadas** (recepción telefónica con IA) y **Sentia** (chat terapéutico con IA) se venden como complementos.
- **Retoma** hace las campañas **salientes** (presupuestos, ausencias, revisiones y huecos liberados); Llamadas atiende las **entrantes**. Retoma no tiene agenda ni presupuestos propios: los lee de Pacientia y escribe allí las citas (origen RETOMA). Con otro programa (Gesden, Clinic Cloud, Doctoralia…) funciona por importación CSV y exporta sus citas.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/salud-clinicas/<app>/comercial/`.

**«Clínica llena» (producto de salida de abril de 2027, canal Marcel) — material hecho el 31-oct-2026** en
`/home/rafa/projects/codeintime/sectores/salud-clinicas/retoma/comercial/`: paquete Pacientia + Anamnia + Portal Doc +
Retoma + Descuelga, con la edición «grupo» y la «veterinaria».
- `Clinica-llena-dossier-comercial.pdf` (10 págs.; fuente `dossier.html`): problema, qué hace, cómo funciona, grupo,
  retorno razonado, precios, veterinaria, datos de salud y perfiles tipo, cómo empezar.
- `Clinica-llena-puntos-de-dolor.pdf` (3 págs.; fuente `puntos-de-dolor.html`): guía del comercial.
- `guion-video-30s.md` y `guion-demo-3min.md` (sin grabar).
- Regenerar: `node build-pdf.mjs [dossier|puntos]`; `CONTACTO="…"` cambia el texto de contacto de la última página.
- Precios usados: una clínica 8.000-12.000 € + 500-700 €/mes; grupo por tramos de `retoma/PRODUCTO.md`
  (3.000/2.000/1.500 € + 175/150/125 €/mes por clínica); veterinaria 1.500 € + 300-500 €/mes por centro.
  Pendiente de Rafa: la cuota por clínica del grupo no cuadra con `VENDIBILIDAD-ESPANA.md` 8.2 (300-500 €/mes por clínica).

## Pacientia — construida (17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/salud-clinicas/pacientia/` (código en `repo/`, repo privado `codeintimes/pacientia`)
- Arranque: `cd repo && make dev` → http://localhost:5210 (o `make up`, todo en Docker). Demo en otro idioma: `make seed LANG=de`.
- Usuario demo: `direccion@pacientia.demo` / `pacientia2026` (más recepción, fisioterapeutas, psicóloga, odontólogos y estética; botones en la pantalla de acceso).
- Cita online pública: http://localhost:5210/reservar/fisio-turia
- Pacientia es el programa de la clínica; **Portal Doc** es la app del paciente (integración probada: `repo/docs/INTEGRACION-PORTAL-DOC.md`). Llamadas y Sentia se conectan por API/FHIR.

## Anamnia — construida como módulo de Pacientia (21-oct-2026)
- Dentro de Pacientia (`pacientia/repo`, repo `codeintimes/pacientia`): menú **Anamnia** y, en la agenda, cita → **Anamnia**.
- Arranque: el de Pacientia (`make dev` → http://localhost:5210). Con IA: `NUCLEO_IA_URL`/`NUCLEO_IA_CLAVE` (nucleo-ia); con el móvil del paciente: `PORTAL_DOC_URL`.
- Usuario demo: `javier@dentalrussafa.demo` / `pacientia2026` (Teresa Llorens en sala, para grabar); `pau@fisioturia.demo` (consulta en valenciano firmada); `marta@fisioturia.demo` (psicología en modo dictado).
- Normativa: `repo/docs/NORMATIVA-ANAMNIA.md`. Guion del vídeo: `repo/docs/DEMO-ANAMNIA.md`.

## Retoma — construida (19-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/salud-clinicas/retoma/` (código en `repo/`, repo privado `codeintimes/retoma`). Puertos 5630 (web), 5631 (API), 5632 (PostgreSQL).
- Arranque: primero Pacientia (`make dev` en `pacientia/repo`), después `cd retoma/repo && make dev` → http://localhost:5630 (o `make up`, todo en Docker). Antes de grabar: `make directo`. Demo en otro idioma: `make seed LANG=de`.
- Usuario demo: `direccion@retoma.demo` / `retoma2026` (también recepción de Russafa y de Fisio Turia, y la Clínica Dental Benimaclet con importación CSV de Gesden; botones en la pantalla de acceso).
- Móvil del paciente para la demo (WhatsApp y llamada simulados): `http://localhost:5630/#/movil/dental-russafa/647134660`.
- Demo de 10 minutos: `repo/docs/DEMO-10-MINUTOS.md`. Integración con Pacientia: `repo/docs/INTEGRACIONES.md`. Otros programas: `repo/docs/IMPORTAR-CSV.md`.
- Precio: implantación 3.000-5.000 € + 300 €/mes (primer año 6.600-8.600 €). Coste de funcionamiento ≈ 100 €/mes por clínica.

## Remesia (encargo «Cobra Seguro») — construida (27-oct-2026)
- **Qué es:** cobro a las aseguradoras de salud para hospitales y grupos de clínicas privados con conciertos: control antes
  de facturar con IA (autorizaciones, códigos, material sin facturar, duplicados, pólizas y plazos, con los euros en juego),
  remesas por canal (portal, SFTP, correo, API FHIR, factura electrónica con Enlace Fiscal), lectura y cruce de la
  liquidación acto a acto, reclamaciones con pruebas citadas y adjuntos, y panel (pendiente por aseguradora y antigüedad,
  mapa de calor de motivos, días de cobro, recuperado frente a la cuota). Herramienta 10 de la segunda ronda.
- **Comprador:** director financiero de un hospital privado o grupo con conciertos (420-440 hospitales privados).
- **Ruta:** `~/projects/codeintime/sectores/salud-clinicas/cobra-seguro` · repo `codeintimes/cobra-seguro` · puertos 5870 (web) y 5871 (API).
- **Arranque:** `cd repo && make dev` → http://localhost:5870 (o `make up`). Antes de grabar: `make directo` (la liquidación
  de 140 páginas llega a los 8 s). Otro idioma: `make seed IDIOMA=de`.
- **Usuarios demo** (contraseña `Serpis2026!`): `amparo.ferrer@hospitalriuserpis.demo` (dirección financiera),
  `jordi.sanchis@…` (facturación de conciertos), `lucia.mora@…` (admisión), `tomas.vidal@auditoresllevant.demo` (auditor).
- **Momento «guau»:** la liquidación de Salvora (140 páginas) se cruza en un segundo con 2.300 actos: 38 pagados por debajo
  del baremo y 12 rechazados sin motivo válido = 46.800 €; un clic genera las 13 reclamaciones y el recuperado sube.
- **Precio:** 15.000-30.000 € de implantación + 400-800 €/mes (demo 22.000 € + 600 €/mes).
- **Integraciones:** nucleo-ia (cliente `cli_cobra_seguro`), Enlace Fiscal, Conectores ERP (factura en el ERP), Cobria (cartera
  para la caja a 13 semanas), Pacientia por su CSV. Pendientes: endpoint de actos en Pacientia, plantilla en Escritia y
  conector en Timonel (`repo/docs/INTEGRACIONES.md`).

## Clínica llena «veterinaria» — construida (27-oct-2026)
Edición de Clínica llena para **grupos veterinarios privados**: Pacientia en su edición veterinaria (mascota con especie,
raza, microchip y propietario; calendario de vacunas y desparasitaciones; revisión geriátrica; peluquería y tienda), Retoma
con el sector «veterinaria» (campañas de vacuna anual, desparasitación, revisión geriátrica y presupuesto de cirugía al
propietario con el nombre de la mascota; panel de grupo por centro con la alerta de vencimientos sin avisar) y Descuelga
con la plantilla «clínica veterinaria» como recepción.
- Rutas: `salud-clinicas/pacientia/` (repo `codeintimes/pacientia`), `salud-clinicas/retoma/` (repo `codeintimes/retoma`),
  `transversal/descuelga/` (repo `codeintimes/descuelga`)
- Arranque: `make dev` en `pacientia/repo` (5210) y en `retoma/repo` (5630, API 5631); `make directo` en Retoma antes de grabar
- Usuario demo: `direccion@vetmediterrania.demo` / `retoma2026` (Retoma, dirección del grupo); en Pacientia
  `recepcion@vetmediterrania.demo` / `pacientia2026`
- Demo: VetMediterrània, 6 centros. Momento «guau»: 300 mascotas con la vacuna vencida en Campanar; un clic activa la
  campaña, en ~30 s entran 85 citas en la agenda de Pacientia y el panel lo muestra en euros. Guion:
  `salud-clinicas/retoma/repo/docs/DEMO-veterinaria.md`.
- Precio: alta de 1.500 € por centro + 300-500 €/mes por centro (demo de 6 centros: 37.800 € el primer año).
