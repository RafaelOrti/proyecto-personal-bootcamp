# Precios para Ecuador (oct-2026)

**Fecha:** 4-oct-2026 · **Para:** Manuel Dueñas (Quito), sectores telecos, distribuidores, contabilidad y banca · **Estado:** propuesta para que Rafa decida. Base: [`precios-orientativos-productos-oct-2026.md`](precios-orientativos-productos-oct-2026.md) (precios de España).

Todo en **dólares (USD), sin IVA**. Tipo de cambio para comparar con España: 1 € = 1,1225 $ (BCE, 2-oct-2026, el mismo del documento de España).

---

## 1. Precios propuestos

Un único precio por herramienta, sin horquillas.

| Herramienta | Implantación | Cuota/mes (AWS, copias, monitorización, actualizaciones y soporte) | Uso incluido | Coste AWS + IA/voz/mes | Margen bruto (cuota ÷ coste) | Margen tras retención del 25 % |
|---|---|---|---|---|---|---|
| **Inspecheck** (instalaciones de técnicos, flota, recepción de mercancía) | 6.900 $ (piloto 1.500 $) | 290 $ | Usuarios ilimitados; 1 h de soporte al mes | 43 $ | ×6,7 | ×5,1 |
| **Sensobox** («sin Excels»: pedidos, rutas, existencias y cobros) | 5.900 $ (prueba de concepto 900 $) | 190 $ | Usuarios ilimitados; 1 h de soporte al mes | 39 $ | ×4,9 | ×3,7 |
| **Contalia** (comprobantes del SRI y facturas con IA → su sistema contable) | 1.500 $ | 190 $ | Hasta 2.000 comprobantes al mes, de ellos hasta 300 en papel o PDF leídos con IA; comprobante extra 0,05 $ | 48 $ | ×4,0 | ×3,0 |
| **Llamadas** (recepcionista telefónica con IA) | 2.900 $ | 590 $ | 1.000 min de llamadas y número ecuatoriano incluidos; minuto extra 0,35 $; 2 h de soporte | 214 $ | ×2,8 | ×2,1 |
| **Cerebro** (asistente interno con sus documentos) | 3.900 $ | 390 $ | Hasta 15 usuarios y unas 1.650 preguntas al mes; 2 h de soporte | 110 $ | ×3,5 | ×2,7 |
| **Chatbot de WhatsApp** (pedidos y consultas de clientes; desarrollo sobre la base de Cerebro, no es un producto existente) | 2.900 $ | 390 $ | Hasta 2.000 conversaciones al mes; conversación extra 0,15 $; 2 h de soporte | 98 $ | ×4,0 | ×3,0 |
| **Test de perfil del inversionista** (el Test MiFID adaptado a la norma ecuatoriana) | 2.500 $ | 190 $ | Usuarios ilimitados; 1 h de soporte | 25 $ | ×7,6 | ×5,7 |
| Advisa | **No ofrecer** | | | | | |
| Informe ex post de costes | **No ofrecer** | | | | | |
| Compilo | **No ofrecer** | | | | | |
| Fondia | **No ofrecer** | | | | | |

**Otras condiciones:**
- **Cambios y funciones nuevas:** 50 $/h (en España, 75 €/h ≈ 84 $/h).
- **Implantación remota.** Los viajes a Ecuador van aparte.
- **Sin permanencia** y con un mes de preaviso, igual que en España.
- **«Margen tras retención»:** la cuota multiplicada por 0,75 (ver la sección 4) y dividida entre el coste. Es lo que de verdad le queda a Codeintime si el cliente retiene el 25 % del impuesto a la renta.
- **Lo que no descuentan los márgenes:** la comisión de Manuel ni el porcentaje que pueda llevarse Aktrion (Inspecheck) o Allfunds (banca).

**Comparación con España:**

| Herramienta | España (sin IVA) | Ecuador | Ratio |
|---|---|---|---|
| Inspecheck | 12.000 € + 390 €/mes (13.470 $ + 438 $) | 6.900 $ + 290 $ | 0,51 / 0,66 |
| Sensobox | 9.900 € + 290 €/mes (11.113 $ + 326 $) | 5.900 $ + 190 $ | 0,53 / 0,58 |
| Contalia | 1.500 € + 290 €/mes (1.684 $ + 326 $) | 1.500 $ + 190 $ | 0,89 / 0,58 |
| Llamadas | 4.900 € + 490 €/mes (5.500 $ + 550 $) | 2.900 $ + 590 $ | 0,53 / **1,07** |
| Cerebro | 6.900 € + 390 €/mes (7.745 $ + 438 $) | 3.900 $ + 390 $ | 0,50 / 0,89 |
| Test MiFID | 3.900 € + 190 €/mes (4.378 $ + 213 $) | 2.500 $ + 190 $ | 0,57 / 0,89 |

**Regla aplicada** (razonada en la sección 5):
- **Implantación ≈ 0,55 veces la de España.** Es trabajo de personas, y en Ecuador la hora se paga a la mitad.
- **Cuota entre 0,6 y 0,9 veces la de España.** AWS, la IA y la voz cuestan lo mismo en dólares, y el software de suscripción se vende allí casi al mismo precio que en España.
- **Suelo de la cuota:** cubrir 3 veces el coste.
- **Excepción, Llamadas:** la telefonía en Ecuador es mucho más cara que en España (sección 2.3), y su cuota sale por encima de la española.

---

## 2. Costes en Ecuador

### 2.1 Región de AWS: `us-east-1` (Virginia)

**Precios leídos en la API de precios de AWS** (`aws pricing get-products`, 4-oct-2026), Linux y bajo demanda:

| Partida | us-east-1 | sa-east-1 (São Paulo) | Diferencia |
|---|---|---|---|
| EC2 t4g.medium | 0,0336 $/h (24,53 $/mes) | 0,0536 $/h (39,13 $/mes) | +60 % |
| EC2 t4g.large | 0,0672 $/h (49,06 $/mes) | 0,1072 $/h (78,26 $/mes) | +60 % |
| Disco gp3 | 0,08 $/GB-mes | 0,152 $/GB-mes | +90 % |
| Snapshots | 0,05 $/GB-mes | 0,068 $/GB-mes | +36 % |
| S3 Standard | 0,023 $/GB-mes | 0,0405 $/GB-mes | +76 % |
| IP pública | 0,005 $/h | 0,005 $/h | = |

**Instalación tipo de Inspecheck:** 42,8 $/mes en Virginia frente a unos 65 $/mes en São Paulo (+52 %).

**Latencia:**
- El tráfico de Ecuador sale hacia EE. UU. por Miami.
- En la prueba de enrutamiento por latencia de Route 53, el 100 % de las peticiones desde Ecuador fue a `us-east-1` — [openmymind.net](https://www.openmymind.net/How-Good-Is-Amazons-Route-53-Latency-Based-Routing/). El dato es de 2013, pero la topología de cables no ha cambiado de lado.
- Entre las dos regiones de AWS hay unos 115 ms — [economize.cloud](https://www.economize.cloud/resources/aws/latency/us-east-1-vs-sa-east-1/). São Paulo no está más cerca de Quito por red.

**Conclusión: `us-east-1`**, que además tiene todos los modelos de Claude en Bedrock. Sin datos en la UE no hace falta el endpoint regional europeo, y la IA sale un 10 % más barata que en España.

**Coste de AWS por herramienta** (mismas configuraciones que en España, con precios de Virginia):

| Herramienta | Configuración | $/mes |
|---|---|---|
| Inspecheck | t4g.medium 24,53 + disco 50 GB 4,00 + snapshots 3,75 + IP 3,65 + S3 150 GB 3,95 + dominio, CloudWatch y correo 2,94 | **42,8** |
| Sensobox | t4g.medium 24,53 + disco 40 GB 3,20 + snapshots 3,00 + IP 3,65 + S3 1,65 + resto 2,94 | **39,0** |
| Contalia | t4g.medium 24,53 + disco 50 GB 4,00 + snapshots 3,75 + IP 3,65 + S3 2,80 + resto 3,04 | **41,8** |
| Llamadas | Igual que Sensobox | **39,0** |
| Cerebro | t4g.large 49,06 + disco 100 GB 8,00 + snapshots 7,50 + IP 3,65 + S3 2,80 + resto 2,94 | **74,0** |
| Chatbot de WhatsApp | t4g.medium 24,53 + disco 50 GB 4,00 + snapshots 3,75 + IP 3,65 + S3 2,80 + resto 2,94 | **41,7** |
| Test de perfil | t4g.small 12,26 + disco 30 GB 2,40 + snapshots 2,25 + IP 3,65 + resto 3,90 | **24,5** |

### 2.2 IA

Precios de Anthropic sin el recargo europeo del 10 %: Haiku 4.5 a 1 $ / 5 $ y Sonnet 5.5 a 2 $ / 10 $ por millón de tokens (entrada / salida). Textract AnalyzeExpense: 0,01 $ por página. Son las mismas fuentes que en el documento de España.

| Herramienta | Suposición | Coste unitario | Coste del uso incluido |
|---|---|---|---|
| Contalia | Factura en papel o PDF: 1,5 páginas de Textract + 3.000 / 500 tokens de Haiku. **El XML del SRI no usa IA**: se lee directamente | 0,0205 $ por documento leído con IA | 300 × 0,0205 = **6 $** |
| Cerebro | 8.000 / 600 tokens de Sonnet por pregunta | 0,022 $ por pregunta | 1.650 × 0,022 = **36 $** |
| Chatbot de WhatsApp | 6 turnos × (3.000 / 150 tokens) de Haiku por conversación | 0,0225 $ por conversación | 2.000 × 0,0225 = **45 $**, más 1.000 plantillas «utility» de Meta × 0,0113 $ = **11 $** |

**Contalia en Ecuador es otra herramienta que en España.**
- Nueve de cada diez facturas son electrónicas — [Primicias](https://primicias.ec/noticias/economia/facturacion-electronica-crece-ecuador), sep-2022.
- El proveedor tiene que enviar el XML al receptor, y el SRI lo publica en «comprobantes recibidos».
- Así que el grueso del trabajo no es leer facturas con IA: es recoger los XML (del correo o del portal del SRI), validarlos, clasificarlos y asentarlos en el sistema contable del cliente (Contífico, Odoo u otro).
- La IA queda para las facturas del exterior, los tickets y el papel.

### 2.3 Voz y telefonía (Llamadas)

| Proveedor | Número ecuatoriano | Llamada entrante | Saliente a fijo / móvil | Fuente |
|---|---|---|---|---|
| **Twilio** | 34 $/mes (local) | 0,0107 $/min | 0,3162 / 0,5298 $/min | [twilio.com/voice/pricing/ec](https://www.twilio.com/en-us/voice/pricing/ec) (leído en la página) |
| Zadarma | Solo 1-800: 114 €/mes y 150 € de alta | Según su plan | 0,079-0,098 €/min a fijo; 0,164-0,205 €/min a móvil | [zadarma.com números](https://zadarma.com/en/tariffs/numbers/ecuador/) y [llamadas](https://zadarma.com/en/tariffs/calls/ecuador/) (leído en la página) |
| FlyNumber | 99,95 $/mes, local o 1-800 (1-800 con 306 $ de alta) | Más el minuto | | [flynumber.com](https://flynumber.com/cities/ecuador/toll_free) (extracto del buscador) |
| Plivo (SIP) | No admite entrantes en Ecuador | | 0,195 / 0,46 $/min | [plivo.com](https://www.plivo.com/sip-trunking/pricing/ec/) (leído en la página) |
| Autocalls (plataforma de voz IA) | 40 $/mes | 0,01 $/min de operador + 0,09-0,20 $/min de IA según el plan | 0,1958 / 0,33 $/min | [autocalls.ai/country/ecuador](https://autocalls.ai/country/ecuador) (leído en la página) |
| CNT, Claro, Netlife (troncal SIP local) | No publican precio | | | |

**La elección es Twilio:** número local a 34 $/mes y entrante a 0,0107 $/min. Puede que pida documentación del cliente para el número; no lo he comprobado.

**Voz IA:** la misma pila de Vapi que en España (plataforma, transcripción, voz y modelo) sale a 0,09-0,13 $/min ([vapi.ai/pricing](https://vapi.ai/pricing), en el documento de España). Calculo con **0,13 $ + 0,0107 $ = 0,14 $/min**.

| Concepto | $/mes |
|---|---|
| AWS | 39 |
| Número de Twilio | 34 |
| 1.000 min × 0,1407 $ | 141 |
| **Total** | **214** |

**Si el cliente es una teleco con su propia centralita o troncal SIP** (lo normal en el sector de Manuel), las llamadas entran a Vapi por SIP sin número de Twilio. El coste baja a unos 169 $/mes y el margen sube a ×3,5 bruto.

**Las llamadas salientes en Ecuador son caras** (0,20-0,53 $/min de operador). Los recordatorios salientes no van incluidos y se presupuestan aparte.

### 2.4 WhatsApp (chatbot)

**Precios de Meta:**
- Ecuador está en la región «Rest of Latin America» — [Meta, WhatsApp pricing](https://developers.facebook.com/docs/whatsapp/pricing).
- Las conversaciones de servicio (respuestas a un cliente que escribe, dentro de 24 h) son **gratis** desde el 1-nov-2024 (misma página).
- Mensajes iniciados por la empresa en Ecuador:
  - Marketing: 0,05-0,07 $.
  - Utility: 0,02-0,04 $.
  - Autenticación: 0,02 $.
  - [chatdaddy.tech](https://chatdaddy.tech/blog/whatsapp-business-api-ecuador), abr-2026; tercero, no verificado.
- Otra fuente da 0,0740 $ en marketing y 0,0113 $ en utility para Ecuador (extracto del buscador; no lo he podido leer en la tarifa de Meta).
- Calculo con 0,0113 $ las confirmaciones de pedido. Si fuera 0,03 $, el coste subiría 19 $/mes y el margen seguiría por encima de ×3,4 bruto.

---

## 3. Mercado y competencia en Ecuador

### 3.1 Desarrollo a medida y mantenimiento

**Tarifas por hora:**
- **Clutch, empresas de desarrollo en Ecuador** — [clutch.co/ec/developers](https://clutch.co/ec/developers) (leído en la página). De las 30 que publican tarifa:
  - 4 están por debajo de 25 $/h;
  - **13 están en 25-49 $/h**;
  - 10 están en 50-99 $/h;
  - 3 están en 100-149 $/h.
  - Proyecto mínimo: de 1.000 a 5.000 $ en las pequeñas (Big Project, Intelgi e Intellek en Guayaquil; WebCreek, Allient y doIT en Quito) y de 50.000 a más de 100.000 $ en las grandes (Kruger, Devsu, Formos).
- **Lemon.io, informe de 2026:**
  - Desarrollador «middle»: 30-35 $/h.
  - Senior: 40-47 $/h; mediana senior, 45 $/h.
  - [lemon.io/rate-calculator/ecuador](https://lemon.io/rate-calculator/ecuador/) (leído en la página). Son autónomos que trabajan para el exterior, así que es el techo del mercado local.
- **Mediana de las empresas de desarrollo en Ecuador:** 37 $/h. Quito y Guayaquil, un 5-10 % por encima del resto del país. — Extracto del buscador sobre [GoodFirms](https://www.goodfirms.co/directory/country/top-software-development-companies/ecuador) y Lemon.io (la web de GoodFirms devolvió 403).

**Proyectos de ERP:**
- **Odoo:** el estimador de «paquetes de éxito» da de 3.060 a 21.250 $ por proyecto de pyme, y «el 80 % en 200 horas o menos». La hora de desarrollo de un partner está en 30-100 $ — [cleverence.com](https://www.cleverence.com/articles/sistemas-erp-es/understanding-the-cost-of-odoo-setup-implementation-4837261/) (extracto del buscador, no verificado).
- **Paquetes oficiales de Odoo:** 25 h por 1.700 € (≈ 1.908 $); 50 h por 3.000 € (≈ 3.368 $); 100 h por 5.400 €; 15 % de descuento para clientes nuevos — [odoo.com/es/pricing-packs](https://www.odoo.com/es/pricing-packs) (leído en la página; solo se muestra en euros).
- **Partners de Odoo en Ecuador:** GAHEOS (Gold, Guayaquil), Compañía Group Solutions (Silver, Guayaquil) e INTI Tecnología (Silver, Cuenca) — [erpresearch.com](https://erpresearch.com/odoo-partners/gaheos-s-a). No publican precios.

**Planes de mantenimiento de agencias de Quito y Guayaquil:** no he encontrado ninguno publicado con precio. Las agencias lo dan a presupuesto, y tampoco he encontrado licitaciones del SERCOP con importe para software a medida.

**Lo que significa para nosotros:**
- Nuestras implantaciones equivalen a unos **50 $/h**: 6.900 $ son unas 138 h. Es la franja media-alta del mercado (Clutch: 25-99 $/h).
- En España, 12.000 € a 75 €/h son unas 160 h. Las horas por proyecto son casi las mismas.

### 3.2 Competencia por herramienta

**Chatbots y asistentes de WhatsApp:**
- **Chattigo:** Grow Up 195 $/mes, Business 349 $ y Corporate 449 $, más el coste de Meta con un 10 % de recargo. Ejemplo de una empresa mediana: unos 545 $/mes. — [blog.chattigo.com](https://blog.chattigo.com/whatsapp-business/cuáles-son-las-tarifas-comunes-para-usar-un-chatbot-con-la-api-de-whatsapp-business), feb-2026 (leído en la página).
- **SleekFlow:** desde 149 $/mes; Premium a 349 $/mes pagando al año. **YCloud Pro:** 89 $/mes. **Wassenger:** 39,90 $/mes. — Extracto del buscador sobre [sleekflow.io](https://sleekflow.io/es/whatsapp-pricing-calculator), [ycloud.com](https://www.ycloud.com/es/pricing) y [wassenger.com](https://wassenger.com/pricing?lang=es), no verificado.
- **Jelou** (ecuatoriana, nació como chatbot de un banco de Ecuador y opera en 13 países): no publica precios y ha dejado de cobrar por conversación — [Vistazo](https://www.vistazo.com/negocios/empresas/2026-06-18-ecuador-jelou-startup-ecuatoriana-convirtio-whatsapp-banco-BE11042223), jun-2026.
- **Rango general:** un agente de IA en WhatsApp va de unos 50 $/mes a más de 3.000 $ de inversión inicial — [leadsales.io](https://leadsales.io/blog/cuanto-cuesta-implementar-chabot-con-ia-para-whatsapp/) (tercero, no verificado).
- **Conclusión:** las plataformas cuestan 150-450 $/mes y el bot hay que construirlo o configurarlo aparte. Nuestro chatbot, a 2.900 $ + 390 $/mes con la IA incluida, está en la misma franja de cuota.

**Voz con IA:**
- **Autocalls:** 0,09-0,20 $/min de IA, más 0,01 $/min de operador y un número de 40 $/mes — [autocalls.ai](https://autocalls.ai/country/ecuador). Con 1.000 min, 130-250 $/mes, pero es una plataforma para montarlo uno mismo, sin la integración con su CRM ni su protocolo.
- No he encontrado recepcionistas de IA ecuatorianas con precio publicado.

**Asistente interno** (precios globales en dólares, iguales en Ecuador):
- Claude Team: 20-25 $/usuario/mes.
- ChatGPT Business: 20-25 $/usuario/mes.
- Microsoft 365 Copilot: unos 30 $/usuario/mes.
- (Fuentes en el documento de España.) Con 15 usuarios son 300-450 $/mes.

**Inspección y servicio técnico:**
- **GoAudits:** 10-30 $/usuario/mes. **SafetyCulture (Mitti):** 24-29 $/usuario/mes. Con 40 técnicos, 400-1.160 $/mes. (Fuentes en el documento de España; el precio en dólares es el mismo.)
- **Fracttal** (mantenimiento, chilena, muy implantada en Latinoamérica): solo a presupuesto — [fracttal.com/es/precios-usd](https://www.fracttal.com/es/precios-usd) (leído en la página: es un formulario).
- **Conclusión:** una teleco con 40 instaladores paga a SafetyCulture unos 12.000 $/año. Inspecheck sale por 10.380 $ el primer año y 3.480 $ los siguientes.

**ERP y distribución:**
- **Siigo Contífico** (Contífico, hoy de Siigo; precios anuales sin IVA y con descuento de primer año):
  - Sistema contable: Gestión Plus 312 $/año, Esencial 352,80 $, Plus 443,25 $ (3 usuarios y 1 bodega) y Premium 567 $ (5 usuarios, varias bodegas y API ilimitada).
  - Punto de venta + sistema: 741,60-810 $/año.
  - [siigo.com/ec/planes](https://www.siigo.com/ec/planes/) (leído en la página).
- **Odoo:** Estándar 11,90-14,90 €/usuario/mes y Personalizado 22,90-27,90 € (≈ 13-31 $) — [odoo.com/es_EC/pricing](https://www.odoo.com/es_EC/pricing) (leído en la página; muestra euros). Con 15 usuarios: unos 200-470 $/mes, más el partner.
- **Conclusión:**
  - Contífico es muy barato (25-50 $/mes), pero es contabilidad y facturación estándar: no lleva rutas ni pedidos a medida.
  - Sensobox (5.900 $ + 190 $/mes) compite con un Odoo implantado: 3.000-21.000 $ de partner más 200-470 $/mes de licencias.
  - Sensobox tiene que emitir la factura electrónica a través de un emisor autorizado (Dátil o similar). Ese coste, de 8 a 34 $/mes, lo paga el cliente.

**Facturación electrónica y OCR:**
- **Dátil:** Lite 8 $/mes (60 documentos), Plus 14 $ (120) y Pro 34 $ (1.200, con inventario e integración contable); 12 meses por el precio de 10; certificado de firma de 20 $/año — [datil.com/precios](http://datil.com/precios) (leído en la página).
- **Siigo Contífico, facturación:** de gratis (24 documentos al año) a 91,43 $/año (ilimitados). **Plan Contador Ilimitado:** 63 $/año — [siigo.com/ec/planes](https://www.siigo.com/ec/planes/).
- **Descarga masiva de XML del SRI:** hay varias extensiones de Chrome (XML Manager, TributaFácil, SmartXml, ContaBot Pro, UpConta y Leviatán) — [extscope.org](https://extscope.org/extension/gbkbepicfihgbemoajgahpmaljcffjkm). Descargan los XML, pero no los asientan en la contabilidad.
- **Conclusión:**
  - Descargar los XML ya es barato o gratis en Ecuador.
  - Contalia se vende como la **contabilización automática** de los comprobantes de todos los clientes de un estudio contable, en su sistema.
  - Por eso la implantación queda en 1.500 $, igual que en España en número: es la puerta de entrada.

**Software para casas de valores y administradoras de fondos:**
- No he encontrado ningún proveedor con precio publicado.
- Las bolsas usan Decevale y el DCV del Banco Central para la custodia — [derechoecuador.com](https://derechoecuador.com/?p=16891).

### 3.3 Banca: ¿hay un equivalente de MiFID en Ecuador?

**Hay perfil de riesgo y deber de conocer al cliente, pero no un MiFID completo:**
- **Resoluciones 598-2020-V y 599-2020-V de la Junta:** el archivo de cada cliente de una casa de valores tiene que incluir el **«perfil de riesgo del cliente»** — [Primicias, 8-oct-2020](https://primicias.ec/noticias/economia/junta-monetaria-reformas-mercado-valores-ecuador) (leído en la página).
- **Asocaval** (asociación de casas de valores) enumera como obligaciones de los intermediarios el «conocimiento del cliente, perfilamiento, idoneidad, revelación de riesgos» — [Primicias, 17-jul-2026](https://www.primicias.ec/revistagestion/analisis/replica-institucional-asocaval-casas-valores-ecuador-mercado-regulacion-128234/) (leído en la página).
- **Regulador y supervisor:** la Junta de Política y Regulación Financiera regula y la Superintendencia de Compañías, Valores y Seguros supervisa.
- **Costes:** no he encontrado ninguna obligación de **informe ex post de costes** ni el formato FinDatEx/EMT.

**El mercado es pequeño y casi todo renta fija:**
- En 2025 se negociaron 18.223 M$, el **99,2 % en renta fija**, y había 25.291 inversores personas naturales — [Vistazo, 27-jul-2026](https://www.vistazo.com/negocios/sectores/2026-07-27-crecimiento-historico-mercado-valores-ecuatoriano-IC11131393) (leído en la página).
- **85 fondos de inversión gestionados por 34 administradoras**, con 3.115 M$ en julio de 2026 y más de 400.000 partícipes — [Primicias](https://www.primicias.ec/economia/administradora-fondos-inversion-reglas-patrimonio-ecuador-131217/) (leído en la página).

**Conclusión por módulo:**

| Módulo | ¿Tiene sentido en Ecuador? | Motivo |
|---|---|---|
| Test MiFID → **Test de perfil del inversionista** | **Sí**, adaptado | La norma exige el perfil de riesgo en el archivo del cliente. Encaja con casas de valores y administradoras de fondos |
| Advisa | No, por ahora | Es asesoramiento y carteras de fondos para EAF. En Ecuador el negocio es intermediar renta fija; casi no hay asesoramiento de carteras |
| Informe ex post de costes | No | No hay obligación equivalente |
| Compilo | No | Solo tiene boletas italianas; las de los fondos ecuatorianos son contratos propios de cada administradora |
| Fondia | No | 85 fondos locales sin proveedores de datos tipo Morningstar; los datos los publica cada administradora |

A esto se suma el bloqueo de propiedad intelectual de Allfunds (sección 7).

---

## 4. Impuestos: factura una LLC de Wyoming a una empresa ecuatoriana

**No es asesoramiento fiscal.** Antes del primer contrato hay que validarlo con un asesor tributario ecuatoriano.

### 4.1 Los tres impuestos

| Impuesto | Quién lo paga | Tarifa | ¿Lo recupera el cliente? | Fuente |
|---|---|---|---|---|
| **IVA sobre la importación de servicios** (incluido el software, el SaaS y la nube) | El cliente: emite una **liquidación de compra** y se autorretiene el 100 % del IVA, que declara él mismo | **15 %** (desde 2024; antes, 12 %) | **Sí**, como crédito tributario, si sus ventas llevan IVA (telecos, distribuidores y estudios contables). **No**, o solo en parte, si vende servicios con IVA del 0 %: los servicios financieros y bursátiles (casas de valores y administradoras) | [ECIJA](https://www.ecija.com/actualidad-insights/ecuador-iva-en-servicios-digitales/) (incluye «software como un servicio (SaaS)»); [Andersen, TIPS 47-2020](https://ec.andersen.com/wp-content/uploads/2020/09/TIPS-47-2020-IVA-servicios-digitales.pdf); tarifa del 15 % en [hacecuentas.com](https://hacecuentas.com/ec/impuestos/iva-y-consumo). El 0 % de los servicios financieros es el artículo 56 de la LRTI (no lo he leído en la fuente primaria) |
| **Retención del impuesto a la renta** sobre pagos al exterior | El cliente la descuenta de nuestra factura y la paga al SRI. **A Codeintime llega el resto** | **25 %** (no hay convenio de doble imposición entre Ecuador y EE. UU.). **37 %** si el pago va a un paraíso fiscal o a un régimen fiscal preferente | No es un coste suyo: sale de nuestra factura | [Primicias, oct-2022](https://primicias.ec/noticias/economia/ecuador-lista-paraisos-fiscales) (25 % / 37 %); Ecuador y EE. UU. solo tienen un acuerdo de intercambio de información (2021, ratificado en 2022): [NMS Law](https://nmslaw.com.ec/blog/2022/07/18/ecuador-eeuu-intercambio-informacion-fiscal/) |
| **Impuesto a la salida de divisas (ISD)** | El cliente, sobre lo que transfiere al exterior | **5 %** de tarifa general en 2026 (el Decreto 272 solo baja al 2,5 % o al 0 % ciertas partidas de bienes, no los servicios) | **No**: es coste para el cliente | [Siigo, ISD 2026](https://www.siigo.com/ec/blog/obligaciones-fiscales/impuesto-a-la-salida-de-divisas/); [Primicias, Decreto 272](https://www.primicias.ec/economia/daniel-noboa-decreto272-tarifa-isd-impuesto-salida-divisas-vigencia2026-112835/) |

### 4.2 Riesgo del 37 % por ser una LLC de Wyoming

- **Wyoming no está en la lista** de paraísos fiscales del SRI (Resolución NAC-DGERCGC15-00000052; en EE. UU. solo figuran las Islas Vírgenes). La última reforma, de ago-2025, sacó a Panamá — [Deloitte](https://www.deloitte.com/latam/es/services/tax/perspectives/ec-actualizacion-sobre-paraisos-fiscales-y-su-impacto-en-precios-de-transferencia-transfer-pricing-newsletter.html).
- **Pero el artículo 5 de esa resolución** trata como paraíso fiscal cualquier **régimen** que cumpla dos de estas condiciones (texto leído en el PDF de [NMS Law](https://nmslaw.com.ec/wp-content/uploads/2017/08/TRIBUTAR-PARAISOS_Y_REGIMENES_FISCALES_PREFERENTES.pdf)):
  - (a) que no exija actividad sustancial en la jurisdicción;
  - (b) que su tarifa efectiva sea inferior al 60 % de la ecuatoriana, «o que dicha tarifa sea desconocida por el sujeto pasivo del Ecuador»;
  - (c) y (d), sobre la opacidad de los propietarios y las acciones al portador.
- **Codeintime es una LLC de Wyoming con dos socios residentes en España** (Rafa y Christian, al 50 %). Por defecto tributa como «partnership» transparente: no paga impuesto federal en EE. UU. por rentas de fuera de EE. UU. y no tiene actividad en Wyoming. Cumpliría (a) y (b).
- **Un cliente prudente o su auditor podría retener el 37 %.** Hay que preguntarlo antes de firmar.

### 4.3 Cómo afecta al precio que ve el cliente

Hay dos maneras de presentar el precio.

**A. Precio de la tabla = importe de la factura, y la retención la soporta Codeintime** (es lo que propongo, y así están calculados los márgenes):
- El cliente paga la factura más el 5 % de ISD sobre lo que transfiere (el 75 % de la factura).
- Su coste real es la factura × **1,0375**, más el IVA del 15 %, que recupera si vende con IVA.
- Codeintime cobra el **75 %** (o el 63 % si le retienen el 37 %).

**B. Precio neto para Codeintime** (el cliente asume la retención: «grossing-up»):
- Para que nos lleguen 1.000 $, la factura tiene que ser de 1.333 $.
- El cliente paga 1.333 $ más el 5 % de ISD sobre 1.000 $: unos **1.383 $**, un 38 % más.
- No es competitivo contra las agencias locales, que facturan con IVA y una retención local del 2-3 % que él mismo recupera.

**Ejemplo con Inspecheck, primer año** (6.900 $ + 12 × 290 $ = 10.380 $ facturados):

| Concepto | Opción A | Opción B |
|---|---|---|
| Factura de Codeintime | 10.380 $ | 13.840 $ |
| Retención del 25 % (la paga el cliente al SRI con cargo a la factura) | 2.595 $ | 3.460 $ |
| Lo que llega a Codeintime | **7.785 $** | **10.380 $** |
| ISD del 5 % (sobre lo transferido; coste del cliente) | 389 $ | 519 $ |
| **Coste real para el cliente** | **10.769 $** | **14.359 $** |
| IVA del 15 % autoliquidado (lo recupera una teleco o un distribuidor) | 1.557 $ | 2.076 $ |

**Formas de evitar la retención del 25 %, para que las estudie el asesor:**
1. **Facturar desde España.** Ecuador y España tienen convenio de doble imposición; los beneficios empresariales sin establecimiento permanente tributan solo en España. Hay que ver si el SRI trata el software como regalía (artículo 12, con retención reducida) y qué papeles pide para aplicar el convenio (el certificado de residencia fiscal) — [SRI, absoluciones de consultas 2023](https://asobanca.org.ec/wp-content/uploads/2023/12/Extractos-Absoluciones-de-Consultas-SRI-Julio-a-Septiembre-2023-9-64.pdf). Los dos socios residen en España, pero la que factura es la LLC: hay que ver si el SRI aplica el convenio a una entidad transparente.
2. **Que facture una sociedad ecuatoriana** (de Manuel o un socio local) con IVA y retención local, y pague a Codeintime una licencia o servicio. La retención y el ISD se trasladan a ese pago, pero el cliente ve una factura normal ecuatoriana. Es útil sobre todo con las casas de valores, que no recuperan el IVA.
3. **Comprobar si la retención del 25 % se puede deducir** en el IRPF de Rafa y Christian, que tributan en España por la parte de la LLC que les corresponde (deducción por doble imposición internacional). Si se puede, la opción A deja de ser una pérdida.

---

## 5. Poder adquisitivo: Ecuador frente a España

| Indicador | Ecuador | España | Ratio | Fuente |
|---|---|---|---|---|
| PIB por habitante (dólares corrientes, FMI, 2026) | 7.384 $ | 41.563 $ | 0,18 | [statisticsoftheworld.com (FMI WEO)](https://statisticsoftheworld.com/country/ECU/IMF.NGDPDPC) y [España](https://statisticsoftheworld.com/country/ESP/IMF.NGDPDPC) (extracto del buscador) |
| Salario mínimo anual 2026 | 482 $ × 12 + décimo tercero + décimo cuarto = 6.748 $ | 1.221 € × 14 = 17.094 € ≈ 19.188 $ | 0,35 | [Vistazo](https://www.vistazo.com/2025-12-15-salario-basico-usd-482-2026-ecuador-incremento-dolares-IC10565269); [Real Decreto 126/2026](https://www.arc-legal.es/real-decreto-que-fija-el-salario-minimo-interprofesional-para-2026/) |
| Sueldo de un programador | Mediana backend: 14.023 $/año (OIT; [globalcostdata](https://globalcostdata.com/es/salary/ecuador/backend-developer/)). Talently: 1.200-1.500 $/mes junior y hasta 3.997 $/mes senior ([talently.tech](https://talently.tech/herramientas/ecuador/salario)) | Media: 29.800 €/año ≈ 33.450 $ ([KeepCoding](https://keepcoding.io/blog/cuanto-gana-un-programador-en-espana/)) | 0,42 (mediana de la OIT) | |
| Hora de agencia | Mediana: 37 $/h; la mayoría en 25-49 $/h (Clutch) | Estudios pequeños: 60-120 €/h (≈ 67-135 $); Codeintime: 75 €/h ≈ 84 $ | 0,4-0,55 | Sección 3.1 y documento de España |
| Software de suscripción local | Siigo Contífico: 26-47 $/mes; Dátil: 8-34 $/mes | Holded: 29-199 €/mes; Quipu: 17-59 €/mes | 0,5-0,9 | Sección 3.2 y documento de España |
| Software de suscripción global | Chattigo, SleekFlow, GoAudits, SafetyCulture, Odoo, Claude o Copilot: **mismo precio en dólares** | Igual | ≈ 1,0 | |

**El ratio, razonado:**
- La renta media de Ecuador es una quinta parte de la española. Pero las empresas que comprarían nuestras herramientas (telecos, distribuidores medianos, estudios contables con cartera y casas de valores) compran tecnología en un mercado dolarizado, y gran parte de su software es global y se paga al mismo precio que en España.
- **Lo que de verdad es más barato en Ecuador es la mano de obra:** el programador y la hora de agencia cuestan entre el 40 % y el 55 % que en España. Esa es la referencia del cliente cuando compara una implantación con «que me lo haga una agencia de Quito».
- **Implantación ≈ 0,55 veces la de España** (unos 50 $/h efectivos, en la franja media-alta de Clutch Ecuador).
- **Cuota ≈ 0,6-0,9 veces la de España**, con el suelo de cubrir 3 veces el coste. AWS, la IA y la voz cuestan lo mismo en dólares, y el software de suscripción global no baja de precio en Ecuador.

---

## 6. Detalle por herramienta

### Inspecheck
- **Uso en Ecuador:**
  - telecos: fotos y lista de comprobación de cada instalación del técnico;
  - distribuidores: revisión de la flota y recepción de mercancía.
- **Precio:** 6.900 $ de implantación, piloto de 1.500 $ y 290 $/mes. Sin licencias por usuario.
- **Frente a la competencia:** con 40 técnicos, SafetyCulture cuesta unos 1.000-1.160 $/mes y GoAudits, 400-1.200 $/mes. A tres años, Inspecheck sale por 17.340 $, frente a 36.000-42.000 $ de SafetyCulture.
- **Por debajo de unos 15 usuarios**, la app de catálogo es más barata, y hay que decirlo.

### Sensobox («sin Excels»)
- **Uso en Ecuador:** distribuidores (pedidos, rutas, existencias y cobros en un solo sistema).
- **Precio:** 5.900 $ de proyecto (primer proceso), prueba de concepto de 900 $ y 190 $/mes.
- **Frente a la competencia:** por debajo de un Odoo implantado por partner (3.000-21.000 $ más 200-470 $/mes de licencias con 15 usuarios). Contífico es más barato, pero no hace rutas ni pedidos a medida.
- **Factura electrónica:** va a través de Dátil u otro emisor autorizado, conectado por API. El emisor lo paga el cliente (8-34 $/mes).

### Contalia
- **Uso en Ecuador:** estudios contables con muchos clientes. Recoge los XML de los comprobantes recibidos (del correo o del portal del SRI), los valida y los asienta en el sistema contable del estudio. La IA lee solo el papel, los PDF sin XML y las facturas del exterior.
- **Precio:** 1.500 $ de implantación y 190 $/mes hasta 2.000 comprobantes, de ellos hasta 300 leídos con IA. Comprobante extra: 0,05 $.
- **Tamaño de referencia:** un estudio con 30 clientes y unas 70 compras al mes por cliente suma unos 2.100 comprobantes.
- **Requiere desarrollo nuevo** (no hay A3):
  - la ingesta de XML del SRI;
  - el conector con el sistema contable de cada estudio (Contífico tiene API en el plan Premium; Odoo también).
  - Ver la duda 5.

### Llamadas
- **Uso en Ecuador:** telecos (atención al cliente masiva, la misma pregunta mil veces al día).
- **Precio:** 2.900 $ de implantación y 590 $/mes con 1.000 min y el número; minuto extra a 0,35 $.
- **Es la única herramienta más cara que en España:** el número ecuatoriano cuesta 34 $/mes (en España, 1,7 €) y el margen se queda en ×2,8 bruto y ×2,1 tras la retención.
- **Con una teleco que conecte su propia troncal SIP**, el margen sube a ×3,5 bruto.
- **Para volúmenes de teleco** (5.000 min al mes o más), conviene un paquete aparte: por ejemplo, 1.490 $/mes con 5.000 min, con un coste de unos 780 $ (×1,9). Ver la duda 4.

### Cerebro
- **Uso en Ecuador:** asistente interno de cualquiera de los cuatro sectores (procedimientos, fichas técnicas, contratos). Se enseña como «chatbot».
- **Precio:** 3.900 $ de implantación y 390 $/mes hasta 15 usuarios. Con 15 usuarios cuesta lo mismo que 15 licencias de ChatGPT Business o Claude Team, con los documentos de la empresa conectados y citados.
- **Más de 15 usuarios:** se presupuesta. En España, el tramo de 40 es de 690 €.
- **Bloqueo del documento de España (duda 3), que sigue en pie:** hay que pasarlo a la API antes de instalarlo.

### Chatbot de WhatsApp (nuevo)
- **Uso en Ecuador:**
  - distribuidores: pedidos y consultas de clientes por WhatsApp;
  - telecos: preguntas frecuentes, averías y estado del servicio.
- **No existe como producto.** Es Cerebro con un canal de WhatsApp Business (la API de Meta) y acceso a su catálogo, existencias o tickets.
- **Precio:** 2.900 $ de implantación y 390 $/mes hasta 2.000 conversaciones; conversación extra a 0,15 $. Incluye la IA y los mensajes de servicio, que son gratis en Meta. Las campañas de marketing por WhatsApp no van incluidas.
- **Frente a la competencia:** Chattigo cuesta 195-449 $/mes solo de plataforma, más Meta y el 10 %, y el bot hay que construirlo.

### Test de perfil del inversionista
- **Uso en Ecuador:** casas de valores y administradoras de fondos. Es el cuestionario y el perfil de riesgo que exige la norma (sección 3.3), adaptado a sus productos de renta fija y a sus fondos.
- **Precio:** 2.500 $ de implantación y 190 $/mes.
- **IVA:** estas entidades venden con IVA del 0 %, así que el 15 % de IVA les cuesta de verdad. Su coste real es la factura × 1,19 (IVA + ISD).

---

## 7. Lo que tiene que decidir Rafa

### Bloqueos

1. **Fiscalidad antes del primer contrato.** Con la LLC de Wyoming, el cliente retiene el 25 % (o el 37 %, si su asesor la considera un régimen preferente; sección 4.2) y paga el 5 % de ISD.
   - Los precios de la tabla suponen que **Codeintime soporta la retención** (opción A): cobra el 75 % y los márgenes de la tabla ya lo descuentan.
   - Hay que decidir entre cuatro caminos:
     - soportar la retención (opción A);
     - repercutirla al cliente (opción B: +38 % para él, poco competitivo);
     - facturar desde España con el convenio entre España y Ecuador;
     - facturar a través de una sociedad ecuatoriana (¿Manuel tiene una?).
   - Mi recomendación: consulta con un asesor tributario ecuatoriano antes de mandar la primera oferta.
2. **Banca: el código es de Allfunds/Finametrix** (la duda 1 del documento de España). El Test de perfil es parte de Advisa, así que tampoco se puede instalar sin autorización. Mientras tanto, Manuel no debería dar cifras de banca.
3. **Inspecheck es código de Aktrion.** El acuerdo por escrito tiene que cubrir también la venta en Ecuador.

### Decisiones de precio

4. **Llamadas:**
   - ¿Aceptas 590 $/mes, más que en España, con un margen de ×2,1 tras la retención?
   - Si no:
     - o se vende solo a telecos que conecten su propia troncal SIP (×3,5 bruto);
     - o se sube a 690 $.
   - Además, para las telecos grandes hace falta un paquete de volumen (por ejemplo, 5.000 min por 1.490 $).
5. **Contalia necesita desarrollo nuevo para Ecuador:** la ingesta de los XML del SRI y el conector con el sistema contable del estudio. ¿Lo paga el primer cliente (subiendo la implantación) o lo asume Codeintime como inversión, con 1.500 $ como puerta de entrada? Manuel tiene que averiguar qué sistemas contables usan sus estudios.
6. **Chatbot de WhatsApp:** ¿se ofrece como desarrollo a medida para cada cliente (instalación propia, no un SaaS), con el precio de la tabla, o se sigue enseñando solo Llamadas y Cerebro? Es lo que piden los distribuidores y las telecos de Manuel.
7. **Tarifa de cambios en Ecuador:** propongo 50 $/h, frente a 75 €/h en España. Tras la retención quedan 37,5 $/h netos.
8. **Comisión de Manuel:** no está descontada en ningún margen. Con una comisión del 10-20 %, Llamadas y Cerebro bajan de ×2 netos. Como cada punto sale a medias, hay que hablarla con Christian.
9. **Tickets más pequeños que en España.** Con una implantación de 0,55 veces la española, igualar los ingresos de un cliente español exige casi dos clientes ecuatorianos, y el soporte de Christian no aguanta muchos a la vez. Conviene que Manuel apunte a pocas cuentas medianas (telecos y distribuidores con 30 o más técnicos o repartidores) y no a estudios contables pequeños en volumen.
10. **Soporte desde España con 7 horas de diferencia** (6 en invierno; Ecuador está en UTC-5 todo el año). Las mañanas de Ecuador son las tardes de España. ¿Quién atiende? ¿Manuel hace soporte de primer nivel?
11. **Viajes:** las implantaciones están calculadas en remoto. Si hay que ir a Quito, ¿se cobra aparte o se incluye en los proyectos grandes?

### Fuentes que no he podido verificar

- **Ecuador:**
  - Las tarifas de las troncales SIP locales (CNT, Claro y Netlife) y los planes de mantenimiento de agencias de Quito y Guayaquil: no las publican.
  - Si Twilio pide documentación para el número local.
- **WhatsApp:**
  - La tarifa exacta de Meta para «Rest of Latin America»: la página remite a un CSV.
- **Impuestos:**
  - El 0 % de IVA de los servicios financieros (artículo 56 de la LRTI), sin leer en la fuente primaria.
  - Cómo trata el convenio entre España y Ecuador el software (artículos 7, 12 y 14).
