# Construcción e inmobiliaria

Código: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Promora | **Empujar** en paquete (nº 6) | «Promotora que vende de noche» (ancla). **21c (24-oct):** precio por promoción (base 2 promociones 10.000-14.000 € + 550-750 €/mes; +1.500 € y +90 €/mes por promoción adicional), Cartera 3D (`/crm/cartera`), promoción de Madrid en la demo, medio de cobro para el AMLR de Diligens |
| Zaguán | **Empujar** en paquete (nº 6) | «Promotora que vende de noche»; retorno frente al coste del primer año del paquete por promoción (21c) |
| Repasa | **Empujar** en paquete (nº 6) | «Promotora que vende de noche»; incluida en el precio por promoción (21c) |
| Pliegia | **Paquete** · editada | «Constructora que licita»; implantación 6.000-9.000 € + 400 €/mes |
| Arrendia | **Paquete** · editada | vía Ariadna; implantación 1.500-3.000 € |
| Obradoc | **Paquete** | «Constructora que licita» |
| Obrafy | **Paquete** | «Constructora que licita» |
| Alquilia | **Crear** (cola abril 2027, nº 15) · construida 23-oct | Alquiladoras de maquinaria: 12.000-20.000 € + 400-700 €/mes; canal Pedro Latorre y Lorenzo |
| Dictamia | **Construida** 2-nov-2026 (Rafa la retoma) · con material comercial | Gabinetes de arquitectura técnica, peritos y empresas de inspección: 6.000-9.000 € + 250 €/mes; venta cruzada con Repasa (peritaciones de postventa) y Obrafy (precios) |
| inspecheck, inspecheck-duplicado | Fuera del estudio | sin cambios |

## Apps que ya tenemos
- inspecheck — inspecciones de obra
- inspecheck-duplicado — copia antigua pendiente de elegir

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Obradoc** ✅ construida (17-oct) | CAE, libro de subcontratación y acceso a obra | desde cero + fichaje de Synchronex | M |
| **Arrendia** ✅ construida (18-oct) | Gestión de alquileres | microrealestate en el commit 479d0ad (MIT solo hasta ese commit) | M |
| **Promora** ✅ construida (18-oct) | CRM y web de promotora: leads, embudo, reserva con firma, pagos Ley 38/1999, visor 3D | desde cero (Nuxt 4 + Three.js) | L |
| **Suelo IA** ✅ construido (28-oct, módulo de Promora) | Director de suelo: búsqueda de solares en el mapa (Catastro + planeamiento GVA en vivo), ficha urbanística leída con IA y citada, volumen 3D, viabilidad residual con sensibilidades, comparativa y paso a promoción. **+5.000-8.000 € sobre Promotora.** `promora/repo`, `make dev` (5500), `/crm/suelo`, usuario `vicent.llorens@terravalhomes.es` / `Promora2026!`; guion `docs/DEMO-SUELO.md` | dentro de Promora (MapLibre + visor 3D de Promora, nucleo-ia, coste de Obrafy) | M |
| **Obrafy** ✅ construida (20-oct) | Partes de obra, mediciones BC3 y certificaciones | desde cero + ThatOpen engine_components (MIT/MPL) | L |
| **Zaguán** ✅ construida (18-oct) | Comercial virtual con IA: atiende cada lead en segundos, 24/7 y en 10 idiomas, cualifica, agenda la visita en Promora y pasa los calientes al comercial | desde cero sobre el motor conversacional, nucleo-ia y Promora | M |
| **Repasa** ✅ construida (19-oct) | Postventa de vivienda nueva: pre-entrega con lista de repasos por gremio, acta de entrega de llaves firmada, incidencias del comprador en garantía LOE y Libro del Edificio (Decreto 25/2011) | desde cero, con el modelo de Inspecheck, compradores de Promora y gremios de Obradoc | M |
| **Pliegia** ✅ construida (20-oct) | Licitaciones públicas con IA: radar diario de la PLACSP, ficha y semáforo «¿podemos ir?», sobre A, criterios, bajas de contratos parecidos y memoria técnica con citas | desde cero sobre nucleo-ia, con datos de licitaciones-espana (MIT) y docling (MIT); solvencia de Obradoc y Obrafy | L |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Dictamia — construida (2-nov-2026)
- Informes de evaluación de edificios (IEEV.CV, Decreto 53/2018), informes de patologías y peritaciones de daños con IA: la técnica dicta y fotografía en la visita (móvil, también sin cobertura); Dictamia transcribe, describe las fotos y pixela caras y matrículas, y redacta cada apartado con **cada frase citando su prueba** (minuto del dictado, foto, nota o texto del despacho; literal comprobado sin IA). Lo no respaldado sale en rojo y bloquea la firma. Lesiones con nivel y actuación, valoración con banco de precios, plazos del IEEV.CV y referencia catastral validada, firma con evidencias SHA-256 encadenadas, PDF y Word, comprobación pública con QR. 5 idiomas.
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/dictamia/` (repo `Codeintimes-apps/dictamia`)
- Arranque: `cd repo && make arrancar` → http://localhost:5700 (o `make up` con Docker); antes de grabar `make directo` (`IDIOMA=de make directo`).
- Usuario demo: `clara.escriva@turiaperitos.demo` / `Dictamia2026!` (técnica; dirección `vicent.moll@turiaperitos.demo`). Gabinete Túria Peritaciones y Arquitectura Técnica; expediente estrella DT-26-0147 (Calle Sueca 41, València, 1975).
- Integraciones: nucleo-ia (transcripción, UltraFace, descripción de fotos, redacción citada; cliente `cli_dictamia` en modo demo), Repasa (`GET /api/v1/incidencias/:codigo/detalle` → peritación), Obrafy (`GET /api/v1/precios`). Sin ellas, IA de reserva local.
- Material comercial: `/home/rafa/empresa/aplicaciones/material-comercial/construccion-inmobiliaria/Dictamia/` (dossier, puntos de dolor, vídeo de PC con y sin voz).

## Alquilia — construida (23-oct-2026)
- Gestión de alquiladoras de maquinaria y equipos (plataformas, maquinaria de obra, carretillas, generadores, casetas): flota con revisiones y caducidades, Gantt de disponibilidad, contratos con firma en el móvil, entregas y devoluciones con fotos que la IA compara (el golpe sale solo en la factura), logística con Rumbix y DocRuta, taller, facturación periódica Verifactu, cobro con Cobria, portal del cliente y **campa en 3D** en vivo. 12.000-20.000 € + 400-700 €/mes.
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/alquilia/` (repo privado `codeintimes/alquilia`)
- Arranque: `cd repo && make up` → http://localhost:5810 (servicio fiscal 5813); antes de grabar `make directo` (`IDIOMA=de make directo`).
- Usuario demo: `gerencia@elevamed.demo` / `Alquilia2026!` (mostrador, logística, taller, administración y el portal `obra@turiallevant.demo` en el README).
- Demo: Elevamed Alquiler de Maquinaria (Riba-roja y Sant Vicent del Raspeig), 300 máquinas, 6 meses de historia, 28 clientes privados (Construcciones Túria Llevant la principal). Escena: la tijera T12E-014 vuelve de Residencial Marxalenes con un golpe.
- Integraciones: Inspecheck (modelo y catálogo de defectos), núcleo fiscal interno, nucleo-ia (endpoint nuevo `/v1/imagenes/comparar`), Rumbix, DocRuta, Cobria y Descuelga sobre la API v1 de Alquilia, Conectores ERP (modelo común) y libro CSV.
- **Tanda 24c (27-oct-2026):** deuda vencida de la demo al 5 % (~57.000 €); alta en nucleo-ia (`cli_alquilia`); reservas de Descuelga «pendientes de confirmar» con obra nueva y franja de entrega; cada factura emitida se escribe en el ERP del cliente por Conectores ERP (el libro CSV se mantiene).

## Obrafy — construida (20-oct-2026)
- Partes de obra desde el móvil (sin cobertura), mediciones sobre BC3, plano PDF e IFC, certificación mensual con retención de garantía y revisión de precios, factura VERI*FACTU + Facturae + UBL (Ley 18/2022), desviaciones de coste y paneles. Canal Paula/AQO y Ariadna; también en el paquete «Constructora que licita». Implantación 4.500-6.500 € + 290-450 €/mes (8.000-12.000 € el primer año).
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/obrafy/` (repo privado `codeintimes/obrafy`)
- Arranque: `cd repo && make dev` → oficina técnica http://localhost:5320 · app del jefe de obra http://localhost:5320/m (API 5321, Postgres 5322, fiscal 5323)
- Usuario demo: `enric.climent@turiallevant.es` / `Obrafy2026!` (gerencia; jefes de obra, oficina técnica, administración y subcontratas en el README y en la pantalla de acceso)
- Demo: Construcciones Túria Llevant (la de Obradoc) con 3 obras: Benimaclet (plano e IFC), **Mas del Rosari de Terraval Homes en Paterna** (BC3 de 363 partidas, la de Promora) y Gran Vía 41; 124 partes de dos meses, 25 certificaciones y 23 facturas; `make seed IDIOMA=de`; antes de grabar `make directo`.
- Integraciones: personal en obra de Obradoc (API v1 nueva `presencia`), novedades de obra en Promora (API v1 nueva `avances`), coste de postventa de Repasa (API v1 nueva `costes`), inspecciones de Inspecheck en el parte, albaranes y voz con nucleo-ia; API v1 propia para Pliegia y Dictamia (presupuesto, banco de precios, lectura de BC3, partes).

## Obradoc — construida (17-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/obradoc/` (repo privado `codeintimes/obradoc`)
- Arranque: `cd repo && make dev` → web http://localhost:5200 · app del encargado http://localhost:5200/m
- Usuario demo: `carmen.navarro@turiallevant.es` / `Obradoc2026!` (resto de roles en el README y en la pantalla de acceso)
- Demo: Construcciones Túria Llevant (València), 3 obras, 13 subcontratas, 84 trabajadores; en 5 idiomas (`make seed LANG=de`)
- **Módulo «Cámara de EPI» ✅ construido (28-oct)**: panel de seguridad en http://localhost:5200/seguridad (gemelo 3D, avisos en directo), foto desde el móvil en /m/epi; IA en nucleo-ia (YOLOX Apache-2.0 + GearGuardNet BSD-3, arnés con Claude), avisos por el motor conversacional, acuses por Recibí, incidencias en el parte de Obrafy. Sin reconocimiento facial, caras pixeladas, 7 días. +4.000-7.000 € por obra. Docs: `repo/docs/EPI.md` y `repo/docs/DEMO-EPI.md`; antes de grabar `make directo`.

## Repasa — construida (19-oct-2026)
- Postventa de vivienda nueva para promotoras y constructoras; se vende por el canal de Ariadna en paquete con Promora y Zaguán.
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/repasa/` (repo privado `codeintimes/repasa`)
- Arranque: `cd repo && make dev` → http://localhost:5510 (API 5511, Postgres 5512)
- Usuario demo: `nuria.castello@terravalhomes.es` / `Repasa2026!` (atención postventa; técnico, dirección, gremios y compradores ES/FR/DE en el README y en la pantalla de acceso)
- Demo enlazada con Promora (Terraval Homes): Campanar entregada con incidencias, Paterna en pre-entrega, l'Albir entregando a compradores extranjeros; `make demo LANG_DEMO=de`; antes de grabar `make en-directo`.
- Integraciones: API v1 de Promora (compradores) y Obradoc (subcontratas), importador de defectos de Inspecheck, conector del motor conversacional para Zaguán (`repo/conector/`).

## Promora — construida (18-oct-2026)
- CRM y web pública para promotoras (primera línea de negocio de la empresa nueva; la vende Ariadna).
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/promora/` (repo privado `codeintimes/promora`)
- Arranque: `cd repo && make dev` → web http://localhost:5500 · CRM http://localhost:5500/crm
- Usuario demo: `marta.ferrer@terravalhomes.es` / `Promora2026!` (dirección comercial; el resto de roles en el README y en la pantalla de acceso)
- Demo: Terraval Homes (València), 3 promociones (Campanar, Paterna, l'Albir), 120 viviendas, ~300 leads, visor 3D; en 5 idiomas (`make seed LANG=de`)
- Antes de grabar: `make directo`. Detalle de producto y adaptación a cada promotora en `PRODUCTO.md`.

## Arrendia — construida (18-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/arrendia/` (repo privado `codeintimes/arrendia`)
- Arranque: `cd repo && make dev` → http://localhost:5310 (o `make up`, todo en Docker); correo de pruebas en http://localhost:5314
- Usuario demo: `toni.ribes@finquesmaritim.es` / `Arrendia2026!` (dirección, contabilidad, propietario e inquilina en el README y en la pantalla de acceso)
- Demo: Finques Marítim (València), 60 inmuebles, 36 propietarios, 54 contratos vigentes, 22 meses de historial; `make seed LANG=de` para otros idiomas
- Integraciones: recibe viviendas de Promora (API `arrendia.vivienda.v1`), exporta a Diligens los alquileres ≥ 10.000 €/mes, Verifactu con el núcleo fiscal

## Zaguán — construida (18-oct-2026)
- Comercial virtual con IA para promotoras (lista B; la vende Ariadna junto con Promora: 6.000-9.000 € + 350 €/mes, 10.200-13.200 € el primer año).
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/zaguan/` (repo privado `codeintimes/zaguan`)
- Arranque: Promora en marcha (`make dev`, 5500) y `cd repo && make dev` → panel http://localhost:5640 · chat web del comprador http://localhost:5640/chat/terraval
- Usuario demo: `marta.ferrer@terravalhomes.es` / `Zaguan2026!` (comerciales Sophie y Hanna y soporte en el README y en la pantalla de acceso)
- Demo: Terraval Homes (la de Promora), 192 leads de historial con ventas atribuidas, 10 conversaciones reales en 10 idiomas y la escena del lead noruego de las 23:40 (`make directo` y http://localhost:5640/escena)
- Integraciones: lee de Promora catálogo, precios, condiciones y huecos y escribe cualificación, conversación, visita y traspaso (API v1 de Promora); otros CRM (Inmovilla, Witei, Sooprema) por webhook e importación (`docs/OTROS-CRM.md`); base de conocimiento en nucleo-ia

## Pliegia — construida (20-oct-2026)
- Licitaciones públicas con IA para constructoras, empresas de limpieza, mantenimiento, jardinería, seguridad, servicios sociales e ingenierías. Canal: Paula/AQO y Ariadna; va en el paquete «Constructora que licita» (Pliegia + Obradoc + Dictamia + Obrafy). Precio: 6.000-9.000 € + 400 €/mes (21-oct-2026).
- Ruta: `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/pliegia/` (repo privado `codeintimes/pliegia`)
- Arranque: `cd repo && make dev` → http://localhost:5660 (API 5661, Postgres 5662; arranca nucleo-ia 5610-5612 si no está en marcha). Antes de grabar: `make en-directo`.
- Usuario demo: `sara.ferrando@turiallevant.es` / `Pliegia2026!` (Construcciones Túria Llevant; dirección, jefe de obra, consulta y Horta Neta Serveis Integrals —limpieza— en el README y en la pantalla de acceso)
- Demo con licitaciones reales de esta semana en la Comunitat Valenciana: Quart de Poblet (local para la Policía Local, 638.659,75 €), Benimodo (pliego en valenciano) y limpieza de Las Naves; 35.224 adjudicaciones reales para las bajas; demo de 10 minutos en `repo/docs/DEMO.md`; 5 idiomas (`make seed IDIOMA=de`).
- Integraciones: solvencia y subcontratas de Obradoc (API v1 `/api/v1/solvencia`, añadida), obras y banco de precios de Obrafy, IA y biblioteca en nucleo-ia.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/<app>/comercial/`.

## Promotora que vende de noche — material comercial (31-oct-2026)
- Paquete de salida en abril (Promora con visor 3D y Cartera + Zaguán + Repasa, con el control AMLR de Diligens de serie), demo Terraval Homes (4 promociones, Madrid incluida). Canal: Ariadna.
- Carpeta: `/home/rafa/empresa/aplicaciones/construccion-inmobiliaria/promotora/` (sin app principal: las tres van a la par).
- Dossier comercial: `dossier.html` → `Promotora-dossier-comercial.pdf` (12 págs.): problema, qué hace, cómo funciona, módulo Suelo IA, retorno (3.025 €/mes en una promotora tipo de dos promociones), perfiles tipo, precio por promoción 10.000-14.000 € + 550-750 €/mes (16.600-23.000 € el primer año; +1.500 € y +90 €/mes por promoción adicional) y cómo empezar.
- Puntos de dolor para comerciales: `puntos-de-dolor.html` → `Promotora-puntos-de-dolor.pdf` (3 págs.).
- Guiones del vídeo de 30 s y de la demo de 3 min: `guiones-video.md` (sin grabar).
- Imágenes: copias en JPG de las capturas de Promora, Zaguán, Repasa y Diligens en `img/`.
- Regenerar los PDF: `node build-pdf.mjs` (o `dossier` / `dolor`); el contacto final se cambia con `CONTACTO="..."`.
