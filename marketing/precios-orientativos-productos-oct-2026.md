# Precios finales (decisión de Rafa, 4-oct-2026)

En los dossieres va un único precio final por producto, sin horquillas ni tramos. Es el valor típico de las
horquillas de abajo, que quedan como referencia del cálculo (AWS, IA, competencia y fuentes).

| Herramienta | Implantación | Cuota/mes (AWS, copias, monitorización, actualizaciones y soporte) |
|---|---|---|
| Inspecheck | 12.000 € (piloto 2.500 €) | 390 € |
| Inspecheck Auto | 9.000 € (piloto 2.500 €) | 290 € |
| Synchronex | 6.900 € | 290 € |
| Contalia | 1.500 € | 290 € (IA incluida) |
| Sensobox | 9.900 € (prueba 1.500 €) | 290 € |
| Formación | 6.900 € | 290 € |
| Cesto (desarrollo parecido) | 18.000 € | 490 € |
| Portal Doc | 9.900 € | 290 € por clínica |
| Sentia | 4.900 € | 390 € (IA incluida) |
| Llamadas | 4.900 € | 490 € con 1.000 min; minuto extra 0,30 € |
| Cerebro | 6.900 € | 390 € (IA incluida) |
| Advisa | 12.000 € | 490 € |
| Test MiFID | 3.900 € (incluido con Advisa) | 190 € |
| Informe ex post de costes | 4.900 € | 190 € |
| Compilo | 2.900 € + 490 € por modelo de boleta | 190 € |
| Fondia | 6.900 € | 290 € (sin licencia de datos de mercado) |

# Precios orientativos de las 16 herramientas (oct-2026)

**Fecha:** 4-oct-2026 · **Para:** los dossieres comerciales (página de precio) · **Estado:** propuesta para que Rafa decida. Hasta que la apruebe, manda [`precios-oficiales.md`](precios-oficiales.md).

**Precios ya publicados que se respetan tal cual:**
- Contalia: 1.500 € cerrados (750 + 750) y mantenimiento desde 190 €/mes.
- Inspecheck e Inspecheck Auto: piloto de 2.500 €, instalación de 9.000 a 18.000 € y mantenimiento de 290 a 490 €/mes.
- «Sin Excels» (Sensobox): de 5.000 a 15.000 €, prueba de concepto de 1.500 € y mantenimiento desde 190 €/mes.
- Synchronex: desde 190 €/mes.
- Verifactu: 690 € de auditoría y paquetes de 2.900 a 5.900 €.
- Escala de mantenimiento: 190 / 390 / 690 €/mes.

Ninguna cifra de aquí los contradice. Cuando creo que alguno está mal, lo digo en la sección final de dudas, sin cambiarlo.

---

## 1. Tabla resumen

Columnas:
- **Coste AWS + IA/mes:** lo que nos cuesta una instalación típica de un cliente: servidor, base de datos, copias, monitorización, correo, y además IA, voz y telefonía donde las haya. Está calculado abajo, línea a línea.
- **Margen:** cuota mensual dividida entre ese coste (objetivo: 3 veces o más).
- **Competidor:** el precio de referencia, con su fuente en la sección de cada herramienta.

Todo sin IVA.

| Herramienta | Implantación | Cuota/mes (todo incluido) | Coste AWS + IA/mes | Margen | Competidor de referencia y su precio |
|---|---|---|---|---|---|
| Inspecheck | Piloto 2.500 € · instalación 9.000-18.000 € | 290-490 € | ≈ 41 € | ×7 a ×12 | SafetyCulture: 24-29 $/usuario/mes (50 usuarios ≈ 1.200-1.450 $/mes) |
| Inspecheck Auto | Piloto 2.500 € · instalación 9.000-18.000 € | 290-490 € | ≈ 44 € | ×6,6 a ×11 | Autoflow (inspección digital): 350 $/mes por taller; GDTaller y Tallerio: 20-149 €/mes |
| Synchronex | 4.900-12.000 € | 190 / 290 / 390 € | ≈ 60 € | ×3,2 a ×6,5 | Factorial: desde 5,5 €/persona/mes; Sesame: 3,75-7 $/empleado/mes |
| Contalia | 1.500 € cerrados | 190 € (hasta 1.000 facturas/mes) · 290 € (hasta 2.500) · 390 € (hasta 4.000) | 58 / 87 / 115 € | ×3,3 / ×3,4 / ×3,4 | Holded: 29-199 €/mes; Quipu: 30 €/mes (250 lecturas); Rossum: desde 18.000 $/año |
| Sensobox («sin Excels») | Prueba de concepto 1.500 € · proyecto 5.000-15.000 € | 190-390 € | ≈ 37 € | ×5 a ×10 | Odoo: 14,90-27,90 €/usuario/mes; MRPeasy: 49-149 $/usuario/mes |
| Formación (FUNDAE) | 4.900-9.900 € | 290 € (hasta 100 alumnos activos/mes) · 390 € (hasta 300) | 76 / 117 € | ×3,8 / ×3,3 | ProAcademy: 79,90-149 €/mes; Sysprovider (Moodle FUNDAE): 194-324 €/mes |
| Cesto (desarrollo parecido a medida) | 12.000-25.000 € | 390-490 € | ≈ 94 € | ×4,1 a ×5,2 | Haddock: 149-299 €/mes; tspoonlab: 110-250 €/mes |
| Portal Doc | 6.900-12.900 € | 290 € por clínica | ≈ 61 € | ×4,8 | Doctoralia Pro: 89-129 €/mes; DriCloud: 42-497 €/mes (portal incluido desde 92 €) |
| Sentia | 3.900-6.900 € | 390 € (hasta 100 pacientes activos) · 590 € (hasta 300) | 105 / 138 € | ×3,7 / ×4,3 | Eholo: 32,90-79,90 €/mes por profesional; Upheal: 39-99 $/mes |
| Llamadas | Prueba 1.500 € · implantación 3.900-6.900 € | 490 € con 1.000 min; minuto extra a 0,30 € | ≈ 159 € (con 0,12 €/min de voz) | ×3,1 | fonio.ai: 99 €/mes con 1.000 min; Arsys: 45-105 €/mes; Aircall: 725 € por 2.500 min |
| Cerebro | Prueba 1.500 € · implantación 4.900-9.900 € | 390 € (hasta 15 usuarios) · 690 € (hasta 40) | 106 / 166 € | ×3,7 / ×4,2 | Copilot M365: 28,10 €/usuario/mes; Claude Team: 20-25 $/usuario/mes; agencia BECAI: 1.200-2.500 € + 79-399 €/mes |
| Advisa | 9.000-15.000 € | 490 € (hasta 10 asesores) | ≈ 64 € (compartido con los módulos de banca) | ×7,7 | Kwanti: 195-224 $/asesor/mes; Quantalys Pro+: 2.200 €/año |
| Test MiFID | 2.900-4.900 € (incluido si va con Advisa) | 190 € (0 € si va con Advisa) | ≈ 23 € | ×8 | Nitrogen Risk Center: 199 $/mes; FinaMetrica: 495 AUD/asesor/año |
| Informe ex post de costes | 3.900-6.900 € | 190-290 € (incluido si va con Advisa) | ≈ 23 € | ×8 a ×12 | Kurtosys, FE fundinfo, Fundsquare: no publican precio |
| Compilo | 2.900 € + 490 € por modelo de boleta | 190 € | ≈ 23 € | ×8 | Signaturit: 35-57 €/usuario/mes; Docusign: 23-38 €/usuario/mes |
| Fondia | 4.900-9.900 € | 290 € (los datos de mercado los contrata la entidad) | ≈ 40 € | ×7 | EODHD: 0-99,99 €/mes; Twelve Data: 79-999 $/mes; Morningstar: no publica |

---

## 2. Cómo se ha calculado

### 2.1 La instalación tipo en AWS

Cada cliente tiene su propia instalación, en su propia cuenta de AWS o en una cuenta nuestra dedicada a él. Va en la región de Irlanda (`eu-west-1`), o en la de Madrid (`eu-south-2`) si el cliente quiere los datos en España: el precio de las instancias que usamos es el mismo en las dos.

Todos los precios son de lista, bajo demanda (sin reservas), a 730 horas al mes. Tipo de cambio: 1 € = 1,1225 $ ([BCE, 2-oct-2026](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html)).

| Partida | Precio unitario (Irlanda) | Fuente |
|---|---|---|
| Servidor EC2 t4g.small (2 GB) / t4g.medium (4 GB) / t4g.large (8 GB) | 0,0184 / 0,0368 / 0,0736 $/h → 13,43 / 26,86 / 53,73 $/mes | Lista de precios de AWS ([EC2 bajo demanda](https://aws.amazon.com/ec2/pricing/on-demand/)), leída en la API pública de precios el 4-oct-2026 |
| Disco gp3 | 0,088 $/GB-mes | API de precios de AWS, archivo EC2 `eu-west-1` («$0.088 per GB-month of General Purpose (gp3) provisioned storage - EU (Ireland)») |
| Copias del disco (snapshots diarios, 14 días) | 0,05 $/GB-mes | Mismo archivo («$0.05 per GB-Month of snapshot data stored - EU (Ireland)») |
| Base de datos gestionada RDS db.t4g.small / db.t4g.medium (PostgreSQL o MySQL) | 0,035 / 0,069 $/h → 25,55 / 50,37 $/mes | API de precios de AWS, archivo RDS `eu-west-1` ([RDS PostgreSQL](https://aws.amazon.com/rds/postgresql/pricing/)) |
| Disco de RDS | 0,127 $/GB-mes | Mismo archivo («$0.127 per GB-month of provisioned gp2 storage running PostgreSQL») |
| IP pública fija | 0,005 $/h → 3,65 $/mes | [VPC pricing](https://aws.amazon.com/vpc/pricing/) («Hourly charge for In-use Public IPv4 Address $0.005») |
| S3 (ficheros, fotos y copias de la base de datos) | 0,023 $/GB-mes | API de precios de AWS, S3 `eu-west-1` («$0.023 per GB - first 50 TB») |
| Dominio en Route 53 | 0,50 $/zona/mes | [Route 53 pricing](https://aws.amazon.com/route53/pricing/) |
| Monitorización CloudWatch | 0,10 $ por alarma; 0,57 $/GB de logs | API de precios de AWS, CloudWatch `eu-west-1` |
| Correo SES | 0,10 $ por cada 1.000 correos | [SES pricing](https://aws.amazon.com/ses/pricing/) |
| Vídeo por CloudFront (Europa) | 0,085 $/GB, con 100 GB gratis al mes; o el plan plano Pro de 15 $/mes | API de precios de CloudFront y [CloudFront pricing](https://aws.amazon.com/cloudfront/pricing/) |
| Certificado SSL (ACM) | Gratis | [ACM pricing](https://aws.amazon.com/certificate-manager/pricing/) |

**Las dos configuraciones de base:**
- **Pequeña** (base de datos en el propio servidor, con copia diaria a S3): t4g.medium, 50 GB de disco, snapshots, IP, 80 GB en S3, dominio, 10 alarmas y 2 GB de logs, correo. Total **43,9 $ ≈ 39 €/mes**.
- **Con base de datos gestionada** (RDS, recomendable para datos de salud, de personal o financieros): t4g.medium más db.t4g.small. Total **68,8 $ ≈ 61 €/mes**.

Las bases MongoDB (Inspecheck, Sensobox y banca) van en el propio servidor, porque la versión gestionada de AWS (DocumentDB) duplica el coste. Su copia es un snapshot diario más un `mongodump` diario a S3.

**Lo que no está incluido:** entorno de preproducción por cliente y alta disponibilidad (dos zonas). Si un cliente los pide, el coste de AWS se duplica o casi, y va a presupuesto.

### 2.2 IA, voz y telefonía

| Partida | Precio | Fuente |
|---|---|---|
| Claude Haiku 4.5 | 1 $ / 5 $ por millón de tokens (entrada / salida) | [Precios de Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), consultado el 4-oct-2026 |
| Claude Sonnet 5.5 | 2 $ / 10 $ por millón de tokens | Misma página |
| Recargo por endpoint regional (datos procesados en la UE) en Bedrock | +10 % | Misma página: «Regional and multi-region endpoints include a 10% premium over global endpoints» |
| Amazon Textract AnalyzeExpense (lectura de facturas) | 0,01 $ por página | API de precios de AWS, Textract `eu-west-1` («$0.01 per Pages for SyncExpensePagesProcessed in EU (Ireland)») |
| Voz IA y telefonía | Ver la sección de Llamadas | |

Para datos de salud, de personal y financieros se usa siempre **Claude en Bedrock con endpoint regional europeo**, con el 10 % de recargo incluido en los cálculos: los datos no salen de la UE ni se usan para entrenar.

### 2.3 Qué paga la cuota mensual

La cuota es un solo precio con todo dentro. Por dentro se reparte así:

1. **Alojamiento en AWS:** servidor, base de datos, disco y almacenamiento, IP y dominio, certificado SSL y correo. Es el coste calculado en cada sección.
2. **Copias y recuperación:** snapshot diario del disco, copia diaria de la base de datos a S3 con 14-30 días de retención, y una prueba de restauración al trimestre.
3. **Monitorización:** alarmas de caída, disco, memoria y errores, con aviso al equipo técnico.
4. **Actualizaciones:** parches de seguridad del sistema y de las librerías, renovación de certificados, y cambios de versión de Android/iOS donde haya app.
5. **Soporte:** dudas y errores por correo o teléfono en horario laboral. La corrección de errores está incluida. Los cambios y funciones nuevas se presupuestan aparte a la tarifa de 75 €/h senior o 55 €/h middle (precios oficiales).
6. **IA, voz y telefonía:** el consumo hasta el volumen que dice cada tramo.

**Sin permanencia:** se avisa con un mes de antelación. Si el cliente se va, se le entrega la base de datos y los ficheros. El código del producto no se entrega, salvo que se pacte.

**Horas de soporte incluidas al mes:**

| Cuota | Horas incluidas |
|---|---|
| 190 € | 1 h |
| 290 € | 2 h |
| 390 € | 3 h |
| 490 € | 4 h |
| 690 € | 6 h |

Con estas horas, el margen real después de las horas de Christian sigue siendo de 2 a 3 veces el coste directo.

### 2.4 El mercado del desarrollo a medida en España (para defender las implantaciones)

**Tarifas por hora y rangos de proyecto:**
- **Duotach**, agencia, 2026:
  - Estudios pequeños: 60-120 €/h.
  - Grandes consultoras: 150-350 €/h.
  - Software a medida: 5.000-100.000 € o más.
  - CRM a medida: 15.000-35.000 €.
  - Mantenimiento: 200-800 €/mes.
  - [duotach.com/blog/software-a-medida-madrid-barcelona](https://duotach.com/blog/software-a-medida-madrid-barcelona) (leído en la página).
- **Asest**, ERP para pymes: de 6.000 a 200.000 €; «en el 70 % de los casos, entre 12.000 y 50.000 €» — [asest.es](https://asest.es/story/cuanto-cuesta-un-erp-para-pymes/) (leído en la página).
- **Clutch**, desarrolladores en España: la mayoría de las empresas destacadas está en 25-49 $/h, y una franja en 50-99 $/h — [clutch.co/es/developers](https://clutch.co/es/developers) (leído en la página).
- **App móvil a medida:** de 10.000 a 120.000 €; MVP de 15.000 a 35.000 € — [devtechnosys.com](https://devtechnosys.com/insights/app-development-cost/spain/) (blog, no verificado).

**Nuestra tarifa:** 75 €/h a cliente final (precios oficiales). Está en la franja baja de los estudios pequeños, así que una implantación de 9.000 € equivale a unas 120 horas.

**Compras públicas parecidas** (datos de la Plataforma de Contratación recogidos por agregadores):

| Contrato | Adjudicación | Fuente |
|---|---|---|
| Control horario, Ayuntamiento de Picanya | 6.800 € (jun-2025) | [Gobierto](https://contratos.gobierto.es/licitaciones/4641061) |
| Control horario y permisos, Ajuntament del Real de Gandia | 7.095 € sin IVA, 4 años (jun-2026) | [alicitar.es](https://www.alicitar.es/licitacion/9290160/) |
| Sistema integral de RRHH, Ajuntament de Premià de Dalt | 89.412,50 € (jul-2026) | [Gobierto](https://contratos.gobierto.es/licitaciones/5152024) |
| Aula virtual y plataforma de teleformación, Ministerio de Agricultura (expediente 2025/0000056) | 34.500 €, a Mainjobs (feb-2026) | [BOE-B-2026-8441](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-8441) (leído en el BOE) |

---

## 3. Herramienta por herramienta

### 3.1 Inspecheck

**Stack** (`projects/construccion/inspecheck`): NestJS + Angular 20 + MongoDB. Las fotos de las inspecciones van a S3. No usa IA.

**Coste AWS al mes** (cliente típico: 30-80 usuarios, 1-3 centros, unas 2.000 inspecciones al mes con 5 fotos cada una, que suman unos 5 GB al mes):

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (API + web + MongoDB) | 26,86 |
| Disco 50 GB + snapshots | 8,15 |
| IP pública | 3,65 |
| S3 150 GB (fotos de un año + copias de Mongo) | 3,95 |
| Dominio, CloudWatch y correo | 2,94 |
| **Total** | **45,6 $ ≈ 41 €** |

**Competencia** (precios por usuario y mes):
- **SafetyCulture**, ahora «Mitti by SafetyCulture»: Premium a 24 $ pagando al año o 29 $ pagando al mes. Enterprise a presupuesto. — [mitti.com/pricing](https://mitti.com/pricing) (leído en la página el 4-oct-2026).
- **GoAudits**: Starter 10 $ y Enterprise 30 $, con facturación anual. — [goaudits.com/pricing](https://goaudits.com/pricing/) (leído en la página).
- **Lumiform**: no publica precio; todo es a presupuesto. — [lumiformapp.com/es/precios](https://lumiformapp.com/es/precios).
- **iAuditoria** (español): 60 / 300 / 900 €/mes. — [Capterra](https://www.capterra.es/software/1023792/iauditoria) (tercero, no verificado).
- **App de inspecciones a medida:** no he encontrado ninguna licitación con importe publicado.

**Razonamiento:**
- Con 50 inspectores, SafetyCulture cuesta 1.200-1.450 $ al mes: entre 15.000 y 17.000 € al año.
- Inspecheck, con instalación de 13.500 € (mitad de la horquilla) y 390 €/mes, suma 18.180 € el primer año y 4.680 € los siguientes. A tres años sale por 22.860 €, frente a unos 46.000-52.000 € de SafetyCulture.
- Además, el catálogo de defectos es el suyo, los datos quedan en su servidor y no hay licencia por usuario.
- Por debajo de unos 15 usuarios, la app de catálogo sale más barata y hay que decirlo.
- Los precios publicados se mantienen: margen de 7 a 12 veces.

**Para pegar en el dossier:**
> **Piloto:** 2.500 € cerrados. Un centro o una línea durante cuatro semanas, con sus defectos reales.
> **Instalación completa:** de 9.000 a 18.000 €, según centros y usuarios. Sin licencias por usuario.
> **Cuota mensual:** de 290 a 490 €. Incluye el servidor propio en la nube, las copias diarias, la vigilancia del sistema, las actualizaciones y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.2 Inspecheck Auto

**Stack** (`projects/automocion/aktrion/arrowauto`): NestJS + MongoDB + Redis con BullMQ (un worker). Fotos y vídeos a S3. En Aktrion corre en App Runner + ElastiCache; para un cliente se monta en un solo servidor.

**Coste AWS al mes** (un concesionario o una red de 2-3 talleres, unas 400 entradas al mes con fotos y vídeo corto):

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (API + worker + Redis + MongoDB) | 26,86 |
| Disco 50 GB + snapshots | 8,15 |
| IP pública | 3,65 |
| S3 300 GB (vídeos y fotos de un año) | 7,40 |
| Dominio, CloudWatch y correo | 2,94 |
| Salida de vídeos al cliente final (unos 20 GB al mes, dentro de los 100 GB gratuitos) | 0 |
| **Total** | **49 $ ≈ 44 €** |

**Competencia:**
- **GDTaller:** 19,90 / 39,90 / 59,90 €/mes. — [gdtaller.com](https://gdtaller.com/) (leído en la página).
- **Programa Taller:** 55,30 / 69,30 / 90,30 €/mes. — [programa-taller.es/precios](https://www.programa-taller.es/precios/) (leído en la página).
- **Tallerio:** 29 / 69 / 149 €/mes, IVA incluido. — [tallerio.app/precios](https://tallerio.app/precios) (leído en la página).
- **ConexAuto:** CORE a 49 €/mes; el plan con agente de voz IA, a presupuesto. — [conexauto.es/precios](https://www.conexauto.es/precios) (leído en la página).
- **Autoflow** (EE. UU.), la referencia en inspección digital con vídeo: 249,99 / 349,99 / 429,99 $/mes por taller. — [autoflow.com/pricing](https://autoflow.com/pricing/) (leído en la página).
- **CitNOW y GT Motive:** no publican precio.

**Razonamiento:**
- Para un taller independiente de 3-5 mecánicos, el software de catálogo cuesta de 20 a 150 €/mes, y nuestra instalación de 9.000 € no tiene sentido. No es nuestro cliente.
- Sí lo es el concesionario o la red de talleres: ahí la inspección digital de referencia (Autoflow) cuesta 350 $ por taller y mes.
  - Con 3 talleres, unos 1.050 $/mes, más el programa de gestión.
  - Inspecheck Auto, con 290-490 €/mes para todos los talleres, se defiende con la integración en su proceso y su marca.
- Se mantienen los precios publicados: margen de 6,6 a 11 veces.

**Para pegar en el dossier:**
> **Piloto:** 2.500 € cerrados. Un taller durante cuatro semanas, con sus coches reales.
> **Instalación completa:** de 9.000 a 18.000 €, según talleres y usuarios. Sin licencias por mecánico.
> **Cuota mensual:** de 290 a 490 €. Incluye el servidor propio en la nube, el almacenamiento de fotos y vídeos, las copias diarias, las actualizaciones y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.3 Synchronex (RRHH y fichajes)

**Stack** (`projects/automocion/aktrion/rrhh`): API Hono + web SPA + MySQL + almacenamiento de documentos tipo S3 (MinIO en local, S3 en AWS). No usa IA.

**Coste AWS al mes** (50-150 trabajadores):

| Partida | $/mes |
|---|---|
| EC2 t4g.medium | 26,86 |
| RDS MySQL db.t4g.small + 20 GB (datos de personal: base gestionada, cifrada, con copias automáticas) | 28,09 |
| Disco 30 GB + snapshots | 4,89 |
| IP pública | 3,65 |
| S3 30 GB (expedientes, nóminas en PDF, justificantes) | 1,19 |
| Dominio, CloudWatch y correo | 2,94 |
| **Total** | **67,6 $ ≈ 60 €** |

**Competencia:**
- **Factorial:** «desde 5,5 €/mes por persona»; el resto, a presupuesto. — [factorial.es/pricing](https://factorial.es/pricing) (leído en la página). Según el comparador controlhorario.com, el plan Starter sale a unos 6,10 €/empleado con un mínimo de 115,90 €/mes (tercero, no verificado).
- **Sesame HR:** 3,75 / 4,25 / 6,25 / 7,00 $/empleado/mes, con un mínimo de 15 empleados. — [sesamehr.com/pricing](https://www.sesamehr.com/pricing/) (leído en la página, web internacional en USD).
- **Woffu:** Lite desde 1,50 €/usuario/mes (hasta 10 empleados); los demás planes, a presupuesto. — [woffu.com/es/precios](https://www.woffu.com/es/precios) (leído en la página).
- **Bizneo, Kenjo y a3:** no publican precio en su web.
- **Compras públicas:** control horario adjudicado por 6.800 € (Picanya) y por 7.095 € a 4 años (Real de Gandia); RRHH integral por 89.412,50 € (Premià de Dalt). Fuentes en el apartado 2.4.

**Razonamiento:**
- Con 100 trabajadores, Factorial o Sesame cuestan de 450 a 650 €/mes: entre 16.000 y 23.000 € a tres años.
- Synchronex, con 6.900 € de implantación y 290 €/mes, suma 17.340 € a tres años. Está a la par, y adaptado a su convenio, sus turnos y sus partes.
- Con 30 trabajadores el SaaS sale más barato (unos 180 €/mes). Ahí solo compensa si el convenio o los turnos no le encajan, que es el argumento que ya está en el «Cómo vender».
- La horquilla de implantación, 4.900-12.000 €, está entre el control horario municipal (unos 7.000 €) y la suite completa (89.000 €).
- La cuota parte de los 190 € ya publicados y sube por tamaño.

**Para pegar en el dossier:**
> **Implantación:** de 4.900 a 12.000 €, según centros, turnos, convenio y conexión con la nómina o la asesoría. Precio cerrado en 48 horas.
> **Cuota mensual:** 190 € hasta 50 trabajadores, 290 € hasta 150 y 390 € hasta 300. Incluye el servidor propio en la nube, la base de datos con copias diarias, las actualizaciones legales y el soporte. Sin permanencia y sin precio por trabajador.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.4 Contalia (facturas con IA → A3)

**Stack** (`projects/contabilidad/aqo`): API + web + 6 workers (correo IMAP, OCR, sincronización con A3, alertas, copia al NAS), PostgreSQL con pgvector y Redis. La lectura es **Textract AnalyzeExpense + Claude Haiku 4.5 en Bedrock**.

La instalación de producción de Aqo (Terraform en `infra/`) es mucho más pesada de lo que necesita un cliente nuevo:
- ECS Fargate con 6 servicios, balanceador, NAT, 5 endpoints de VPC, RDS db.t4g.small y ElastiCache.
- Calculo que cuesta **unos 200-230 €/mes** solo de AWS: Fargate a 0,04048 $/vCPU-h y 0,004445 $/GB-h, endpoints a 0,011 $/h cada uno y por zona, más el balanceador y el NAT.
- Para un cliente nuevo se monta todo en un servidor.

**Coste AWS al mes (instalación en un servidor):**

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (API, workers, PostgreSQL y Redis) | 26,86 |
| Disco 50 GB + snapshots | 8,15 |
| IP pública | 3,65 |
| S3 100 GB (facturas originales y copias) | 2,80 |
| Dominio, CloudWatch y correo | 3,04 |
| **Subtotal AWS** | **44,5 $ ≈ 40 €** |

**Coste de IA por factura** (suposición: 1,5 páginas por factura; Haiku recibe unos 3.000 tokens y devuelve unos 500):
- Textract: 1,5 páginas × 0,01 $ = 0,015 $.
- Haiku en Bedrock UE: 3.000 × 1,10 $/M + 500 × 5,50 $/M = 0,006 $.
- **Total: 0,021 $ ≈ 0,019 € por factura.**

| Volumen al mes | IA | AWS + IA | Cuota | Margen |
|---|---|---|---|---|
| 1.000 facturas | 19 € | 58 € | 190 € | ×3,3 |
| 2.500 facturas | 47 € | 87 € | 290 € | ×3,4 |
| 4.000 facturas | 75 € | 115 € | 390 € | ×3,4 |

**Competencia:**
- **Holded:** Plus 15 €/mes (250 facturas al año), Básico 29 € (1.000), Estándar 59 € (3.000), Avanzado 99 € (10.000), Premium 199 € (ilimitadas). — [holded.com/es/precios](https://www.holded.com/es/precios) (leído en la página).
- **Quipu:** Starter 17 €/mes (30 lecturas al mes), Solution 30 € (250), Premium 59 € (350); 50 lecturas extra por 10 €. — [getquipu.com/es/plan-de-precios](https://getquipu.com/es/plan-de-precios) (leído en la página).
- **Inmatic** (español, exporta a A3): de unos 599 €/año (unos 0,12 €/documento) a 7.299 €/año (unos 0,073 €/documento), con permanencia de 12 meses. — [copilotgestoria.com](https://copilotgestoria.com/blog/inmatic-precios-opiniones-2026-cuanto-cuesta-contabilizar-cada-factura-alternativas) (tercero, no verificado).
- **Rossum:** Starter desde 18.000 $/año. — [rossum.ai/pricing](https://rossum.ai/pricing/) (leído en la página).
- **Nanonets:** 100 $/mes por 100 créditos; menos de 2 $ por factura de principio a fin. — [nanonets.com/pricing](https://nanonets.com/pricing) (leído en la página).
- **a3 / Wolters Kluwer y Biloop:** no publican precio.

**Razonamiento:**
- Holded y Quipu leen la factura dentro de su propio programa de contabilidad.
- Contalia hace otras cosas:
  - recoge la factura de donde llegue (correo, WhatsApp, papel);
  - comprueba que los importes cuadran y que no esté duplicada;
  - la deja en el A3 que ya usa el cliente o su gestoría.
- El competidor directo es Inmatic: con 1.000 facturas al mes (12.000 al año), está entre 900 y 1.400 €/año más permanencia.
- Contalia, con 1.500 € y 190 €/mes, cuesta más el primer año. A cambio:
  - va instalada en su servidor;
  - está adaptada a sus reglas;
  - no tiene permanencia;
  - la cuota incluye el soporte.
- Se mantiene el precio cerrado de 1.500 €. La cuota de 190 € solo aguanta el margen de 3 veces hasta unas 1.000 facturas al mes: por eso los tramos.

**Para pegar en el dossier:**
> **Puesta en marcha:** 1.500 € cerrados, funcionando en dos semanas: 750 € al empezar y 750 € al entregar.
> **Cuota mensual:** 190 € hasta 1.000 facturas al mes, 290 € hasta 2.500 y 390 € hasta 4.000. Incluye la lectura con IA, el servidor propio en la nube, las copias diarias, la conexión con A3 y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.5 Sensobox («tu negocio sin Excels»)

**Stack** (`projects/erp/sensobox`): backend Node con MongoDB y OCR con Tesseract en EC2 (el despliegue actual usa una t3.micro); frontend en S3 + CloudFront. No usa IA de pago.

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (API + MongoDB) | 26,86 |
| Disco 40 GB + snapshots | 6,52 |
| IP pública | 3,65 |
| S3 50 GB + CloudFront (dentro de la capa gratuita) | 1,65 |
| Dominio, CloudWatch y correo | 2,94 |
| **Total** | **41,6 $ ≈ 37 €** |

**Competencia:**
- **Odoo** (fabricación incluida en el plan con todas las apps): Estándar 14,90 €/usuario/mes pagando al año, Personalizado 27,90 €. — [odoo.com/es_ES/pricing](https://www.odoo.com/es_ES/pricing) (leído en la página). La implantación con un partner va aparte y no tiene precio publicado.
- **Holded Fabricación:** complemento de 25 €/mes sobre el plan base. — [holded.com/es/precios](https://www.holded.com/es/precios) (leído en la página).
- **MRPeasy:** 49-149 $/usuario/mes. — [mrpeasy.com/es/precios](https://www.mrpeasy.com/es/precios/) (leído en la página).
- **Katana MRP:** desde 299 $/mes más el módulo de fabricación de 199 $/mes; puesta en marcha de 2.000 $. — [katanamrp.com/pricing](https://katanamrp.com/pricing/) (leído en la página).
- **ERP para pymes, a medida o implantado:** en el 70 % de los casos, de 12.000 a 50.000 € (Asest; ver el apartado 2.4).

**Razonamiento:**
- Con 15 usuarios, Odoo cuesta unos 225-420 €/mes más la implantación del partner.
- Nuestro proyecto de 5.000-15.000 € está por debajo del rango habitual de un ERP para pymes (12.000-50.000 €), porque se empieza por un proceso y no por todo el ERP.
- Se mantienen los precios publicados.

**Para pegar en el dossier:**
> **Prueba de concepto:** 1.500 € cerrados, dos semanas sobre un proceso real.
> **Proyecto:** entre 5.000 y 15.000 €, por fases y empezando por lo que más duele, con precio cerrado antes de empezar.
> **Cuota mensual:** de 190 a 390 €, según el tamaño. Incluye el servidor propio en la nube, las copias diarias, las actualizaciones y el soporte. Sin permanencia y sin licencias por usuario.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.6 Formación (teleformación FUNDAE)

**Stack** (`projects/formacion/conectian-formacion`): API + web, PostgreSQL, vídeo en HLS y pagos con Stripe. La comisión de Stripe va en la cuenta del cliente, no en la nuestra.

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.medium | 26,86 |
| RDS PostgreSQL db.t4g.small + 20 GB | 28,09 |
| Disco 40 GB + snapshots | 6,52 |
| IP pública | 3,65 |
| S3 80 GB (unas 90 horas de vídeo a 720p, más las copias) | 2,34 |
| Dominio, CloudWatch y correo | 2,94 |
| **Base** | **70,4 $ ≈ 63 €** |
| Emisión del vídeo con 100 alumnos activos × 6 h × 0,45 GB/h = 270 GB (170 GB de pago a 0,085 $) | 14,45 $ ≈ 13 € → **total ≈ 76 €** |
| Emisión del vídeo con 300 alumnos activos: 810 GB (710 GB de pago) | 60,35 $ ≈ 54 € → **total ≈ 117 €** |

Con el plan plano CloudFront Pro (15 $/mes, 50 TB incluidos según su web) el vídeo saldría por 15 $ en los dos casos. Lo dejo calculado a precio por GB para ir sobre seguro.

**Competencia:**
- **ProAcademy** (español, con módulo FUNDAE): 79,90 €/mes hasta 50 alumnos y 149 €/mes hasta 100. — [proacademy.app](https://proacademy.app/) (leído en la página).
- **Sysprovider** (Moodle dedicado para FUNDAE/SEPE): unos 194 / 255 / 324 €/mes, con una implantación de referencia de unos 700 €. — [sysprovider.es](https://www.sysprovider.es/blog/hosting-moodle-fundae-vps-formacion-bonificada/) (leído en la página).
- **evolCampus:** 70-450 €/mes de 50 a 500 alumnos. — [bit4learn.com](https://bit4learn.com/es/lms/evolcampus/) (tercero, no verificado).
- **MoodleCloud:** de 150 a 1.850 €/año, sin módulo FUNDAE. — [moodlecloud.com](https://www.moodlecloud.com/standard-plans/) (leído en la página).
- **Compra pública:** aula virtual y plataforma de teleformación del Ministerio de Agricultura, adjudicada por 34.500 € ([BOE-B-2026-8441](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-8441)).

**Razonamiento:**
- Una academia pequeña tiene alternativas de 80-150 €/mes. No es nuestro cliente.
- Sí lo son:
  - la academia o asociación que quiere su propia plataforma con su marca, su dominio, su cobro con Stripe y el pack documental adaptado a su gestoría;
  - la que ya paga 200-450 €/mes y está atada a la plataforma de otro.
- La implantación de 4.900-9.900 € incluye terminar lo que hoy falta: la matrícula por la propia empresa y el pago real (ver los avisos del LEEME).
- Queda muy por debajo de los 34.500 € de la licitación del Ministerio.

**Para pegar en el dossier:**
> **Implantación:** de 4.900 a 9.900 €. Plataforma con su marca y su dominio, sus cursos cargados, cobro online en su propia cuenta y el pack documental de FUNDAE para la gestoría.
> **Cuota mensual:** 290 € hasta 100 alumnos activos al mes y 390 € hasta 300. Incluye el servidor propio, la emisión del vídeo, las copias diarias, las actualizaciones y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.7 Cesto (se vende un desarrollo parecido, no Cesto)

Cesto es la app de un cliente (Patrick Holm). Este precio es para **un desarrollo a medida parecido**, por ejemplo para un distribuidor que recibe pedidos de restaurantes por WhatsApp y teléfono.

**Stack de referencia** (`projects/retail/cesto-ai/codigo`): backend + frontend + servicio de IA en Python (FastAPI, scikit-learn, Groq), PostgreSQL y Redis.

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.large (backend, frontend, servicio de IA y Redis) | 53,73 |
| RDS PostgreSQL db.t4g.small + 20 GB | 28,09 |
| Disco 60 GB + snapshots | 9,78 |
| IP pública | 3,65 |
| S3, dominio, CloudWatch y correo | 4,59 |
| **Subtotal AWS** | **99,8 $ ≈ 89 €** |
| IA (previsión de pedidos y sugerencias; volumen bajo) | unos 5 € |
| **Total** | **≈ 94 €** |

**Competencia:**
- **Haddock:** All in One 299 €/mes; Fina 149 €/mes. — [haddock.app/precios](https://haddock.app/precios) (leído en la página).
- **tspoonlab:** 110-250 €/mes. — [tspoonlab.com/hoteles](https://www.tspoonlab.com/hoteles/) (leído en la página).
- **Choco:** gratis para el restaurante; al distribuidor le cobra una cuota a medida más una implantación, sin precio publicado. — [choco.com/es](https://choco.com/es).
- **Software a medida de tamaño CRM:** 15.000-35.000 € (Duotach; ver el apartado 2.4).

**Razonamiento:**
- El distribuidor que quiere su propio portal de pedidos con su catálogo y sus precios por cliente no lo encuentra de catálogo (Choco no publica precio).
- Un desarrollo así, de 12.000 a 25.000 €, está dentro del rango de un CRM a medida en España.

**Para pegar en el dossier:**
> **Desarrollo a medida:** de 12.000 a 25.000 €, por fases y con precio cerrado antes de empezar. Lo que ves en Cesto lo construimos para tu negocio, con tu catálogo, tus precios y tus clientes.
> **Cuota mensual:** de 390 a 490 €. Incluye el servidor propio en la nube, la base de datos con copias diarias, las actualizaciones y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.8 Portal Doc (portal del paciente)

**Stack** (`projects/salud/portal-doc/repo`):
- API NestJS 11 (hoy guarda los datos en un JSON; hay que pasarla a PostgreSQL y eso entra en la implantación).
- Web de la clínica en Angular 20.
- App del paciente en Ionic/Capacitor para iOS y Android.
- Los avisos al móvil van por Firebase Cloud Messaging, que es gratis.

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (API + web) | 26,86 |
| RDS PostgreSQL db.t4g.small + 20 GB (datos de salud: base gestionada, cifrada, con copias automáticas) | 28,09 |
| Disco 30 GB + snapshots | 4,89 |
| IP pública | 3,65 |
| S3 50 GB (documentos del paciente y copias) | 1,65 |
| Dominio, CloudWatch y correo (5.000 avisos al mes) | 3,24 |
| **Total** | **68,4 $ ≈ 61 €** |

Las cuentas de desarrollador de Apple (99 $ al año) y de Google Play (25 $, pago único) van a nombre de la clínica: la app se publica con su marca.

**Competencia** (programas de gestión de clínica que incluyen portal o app del paciente):
- **Doctoralia Pro:** 89 / 109 / 129 €/mes, pagando al año. — [pro.doctoralia.es/precios](https://pro.doctoralia.es/precios) (leído en la página).
- **DriCloud:** de 42 €/mes (1 profesional) a 497 €/mes (31-50 usuarios). El portal del paciente está incluido desde el plan Solo, de 92 €/mes. — [dricloud.com/precios](https://dricloud.com/precios/) (leído en la página).
- **Flowww** (estética): licencia de 59 a 249 €/mes, más 40 €/mes por la app para el cliente y 20 €/mes por el portal web. — [flowww.es/precios](https://www.flowww.es/precios) (leído en la página).
- **Nubimed:** de 27,40 a 50,10 €/mes. — [nubimed.com/precios](https://www.nubimed.com/precios/) (leído en la página).
- **Clinic Cloud y Gesden:** no publican precio.
- **App móvil a medida en España:** MVP de 15.000 a 35.000 € ([devtechnosys](https://devtechnosys.com/insights/app-development-cost/spain/), blog, no verificado).

**Razonamiento:**
- Portal Doc no compite con el programa de gestión de la clínica: es la capa que ve el paciente, con la marca de la clínica en las tiendas de apps.
- El portal genérico de Doctoralia o DriCloud está dentro de su programa: no lleva la marca de la clínica ni sigue sus recorridos por tratamiento (fertilidad, cirugía, ortodoncia).
- Nuestro cliente es la clínica mediana o el grupo con tratamientos largos, no la consulta de un solo médico.
- La implantación de 6.900-12.900 € incluye publicar dos apps y montar sus recorridos. Está muy por debajo de una app a medida (15.000-35.000 €) porque la base ya está hecha.

**Para pegar en el dossier:**
> **Implantación:** de 6.900 a 12.900 €. La app del paciente con la marca de la clínica en App Store y Google Play, el panel web y sus tratamientos montados como recorridos.
> **Cuota mensual:** 290 € por clínica. Incluye el servidor propio en la nube, la base de datos cifrada con copias diarias, los avisos al móvil, las actualizaciones de la app con cada versión de iPhone y Android, y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.9 Sentia (acompañamiento psicológico con IA entre sesiones)

**Stack** (`projects/salud/sentia`): FastAPI con PostgreSQL, Redis, Neo4j, ChromaDB y workers Celery. Hoy usa Groq como modelo de lenguaje y tiene soporte para Anthropic y OpenAI. Para datos de salud mental se calcula con **Claude Haiku 4.5 en Bedrock con endpoint europeo** (1,10 $ / 5,50 $ por millón de tokens).

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.large (API, Celery, Redis, Neo4j y ChromaDB necesitan 8 GB) | 53,73 |
| RDS PostgreSQL db.t4g.small + 20 GB | 28,09 |
| Disco 60 GB + snapshots | 9,78 |
| IP pública | 3,65 |
| S3, dominio, CloudWatch y correo | 3,90 |
| **Subtotal AWS** | **99,1 $ ≈ 88 €** |

**Coste de IA** (suposición: cada paciente activo escribe 20 mensajes al mes de unos 4.000 tokens de entrada con el historial y 300 de salida, más 4 resúmenes para la psicóloga de 10.000 y 1.000 tokens):
- **40 pacientes activos:** 7,5 $ ≈ 7 €/mes.
- **100 pacientes:** ≈ 17 €.
- **300 pacientes:** ≈ 50 €.

| Tramo | Coste AWS + IA | Cuota | Margen |
|---|---|---|---|
| Hasta 100 pacientes activos | 105 € | 390 € | ×3,7 |
| Hasta 300 pacientes activos | 138 € | 590 € | ×4,3 |

**Competencia:**
- **Eholo** (España): 32,90 / 54,90 / 79,90 €/mes por profesional, con 20 €/mes por cada profesional extra. La IA y la transcripción solo van en el plan Premium. — [eholo.health](https://eholo.health/en/eholo-software-pricing) (leído en la página).
- **Upheal:** notas con IA a 39 $/mes; EHR Pro a 99 $/mes. — [upheal.io/pricing](https://www.upheal.io/pricing) (leído en la página).
- **Mentalyc:** de 14,99 a 119,99 $/mes por profesional. — [mentalyc.com/pricing](https://www.mentalyc.com/pricing) (leído en la página).
- **PsicoReg** (España; app del paciente con autorregistros entre sesiones, el competidor más parecido): no pude leer su precio.

**Razonamiento:**
- Las herramientas de catálogo son para la psicóloga: notas y agenda.
- Sentia acompaña al paciente entre sesiones y le da a la psicóloga un resumen. Tiene sentido en un centro con varios profesionales, en una mutua o en un servicio de atención al empleado, con los datos en su propio servidor en Europa.
- Para una psicóloga sola, Eholo a 30-80 €/mes es más razonable, y hay que decirlo.

**Para pegar en el dossier:**
> **Implantación:** de 3.900 a 6.900 €, con su marca, sus profesionales y sus contenidos de apoyo cargados.
> **Cuota mensual:** 390 € hasta 100 pacientes activos y 590 € hasta 300. Incluye la IA, el servidor propio en Europa, la base de datos cifrada con copias diarias, las actualizaciones y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.10 Llamadas (recepcionista telefónica con IA para clínicas)

**Stack** (`projects/salud/llamadas`):
- Panel Next.js 16 con Convex (base de datos y funciones) y Clerk para el acceso (gratis hasta 10.000 usuarios al mes).
- Voz por Vapi, con número español de Zadarma por SIP.
- Modelo de lenguaje por OpenRouter, en tiempo real y para el informe posterior a la llamada.

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.medium (Next.js + Convex autoalojado) | 26,86 |
| Disco 40 GB + snapshots | 6,52 |
| IP pública | 3,65 |
| S3 50 GB (grabaciones y transcripciones) | 1,65 |
| Dominio, CloudWatch y correo | 2,94 |
| **Subtotal AWS** | **41,6 $ ≈ 37 €** |

**Coste de voz y telefonía por minuto:**

| Partida | Precio | Fuente |
|---|---|---|
| Plataforma Vapi | 0,05 $/min | [vapi.ai/pricing](https://vapi.ai/pricing) (leído en la página) |
| Transcripción (Deepgram en Vapi) | 0,0095-0,0099 $/min | Misma página |
| Voz (ElevenLabs en Vapi) | 0,0146-0,0238 $/min | Misma página |
| Modelo de lenguaje | 0,0077-0,0452 $/min | Misma página (con OpenAI; con Haiku por OpenRouter, en la parte baja) |
| Línea SIP a Vapi | 0 $ | Misma página (SIP propio sin coste) |
| Número fijo español de Zadarma | 1,7 €/mes; entrantes gratis | [zadarma.com](https://zadarma.com/en/tariffs/numbers/spain/madrid/) (leído en el HTML de la página) |
| Llamadas salientes (recordatorios) | 0,011 €/min a fijo y 0,018 €/min a móvil, con número de la UE | [zadarma.com/en/tariffs/calls/spain](https://zadarma.com/en/tariffs/calls/spain/) |

**Total por minuto:**
- Unos **0,09-0,13 $/min**. Es mi cálculo; Vapi no publica un total.
- Retell, que sí da un ejemplo, sale a unos 0,11 $/min ([retellai.com/pricing](https://www.retellai.com/pricing)).
- Para ir sobre seguro calculo **0,12 €/min**, con el informe posterior incluido.

**Volumen típico:** una clínica con 20 llamadas al día de unos 2,3 minutos y 22 días al mes son unos 1.000 minutos al mes.

| Concepto | €/mes |
|---|---|
| AWS | 37 |
| Voz: 1.000 min × 0,12 € | 120 |
| Número | 1,7 |
| **Coste total** | **≈ 159 €** |
| **Cuota de 490 € con 1.000 minutos incluidos** | **margen ×3,1** |
| Minuto extra a 0,30 € | ×2,5 sobre el coste prudente y ×3,3 sobre el probable (0,09 €) |

**Competencia:**
- **Arsys Recepcionista IA** (España):
  - 45 €/mes con 30 llamadas, 75 €/mes con 100 llamadas, 105 €/mes con llamadas ilimitadas.
  - Llamada extra a 0,39-0,49 €.
  - [arsys.es/soluciones-ia/recepcionista](https://www.arsys.es/soluciones-ia/recepcionista) (leído en la página).
- **fonio.ai:**
  - 99 €/mes con 1.000 min (extra a 0,12 €/min); 299 €/mes con 3.600 min (extra a 0,08 €).
  - [fonio.ai/es/precios](https://www.fonio.ai/es/precios) (leído en la página).
- **Aircall AI Voice Agents:**
  - 500 min por 175 €; 2.500 min por 725 €; sin paquete, 0,49 €/min.
  - Exige además la licencia de Aircall, de 30-50 €/usuario/mes con un mínimo de 3.
  - [aircall.io/es/precios](https://aircall.io/es/precios/) (leído en la página).
- **CloudTalk AI Receptionist:**
  - De 99 €/mes (200 min) a 699 €/mes (2.500 min); exceso a 0,50 €/min.
  - [Blog de CloudTalk](https://www.cloudtalk.io/es/blog/cuanto-cuesta-el-servicio-de-respuesta-con-ia/).
- **Interactive Powers** (España):
  - Desde 0,169 €/min, con un mínimo de 10.000 min al mes y 300 € de alta.
  - [Tarifas en PDF](https://downloads.ivrpowers.com/pricing/IntPowers-Tarifas-Clientes-2026-ES.pdf) (leído).
- **Secretaría virtual humana:**
  - Paquetes de 49-109 €/mes con 40-80 llamadas, o 1-1,50 € por llamada.
  - [Blog de AInora](https://ainora.lt/es/blog/secretaria-virtual-vs-recepcionista-ia-espana-2026) (competidor, no verificado).

**Razonamiento:**
- Aquí el mercado es barato y está muy copado: fonio da 1.000 minutos por 99 €.
- Nuestros 490 € solo se justifican si la recepcionista hace las preguntas del protocolo médico de cada tratamiento y deja el informe en el panel de la clínica, conectada a su agenda. Es lo que hace la app; lo genérico no lo hace.
- Cliente objetivo: clínicas con varias sedes o con mucho volumen de llamadas, no la consulta pequeña.
- La prueba de dos semanas por 1.500 € es la ya publicada para asistentes («Cómo vender»).

**Para pegar en el dossier:**
> **Prueba:** 1.500 € cerrados, dos semanas atendiendo llamadas reales con su protocolo.
> **Implantación:** de 3.900 a 6.900 €, con el número de teléfono, las preguntas de cada tratamiento y la conexión con su agenda.
> **Cuota mensual:** 490 € con 1.000 minutos de llamadas incluidos. Cada minuto de más, 0,30 €. Incluye la voz con IA, la línea telefónica, el servidor propio, las grabaciones y transcripciones, las copias diarias y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.11 Cerebro (asistente interno con los documentos de la empresa)

**Stack** (`projects/ia/cerebro`, `deployment/docker-compose`): API Python, PostgreSQL con pgvector, Redis, nginx y un contenedor de copias. Hoy el chat responde a través del `claude` CLI; para un cliente tiene que ir por la API (ver la duda 3). Se calcula con **Claude Sonnet 5.5 en Bedrock con endpoint europeo** (2,20 $ / 11 $ por millón de tokens).

**Coste AWS al mes:**

| Partida | $/mes |
|---|---|
| EC2 t4g.large (API, PostgreSQL con pgvector, Redis y nginx) | 53,73 |
| Disco 100 GB + snapshots | 16,30 |
| IP pública | 3,65 |
| S3 100 GB (documentos originales y copias) | 2,80 |
| Dominio, CloudWatch y correo | 2,94 |
| **Subtotal AWS** | **79,4 $ ≈ 71 €** |

**Coste de IA por pregunta:**
- Suposición: unos 8.000 tokens de entrada (los trozos de documento recuperados y las instrucciones) y 600 de salida.
- 8.000 × 2,20 $/M + 600 × 11 $/M = **0,024 $ ≈ 0,022 € por pregunta**.

| Tramo | Preguntas al mes | IA | AWS + IA | Cuota | Margen |
|---|---|---|---|---|---|
| Hasta 15 usuarios | unas 1.650 (5 al día) | 36 € | 106 € | 390 € | ×3,7 |
| Hasta 40 usuarios | unas 4.400 | 95 € | 166 € | 690 € | ×4,2 |

**Competencia:**
- **Claude Team:** 20-25 $/usuario/mes. — [claude.com/pricing](https://claude.com/pricing) (leído en la página).
- **Google Workspace con Gemini:** 6,80 / 13,60 / 21,10 €/usuario/mes. — [workspace.google.com/intl/es/pricing](https://workspace.google.com/intl/es/pricing) (leído en la página).
- **Microsoft 365 Copilot:** 28,10 €/usuario/mes como complemento. — [microsoft.com/es-es](https://www.microsoft.com/es-es/microsoft-365/business/with-copilot-plans-and-pricing) (la web carga el precio con JavaScript; dato de terceros, no verificado).
- **ChatGPT Business:** 20-25 $/usuario/mes. — [eesel.ai](https://www.eesel.ai/es/blog/precios-chatgpt-work) (tercero, no verificado).
- **Glean:** unos 45-50 $/usuario/mes, con mínimo de unos 100 puestos. — [gosearch.ai](https://www.gosearch.ai/blog/glean-pricing-explained) (tercero, no verificado).
- **BECAI** (agencia española): chatbot con tus documentos por 1.200-2.500 € de implantación y 79-399 €/mes. — [becai.eu/precios-agencia-ia](https://becai.eu/precios-agencia-ia/) (leído en la página).
- **Rango de mercado en España** para un copiloto con la documentación propia: 5.000-8.000 € de implantación más 200-300 €/mes. — [sancantia.com](https://www.sancantia.com/blog/donde-contratar-implementacion-chatbots-agentes-ia-espana) (blog, no verificado).

**Razonamiento:**
- Con 40 usuarios, Copilot cuesta unos 1.124 €/mes y Claude Team unos 800-1.000 $/mes. Cerebro, a 690 €/mes, sale a 17 € por usuario.
- Además, los documentos quedan en su servidor y el asistente responde citando el trozo exacto.
- Con 15 usuarios, Gemini dentro de Workspace (unos 200 €/mes) es más barato. Cerebro se justifica si tienen muchos documentos propios (procedimientos, contratos, fichas técnicas) que no están en Google ni en Microsoft.
- La implantación de 4.900-9.900 € está en el rango de mercado de 5.000-8.000 €, algo por encima cuando hay que conectar varias fuentes.

**Para pegar en el dossier:**
> **Prueba:** 1.500 € cerrados, dos semanas con una parte real de su documentación.
> **Implantación:** de 4.900 a 9.900 €, según cuántas fuentes de documentos haya que conectar y qué permisos tenga cada equipo.
> **Cuota mensual:** 390 € hasta 15 usuarios y 690 € hasta 40. Incluye la IA, el servidor propio en Europa, las copias diarias, las actualizaciones y el soporte. Sin licencias por usuario y sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

### 3.12 a 3.16 Banca: lo común a los cinco productos

**Stack** (`projects/banca/banca`):
- **Advisa:** Node 22 + AngularJS + MongoDB, con Chromium para los PDF. El test MiFID y el informe ex post de costes son parte de Advisa.
- **Fondia:** API Node + MongoDB, con conectores de datos por proveedor.
- **Compilo:** API + web + MongoDB, separado.

Una entidad que contrate Advisa, Test MiFID, el informe de costes y Fondia los tiene **en una sola instalación**.

**Coste AWS al mes:**

| Instalación | Partidas | Total |
|---|---|---|
| Advisa + módulos + Fondia | EC2 t4g.large 53,73 $ + disco 60 GB y snapshots 9,78 $ + IP 3,65 $ + S3, dominio, CloudWatch y correo 4,59 $ | **71,7 $ ≈ 64 €** |
| Compilo solo | EC2 t4g.small 13,43 $ + disco 30 GB y snapshots 4,89 $ + IP 3,65 $ + resto 3,90 $ | **25,9 $ ≈ 23 €** |

Si un producto de banca se vende suelo, sin Advisa, va en una t4g.small o t4g.medium: entre 23 y 40 €.

**Datos de mercado:** Fondia necesita una fuente de precios y datos de fondos. Las serias (Morningstar, FE fundinfo, VDOS, Lipper) **no publican precio** y su licencia no se puede revender. La contrata la entidad a su nombre y **no va en nuestra cuota**.

**Tamaño del mercado:**
- Boletín de la CNMV (II-2025, cuadro 2.1): 88 EAF y 49 EAFN a cierre de 2024 — [cnmv.es](https://www.cnmv.es/DocPortal/Publicaciones/Boletin/Boletin_II_2025_ES.pdf).
- Funds Society, 20-ene-2026: 96 EAF y 58 EAFN — [fundssociety.com](https://www.fundssociety.com/es/?p=292879).
- Con las cifras de la CNMV (63,1 M€ de comisiones en 2024 entre todas), la EAF media factura unos 450.000 € al año. Es un cálculo mío; la mediana será menor.
- Conclusión: es un mercado pequeño de clientes con dinero.

**Desarrollo MiFID a medida para una EAF:** no he encontrado ningún caso ni licitación con precio publicado.

#### 3.12 Advisa (asesoramiento y carteras)

**Competencia** (por asesor):
- **Kwanti:** 224 $/usuario/mes (asesor solo, pago anual) y 195 $ a partir de 5 usuarios. — [kwanti.com/pricing](https://www.kwanti.com/pricing) (extracto del buscador; la web devolvió error).
- **Quantalys Pro+:** 2.200 €/año (unos 183 €/mes). — [kit de la CNCGP](https://www.cncgp.fr/uploads/adhesion/Kit_JeuneInstalle_Mai2025.pdf) (tercero).
- **Sharesight Business:** 13,50 $/cartera/mes. — [sharesight.com/pricing](https://www.sharesight.com/pricing/) (leído en la página).
- **Morningstar Direct:** unos 18.000 $/año el primer usuario. — [fitgap](https://us.fitgap.com/products/morningstar-direct) (tercero, no verificado).
- **Finametrix (Allfunds), Openfinance e Inversis:** no publican precio.

**Razonamiento:**
- Una EAF de 10 asesores pagaría por Kwanti unos 1.950 $/mes (≈ 21.000 €/año).
- Advisa, con 12.000 € de implantación y 490 €/mes, suma 17.880 € el primer año y 5.880 € los siguientes.

**Para pegar en el dossier:**
> **Implantación:** de 9.000 a 15.000 €, con sus clientes, carteras y productos cargados y los informes con su marca.
> **Cuota mensual:** 490 € hasta 10 asesores. Incluye el servidor propio en la nube, las copias diarias, las actualizaciones normativas y el soporte. Los datos de mercado los contrata la entidad con su proveedor. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

#### 3.13 Test MiFID

**Competencia:**
- **Nitrogen** (antes Riskalyze): Risk Center a 199 $/mes y Elite a 495 $/mes, con compromiso anual. — [nitrogenwealth.com/pricing](https://nitrogenwealth.com/pricing/) (leído en la página).
- **FinaMetrica (Morningstar):** 495 AUD/asesor/año. — [morningstar.com.au](https://digital.morningstar.com.au/FinaMetrica-CPAL-Xnv8barCR4y9) (oferta para una red australiana, no verificado).
- **Oxford Risk y los proveedores españoles:** no publican precio. En España el test suele ir dentro de la suite.

**Para pegar en el dossier:**
> **Implantación:** de 2.900 a 4.900 €, con el cuestionario adaptado a su política de idoneidad y conveniencia. Incluido si se contrata con Advisa.
> **Cuota mensual:** 190 €, incluida en la de Advisa si van juntos. Incluye el servidor, las copias diarias, las actualizaciones normativas y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

#### 3.14 Informe ex post de costes

**Competencia:**
- Kurtosys, FE fundinfo, Fundsquare, Clearstream Fund Desk e ICE **no publican precio**.
- La plantilla FinDatEx EMT es gratuita; lo que se paga son los datos — [EFAMA](https://efama.org/newsroom/news/findatex-platform-launches-emt-v3-standardising-data-sharing-under-mifid-2).
- No he encontrado ninguna referencia de precio pública para este producto. La horquilla es una estimación por horas: conectar las fuentes de la entidad (custodio y ficheros EMT) son entre 50 y 90 horas a 75 €/h.

**Para pegar en el dossier:**
> **Implantación:** de 3.900 a 6.900 €, según de dónde salgan los datos de costes (custodio, ficheros EMT de las gestoras). Incluido el primer informe anual a todos sus clientes.
> **Cuota mensual:** de 190 a 290 €, incluida en la de Advisa si van juntos. Incluye el servidor, las copias, la actualización de las plantillas normativas y el soporte. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

#### 3.15 Compilo (boletas de suscripción)

Hoy solo tiene boletas italianas: cada modelo de boleta nuevo (por gestora o por comercializador) hay que cargarlo y probarlo.

**Competencia** (firma y formularios, que es lo que más se le parece):
- **Signaturit:** Business 35 €/usuario/mes y Business+ 57 €/usuario/mes, pagando al año. — [signaturit.com/es/precios](https://www.signaturit.com/es/precios) (leído en la página).
- **Docusign:** Standard 23 € y Business Pro 38 €/usuario/mes. — [docusign](https://ecom.docusign.com/es-ES/plans-and-pricing) (leído en la página).
- **Allfunds Connect:** no publica precio.

**Para pegar en el dossier:**
> **Implantación:** 2.900 €, con 490 € por cada modelo de boleta que haya que cargar y probar.
> **Cuota mensual:** 190 €. Incluye el servidor propio en la nube, las copias diarias, las actualizaciones y el soporte. Sin permanencia y sin precio por boleta.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

#### 3.16 Fondia (datos de fondos por API)

**Competencia:**
- **EODHD:** 0 / 19,99 / 29,99 / 59,99 / 99,99 €/mes. Los fundamentales de fondos solo cubren EE. UU. — [eodhd.com/pricing](https://eodhd.com/pricing) (leído en la página).
- **Twelve Data:** 79 / 229 / 999 $/mes. — [twelvedata.com/pricing](https://twelvedata.com/pricing) (leído en la página).
- **Morningstar Data, FE fundinfo, VDOS y Lipper:** no publican precio.

**Razonamiento:** Fondia no vende datos. Vende la capa que une las fuentes de la entidad, las limpia y las sirve por API a sus herramientas. Por eso la cuota no incluye la licencia de datos.

**Para pegar en el dossier:**
> **Implantación:** de 4.900 a 9.900 €, según cuántas fuentes de datos haya que conectar.
> **Cuota mensual:** 290 €. Incluye el servidor propio en la nube, la carga diaria de datos, las copias, la vigilancia del sistema y el soporte. La licencia de datos de mercado la contrata la entidad con su proveedor. Sin permanencia.
> *Precios orientativos sin IVA; propuesta cerrada por escrito tras una primera reunión.*

---

## 4. Lo que tiene que decidir Rafa

### Bloqueos antes de poner un precio por escrito

1. **Banca: el código es de Allfunds/Finametrix.**
   - El README de `projects/banca/banca` dice que no se puede publicar ni distribuir sin autorización por escrito de Allfunds.
   - Instalar Advisa, Fondia o Compilo en un cliente es distribuirlo.
   - Mi recomendación: **no poner precios de banca en los dossieres** hasta tener esa autorización o haber reescrito el código. El «Cómo vender» ya dice «A definir. No des cifras», y lo respeto.
   - Los precios de las secciones 3.12 a 3.16 quedan calculados para cuando se resuelva.
2. **Inspecheck, Inspecheck Auto y Synchronex son código de Aktrion.**
   - Hace falta el acuerdo por escrito (lo dice el LEEME de Inspecheck).
   - Hay que saber si Aktrion se lleva un porcentaje: los márgenes de este documento no lo descuentan.
3. **Cerebro no puede venderse tal como está.**
   - El chat responde a través del `claude` CLI con la suscripción de Claude Code del ordenador. Eso no sirve para dar servicio a un cliente.
   - Antes de instalarlo hay que pasarlo a la API (Bedrock o Anthropic), que es lo que está calculado aquí.
   - La anonimización no está conectada: no prometerla.
4. **Sentia necesita una revisión legal antes de venderse.**
   - Trata datos de salud mental y detecta patrones (ansiedad, depresión). Puede caer en producto sanitario (MDR) o en IA de alto riesgo.
   - Necesita en todo caso una evaluación de impacto (EIPD).
   - Además, hoy usa Groq, con servidores fuera de la UE: hay que pasarlo a un endpoint europeo, que es lo que está calculado aquí.
5. **Llamadas todavía no hace llamadas reales** (faltan Vapi y Zadarma). Los precios valen, pero el piloto tiene que empezar por ponerlo en marcha.
6. **Portal Doc:** confirmar con Marcel que se puede enseñar y vender, y cómo se reparte.

### Decisiones de precio

7. **Contalia: ¿IA dentro de la cuota o «al coste» aparte?**
   - El «Cómo vender» y el dossier dicen «mantenimiento desde 190 €/mes; el consumo de IA, aparte y al coste».
   - Aquí, como pediste, la IA va dentro, por tramos de facturas (190 / 290 / 390 €). Así no se contradice el «desde 190 €», pero cambia la letra pequeña.
   - Si te vale, hay que cambiar esa frase en el «Cómo vender» y en el dossier de Contalia. Yo no lo he tocado.
8. **Contalia: la cuota de 190 € no cubre la instalación actual de Aqo.**
   - La infraestructura que tiene montada Aqo (ECS con 6 servicios, NAT, endpoints, RDS y ElastiCache) cuesta unos 200-230 €/mes solo de AWS. Es una estimación mía con los precios de lista.
   - Si Aqo paga 190 €, perdemos dinero cada mes. Dos salidas:
     - pasar a Aqo a una cuota de 390-690 €;
     - adelgazar su instalación a un servidor, como la que está calculada aquí.
   - Para los clientes nuevos, instalación en un servidor.
9. **Horas de soporte incluidas en la cuota** (de 1 h con 190 € a 6 h con 690 €). Es mi propuesta; sin un límite, la cuota se come las horas de Christian.
10. **¿En qué cuenta de AWS va cada cliente?**
    - Recomiendo una cuenta nuestra por cliente, con AWS Organizations: facturamos nosotros y la cuota lo incluye todo.
    - Si el cliente quiere su propia cuenta y paga AWS directamente, la cuota baja en el coste de AWS de su sección (de 40 a 100 €).
11. **¿Región de Madrid o de Irlanda?** El precio es el mismo para EC2. Para salud y banca, Madrid se vende mejor («los datos no salen de España»).
12. **Inspecheck Auto para talleres independientes.** Con 9.000 € de mínimo no tiene sentido para un taller de 3-5 mecánicos, que tiene programas de 20-150 €/mes. Aleix trabaja talleres en Alicante: conviene decirle que apunte a concesionarios y redes de talleres.
13. **Llamadas, Sentia y Portal Doc compiten con productos de catálogo muy baratos.**
    - fonio da 1.000 minutos por 99 €/mes; Arsys cobra 45-105 €/mes; Eholo, 30-80 €/mes por psicóloga; Doctoralia, 89-129 €/mes.
    - Con la regla de cubrir 3 veces el coste, Llamadas no puede bajar de unos 490 €/mes, porque la voz es un coste real por minuto.
    - O se venden solo a clínicas grandes o con varias sedes, o se acepta un margen menor en los minutos. Lo tienes que decidir tú.
14. **Cesto** es la app de Patrick Holm. El precio de la sección 3.7 es el de un desarrollo parecido para otro cliente, nunca el de Cesto.

### Precios publicados que revisaría (sin cambiarlos)

- **Synchronex «desde 190 €/mes»:** con la base de datos gestionada el margen es de 3,2 veces, justo en el límite. Vale para empresas de hasta 50 trabajadores; por encima, 290-390 € como propongo.
- **Contalia 1.500 €:** es barato para lo que hace (la instalación en el cliente más la conexión con A3), pero funciona como puerta de entrada y está publicado. No lo tocaría; el margen va en la cuota.
- El resto (Inspecheck, Inspecheck Auto, Sensobox y Verifactu) está dentro del mercado y con margen holgado.

---

# Revisión de mercado España (4-oct-2026)

**Pregunta:** ¿están bien los precios finales de la tabla del principio, sobre todo las cuotas mensuales? **Respuesta corta:** las implantaciones están en mercado y no hace falta tocarlas. Las cuotas también lo están si se miran como «15-20 % del desarrollo al año». Se quedan cortas en cuatro casos cuando se cuentan las horas de soporte que de verdad se comen: **Formación, Cesto, Portal Doc y el Informe ex post de costes**. Además, las cuotas con IA o voz necesitan un límite de uso escrito; sin él, el margen depende de cuánto use el cliente.

## R.1 Fuentes (leídas el 4-oct-2026, salvo que se diga otra cosa)

### Mantenimiento de software y apps a medida en España

| Fuente | Qué dice | Enlace |
|---|---|---|
| ReÁnima (agencia de mantenimiento de apps) | Planes correctivos: **145 €/mes con hasta 2 h** («no acumulables», respuesta en 48 h), **345 €/mes con hasta 3 h** (acumulables 2 meses, respuesta en 24 h) y **745 €/mes con hasta 8 h**. Evolutivos: 1.495 €/mes (20 h), 2.495 €/mes (35 h). Sin IVA. El hosting «corresponde normalmente al cliente», o sea, va aparte | [reanimasoluciones.com](https://www.reanimasoluciones.com/mantenimiento/mantenimiento-aplicaciones-moviles-nativas-android-ios) |
| ASD Solutions (Valencia) | «Mantenimiento mensual desde 500 €/mes», con bolsa de horas o SLA. Auditoría técnica 190 €; proyecto grande desde 5.000 € | [asdsolutions.es](https://asdsolutions.es/es/agencia-desarrollo-valencia/) |
| Dribba (apps) | Mantenimiento anual orientativo para apps medianas: Esencial «desde 6.000 €» (≈ 500 €/mes), Estándar «9.000-15.000 €», Evolutivo «desde 18.000 €» | [dribba.com](https://dribba.com/mantenimiento-app-movil) |
| Yeeply | «App sencilla: entre 300 y 1.200 € al mes»; app media, 1.200-4.000 €; app compleja, 4.000-12.000 € o más | [yeeply.com](https://yeeply.com/blog/mantener-app-tras-lanzamiento/) |
| Duotach (ya en el apartado 2.4) | Mantenimiento 200-800 €/mes; estudios pequeños 60-120 €/h | [duotach.com](https://duotach.com/blog/software-a-medida-madrid-barcelona) |

### La regla del 15-20 % anual

| Fuente | Qué dice | Enlace |
|---|---|---|
| App&Web (agencia española) | Mantenimiento «entre un 15 % y un 25 % anual» del coste inicial: errores, parches de seguridad, dependencias, mejoras menores y monitorización | [appandweb.es](https://www.appandweb.es/blog/cuanto-cuesta-desarrollar-app-a-medida/) |
| CodeStringers (EE. UU.) | «A long-standing industry rule of thumb pegs annual maintenance at roughly 15–20% of the original development cost». **No cita ningún estudio** que la origine | [codestringers.com](https://www.codestringers.com/articles/software-maintenance-costs-explained) |
| SAP y Oracle (referencia de fabricante) | El soporte anual de los dos es el **22 % del valor de la licencia** | [InfoWorld (SAP)](https://www.infoworld.com/article/2631792/sap-agrees-to-delay-full-enterprise-support-price-rise.html), [Redress Compliance (Oracle)](https://redresscompliance.com/oracle-support-options-comparison-guide.html) |

**Conclusión sobre la regla:** se usa de verdad (agencias de España e Italia la citan, y los grandes fabricantes cobran un 22 %), pero es una regla práctica sin estudio detrás. Ninguna fuente dice que incluya el alojamiento: es solo el trabajo. Para nuestras implantaciones (1.500-18.000 €) da entre 20 y 300 €/mes de trabajo, a lo que hay que sumar AWS e IA.

### Precio por hora en España

| Fuente | Qué dice | Enlace |
|---|---|---|
| TarifaAutónomo (freelance, 2026) | Junior 20-35 €/h; middle 35-55 €/h; **senior 55-85 €/h**; experto 85-150 €/h. IA: +25-40 %; cloud y DevOps: +20-30 % | [tarifaautonomo.com](https://tarifaautonomo.com/blog/tarifa-hora-programador-espana) |
| ProfesionalHosting (administración de sistemas) | Hora extra a **45 €/h en horario de oficina y 99 €/h fuera** | [profesionalhosting.com](https://www.profesionalhosting.com/administracion-servidores/) |
| Duotach | Estudios pequeños 60-120 €/h; consultoras grandes 150-350 €/h | apartado 2.4 |

Nuestros 75 €/h senior están en la parte alta del freelance y en la parte baja de una agencia. Están bien.

### Alojamiento gestionado + mantenimiento en España

| Fuente | Qué dice | Enlace |
|---|---|---|
| ProfesionalHosting | Admin VPS **101,97 €/mes con 2 h**; Admin CLOUD **122,57 €/mes con 3 h**; Admin DEDICADO 149,35 €/mes con 5 h. «Horas no usadas no acumulables». Solo sistemas: el servidor va aparte y no incluye la aplicación | [profesionalhosting.com](https://www.profesionalhosting.com/administracion-servidores/) |
| Avantys | Administración «desde 39 €/mes» más la máquina, que puede ser AWS; incluye SLA, parches, monitorización y copias | [avantys.com](https://avantys.com/vps-linux/) |
| acens (Telefónica) | Cloud gestionado desde 46 €/mes; servicios gestionados de AWS a presupuesto | [acens.com](https://www.acens.com/aws-by-acens/servicios-gestionados) (extracto del buscador) |
| Linube | Administración de AWS 24x7, sin precio publicado | [linube.com](https://linube.com/administracion-amazon) |

**Lectura:** alojar y vigilar un servidor de AWS cuesta en España **de 40 a 150 €/mes más la máquina**, sin tocar la aplicación. Si se le suma un mantenimiento de la aplicación tipo ReÁnima (145-345 €), el mercado cobra **entre 250 y 550 €/mes** por lo que nuestra cuota incluye.

### Contratos públicos de mantenimiento

| Contrato | Importe | Al mes | Enlace |
|---|---|---|---|
| Hosting, mantenimiento y soporte de la plataforma de formación de EGARSAT (mutua), 36 meses | 12.945 € sin IVA de presupuesto base (jun-2026; en evaluación) | **≈ 360 €** | [alicitar.es](https://www.alicitar.es/licitacion/13001025/servicios-de-hosting-mantenimiento-y-soporte-asociados-a-la-plataforma-de-formac) |
| Alojamiento en servidor dedicado, mantenimiento integral (correctivo, evolutivo, preventivo) y soporte del portal visitpalma.com, 1 año | 8.825,70 € sin IVA (ago-2026) | **≈ 735 €** | [licitaciones.io](https://licitaciones.io/licitacion/licitacion-de-alojamiento-web-y-mantenimiento-del-portal-visitpalmacom-5ddab9cf18a4) |
| Mantenimiento y nuevas funcionalidades de la aplicación del cementerio (GICEM), Ayuntamiento de Zaragoza, 2 años | 135.000 € sin IVA, adjudicado a SGV Software Grupo V | ≈ 5.600 € (con desarrollo evolutivo) | [zaragoza.es](https://www.zaragoza.es/sede/servicio/contratacion-publica/7530) |
| Control horario, Real de Gandia, 4 años (ya en 2.4) | 7.095 € sin IVA, con implantación | ≈ 150 € todo incluido | [alicitar.es](https://www.alicitar.es/licitacion/9290160/) |

El más parecido a nuestro caso es el de EGARSAT: una plataforma de formación con hosting, mantenimiento y soporte por unos 360 €/mes. Nuestra cuota de Formación (290 €) está por debajo.

### Competencia SaaS: lo nuevo respecto a las secciones 3.x

**Voz con IA (Llamadas):**
- **Gravitas AI** (España): cuota plana «desde 490 €/mes» o «desde 350 €/mes» más consumo; implantación «desde 1.200 €»; voz a 0,10 €/min orientativo. — [gravitasai.es](https://gravitasai.es/productos/recepcion-247.html).
- **Studio SmartWork**: un agente de voz cuesta «entre 0,12 y 0,30 € por minuto de llamada todo incluido»; suscripciones de «~50-500 €/mes según volumen». — [studiosmartwork.com](https://studiosmartwork.com/blog/cuanto-cuesta-un-agente-de-voz-ia/).
- **Clinicbot** (Plan Pro 55 €/mes, llamada a 0,19 €/min), **Habla** (desde 49 €/mes con 75 llamadas) y **AgentIA** (199 €/mes con minutos ilimitados). — Extractos del buscador sobre [clinicbot.es](https://clinicbot.es/), [myhabla.com](https://myhabla.com/blog/precio-recepcionista-virtual-ia-espana-comparativa-2026) y [agentiaia.com](https://agentiaia.com/); no los he leído en la página.

**Asistentes con documentos propios (Cerebro):** copiloto RAG de 5.000-8.000 € de implantación ([sancantia.com](https://www.sancantia.com/blog/donde-contratar-implementacion-chatbots-agentes-ia-espana), ya citado), y operación de 200-600 €/mes con hosting, modelo y supervisión (extracto del buscador de [javadex.es](https://www.javadex.es/blog/cuanto-cuesta-implementar-ia-pyme-espana-2026); la página no devolvió el texto).

**Banca:** ver la subsección «Italia (banca)». En España no hay más precios publicados que los de las secciones 3.12-3.16.

## R.2 Cómo se fija cada cuota

Cada cuota tiene que cubrir, **aunque el cliente gaste todas sus horas**:
1. el coste de AWS + IA/voz con el uso incluido, **multiplicado por 2** (colchón para picos y para el tiempo de vigilancia que no se apunta);
2. las horas de soporte incluidas, a **75 €/h** (la tarifa senior oficial: lo que esas horas de Christian valdrían vendidas fuera).

Y el resultado tiene que quedar dentro de lo que se paga en España (250-550 €/mes por servidor + mantenimiento de una aplicación).

**Horas incluidas:** soporte y corrección de errores por correo o teléfono, en horario laboral. **No son acumulables** (igual que ReÁnima Tranquilidad y ProfesionalHosting). Los cambios y funciones nuevas se presupuestan aparte.

**Hora extra fuera de la cuota: 75 €/h** en horario laboral (igual que la tarifa oficial; está entre los 55-85 €/h de un senior freelance y los 60-120 €/h de una agencia). **Urgencias fuera de horario: 110 €/h** (ProfesionalHosting cobra 99 €/h).

## R.3 Tabla: actual frente a propuesta

Sin IVA. «Coste peor caso» = AWS + IA con el uso incluido + todas las horas a 75 €/h. «Margen» = cuota ÷ coste peor caso.

| Herramienta | Actual | **Implantación propuesta** | **Cuota/mes propuesta** | Uso incluido y exceso | Horas incluidas | AWS + IA | Coste peor caso | Margen |
|---|---|---|---|---|---|---|---|---|
| Inspecheck | 12.000 € + 390 € (piloto 2.500 €) | **12.000 €** (piloto 2.500 €) | **390 €** | Sin límite de usuarios | 3 h | 41 € | 266 € | ×1,5 |
| Inspecheck Auto | 9.000 € + 290 € (piloto 2.500 €) | **9.000 €** (piloto 2.500 €) | **290 €** | Sin límite de mecánicos | 2 h | 44 € | 194 € | ×1,5 |
| Synchronex | 6.900 € + 290 € | **6.900 €** | **290 €** | Sin precio por trabajador | 2 h | 60 € | 210 € | ×1,4 |
| Contalia | 1.500 € + 290 € (IA incluida, sin límite) | **1.500 €** (publicado, no se toca) | **290 €** | **1.000 facturas/mes**; factura extra **0,10 €** | 2 h | 58 € | 208 € | ×1,4 |
| Sensobox | 9.900 € + 290 € (prueba 1.500 €) | **9.900 €** (prueba 1.500 €) | **290 €** | Sin límite de usuarios | 2 h | 37 € | 187 € | ×1,6 |
| Formación | 6.900 € + 290 € | **6.900 €** | **390 €** ↑ | **300 alumnos activos/mes**; alumno activo extra **0,50 €** | 2 h | 117 € | 267 € | ×1,5 |
| Cesto (desarrollo parecido) | 18.000 € + 490 € | **18.000 €** | **590 €** ↑ | — | 4 h | 94 € | 394 € | ×1,5 |
| Portal Doc | 9.900 € + 290 € por clínica | **9.900 €** | **390 € por clínica** ↑ | Pacientes sin límite | 3 h | 61 € | 286 € | ×1,4 |
| Sentia | 4.900 € + 390 € | **4.900 €** | **390 €** | **100 pacientes activos/mes**; paciente activo extra **2 €** | 2 h | 105 € | 255 € | ×1,5 |
| Llamadas | 4.900 € + 490 € (1.000 min; extra 0,30 €) | **4.900 €** | **490 €** | **1.000 minutos/mes**; minuto extra **0,30 €** | 2 h | 159 € | 309 € | ×1,6 |
| Cerebro | 6.900 € + 390 € | **6.900 €** | **390 €** | **15 usuarios**; usuario extra **15 €/mes** | 2 h | 106 € | 256 € | ×1,5 |
| Advisa | 12.000 € + 490 € | **12.000 €** | **490 €** | Hasta 10 asesores; asesor extra 39 €/mes | 4 h | 64 € | 364 € | ×1,3 |
| Test MiFID | 3.900 € + 190 € | **3.900 €** (incluido con Advisa) | **190 €** (incluido con Advisa) | — | 1 h | 23 € | 98 € | ×1,9 |
| Informe ex post de costes | 4.900 € + 190 € | **4.900 €** | **290 €** ↑ | Informe anual a todos sus clientes | 2 h | 23 € | 173 € | ×1,7 |
| Compilo | 2.900 € + 490 €/boleta + 190 € | **2.900 € + 490 € por modelo de boleta** | **190 €** | **5 modelos de boleta mantenidos**; modelo extra **25 €/mes** | 1 h | 23 € | 98 € | ×1,9 |
| Fondia | 6.900 € + 290 € | **6.900 €** | **290 €** (sin licencia de datos) | — | 2 h | 40 € | 190 € | ×1,5 |

↑ = sube respecto a la tabla actual. Ninguna implantación cambia.

## R.4 Razonamiento herramienta por herramienta

- **Inspecheck (390 €, 3 h).** Con la regla del 15-20 % sobre 12.000 € salen 150-200 €/mes de trabajo más 41 € de AWS. El mercado de servidor + mantenimiento (ReÁnima 345 € con 3 h, más hosting) ronda los 400 €. Está bien como está.
- **Inspecheck Auto (290 €, 2 h).** El 15-20 % de 9.000 € son 115-150 €/mes más 44 € de AWS. Con 2 h cubre el peor caso con ×1,5. Se mantiene.
- **Synchronex (290 €, 2 h).** El control horario público sale muy barato (unos 150 €/mes en Real de Gandia, con implantación). Factorial o Sesame cuestan 450-650 €/mes con 100 trabajadores. 290 € queda en medio y cubre el peor caso con ×1,4. Se mantiene. Las dudas de los trabajadores las resuelve RR. HH., no nosotros: si un cliente quiere que atendamos a los empleados, va a presupuesto.
- **Contalia (290 €, 2 h, 1.000 facturas).** La implantación de 1.500 € no se toca. La cuota «con la IA incluida» y sin límite es el único riesgo real de la tabla: con 4.000 facturas el coste sube a 115 € y la cuota no cambia. Se fija un límite de 1.000 facturas al mes y el exceso a 0,10 €. Cuesta 0,019 € (×5) y está entre los 0,07 y 0,12 € por documento de Inmatic (sección 3.4). Sigue pendiente lo de la instalación actual de Aqo, que cuesta unos 200-230 €/mes solo de AWS (duda 8).
- **Sensobox (290 €, 2 h).** El 15-20 % de 9.900 € son 125-165 €/mes más 37 € de AWS. Cubre el peor caso con ×1,6. Se mantiene.
- **Formación (sube a 390 €, 2 h, 300 alumnos activos).** Es la que más baja estaba. Con 300 alumnos el vídeo sube el coste a 117 €. A 290 €, dos horas de soporte dejarían el margen en ×1,1. La referencia más parecida, el contrato público de EGARSAT, paga unos 360 €/mes por hosting, mantenimiento y soporte de una plataforma de formación. Sysprovider cobra 194-324 €/mes solo por el Moodle gestionado, sin desarrollo propio. 390 € con 300 alumnos está en línea. El alumno extra a 0,50 € cuesta unos 0,20 € de vídeo.
- **Cesto, desarrollo parecido (sube a 590 €, 4 h).** Es la aplicación más grande: backend, frontend, servicio de IA en Python, PostgreSQL y Redis, sobre 18.000 €. El 15-20 % da 225-300 €/mes de trabajo más 94 € de AWS: 320-395 €. Con las 4 h que va a pedir un distribuidor con pedidos todos los días, 490 € deja ×1,24, demasiado justo. 590 € deja ×1,5 y queda por debajo de los 735 €/mes de visitpalma.com y dentro de los 300-1.200 € de Yeeply para una app sencilla.
- **Portal Doc (sube a 390 € por clínica, 3 h).** Lleva dos apps en las tiendas, que hay que actualizar con cada versión de iOS y Android. Ese mantenimiento es el que cobran ReÁnima (345 € con 3 h, sin hosting) y Dribba (desde 6.000 €/año, unos 500 €/mes). A 290 € con 2 h quedaba en ×1,4 y sin margen para las publicaciones en las tiendas. A 390 € con 3 h, ×1,4 en el peor caso y por debajo del mercado de mantenimiento de apps. Sigue siendo más caro que Doctoralia (89-129 €), pero eso ya estaba asumido (duda 13).
- **Sentia (390 €, 2 h, 100 pacientes activos).** El precio se mantiene, pero se escribe el límite: 100 pacientes activos y 2 € por paciente extra (cada uno cuesta unos 0,17 € de IA). Cubre el peor caso con ×1,5.
- **Llamadas (490 €, 2 h, 1.000 min, extra a 0,30 €).** Gravitas AI, el competidor español más parecido (agente a medida conectado a la agenda), cobra exactamente «desde 490 €/mes». El minuto todo incluido de mercado está en 0,12-0,30 € (Studio SmartWork), CloudTalk cobra el exceso a 0,50 € y Aircall a 0,49 €. Se mantiene todo. Con 1.000 minutos solo caben 2 h: la voz es el coste grande.
- **Cerebro (390 €, 2 h, 15 usuarios).** Dentro del rango de 200-600 €/mes de operación de un asistente RAG y por debajo de Copilot (28,10 €/usuario: 420 € con 15). Se escribe el límite: 15 usuarios y 15 €/mes por usuario extra (cada uno cuesta unos 2,40 € de IA; Copilot cobra 28,10 €).
- **Advisa (490 €, 4 h, 10 asesores).** Muy por debajo de Kwanti (unos 1.950 $/mes con 10 asesores) y en la franja italiana de 250-750 €/mes en software de compliance para una SCF (ver Italia). Cubre el peor caso con ×1,3: el más justo, pero las 4 h son para cambios normativos, que no llegan todos los meses. Se mantiene. Asesor extra a 39 €/mes para que no haya un techo escondido.
- **Test MiFID (190 €, 1 h).** Nitrogen cobra 199 $/mes. Se mantiene; va incluido con Advisa.
- **Informe ex post de costes (sube a 290 €, 2 h).** El trabajo se concentra en el primer trimestre: el informe anual sale antes de abril y los ficheros de custodios y gestoras cambian de formato de un año a otro. Una hora al mes no alcanza para esa campaña. Con 290 € y 2 h, ×1,7.
- **Compilo (190 €, 1 h, 5 modelos).** Lo que da trabajo no es el servidor, sino que las gestoras cambian sus boletas. Se incluyen 5 modelos mantenidos y 25 €/mes por cada uno más. La carga inicial sigue a 490 € por modelo.
- **Fondia (290 €, 2 h).** Los conectores se rompen cuando el proveedor cambia el formato. Con 2 h cubre el peor caso con ×1,5. La licencia de datos sigue fuera.

**Lo que cambia en los dossieres si Rafa lo aprueba:** Formación 390 €, Cesto 590 €, Portal Doc 390 € por clínica, Informe ex post 290 €, los límites de uso (Contalia, Formación, Sentia, Cerebro y Compilo) y la hora extra a 75 €/h (110 € urgente). No he tocado ningún dossier.

## R.5 Italia

Dos motivos para tener precios de Italia:
- **Lorenzo Morbiani**, el comercial italiano, va a vender en España y en Italia, en sus sectores: automoción, mudanzas y retail. Sus herramientas son Inspecheck, Inspecheck Auto, Synchronex, Sensobox, Contalia, Llamadas, Cerebro y Cesto.
- **Banca:** Compilo hoy solo tiene boletas italianas, así que Italia es su mercado principal. MiFID II se aplica igual en los dos países (idoneidad, informe de costes ex ante y ex post).

### R.5.1 Fuentes generales de Italia

| Fuente | Qué dice | Enlace |
|---|---|---|
| SystemForge (2026) | Senior freelance 65-130 €/h; «Una software house strutturata costa mediamente **60-150 €/ora**»; full-stack senior en Milán 80-110 €/h | [systemforge.it](https://systemforge.it/blog/tariffe-programmatore-freelance-italia-2026/) |
| Matech Studio (2026) | Canon anual de mantenimiento: «tra il **15% e il 25%** del costo di sviluppo iniziale». Software sencillo (desarrollo de 20-40 k€): **3.000-8.000 €/año** de canon (250-667 €/mes) | [matechstudio.com](https://matechstudio.com/blog/manutenzione-software) |
| Simone Giusti | 15-20 % del desarrollo inicial: «una regola pratica diffusa», sin fuente | [simonegiusti.it](https://www.simonegiusti.it/blog/costi-manutenzione-software) |
| Eurostat, coste laboral por hora | Italia 30,9 €/h (2024) — [Sky TG24](https://tg24.sky.it/economia/2025/04/10/lavoro-costo-orario-paesi-ue); España 26,4 €/h (2025) — [Bolsamanía/Europa Press](https://www.bolsamania.com/noticias/economia/economia--los-costes-laborales-en-espana-suben-un-35-en-2025-pero-siguen-lejos-de-la-media-de-la-ue--22217718.html) | |
| Eurostat, PIB per cápita en PPA 2025 | Italia y España, los dos «within 10% below the EU average» | [nsi.bg (nota de Eurostat)](https://www.nsi.bg/en/press-release/purchasing-power-parities-and-gdp-per-capita-in-the-eu-2025-flash-estimates-9362) |

### R.5.2 Competencia italiana por herramienta

| Herramienta | Competidor y precio | Enlace |
|---|---|---|
| Inspecheck | SafetyCulture/Mitti cobra lo mismo en toda Europa: 24-29 $/usuario/mes (sección 3.1) | [mitti.com/pricing](https://mitti.com/pricing) |
| Inspecheck Auto | **officina.it**: Base 29 €/mes (100 fichas de trabajo, 3 usuarios), Pro 49 €, Business 69 € (ilimitadas), Illimitato 199 €/mes | [officina.it/prezzi](https://officina.it/prezzi) (leído en la página) |
| Inspecheck Auto | OxygenCar Smart 66,86 €/mes; FAST Officina a 1,90 € por día de uso | Extracto del buscador sobre [oxygencar.it](https://oxygencar.it/prezzi/listino-meccatronici/) y [gestionalefast.it](https://www.gestionalefast.it/news/gestionale-fast-officina-paghi-solo-se-lo-usi) |
| Synchronex (rilevazione presenze) | Factorial «~5-6 €/utente/mese»; Deputy desde 4,50 €; Zoho People desde 1,50 €. «Per team di 20-30 dipendenti… tra i 150 e i 400 euro al mese» | [skello.io](https://www.skello.io/it/blog/software-rilevazione-presenze-migliori-strumenti-prezzi) (leído en la página) |
| Synchronex | Zucchetti (Presenze/Infinity) y Jet HR: sin precio publicado | [jethr.com](https://www.jethr.com/funzionalita/rilevazione-presenze/controllo-presenze-dipendenti), [Capterra (Zucchetti)](https://www.capterra.com/p/187936/Time-Attendance/) |
| Contalia | **Invoox** (IA para facturas recibidas): gratis con 10 facturas/mes, **Team 49 €/mes hasta 500 facturas**, Business 99 €/mes con API. OCR con plantillas 50-200 €/mes; RPA 200-1.000 €/mes | [invoox.io](https://invoox.io/blog/registrazione-automatica-fatture-passive/) (leído en la página) |
| Contalia | Según la misma fuente, el XML del SDI ya trae los datos estructurados («l'accuratezza è del 100%»), pero solo cubre «il 50-70 percento del volume di una PMI tipica». Quedan fuera los PDF de quien no está obligado, los proveedores de la UE y de fuera, los SaaS internacionales, el papel y las notas de gastos | [invoox.io](https://invoox.io/blog/registrazione-automatica-fatture-passive/) |
| Contalia | TeamSystem Contabilità in Cloud: 612 / 1.224 / 1.728 €/año, con «Contabilità Automatica» de facturas recibidas. Fatture in Cloud (TeamSystem): 48-612 €/año. Aruba: 29,90 €/año (emisión, recepción SDI y conservación) | Extractos del buscador sobre [lucasammarco.com](https://lucasammarco.com/blog/ai-gestionali-italiani-teamsystem-zucchetti-2026) y [centrofiscale.com](https://centrofiscale.com/aruba-fattura-elettronica-costi-2026/); no verificados |
| Llamadas | **Voicierge**: Base **129 €/mes con 1.000 min**, Pro 299 € con 2.500, Business 649 € con 6.000; 100 min extra por 11-15 €; integraciones con el programa de gestión «a preventivo» | [voicierge.ai](https://voicierge.ai/guide/quanto-costa-assistente-telefonico-ai) (leído en la página) |
| Llamadas | MyCentralino Receptionist AI 34 € (≈200 min), 99 € (≈600 min) y 299 € (≈2.000 min) cada 30 días; Centralino VoIP AI Voice Pro 164,80 €/mes con 1.000 min | Extracto del buscador sobre [mycentralino.com](https://www.mycentralino.com/receptionist-ai/) y [centralino-voip.cloud](https://centralino-voip.cloud/ai-voice); no verificado |
| Cerebro | Copilot, Claude Team y Gemini cobran lo mismo en euros en toda la zona euro (sección 3.11) | sección 3.11 |
| Cesto (pedidos HoReCa) | Ristoply, Beak, Soplaya y ApeTime: ninguno publica precio. Soplaya es distribuidor con plataforma propia, no software para el distribuidor | [ristoply.com](https://www.ristoply.com/), [b2beak.com](https://www.b2beak.com/), [soplaya.com](https://soplaya.com/) |
| Mudanzas (sector de Lorenzo) | MoveitPro, Moverxpro360, Elromco: programas extranjeros sin precio en Italia. No hay un programa italiano de mudanzas con precio publicado | [capterra.it](https://www.capterra.it/software/154185/moveitpro) |

### R.5.3 Fuentes de banca en Italia

| Fuente | Qué dice | Enlace |
|---|---|---|
| Athena SCF | Coste anual de una SCF en «software operativo (CRM, reportistica, compliance)»: **3.000-9.000 €** (250-750 €/mes) | [athenaconsulenza.it](https://athenaconsulenza.it/costi-aprire-scf/) |
| Athena SCF | Los programas más usados por las SCF son Fee Only Platform y FIDA4advisor; sus precios: «devi sentire direttamente le due aziende… hanno quasi livellato i prezzi». No los publican | [athenaconsulenza.it](https://athenaconsulenza.it/software-per-consulente-finanziario-indipendente-quale-scegliere/) |
| Consultique (Fee Only Platform / APM) | Base de más de 210.000 instrumentos, «Questionario MiFID» y «Reportistica MiFID II automatica (costi ex-ante, ex-post…)». Solo a presupuesto | [consultique.com](https://www.consultique.com/it/come-diventare-consulente-finanziario/avvio-alla-professione/software-consulente-finanziario/) |
| Finanza.tech (análisis de empresas, no MiFID) | T.E.D. 147,54 €/mes; T.E.D. plus 250 €/mes. Referencia de lo que paga el sector por una herramienta profesional | [finanza.tech](https://www.finanza.tech/piani-e-prezzi) |
| InfoCert GoSign Business (firma, lo más parecido a Compilo) | 249 €/usuario/año | Extracto del buscador sobre [Capterra](https://www.capterra.com/p/239356/GoSign/pricing/); no verificado |
| FIDA (datos de fondos italianos) | Datos de fondos, ETF y productos de seguros por API y DataFeed; más de 150 clientes institucionales. Sin precio | [FundsPeople](https://fundspeople.com/it/fida-fonte-indipendente-di-dati-analisi-e-piattaforme-finanziarie/) |
| Objectway, Prometeia, MFE, Moneyfarm B2B, Morningstar Italia | No publican precio. Objectway factura más de 120 M€ y tiene más de 250 clientes: no compite en el tamaño de nuestro cliente | [Business Wire](https://www.businesswire.com/news/home/20250801871349/it) |
| OCF, relación anual (julio de 2026) | **103 SCF** y **851 consultores autónomos** a cierre de 2025 (en España, 96 EAF y 58 EAFN) | [Teleborsa / Borsa Italiana](https://www.borsaitaliana.it/borsa/notizie/teleborsa/economia/consulenti-finanziari-cresce-albo-aumentano-aspiranti-in-particolare-i-giovani-157_2026-07-07_TLB.html?lang=it) |

### R.5.4 ¿Valen los precios de España tal cual?

- **IVA del 22 %:** no cambia nada. Los precios son sin IVA. Un servicio B2B vendido a una empresa italiana tributa en Italia por inversión del sujeto pasivo: el cliente se autoliquida el 22 % y, si tiene actividad sujeta (taller, mudanzas, retail, SCF), se lo deduce. Solo es un coste para un banco, que apenas deduce, igual que el 21 % en España.
- **Poder adquisitivo:** casi igual (los dos, a menos de un 10 % de la media de la UE).
- **Tarifas del sector:** más altas en Italia. La hora de una software house va de 60 a 150 €/h (en España, 60-120 €/h) y el coste laboral es un 15-20 % mayor. El canon anual del 15-25 % es la misma regla. **Hay margen para cobrar igual o un poco más, nunca menos.**
- **El SaaS de catálogo es igual de barato o más:** officina.it desde 29 €, Voicierge con 1.000 minutos por 129 €, Invoox con 500 facturas por 49 €. Igual que en España, nuestro cliente es la empresa mediana que no encaja en el catálogo, no la pequeña.
- **Coste propio:** AWS cuesta lo mismo (la región de Milán, `eu-south-1`, cuesta algo más que Irlanda; se puede seguir en Irlanda). El soporte en italiano lo da Lorenzo de primera línea, o Christian por escrito. La hora extra sube a **85 €/h** (urgencias 120 €/h) para alinearla con las software houses italianas.

**Regla aplicada:** la cuota es **igual que en España** en todas las herramientas, porque ya está dentro del mercado italiano y lo que cuesta (AWS, IA y horas) es lo mismo. La **implantación sube solo donde hay trabajo real de adaptación a Italia**: conectores o normas que en España no existen.

### R.5.5 Precio final único en Italia

Sin IVA. Las horas incluidas y los límites de uso son los mismos que en España (tabla R.3).

| Herramienta | Implantación | Cuota/mes | Uso incluido y exceso | Horas | ¿Igual que en España? Por qué |
|---|---|---|---|---|---|
| Inspecheck | **12.000 €** (piloto 2.500 €) | **390 €** | Sin límite de usuarios | 3 h | **Igual.** SafetyCulture cobra lo mismo en toda Europa. La traducción de la interfaz al italiano entra en la implantación |
| Inspecheck Auto | **9.000 €** (piloto 2.500 €) | **290 €** | Sin límite de mecánicos | 2 h | **Igual.** El software de taller italiano (29-199 €/mes) es para el taller independiente, que tampoco aquí es nuestro cliente. A Lorenzo: concesionarios y redes de talleres |
| Synchronex (rilevazione presenze) | **7.900 €** | **290 €** | Sin precio por trabajador | 2 h | **Implantación +1.000 €.** Hay que adaptar el convenio (CCNL) y exportar las horas al programa de nóminas del consulente del lavoro (Zucchetti, TeamSystem) para el Libro Unico del Lavoro. La cuota está dentro de los 150-400 €/mes que cuesta en Italia una solución completa para 20-30 trabajadores |
| Contalia | **2.900 €** | **290 €** | **1.000 documentos/mes**; documento extra **0,10 €** | 2 h | **Implantación distinta; cuota igual.** El precio de 1.500 € solo está publicado en España y depende del conector con A3. En Italia hay que leer el XML del SDI (que llega por el canal que el cliente ya tiene: Aruba, Fatture in Cloud o su commercialista) y conectar con TeamSystem o Zucchetti. Los dos conectores son trabajo nuevo. Aviso: el XML del SDI ya lo contabiliza TeamSystem solo, así que Contalia aporta en el 30-50 % restante (proveedores extranjeros, tickets, papel) y en el control de duplicados y cuadres. Solo tiene sentido a partir de unos 300 documentos al mes; por debajo, Invoox (49 € con 500 facturas) es más barato |
| Sensobox | **9.900 €** (prueba 1.500 €) | **290 €** | Sin límite de usuarios | 2 h | **Igual.** Odoo cobra lo mismo en euros en Italia y el trabajo es por proceso, no por país |
| Llamadas | **4.900 €** | **490 €** | **1.000 minutos/mes**; minuto extra **0,25 €** | 2 h | **Cuota igual, minuto extra más barato.** En Italia, Voicierge da 1.000 minutos por 129 € y cobra el extra a 0,11-0,15 €/min. Nuestros 490 € se defienden igual que en España (preguntas propias del cliente, conexión con su agenda: Voicierge las cobra «a preventivo»), pero 0,30 € por minuto chirría al lado de 0,15 €. 0,25 € sigue cubriendo el doble del coste (0,12 €). Hace falta un número italiano (+39) en la implantación |
| Cerebro | **6.900 €** | **390 €** | **15 usuarios**; usuario extra **15 €/mes** | 2 h | **Igual.** Copilot y Claude Team cuestan lo mismo en euros; el modelo funciona en italiano sin trabajo extra |
| Cesto (desarrollo parecido) | **18.000 €** | **590 €** | — | 4 h | **Igual.** Las plataformas HoReCa italianas (Ristoply, Beak) no publican precio y el desarrollo a medida es el mismo trabajo |
| Advisa | **13.900 €** | **490 €** | Hasta 10 asesores; asesor extra 39 €/mes | 4 h | **Implantación +1.900 €.** Interfaz e informes en italiano y reglas de Consob y OCF: unas 25 h. La cuota cae dentro de los 250-750 €/mes que gasta una SCF en software |
| Test MiFID (questionario MiFID) | **3.900 €** (incluido con Advisa) | **190 €** (incluido con Advisa) | — | 1 h | **Igual.** Es la misma norma europea (directrices de ESMA sobre idoneidad) |
| Informe ex post (rendicontazione costi ex post) | **4.900 €** | **290 €** | Informe anual a todos sus clientes | 2 h | **Igual.** Misma norma; las pautas de ASCOFIND para el formato entran en la implantación |
| Compilo (moduli di sottoscrizione) | **2.900 € + 490 € por modelo de boleta** | **190 €** | 5 modelos mantenidos; modelo extra 25 €/mes | 1 h | **Igual.** Ya está hecho para Italia. Es la puerta de entrada y no conviene encarecerla |
| Fondia (dati fondi) | **6.900 €** | **290 €** | Sin licencia de datos (FIDA, Morningstar, etc., a cargo de la entidad) | 2 h | **Igual.** El trabajo es conectar fuentes, igual en los dos países |
| **Hora extra** | **85 €/h**; urgencias fuera de horario, 120 €/h | | | | **Distinta** (en España, 75 € y 110 €). Software houses italianas a 60-150 €/h y soporte en italiano |

**Para Lorenzo:** en los sectores que trabaja, el producto natural para **mudanzas** es Sensobox (presupuestos, órdenes de trabajo y planificación sin Excels) y, si recibe muchas llamadas para pedir presupuesto, Llamadas. No hay un programa italiano de mudanzas con precio publicado contra el que compararse. Para **retail y distribución**, Cesto y Contalia. Para **automoción**, Inspecheck Auto en concesionarios y Synchronex.

**El bloqueo de la duda 1 sigue en pie también en Italia:** el código de banca es de Allfunds/Finametrix y no se puede instalar en un cliente sin su autorización por escrito. Estos precios son para cuando eso se resuelva. Lo mismo vale para Inspecheck, Inspecheck Auto y Synchronex, que son código de Aktrion (duda 2).
