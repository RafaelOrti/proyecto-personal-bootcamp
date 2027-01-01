# Industria y fabricación

Código: `/home/rafa/projects/codeintime/sectores/industria-manufactura/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Ofertec | **Empujar** (nº 7) | 8.000-12.000 € + 400 €/mes; «Constructora que licita» y «Planta y pedidos» |
| Averix | **Empujar** (nº 9) | 9.000-14.000 € + 500 €/mes |
| Ritmia | **Empujar** en paquete planta (nº 10) | «Planta y pedidos»: 12.000-18.000 € + 600-800 €/mes |
| Sensobox + Planifica | **Empujar** en paquete planta (nº 10) | «Planta y pedidos» |
| Lotea | **Paquete** planta (nº 10) | «Planta y pedidos» |
| Conformia | **Construida** (21-oct, lista A) | 7.000-12.000 € + 250-500 €/mes según modelos; «Fabricante con soporte 24/7» con Averix y Ofertec; Reglamento de Máquinas 20-ene-2027 y CRA |
| Planta 3D | **Construida** (23-oct, cola abril nº 3) | Dentro de «Planta y pedidos» y «Fabricante con soporte 24/7»; como módulo 4.000-8.000 € de implantación + 150-300 €/mes |
| Energía de planta + CAE (módulo de Planta 3D) | **Construido** (27-oct, segunda ronda nº 11) | +6.000-9.000 € de implantación + 150-250 €/mes sobre el paquete planta |
| Calidia (cola) | **No construir** | hardware y piloto en planta: negocio de integrador. Su sitio lo ocupa **Atisba** (28-oct), solo software y con el hardware en manos del integrador socio |

## Apps que ya tenemos
- sensobox

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Ritmia** ✅ construida (18-oct) | Control de planta y OEE | Sensobox + frangoteam/FUXA (MIT) | M |
| **Lotea** ✅ construida (18-oct) | Inventario de fábrica: lotes, series, genealogía, etiquetas GS1/DataMatrix, PMP/FIFO y EUDR por lote | inventree/InvenTree (MIT) | S-M |
| **Ofertec** ✅ construida (20-oct) | Ofertas técnicas y presupuestos con IA para instaladoras, ingenierías, carpintería metálica y fabricantes a medida (lista B, canal Paula/AQO) | Propia sobre nucleo-ia + BC3 de Obrafy · 27-oct (tanda 24d): captcha invisible sin cookies en el enlace público del configurador 3D | M |
| **Conformia** ✅ construida (21-oct) | Marcado CE de máquinas (Reglamento 2023/1230) y CRA: expediente por modelo y número de serie, riesgos con borrador de IA, declaración UE en 5 idiomas, placa con QR, instrucciones digitales, SBOM y notificación a ENISA · 27-oct (tanda 24d): con Escritia configurada, la declaración se firma allí (firma avanzada, certificado de evidencias y PAdES) | Propia sobre nucleo-ia + Averix | M |
| **Averix** ✅ construida (21-oct) | Asistente técnico de SAT con IA que responde con los manuales del fabricante, por WhatsApp y web, en 5 idiomas; partes, garantías, entrevistas al técnico senior y panel de retorno (lista B, canal Paula/AQO, paquete «Fabricante con soporte 24/7») | Propia sobre nucleo-ia + motor conversacional | M |
| **Planta 3D** ✅ construida (23-oct) | Gemelo digital 3D de la fábrica: máquinas en vivo con OEE, material y lotes, avisos, ficha con placa CE y parte en Averix, repetición del turno, mapas de calor, ¿y si…?, dirección y TV; editor de planta desde el plano | Propia con React Three Fiber (MIT) sobre Ritmia, Sensobox, Lotea, Averix y Conformia | M |
| **Planifica** (módulo de Sensobox) ✅ construida (18-oct) | Planificación de producción y capacidad; sustituye a Mantenia, que se quitó por solaparse con ArrowSchedule de Aktrion | frePPLe edición community (MIT) | M |

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/industria-manufactura/<app>/comercial/`.

## Construidas
### Ritmia (18-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/ritmia/` (código en `repo/`, repo privado `codeintimes/ritmia`).
- Arranque: `cd ritmia/repo && docker compose up -d --build` → http://localhost:5330 (demo en directo antes de grabar: `make demo`).
- Usuario demo: `jefe.turno@ritmia.demo` / `demo1234` (también `direccion@`, `operario@`, `pantalla@ritmia.demo`).
- Demo: Envases Turia (Paterna, 8 inyectoras, 3 turnos) y Cerámicas Millars (línea de porcelánico de Castellón), simulador MQTT + Modbus.

### Planifica (18-oct-2026, módulo de Sensobox)
- Ruta: dentro de `sensobox/` (backend `sensobox_back/src/planning`, front `sensobox_front/src/scenes/planifica`); fichas en `industria-manufactura/planifica/`.
- Arranque: el de Sensobox (http://localhost:5108 › Planifica). Demo: `POST /planning/demo?lang=es` (ver `sensobox/PLANIFICA.md`).
- Usuario demo: `laura.martin@envasesturia.es` / `Demo2026!` (administradora de la demo de Sensobox).
- Ritmia y Planifica se hablan: órdenes de Sensobox → Ritmia; piezas fabricadas y OEE real → Sensobox/Planifica.

## Lotea (construida 18-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/industria-manufactura/lotea/repo` (repo privado codeintimes/lotea)
- Arranque: `docker compose up --build` → http://localhost:5340
- Usuario demo: `amparo` / `lotea2026` (dirección, ve las dos empresas); más usuarios por rol en el README
- Demo: Mobles La Costera (muebles, l'Alcúdia de Crespins / Ontinyent, madera y piel EUDR) y Envases Clariano (cartón y PET, Ontinyent)
- Producto y precio: `lotea/PRODUCTO.md` · capturas en `lotea/capturas/`
- **Módulo EUDR (23-oct-2026):** DDS en TRACES (API SOAP V3, simulada en demo), parcelas GeoJSON/KML, riesgo por proveedor, operador intermedio, expediente PDF y archivo 5 años. Menú Cumplimiento › EUDR con `lucia` / `lotea2026`; antes de grabar `repo/scripts/directo.sh`. Precio 3.000-5.000 € + 150 €/mes (dentro de «Planta y pedidos»). Normativa: `repo/docs/EUDR.md`; guion: `repo/docs/DEMO-EUDR.md`.
- **Módulo Envasia (23-oct-2026):** fichas de envase, toneladas puestas en el mercado desde ventas de Lotea/ERP/Sensobox, declaración anual del RD 1055/2022 (Excel MITECO, PDF, CSV por SCRAP) y declaración UE de conformidad del Reglamento (UE) 2025/40. Menú Cumplimiento › Envases. Dentro de «Planta y pedidos»: 1.200 € + 39 €/mes. `repo/docs/ENVASES.md`.
- **Módulo de residuos industriales (23-oct-2026):** en Lotea (no en Sensobox): LER y punto de generación (o máquinas de Ritmia), plazo de 6 meses en verde/ámbar/rojo, archivo cronológico, gestores y contratos, solicitud de recogida, NT y DI con XML para eSIR (simulado), memoria anual; API `/lx/api/residuos/` para Planta 3D. Dentro de «Planta y pedidos»: 1.500 € + 49 €/mes. `repo/docs/RESIDUOS.md`. Antes de grabar: `scripts/directo.sh es`.

## Ofertec (construida 20-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/ofertec/` (código en `repo/`, repo privado `codeintimes/ofertec`).
- Arranque: `cd ofertec/repo && make dev` → http://localhost:5680 (correos de la demo en http://localhost:5684). Antes de grabar: `make en-directo`; parar: `make parar`.
- Usuario demo: `jordi.server@climafoc.demo` / `Ofertec2026!` (técnico de ofertas); también `amparo.belda@` (dirección), `toni.grau@` (comercial), `lucia.sanchis@` (compras) y `elena.moscardo@metalicasalbufera.demo` (fabricante).
- Demo: Climafoc Llevant (climatización y PCI, Paterna; 300 ofertas, 5 proveedores, 3 peticiones de esta semana, una con planos en PDF) y Metálicas Albufera (carpintería metálica, Silla; peticiones en inglés y francés).
- Producto y precio: `ofertec/PRODUCTO.md` (8.000-12.000 € + 400 €/mes) · capturas en `ofertec/capturas/` · integraciones: Obrafy (BC3), Sensobox (orden de fabricación), Pedidia (aceptación como pedido), nucleo-ia.


## Averix (construida 21-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/averix/` (código en `repo/`, repo privado `codeintimes/averix`).
- Arranque: `cd averix/repo && make dev` → http://localhost:5690 (correos de la demo en http://localhost:5694). Antes de grabar: `make en-directo`; parar: `make parar`.
- Usuario demo: `laia.esteve@fornival.demo` / `Averix2026!` (técnico SAT); también `vicent.llorens@` (técnico senior), `inmaculada.ferrandis@` (dirección) y `c.lefevre@boulangerie-lefevre.demo` (cliente final, portal).
- Demo: Fornival Hornos Industriales (Quart de Poblet; ficticia): 5 modelos de hornos para panadería y cerámica, manuales en PDF generados (21-29 págs, ES+EN) con 158 códigos de error y esquemas, 5 boletines, ~200 averías resueltas, 58 máquinas en clientes de España, Francia, Alemania e Italia; caso E-217 por foto de pantalla en francés listo para grabar (guion de 10 minutos en el README).
- Producto y precio: `averix/PRODUCTO.md` (9.000-14.000 € + 500 €/mes; coste 100-190 €/mes por empresa) · capturas en `averix/capturas/` · integraciones: nucleo-ia, motor conversacional, Ofertec (misma base del fabricante), Sensobox, Ritmia y Lotea (endpoints nuevos), Conformia (conector hecho, 21-oct) · normativa: `repo/docs/NORMATIVA.md`.

## Conformia (construida 21-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/conformia/` (código en `repo/`, repo privado `codeintimes/conformia`).
- Arranque: `cd conformia/repo && make dev` → http://localhost:5560 (correos de la demo en http://localhost:5564; página del QR sin sesión en http://localhost:5560/i/FT1200-24-0187). Antes de grabar: `make en-directo`; parar: `make parar`.
- Usuario demo: `nuria.castello@conformia.demo` / `Conformia2026!` (dirección, ve Fornival y Planatec); también `ximo.peris@fornival.demo` (oficina técnica), `rosa.navarro@` (calidad), `adrian.soler@` (software), `inmaculada.ferrandis@fornival.demo` (firma), `marta.climent@auditoria.demo` (auditor) y `vicent.ribes@`, `elena.gil@`, `pau.forner@`, `sergio.marti@planatec.demo`.
- Demo: Fornival Hornos Industriales (la de Averix, 5 hornos y sus 58 series; FT-1200 a medio adaptar, 29 máquinas sin manual en su lengua) y Planatec Maquinària Ceràmica (Vila-real; prensa PH-3200 con PLC y SBOM, CVE-2026-53266 del catálogo KEV con la cuenta atrás de ENISA en marcha; célula CP-600 con IA del anexo I esperando organismo notificado).
- Producto y precio: `conformia/PRODUCTO.md` (7.000-12.000 € + 250-500 €/mes) · capturas en `conformia/capturas/` · guion del vídeo en `repo/docs/DEMO.md` · normativa en `repo/docs/NORMATIVA.md` · integraciones: Averix (manuales = instrucciones del QR; API v1 nueva), Ofertec (oferta ganada → expediente), nucleo-ia (lectura de Word añadida), Lotea y Sensobox.

## Configurador 3D de producto (módulo de Ofertec, construido 23-oct-2026)
- Ruta: `ofertec/repo` (menú «Configurador 3D»); arranque `make dev` → http://localhost:5680/configurador.
- Usuario demo: `sergi.monzo@fornival.demo` / `Ofertec2026!` (comercial de Fornival, el del vídeo); `ximo.peris@fornival.demo`
  administra el catálogo. Enlace público: http://localhost:5680/c/fornival-horno-tunel.
- Qué hace: el cliente o el comercial configura en 3D (horno túnel de Fornival, cubierta VRF de Climafoc, puerta de
  Metálicas Albufera), el precio sale con las tarifas y márgenes de Ofertec y con un clic sale la oferta en PDF con vistas
  3D y BOM; versiones; ganada → Sensobox con la BOM. Pieza espectacular del paquete «Fabricante con soporte 24/7».
- Precio del módulo: 3.000-6.000 € de implantación + 100-200 €/mes. Guion del vídeo: `ofertec/repo/docs/DEMO-CONFIGURADOR.md`.

## Planta 3D (construida 23-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/planta-3d/` (código en `repo/`, repo privado `codeintimes/planta-3d`).
- Arranque: `cd planta-3d/repo && make up` → http://localhost:5780. Antes de grabar: `make directo` (IDIOMA=de…); escena «guau» con la tecla G
  o sin manos en `http://localhost:5780/#/vivo/paterna?cine=1`; parar: `make parar`.
- Usuario demo: `direccion@planta3d.demo` / `Planta2026!` (también `jefe.turno@`, `operario@`, `pantalla@` para la TV e `implantacion@` para el editor).
- Demo: Envases Turia (Paterna, la de Ritmia y Planifica) con 25 elementos; la inyectora 3 se avería, se abre el parte y Planifica pasa su OF a la
  inyectora 4. Segunda planta Cerámicas Millars (Vila-real) con prensa Planatec y horno y secadero Fornival, enlazados de verdad con Conformia y Averix.
- Producto y precio: `planta-3d/PRODUCTO.md` (mensaje de 30 s y paquetes) · guion en `repo/docs/DEMO.md` · capturas en `planta-3d/capturas/` ·
  endpoints nuevos: Ritmia (live, timeline, plants), Sensobox (pedidos en riesgo), Averix (POST /api/v1/partes). Pendiente en Lotea: lotes por OF.
- **Módulo Energía de planta + CAE (27-oct-2026, segunda ronda nº 11):** capa «Energía» en la nave (tecla E: color por consumo,
  cables desde el CT, mapa de calor), panel `#/energia/<planta>` (coste de hoy y del mes, curva frente a la contratada P1-P6 con
  excesos, coste por máquina, pieza y OF con lote, anomalías de la IA, simulador con CAE, tarifa 6.1TD 2026 con fuentes,
  expediente PDF para la auditoría y los CAE). Escena «guau»: `#/vivo/castellon?cine=energia` (o tecla J): el horno de Millars
  en vacío de madrugada, 18.400 €/año, aceptar y sello CAE. Gobernalle: `GET /api/v1/energia/semana` (solo lectura). Normativa
  y conector de contadores (CSV, datadis, Modbus/MQTT) en `repo/docs/ENERGIA.md`; guion en `repo/docs/DEMO-ENERGIA.md`.
  Escena principal de Planta 3D: el horno de Millars (decisión del 24-oct).

## Carbonia — CBAM (construida 23-oct-2026)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/carbonia/` (código en `repo/`, repo privado `codeintimes/carbonia`).
- Arranque: `cd carbonia/repo && make dev` → http://localhost:5790 (API 5791, correos de la demo http://localhost:5794). Antes de grabar: `make directo`; parar: `make parar`.
- Usuario demo (contraseña `Carbonia2026!`): `marta.ferrer@perfileria-llevant.demo` (compras y aduanas); también `jordi.alcaraz@perfileria-llevant.demo` (dirección financiera) y `elena.navarro@transitosgrao.demo` (transitario con 5 importadores). Proveedor turco sin cuenta: http://localhost:5790/p/kocaeli-demo-2026
- Qué hace: umbral de 50 t por EORI, declarante autorizado, importaciones desde ERP (Conectores ERP), Excel o DUA leído con IA (nucleo-ia) con citas, portal del productor extranjero en 9 idiomas, cálculo con los valores oficiales de la Comisión (2025/2621 y 2025/2620) y el precio trimestral publicado, declaración del 30-sep-2027 (XML/Excel, expediente PDF, envío simulado), panel con mapa y multicliente para transitarios.
- Demo: Perfilería Llevant (Paterna; ficticia), 2.287 t de Turquía, India, China y Ucrania; momento «guau»: el proveedor turco manda sus datos y el coste del año baja de 280.086 € a 217.783 €. Tránsitos Grao (València) con 5 importadores.
- 27-oct (tanda 24f): cuotas del transitario facturadas con Enlace Fiscal (Verifactu, `ENLACE_FISCAL_URL`/`ENLACE_FISCAL_CLAVE`); importaciones enlazadas con su compra y lote en Lotea (`LOTEA_URL`); autoridad CBAM en España: MITECO (Oficina Española de Cambio Climático), régimen sancionador español no publicado (ver `repo/docs/NORMATIVA.md`). Lotea gana `GET /lx/api/compras/<ref>/`.
- Producto y precio: `carbonia/PRODUCTO.md` (importador 6.000-9.000 € + 250 €/mes; transitario 9.000-14.000 € + 45-290 €/mes por cliente) · capturas en `carbonia/capturas/` · guion en `repo/docs/DEMO.md` · normativa en `repo/docs/NORMATIVA.md`.

## Atisba — calidad con visión artificial e IA (construida 28-oct-2026, encargo «Inspecta», segunda ronda nº 15)
- Ruta: `/home/rafa/projects/codeintime/sectores/industria-manufactura/inspecta/` (código en `repo/`, repo privado `codeintimes/atisba`).
- Arranque: `cd inspecta/repo && make dev` → http://localhost:5900 (API 5901, visión 5902). Antes de grabar: `make directo` (IDIOMA=de…);
  escena «guau»: `#/vivo/ins-01` → «Escena del horno» o sin manos `#/vivo/ins-01?cine=1&escena=1`; parar: `make parar`.
- Usuarios demo (contraseña `Atisba2026!`): `calidad@millars.demo` (dirección de calidad), `turno@millars.demo`, `operario@millars.demo`,
  `auditor@millars.demo`, `calidad@envasesturia.demo`, `turno@envasesturia.demo`, `implantacion@atisba.demo`.
- Qué hace: estaciones de inspección por punto de línea (GigE Vision, USB3 Vision, RTSP o fotos subidas), **aprende solo con piezas buenas**
  (PatchCore propio sobre ResNet-18 de torchvision, BSD-3; referencia Apache-2.0; sin YOLO/AGPL), prueba y ajuste del umbral, inspección en
  vivo con mapa de calor, decisión buena/leve/rechazo y explicación en lenguaje llano (nucleo-ia, Claude en Bedrock UE; sin clave, la suya),
  registro con lote y OF, gráfico p por turno y regla de racha, avisos por WhatsApp y correo con causa probable cruzada con el proceso,
  paro de línea y lote retenido, PDF por lote y cliente y evidencia ISO 9001/IFS/BRCGS/CE con huella SHA-256. 5 idiomas.
- Demo: Cerámicas Millars (INS-01 a la salida del horno HR-01) y Envases Turia (tapones de INY-03 y etiquetado de botes), con imágenes
  generadas por código. Momento «guau»: grieta de 3 cm casi invisible en la esquina superior izquierda, 4 más en menos de 10 min, la IA
  señala el horno (zona de enfriamiento lento cruzada con Planta 3D) y para la línea antes de fabricar el lote.
- Integraciones: Planta 3D (estación latiendo en la nave y API de proceso, nuevo), Ritmia (`POST /api/integration/quality`, nuevo),
  nucleo-ia (`cli_atisba`), Sensobox (OF), Lotea (retener lote: contrato en `repo/docs/INTEGRACIONES.md`), Conformia y Gobernalle
  (API v1 de solo lectura de Atisba).
- Producto y precio: `inspecta/PRODUCTO.md`: **15.000-30.000 € por línea** (demo 22.000 €) + 350 €/mes; estación adicional +6.000 €;
  hardware aparte del **integrador socio** (Codeintime no vende ni instala cámaras: así se evita el problema de Calidia) · guion en
  `repo/docs/DEMO.md` · capturas en `inspecta/capturas/`.

## Fabricante 24/7 — material comercial (31-oct-2026)
- Paquete de salida en abril (Ofertec con configurador 3D + Conformia + Averix), demo Fornival Hornos Industriales.
- Carpeta: `/home/rafa/empresa/aplicaciones/industria-manufactura/fabricante-24-7/` (sin app principal: las tres van a la par).
- Dossier comercial: `dossier.html` → `Fabricante-24-7-dossier-comercial.pdf` (12 págs.): problema, qué hace, cómo funciona, retorno (4.220 €/mes en un fabricante tipo), perfiles tipo, precio 16.000-26.000 € + 750-1.400 €/mes (25.000-43.000 € el primer año) y cómo empezar.
- Puntos de dolor para comerciales: `puntos-de-dolor.html` → `Fabricante-24-7-puntos-de-dolor.pdf` (3 págs.).
- Guiones del vídeo de 30 s y de la demo de 3 min: `guiones-video.md` (sin grabar).
- Regenerar los PDF: `node build-pdf.mjs` (o `dossier` / `dolor`); el contacto final se cambia con `CONTACTO="..."`.
