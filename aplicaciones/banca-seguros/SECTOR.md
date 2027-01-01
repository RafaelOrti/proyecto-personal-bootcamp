# Banca y seguros

Código: `/home/rafa/projects/codeintime/sectores/banca-seguros/`


## Estado comercial (21-oct-2026)
Interno. Decisión de Rafa tras el estudio de mercado (`../../../projects/codeintime/sectores/_investigacion/VENDIBILIDAD.md`).
Estados: Empujar · Paquete · Retirada (fuera de la oferta suelta; queda como demo o módulo) · Aparcada · No construir.

| App | Estado comercial | Cómo se vende |
|---|---|---|
| Diligens | **Paquete** | «Promotora que vende de noche» y «Asesoría aumentada» |
| Diligens Monitor | **Venta suelta** | entidades de pago, EDE, financieras de consumo, gestoras y aseguradoras; junto a Resilienza; 15.000-25.000 € + 500-900 €/mes |
| Resilienza (Registro DORA) | **Venta suelta** · «DORA completo» (26-oct) | ~800 entidades privadas en España (EP, EDE, ESI, EAF, SGIIC, SGEIC, cripto, aseguradoras); 8.000-10.000 € + 2.900 €/año; campaña en febrero a la lista nacional; con Diligens Monitor a las entidades de pago |
| Corredia | **Retirada** | demo; mercado en contracción y sin canal |
| banca, allfunds | Fuera del estudio | sin cambios |

## Apps que ya tenemos
- banca — Advisa (AngularJS)
- allfunds

## Apps nuevas propuestas (aprobadas por Rafa el 17-oct)
| App | Qué hace | Base | Esfuerzo |
|---|---|---|---|
| **Diligens** ✅ construida (17-oct) | Prevención de blanqueo para asesorías, despachos e inmobiliarias | moov-io/watchman (Apache-2.0) + desde cero; listas oficiales UE/ONU/OFAC | M |
| **Resilienza (Registro DORA)** ✅ construida (21-oct) | Registro de información DORA, incidentes TIC, riesgo TIC y contratos (art. 30) para entidades financieras pequeñas | núcleo propio (Probo MIT solo como referencia; ficheros oficiales EBA) | M |
| **Corredia** ✅ construida (19-oct) | Gestión de corredurías y agencias de seguros, con siniestros 24/7 por WhatsApp con IA | desde cero (Fastify + React/MUI); libro de comisiones propio en lugar de blnk | L |

## Diligens · construida (17-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/banca-seguros/diligens/repo` · repo privado `codeintimes/diligens`
- Arranque: `make dev` (web http://localhost:5190, API 5191, PostgreSQL 5192, motor Watchman 5193). Demo en otro idioma: `make seed LANG=de`
- Usuario demo: `vicent.garcia@turiaconsultors.es` / `Diligens2026!` (responsable de cumplimiento). Resto de roles en el README.
- Listas oficiales UE, ONU, OFAC y Reino Unido (sin OpenSanctions); PRP con registro propio. F19 simulado, no se envía nada al SEPBLAC.
- Producto y precios: `diligens/PRODUCTO.md` · procedencia y licencias: `diligens/ORIGEN.md` · capturas: `diligens/capturas/`
- **Módulo AMLR (23-oct-2026, Reglamento (UE) 2024/1624, 10-jul-2027):** panel con cuenta atrás, director y responsable de cumplimiento con acta, autoevaluación de riesgo con informe PDF, manual generado, formación anual y compraventas de Promora marcadas en ámbar o rojo con el motivo (efectivo, país de riesgo, sociedad interpuesta). Demo: promotora Terraval, `pilar.gomez@terravalhomes.es` / `Diligens2026!`; antes de grabar `make directo`. Dentro de «Promotora que vende de noche»: 1.500 € de puesta en marcha + 49 €/mes. Normativa en `repo/docs/AMLR.md`.
- **Diligens Monitor (27-oct-2026) ✅ construido**, vigilancia continua de operaciones (AMLR art. 26 y 69, Ley 10/2010, RD 304/2014, Reglamento 2023/1113): ingesta CSV/SFTP/API, 10 reglas sin programar con simulación, puntuación de anomalía explicable, la IA explica cada alerta en una frase (nucleo-ia), bandeja con cuatro ojos, expediente con borrador de comunicación al SEPBLAC y F19, panel con grafo de flujos en vivo y cuenta atrás. Demo: Lonja Pay (la de Resilienza), 4.979 clientes y 6 meses; `ivan.ferrando@lonjapay.demo` / `Diligens2026!` (analista; resto en el README). Arranque `make dev`; antes de grabar `make directo-monitor`. Normativa en `repo/docs/MONITOR.md`, guion en `repo/docs/DEMO-MONITOR.md`. 15.000-25.000 € + 500-900 €/mes.

## Corredia · construida (19-oct-2026)
- Código: `/home/rafa/projects/codeintime/sectores/banca-seguros/corredia/repo` · repo privado `codeintimes/corredia`
- Arranque: `make dev` (web http://localhost:5450, API 5451 con el motor conversacional, PostgreSQL 5452, servicio fiscal 5453, Mailpit 5454). Demo en otro idioma: `make seed LANG=de`. Antes de grabar: `make directo`.
- Usuarios demo (contraseña `corredia2026`): `direccion@corredia.demo` (dirección), `comercial@corredia.demo` (mediador), `admin@corredia.demo` (administración), `colaborador@corredia.demo` (auxiliar externo), `cliente@corredia.demo` (portal). Móvil del cliente para la demo de WhatsApp: http://localhost:5450/#/movil/612345678
- Demo: correduría Llevant Assegurances (València), 800 clientes, 1.500 pólizas de 8 compañías ficticias, ~40 recibos devueltos este mes, ~240 renovaciones a 60 días, 48 siniestros abiertos.
- Qué hace: importación EIAC V07.1 y CSV de compañía con validación y conciliación; recibos devueltos priorizados por cobertura (art. 15 LCS) con aviso por WhatsApp; renovaciones con comparativa de 4 compañías; siniestros 24/7 por WhatsApp y voz (motor conversacional, modo demo sin clave de IA); comisiones en partida doble con liquidaciones conciliadas, factura exenta E1 (núcleo fiscal, VERI*FACTU simulado) y colaboradores con IRPF; IDD (información previa, test de exigencias y necesidades, IPID, idoneidad), formación 25/25/15 h (RD 287/2021), registro DGSFP y DEC; portal del cliente; venta cruzada con IA (nucleo-ia opcional); cinco idiomas.
- Integraciones: **Diligens** hace el KYC de vida y ahorro (se añadieron en Diligens los productos de vida y el tipo de sujeto «correduría»); **motor conversacional** para WhatsApp y voz; **nucleo-ia** para las campañas; **núcleo fiscal** para las facturas.
- Producto y precios: `corredia/PRODUCTO.md` (3.500-12.000 € de implantación + 190-690 €/mes; asistente 24/7 +150 €/mes) · procedencia: `corredia/ORIGEN.md` · capturas: `corredia/capturas/`

## Resilienza (Registro DORA) · construida (21-oct-2026) · edición «DORA completo» (26-oct-2026)
- **DORA completo** (21d): lista nacional de 806 obligadas desde los registros oficiales (EBA, CNMV, ESMA, EIOPA) en la pantalla interna «Prospección nacional» (`pau.climent@resilienza.demo`); presentación por el canal de cada supervisor (XBRL-XML al BdE, Excel por Cifradoc a la CNMV, Telemático 247 a la DGSFP; modo simulado o asistido con número de registro de entrada; `repo/docs/ENVIO.md`); «Corregir con IA» con la cita del contrato; firma de adendas del art. 30 con seguimiento; cuenta atrás a la ventana de marzo; enlace y acceso común con Diligens Monitor. Commits e037951, e9f2220, 3851428. Guion: `repo/docs/DEMO.md`.
- Código: `/home/rafa/projects/codeintime/sectores/banca-seguros/registro-dora/repo` · repo privado `codeintimes/registro-dora`
- Arranque: `make dev` (web http://localhost:5440, API 5441, PostgreSQL 5442, Mailpit 5443). Demo en otro idioma: `make seed LANG=de`. Antes de grabar: `make directo` (incidente grave con la notificación inicial a 3 h 10 min).
- Usuarios demo (contraseña `Resilienza2026!`): Albufera Capital EAF (CNMV, régimen simplificado) `vicenta.ferrer@albuferacapital.demo` (dirección), `jordi.montaner@albuferacapital.demo` (riesgo TIC), `lucia.benlloch@albuferacapital.demo` (cumplimiento), `ramon.escriva@albuferacapital.demo` (auditor); Lonja Pay, entidad de pago (Banco de España) `teresa.alcaniz@lonjapay.demo`, `andres.cuenca@lonjapay.demo`, `marta.peiro@lonjapay.demo`, `elena.guillem@lonjapay.demo`; consultor de las dos `pau.climent@resilienza.demo`.
- Qué hace: inventario de 40 proveedores TIC con cadena de subcontratación, sustituibilidad y salida; registro de información con las 15 plantillas del RE 2024/2956 (taxonomía DORA 4.0 de la EBA), validado con las reglas oficiales de la EBA, del Banco de España y de la CNMV y exportado en xBRL-CSV (validado con Arelle) o en el Excel de la CNMV, envío simulado con justificante; revisión de contratos PDF contra el art. 30 con cita y página y adenda propuesta; incidentes con clasificación RD 2024/1772, cuenta atrás de 4 h / 24 h / 72 h / 1 mes (RD 2025/301) y notificaciones en PDF; marco de riesgo general o simplificado (art. 16) con mapeo ISO 27001 y ENS; pruebas de resiliencia; informe al consejo; cinco idiomas.
- Ámbito comprobado en el DOUE: las corredurías pyme (como las de Corredia) están fuera de DORA (art. 2.3.e); las aseguradoras excluidas de Solvencia II por tamaño también (art. 2.3.b).
- Integraciones: **Diligens** (alta común de la entidad; se añadieron los tipos EAF/ESI, gestora y entidad de pago), **Escritia** (plantilla `adenda_dora_art30`, token `esc_demo_resilienza`), **nucleo-ia** (cliente de demo `cli_resilienza`), **Corredia** (aviso de exención en sus ajustes).
- Producto y precios: `registro-dora/PRODUCTO.md` (4.500-7.500 € de implantación + 1.900-3.900 €/año; primer año 6.400-11.400 €) · procedencia: `registro-dora/ORIGEN.md` · capturas: `registro-dora/capturas/`

Estudio completo (mercado, normativa, líderes y repos) en `investigacion.md`.

## Material comercial
Cuando esté listo: dossier PDF, puntos de dolor y vídeos de cada app, en `/home/rafa/projects/codeintime/sectores/banca-seguros/<app>/comercial/`.
