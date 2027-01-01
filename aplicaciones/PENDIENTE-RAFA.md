# Pendiente de Rafa

Decisiones y altas que solo puede hacer Rafa, por app. Las va añadiendo la revisión automática; nada de esto bloquea el desarrollo.

# ALTAS PARA SALIR EN ABRIL (punto 13, 30-oct-2026)

Ordenadas por impacto en los 5 productos de salida (Enlace Fiscal, Pedidia, Fabricante 24/7, Clínica llena y Promotora). **En todas: sin la variable, la app sigue en modo demo; con la variable pasa a real sin tocar código.** Cada comando de comprobación hace una llamada mínima sin efectos (no envía mensajes ni da de alta registros) y termina en **OK**, **SIMULADO/DEMO** (falta la variable) o **FALLO** con la pista. `make probar-conexiones` en cada app lanza todas las suyas. Las rutas de repo son de `~/projects/codeintime/sectores/`. Criterio del 24-oct: se dan de alta con el primer cliente que las necesite, salvo la 1 y la 2, que conviene tener antes para enseñar el modo real.

## 1. Claude en Amazon Bedrock, región UE (eu-west-1)
- **Desbloquea:** la IA real de los 5 productos. Por nucleo-ia: Pedidia (lectura de pedidos), Averix, Conformia, Ofertec, Pacientia/Anamnia, Escritia, Promora (Suelo IA) y el resto del catálogo. Por el motor conversacional: el comercial IA de Zaguán, Retoma, la recepcionista de Descuelga y las conversaciones de Pedidia.
- **Pasos:** consola de AWS (la cuenta que ya existe) → región **Europa (Irlanda) eu-west-1** → Amazon Bedrock → **Acceso a modelos** → activar Claude Sonnet 5.5, Haiku 5.5 y Opus 4.8 (respaldo) → **Claves de API** → crear una clave de API de Bedrock (o un usuario IAM con permiso `bedrock:InvokeModel` y su par de claves).
- **Coste:** sin cuota fija; pago por uso en la factura de AWS. Haiku 0,10 $/0,50 $ y Sonnet 2 $/10 $ por millón de tokens de entrada/salida. Una demo cuesta céntimos; la comprobación, menos de un céntimo.
- **Dónde se pega:** `AWS_BEARER_TOKEN_BEDROCK` (o `AWS_ACCESS_KEY_ID` + `AWS_SECRET_ACCESS_KEY`) en el `.env` de `transversal/nucleo-ia/repo` y en el de cada app con motor: Zaguán, Retoma, Descuelga y Pedidia. La región ya viene puesta (`eu-west-1`) y fuera de la UE se rechaza. Las demás apps no llevan la clave: hablan con nucleo-ia con su `NUCLEO_IA_URL` + `NUCLEO_IA_CLAVE` (o usuario de plataforma), que ya están.
- **Comprobar:** `make probar-ia` en nucleo-ia (proveedor, región, modelo y una respuesta de 5 tokens). En cada app, `make probar-ia` dice si nucleo-ia responde con su clave y si está en modo real.

## 2. Certificado para la AEAT (Verifactu en el entorno de pruebas)
- **Desbloquea:** Enlace Fiscal enviando de verdad a la AEAT de pruebas (el «QR que aparece en su propia factura» con respuesta real), y de paso el núcleo fiscal que comparten Facturnia y Cajalia.
- **Pasos:** para **pruebas** vale tu certificado de persona física de la FNMT (sede.fnmt.gob.es → solicitar → acreditar identidad en una oficina o con DNIe → descargar el .p12). Para **producción** hace falta el certificado de **representante de persona jurídica** de la SL española (cuando exista) o el del propio cliente; con certificados antiguos, si no abre, convertir con `openssl pkcs12 -legacy`.
- **Coste:** persona física, gratis; representante de persona jurídica, unos 14 € + IVA.
- **Dónde se pega:** copiar el .p12 en `transversal/enlace-fiscal/repo/certificados/` (en .gitignore) y en `.env`: `FISCAL_CERT_RUTA` y `FISCAL_CERT_CLAVE`. Con `FISCAL_MODO` vacío pasa solo de simulado a **pruebas**; producción solo escribiendo `FISCAL_MODO=produccion`. `FISCAL_SELLO=1` si es certificado de sello.
- **Comprobar:** `make probar-aeat` (titular, NIF, caducidad con aviso a 30 días y una consulta de facturas del NIF con TLS mutuo a prewww1, sin dar de alta nada). El formato de la consulta no se ha podido validar contra la AEAT real: la primera ejecución lo confirma; si la AEAT rechazara la consulta, el comando dice igualmente si aceptó el certificado.
- **Declaración responsable:** la firma la SL española (decisión del 24-oct). Cuando exista, rellenar `PRODUCTOR_NOMBRE`, `PRODUCTOR_NIF`, `PRODUCTOR_DIRECCION`, `PRODUCTOR_LUGAR` (y `PRODUCTOR_EMAIL`, `PRODUCTOR_WEB`, `DECLARACION_FECHA`) en el `.env` de Enlace Fiscal; vacíos, sale el marcador interno.

## 3. Correo transaccional con Amazon SES
- **Desbloquea:** el correo real de los 5 productos: Pedidia (respuestas y lectura del buzón), Averix, Conformia y Ofertec (Fabricante 24/7), Pacientia, Descuelga y Escritia (Clínica llena; Escritia también firma en Fabricante), Zaguán, Promora y Repasa (Promotora).
- **Pasos:** consola de AWS → Amazon SES en **eu-west-1** → Identidades → **verificar el dominio** codeintime.com (3 registros CNAME de DKIM en el DNS) y el remitente → **solicitar salir del sandbox** (formulario, suele tardar 24 h) → Configuración SMTP → **Crear credenciales SMTP** (son distintas de las claves IAM).
- **Coste:** 0,10 $ por 1.000 correos.
- **Dónde se pega:** `SMTP_URL=smtp://USUARIO_SMTP:CLAVE@email-smtp.eu-west-1.amazonaws.com:587` y el remitente verificado en el `.env` de cada app: Zaguán, Descuelga, Pedidia (más `IMAP_HOST`, `IMAP_USUARIO`, `IMAP_CLAVE` del buzón de pedidos), Pacientia y Escritia (`SMTP_URL`, `SMTP_REMITENTE`), Averix (`AVERIX_SMTP_URL`, `AVERIX_SMTP_REMITENTE`), Conformia (`CONFORMIA_SMTP_URL`, `CONFORMIA_SMTP_REMITENTE`), Ofertec (`OFERTEC_SMTP_URL` y opcional `OFERTEC_SMTP_REMITENTE`; si se deja vacío, sale con la dirección de cada comercial y su dominio tiene que estar verificado en SES), Promora y Repasa (`SMTP_URL`, `CORREO_REMITENTE`).
- **Comprobar:** `make probar-correo` en cada app (se conecta y se identifica con el servidor, no envía nada).

## 4. WhatsApp Business (Cloud API de Meta)
- **Desbloquea:** Pedidia (pedidos por WhatsApp), Averix (el cliente manda la foto del error), Zaguán (comercial IA 24/7) y los avisos de Promora y Repasa, Retoma y Descuelga (Clínica llena).
- **Pasos:** Meta Business Manager con la empresa **verificada** → developers.facebook.com → crear app de tipo Empresa → producto WhatsApp → añadir un número que no esté en la app normal de WhatsApp → **usuario del sistema** con token permanente (permisos `whatsapp_business_messaging` y `whatsapp_business_management`) → webhook `https://<app>/…/v1/channels/whatsapp/webhook` con el token de verificación, suscrito a `messages` → **aprobar las plantillas** (categoría Utilidad): Descuelga `confirmacion_cita` y `aviso_recado`; Promora 2 y Repasa 11 (lista exacta con `make plantillas-meta` en cada repo, en es, en_GB, fr, de e it).
- **Coste:** conversaciones que abre el cliente, gratis; plantillas de utilidad, unos 0,02 € cada una.
- **Dónde se pega:** `WHATSAPP_TOKEN`, `WHATSAPP_PHONE_NUMBER_ID` (el «Identificador del número», no el teléfono), `WHATSAPP_APP_SECRET` y `WHATSAPP_VERIFY_TOKEN` en el `.env` de Zaguán, Retoma, Descuelga, Pedidia y Averix. Promora y Repasa no llevan token: mandan por el motor de Zaguán con `MOTOR_URL=https://<zaguan>/api/motor` y `MOTOR_CLAVE` = el valor que inventes para `ZAGUAN_CLAVE_AVISOS_PROMORA` / `ZAGUAN_CLAVE_AVISOS_REPASA` en el `.env` de Zaguán (una por servicio, para que la auditoría las distinga). El número del cliente lo toma el motor de `WHATSAPP_PHONE_NUMBER_ID` mientras la ficha tenga el de la demo.
- **Comprobar:** `make probar-whatsapp` (lee el número en Meta y dice nombre verificado y calidad, sin enviar). En Promora y Repasa comprueba que el motor responde y está en modo Meta.

## 5. Teléfono con IA: Vapi + el número de Zadarma
- **Desbloquea:** la recepcionista IA que coge el teléfono de noche (Descuelga, Clínica llena), las llamadas de Retoma y la voz de Zaguán.
- **Pasos:** ya hay un número de Zadarma (`+34 960 73 01 34`) dado de alta en Vapi desde Llamadas: sirve para la primera prueba sin comprar nada. En vapi.ai → API Keys → copiar la **clave privada**; Phone Numbers → copiar el id del número; crear el asistente con el JSON que genera el motor (pasos exactos en `transversal/descuelga/repo/docs/NUMERO-REAL.md`). Para cada cliente: en Zadarma, SIP trunk hacia Vapi e importar el número en Vapi; desvío del número del negocio si comunica o no contesta.
- **Coste:** Vapi ~0,05 $/min de plataforma más voz y transcripción; Zadarma ~4 €/mes por número geográfico y ~0,01 €/min de entrada.
- **Dónde se pega:** `VAPI_API_KEY`, `VAPI_PHONE_NUMBER_ID` y `VAPI_SERVER_SECRET` (cadena larga aleatoria que inventas tú) en el `.env` de Descuelga, Retoma y Zaguán.
- **Comprobar:** `make probar-voz` (lista los números de Vapi y comprueba que el tuyo existe; no llama).
- **Necesita además:** la app en un servidor público con HTTPS para que Vapi le hable (no vale el localhost).

## 6. ERP del cliente: Business Central y Holded (Conectores ERP)
- **Desbloquea:** Pedidia escribiendo el pedido en el ERP del cliente (y Administración sin teclear). Odoo ya está probado contra el sistema real.
- **Pasos:** con el primer cliente que los use (decisión del 24-oct). **Business Central:** prueba gratis de 30 días (ampliable a 90) con un correo de empresa → registrar una app en Microsoft Entra con permiso `API.ReadWrite.All` → darla de alta en BC en «Aplicaciones de Microsoft Entra». **Holded:** la API solo está en planes de pago; el cliente genera la clave en Configuración → Desarrolladores.
- **Coste:** BC gratis en prueba; Holded desde ~14,50 €/mes (lo paga el cliente).
- **Dónde se pega:** en el asistente de Conectores ERP (http://localhost:5770 → Conexiones), que la guarda cifrada. Para probar antes del alta: `ERP_HOLDED_API_KEY`, o `ERP_BC_TENANT_ID`, `ERP_BC_CLIENT_ID`, `ERP_BC_CLIENT_SECRET`, `ERP_BC_ENTORNO`, `ERP_BC_EMPRESA` en el `.env` de `transversal/conectores-erp/repo`.
- **Comprobar:** `make probar-erp CONECTOR=holded|bc|odoo` o `make probar-erp CONEXION=<id>` (solo lectura).

## 7. Fuera de los 5 de salida (para cuando toque)
- **TRACES (Lotea EUDR, paquete Planta y pedidos):** gratis; el cliente con su EU Login pide «Web Services Access», primero en el entorno de pruebas. `TRACES_USUARIO`, `TRACES_CLAVE`, `TRACES_CLIENT_ID` (y `TRACES_URL` solo para producción) en el `.env` de `industria-manufactura/lotea/repo`. Comprobar: `make probar-traces` (servicio de eco).
- **FUNDAE (Conectian Formación, Alfabetiza):** no hay API ni credencial que pegar: la app exporta el XML y se sube en la aplicación de FUNDAE con el certificado de la entidad. Lo que falta es decidir quién es el **tutor FUNDAE**.

## Lo que sigue necesitando algo más que una credencial
- Un **servidor público con HTTPS** por cliente (o compartido) para los webhooks de Meta y de Vapi.
- **Verificación de la empresa en Meta**, aprobación de cada plantilla y **salida del sandbox de SES**: trámites que tardan días.
- La **SL española** para el certificado de producción y la firma de la declaración responsable.
- Repasa: el SMS no tiene proveedor (queda simulado). Las pantallas «Avisos» de Promora y Repasa aún no enseñan el estado del envío (el dato ya está guardado).
- Pedidia: las bases sembradas antes del 30-oct guardan el número de demo `34960000000`, que parece real: hacer `make seed` (o vaciar ese campo) antes de pegar el número de Meta.
- En instalaciones con varias clínicas en un mismo Retoma, el WhatsApp entrante se asigna a `MOTOR_DEFAULT_TENANT` hasta que cada clínica tenga su número real en su ficha.

## Decisiones pendientes recientes
- **(a) Condiciones del Programa piloto** (`~/empresa/aplicaciones/programa-piloto/`): implantación a **mitad de precio**, **3 meses de cuota** gratis y **cuota congelada 2 años**, a cambio de testimonio y cifras reales. ¿Las validas tal cual? Hasta entonces no sale ninguno de los 14 correos.
- **(b) Precio de la «Auditoría y plan de continuidad» del Rescate de software:** **3.000 €** en `_investigacion/VENDIBILIDAD-ESPANA.md` (y en el dossier del punto 10) frente a **490 €** («Auditoría de sistema huérfano», `~/empresa/marketing/precios-oficiales.md`, línea 42). Hay que dejar uno solo en los dos sitios.

---

## Configurador 3D (Ofertec) — 23-oct-2026
- Precio del módulo: ¿3.000-6.000 € de implantación + 100-200 €/mes? Cada familia nueva necesita un modelo 3D hecho por nosotros en la implantación.
- ¿El comercial genera ofertas desde el configurador con precios de catálogo (sin tocarlos) y aprobación de Ofertec antes de enviar? Así está.
- Precio en el enlace público: lo decide cada empresa (exacto, «desde» o sin precio). Antes de publicarlo en internet, añadir captcha.
- Antes de grabar: comprobar la fluidez en un portátil y una tableta reales y rehacer las capturas en español.

## Lotea EUDR — 23-oct-2026
- Para TRACES real: el cliente se da de alta como operador en TRACES (pruebas y producción) con su EU Login y activa el servicio web; sus credenciales van en `TRACES_USUARIO`, `TRACES_CLAVE` y `TRACES_CLIENT_ID`.
- Precio: 3.000-5.000 € + 150 €/mes, o dentro de «Planta y pedidos». ¿Vale?
- Integración: Enlace Fiscal ya pone el número de DDS en la factura (23-oct, con `LOTEA_URL`); falta Facturnia.
- Confirmar con un cliente real que las cajas de cartón de embalaje (capítulo 48) entran en la EUDR; y vigilar si se publica la salida del cuero del anexo I.

## Conectores ERP — 23-oct-2026
- Abrir una prueba gratuita de Business Central con un correo de Codeintime para probarlo de verdad (hoy solo Odoo está probado contra el sistema real).
- ¿Pagar un plan de Holded (~14,50 €/mes) para probar su API real?
- ¿Mantener la demo como está (Pedidia → Hidrotermia, Cobria → Hortanova) o pasar Pedidia a Hortanova?
- Primer cliente con a3ERP o Sage: qué partner nos da la licencia de la API de a3 y confirma las tablas de Sage.
- Precio: 1.500-3.000 € por conector dentro del proyecto. ¿Vale?

## Planta 3D — 23-oct-2026
- Escena «guau» del vídeo: ¿añadimos el fabricante de inyectoras como segunda empresa en Averix y Conformia (todo real), o pasamos la escena al horno de Cerámicas Millars, que ya funciona de verdad?
- Precio: 4.000-8.000 € + 150-300 €/mes suelto, o dentro de «Planta y pedidos» y «Fabricante 24/7». ¿Vale?
- Antes de grabar: comprobar la fluidez en un portátil real con tarjeta gráfica.

## Carbonia (CBAM) — 23-oct-2026
- Precio: importador 6.000-9.000 € + 250 €/mes; transitario 9.000-14.000 € + 45 €/mes por cliente bajo el umbral y 190-290 €/mes por cliente sujeto a CBAM. ¿Vale el reparto?
- ¿Conectamos la facturación de las cuotas del transitario a Enlace Fiscal y la orden de compra a Lotea?
- Antes de usarla en material comercial: confirmar la autoridad competente en España y la cuantía de la sanción (marcado «revisar» en `docs/NORMATIVA.md`).
- Para el registro CBAM real: falta que la Comisión publique el XML oficial de la declaración definitiva; la conexión al registro está simulada.

## Alquilia — 23-oct-2026
- Precio: 12.000-20.000 € + 400-700 €/mes. ¿Vale?
- ¿Añadimos a Descuelga una plantilla «alquiladora» que reserve máquinas por días? (Alquilia ya tiene la API.)
- ¿Añadimos a Conectores ERP escribir facturas en el ERP del cliente? Hoy Alquilia exporta un libro en CSV.
- Para comparar fotos con Claude real hace falta dar de alta a Alquilia en nucleo-ia (sin eso compara en el servidor; la demo funciona igual).
- La foto de la plataforma es CC BY 4.0: hay que mantener la atribución (`web/public/demo/fotos/CREDITOS.json`).
- La demo deja 119.000 € vencidos para que Cobria tenga trabajo; puede parecer mucho en pantalla.

## Mando (dirección por voz) — 23-oct-2026
- **Nombre:** ya existe «Mando AI» (atención al cliente con IA). Propuesta: «Timonel» (confirmar en OEPM y EUIPO). ¿Cuál?
- Precio: incluida en los paquetes grandes, o añadido de 2.000-4.000 € + 100-200 €/mes. Coste ~10-15 €/mes por cliente. ¿Vale?
- Para el vídeo: Pedidia no tiene demo de Hortanova; ¿se graba esa pregunta con Hidrotermia o cargamos Hortanova en Pedidia (~1 día)?
- Micrófono en móvil fuera de localhost necesita HTTPS (resolver con las demos en línea).

## Almacén 3D (Estibo) — 23-oct-2026
- Precio: 3.000-6.000 € + 100-200 €/mes, o incluido en «Distribuidor sin teclear». La cuota es estimación: validarla con los comerciales.
- El ahorro de la demo es pequeño (275 €/mes) porque el operador de demo prepara ~54 líneas al día; en el vídeo conviene enseñar el «¿y si…?» con más líneas.

## Enlace Fiscal — dos tramos (ediciones 21a, 23-oct-2026)
- **Cuota en venta directa (decide Rafa):** la app usa 90 €/mes («Verifactu») y 150/250 €/mes («Completo B2B»), los de VENDIBILIDAD-ESPANA. Recomendación: **190-390 €/mes en venta directa** y **90-150 €/mes en reventa por gestoría**. No se enseña al cliente hasta que decidas; se cambia en `server/src/dominio/diagnostico.ts` (`PRECIOS.cuotas`).
- ¿Vale el reparto del tramo «Completo B2B» (B2B 2.200 €, plataforma 900 €, vuelta al ERP 900 €, sobre la conexión) y que las empresas con ERP estándar se recomienden a «Completo B2B» aunque facturen menos de 8 M€ (su ERP ya les da Verifactu)?
- Sage 200 real: el detalle fiscal sale de `ResumenCliente` y `LineasAlbaranCliente` (nombres públicos, a confirmar con el partner de Sage, como el resto del mapa).
- Lotea en vivo en la demo: hoy la demo de Mobles La Costera trae las referencias DDS ya leídas; para enseñarlo en vivo hay que arrancar Lotea y poner `LOTEA_URL` (y que el lote exista en Lotea).

## Tresmin nacional (ediciones 21b, 23-oct-2026)
- **Precio por marca o por volumen de clientes** (9.000 € y 400 €/mes hasta 50.000 clientes; 10.500/550 hasta 250.000; 12.000/700 hasta 1 M; 13.500/900 más; +1.500 € y +100 €/mes por marca, topes 15.000 € y 900 €/mes): ¿vale la escala?
- **Plazo de facturación en telecomunicaciones:** la ley sectorial da un mes y la Ley 10/2025 (supletoria) 5 días; Tresmin aplica 5 días, el más exigente. Confirmar con un despacho antes de vender a operadores.
- **Financieras:** la Ley 10/2025 es supletoria y no les aplica la encuesta ni la auditoría anual; el informe para la dirección sigue sirviendo, pero el argumento de venta es el plazo de un mes y los 15 días hábiles de servicios de pago. ¿Se empujan o se dejan para un segundo momento?
- **Paquete «Cliente bien atendido» (Tresmin + Verifica):** precio conjunto y quién lo vende cuando Verifica esté terminada.
- Lista nacional de obligadas (registros CNMC de operadores postales y de telecomunicaciones, comercializadoras, CONFEBUS): pendiente de montar en la fase de material comercial.

## Cobria — precio único con Caja (ediciones 21c, 23-oct-2026)
- **Reventa por gestoría:** se mantiene a 50-90 €/mes por cliente y ahora **incluye la caja** (antes +20 €/mes). ¿Lo dejas así o subes la reventa a 70-110 €/mes con la caja?
- **Implantación de la demo:** 9.000 € (centro del tramo 8.000-10.000 €). El retorno del Panel se calcula con la implantación y la cuota que tenga cada empresa en Ajustes; para un cliente real hay que poner la suya.
- **Retorno «× 20» de la demo:** suma los cobros recuperados con Cobria (anualizados), el coste financiero de la caja liberada y las horas. Si prefieres una cifra más prudente (solo caja y horas), se cambia en `server/dominio/panel.ts` (`retornoProducto`).


## Verifica — 23-oct-2026
- Precio: 15.000-30.000 € + 59 €/agente/mes o 0,09 €/llamada (mínimo 900 €/mes). ¿Cuota por agente o por llamada?
- ¿Transcripción con Whisper propio en GPU o externo (unas 10 veces más caro)?
- ¿Retener el contrato automáticamente o solo avisar?
- ¿Dónde se alojan las grabaciones (UE; servidor nuestro o del cliente) y cuánto se conservan (5 años por defecto)?
- Falta la plantilla del contrato de encargo del tratamiento (art. 28 RGPD).
- El RD 88/2026 es solo de electricidad: revisar la norma del gas antes de vender a comercializadoras de gas.

## Módulos de paquete (AMLR, Envasia, Residuos) — 24-oct-2026
- Precios dentro del paquete: AMLR 1.500 € + 49 €/mes; Envasia 1.200 € + 39 €/mes; Residuos 1.500 € + 49 €/mes (cuota incluida en la del paquete). ¿Vale?
- Conservación AMLR: 10 años (Ley 10/2010) hasta que salga la ley española de transposición; el reglamento dice 5.
- Promora: pedir el medio de cobro al marcar un pago como cobrado (cambio pequeño).
- Envío real a eSIR: certificado del cliente y validar el XML con el esquema E3L 3.6 del MITECO.

## Clínica llena «grupo» (ediciones 21c, 23-oct-2026)
- **Tramos por clínica:** 3-5 clínicas 3.000 € + 175 €/mes; 6-10 2.000 € + 150 €/mes; 11-50 1.500 € + 125 €/mes (15.000-40.000 € el primer año para 3-13 clínicas; un grupo de 20 son 58.800 €). La cuota por clínica queda por debajo del paquete de una sola clínica (500-700 €/mes): ¿vale el descuento por volumen o subimos la cuota y bajamos el alta? Se cambia en `retoma/repo/server/dominio/grupo.ts` (`TRAMOS_GRUPO`).
- **Grupos de más de 13 clínicas:** pasan de 40.000 €. ¿A medida, o tope?
- **Ocupación de las clínicas que no usan Pacientia:** en la demo viene de la carga; con un grupo real hace falta leerla de su programa (Gesden, Clinic Cloud) o de Pacientia (`/api/v1/integracion/red`, ya hecho). Pendiente de enchufar en Retoma al primer cliente.


## Repone — 24-oct-2026
- Precio: distribuidor 12.000-18.000 € + 300-400 €/mes; cadena 15.000-25.000 € + 400-500 €/mes. ¿Vale?
- ¿Enchufamos Repone en Mando («¿qué me voy a quedar sin stock esta semana?»)? El código está en `docs/INTEGRACIONES.md`.
- Para el pedido de compra real en el Odoo de demo: crear la clave «repone» en Conectores ERP para Hortanova e instalar el módulo de Compras en la base de Odoo actual. → **Hecho 28-oct (tanda 24e)**: P00014 en Odoo desde Repone.
- Estibo y Repone usan clientes de demo distintos (Horta Viva / Hortanova): unificar si se quiere enseñar juntos.
- El mapa usa OpenFreeMap (necesita internet).

---

# DECISIONES TOMADAS (24-oct-2026, por encargo de Rafa: «toma todas las decisiones por mí»)

Criterios: no gastar dinero ni dar de alta cuentas a su nombre (eso se hace con el primer cliente que lo necesite); no tocar AQO ni Aktrion; ante la duda, la opción más prudente y más creíble en una demo. Las que necesitan código están en PLAN.md, punto 24.

**Transversales**
- **Proveedor de IA:** Claude en **Amazon Bedrock, región UE** (datos en la UE, facturación AWS que ya existe). Afecta a todas las apps con IA. Se activa con el primer cliente.
- **Voz y telefonía:** **Vapi** (ya integrado en Llamadas, Descuelga y el motor) con el número de Zadarma que ya existe.
- **WhatsApp:** API oficial de Meta (Cloud API), sin intermediarios. **Correo transaccional:** Amazon SES. Altas con el primer cliente.
- **Precios propuestos por los agentes:** se aceptan **todos tal como están** salvo los cambios de abajo.
- **Firma de la declaración responsable de Enlace Fiscal** (y cualquier documento que exija NIF español): la **SL española** nueva; hasta que exista, queda el marcador interno.

**Por app**
- **Retoma:** se mantiene SolidJS + Kobalte con su estilo propio; no se rehace.
- **Repasa:** traducir el texto del comprador con nucleo-ia; **sí** se activa en Zaguán; avisos por SES y WhatsApp de Meta.
- **Cobria / AQO / Contalia:** los PR de AQO y Contalia **no se fusionan** (orden de Rafa). Reventa por gestoría **sube a 70-110 €/mes con la caja incluida**. El retorno del panel pasa a la versión **prudente** (caja liberada + horas) por defecto, con la completa como opción.
- **Enlace Fiscal:** cuota **190 €/mes («Verifactu») y 390 €/mes («Completo B2B») en venta directa**; **90/150 €/mes en reventa por gestoría**. «Completo B2B» se recomienda solo a quien facture más de 8 M€; a los demás se les ofrece como opción para adelantarse al 6-oct-2028, sin empujar.
- **Configurador 3D:** precio aceptado; el comercial genera ofertas con precios de catálogo y aprobación de Ofertec (como está); **captcha** en el enlace público antes de publicarlo.
- **Lotea EUDR:** precio aceptado; las cajas de cartón se mantienen dentro (prudente) hasta confirmarlo con un cliente; Facturnia también pondrá el número de DDS.
- **Conectores ERP:** Business Central y Holded se prueban de verdad con el primer cliente que los use (sin pagar ahora); Pedidia pasa su demo a **Hortanova** (en marcha en 21d); partner de a3/Sage al primer cliente; precio aceptado. **Sí** a escribir facturas en el ERP del cliente.
- **Planta 3D:** la escena «guau» pasa al **horno de Cerámicas Millars**, que ya funciona de verdad con Averix y Conformia (sin trabajo nuevo). → **Hecho 28-oct (tanda 24e)**: guion y `#/vivo/castellon?cine=1` en `docs/DEMO.md`.
- **Carbonia:** precio aceptado; **sí** a facturar las cuotas del transitario con Enlace Fiscal y a enlazar la orden de compra con Lotea; antes del material comercial, investigar autoridad competente y sanción en España.
- **Alquilia:** precio aceptado; **sí** a la plantilla «alquiladora» de Descuelga (reservas por días); **sí** a darla de alta en nucleo-ia; la deuda vencida de la demo **baja al 5 %** para que no parezca exagerada; se mantiene la atribución CC BY.
- **Mando:** pasa a llamarse **«Timonel»**, después de comprobar OEPM y EUIPO; si hay choque, el agente propone otro sin choques. Precio aceptado. **Sí** se enchufa Repone a Timonel. → **Hecho 27-oct como «Gobernalle»** (Timonel choca; ver abajo).
- **Almacén 3D:** precio aceptado; en el vídeo se enseña el «¿y si…?» con volumen de almacén real.
- **Tresmin:** escala de precios aceptada; se mantiene el plazo de 5 días en facturación de telecomunicaciones (el más exigente, seguro) y se consulta a un despacho con el primer operador; las **financieras quedan para un segundo momento**. Paquete **«Cliente bien atendido» (Tresmin + Verifica) con un 15 % de descuento** sobre la suma; lo vende el comercial de energía y telecomunicaciones.
- **Verifica:** cuota principal **por agente (59 €/mes)**; por llamada solo para centros grandes. Transcripción **externa al principio** (sin invertir en GPU); Whisper propio cuando haya 3 clientes. Por defecto **avisa siempre y retiene solo las de riesgo alto** (configurable). Grabaciones en **servidor nuestro en la UE**, 5 años configurable. Se prepara la plantilla del **contrato de encargo** (art. 28 RGPD) en Escritia. Antes de vender a comercializadoras de gas, revisar su norma.
- **Módulos de paquete:** precios aceptados; conservación AMLR a **10 años**; Promora pedirá el medio de cobro al marcar un pago; eSIR real con el primer cliente.
- **Clínica llena «grupo»:** tramos aceptados; **más de 13 clínicas, a medida con tope de 40.000 € el primer año**; ocupación de clínicas sin Pacientia, al primer cliente.
- **Repone:** precio aceptado; **sí** a Timonel; instalar el módulo de Compras en el Odoo de demo y crear la clave «repone». → **Hecho 28-oct (tanda 24e).**
- **Descuelga:** **sustituye a Llamadas** como producto (Llamadas queda como heredada). Planes 150/220/300 €/mes y 0,20 €/minuto extra aceptados.
- **Anamnia:** **incluida** en «Clínica llena»; audio borrado a las 72 h; transcripción con Whisper `medium` o superior en producción.
- **Alfabetiza:** mensaje **«medidas demostrables»**; el curso en valenciano va como curso aparte; una asesoría sin Recibí firma dentro de Alfabetiza; los cambios en Conectian **no** se suben a `conectian/`. Entidad que imparte y tutor: la SL española y un tutor designado con el primer cliente.
- **Conformia:** **sí** a que Escritia firme PDF externos; envío real a ENISA más adelante, cuando haya organismo en España; normas armonizadas editables (como está).
- **Escritia:** firma avanzada propia con evidencias (sin prestador cualificado por ahora); sin pasarela de pago por ahora.
- **Recadia:** la pestaña de Recadia en Tramea va **activada por defecto** en implantaciones conjuntas; tarifa de plantillas de Meta, al dar de alta el número.
- **Pliegia, Ofertec, Averix:** sin cambios; IA en Bedrock UE.
- **Admisiones 24/7 (27-oct, ediciones rápidas de la segunda ronda):** se construye como **app propia** (`educacion-formacion/admisiones`, repo `codeintimes/admisiones`) que reutiliza el núcleo de Zaguán, no como modo de Zaguán: el catálogo (programas, becas, financiación), la agenda (asesores y entrevistas), la cualificación y el embudo hasta la matrícula no encajan en un CRM inmobiliario sin ensuciarlo. **Precio:** 12.000 € + 300 €/mes con una sede, +2.000 € y +100 €/mes por sede adicional, techo 20.000 € + 600 €/mes (la demo, 2 sedes: 18.800 € el primer año). Idiomas del alumno: es, en, fr, de, it y **portugués** (añadido al motor conversacional como lengua opcional; también se corrigió que «Personalmanagement», «Recursos Humanos» o «Human Resources» pasaran la conversación a una persona). Agenda y catálogo propios; con el CRM educativo del cliente, por eventos firmados. Matrícula atribuida si el alumno pasó por la IA.
- **Postventa llena (27-oct):** se construye como **modo de Retoma** (sector «automoción»), no como app propia: campañas, voz, panel de grupo y móvil del cliente son los mismos; cambian los textos (vehículo, matrícula, km), las campañas de vencimiento (revisión por km, ITV, neumáticos, campaña técnica), el vocabulario y la paleta. Agenda en **Boxa** por su API pública de cita online (sin tocar Boxa) o en la del concesionario por CSV del DMS. **Precio:** 12.000 € hasta 4 instalaciones, +1.500 € por instalación, tope 20.000 €, + 350 €/mes + 50 €/mes por instalación.
- **Clínica llena «veterinaria» (27-oct):** se hace como edición de Pacientia (especialidad VETERINARIA: el paciente es la mascota y se escribe al propietario), sector «veterinaria» de Retoma y plantilla de Descuelga, sin tocar la dental, la de fisio ni Anamnia. **Precio:** alta de 1.500 € por centro + 400 €/mes por centro (300 €/mes desde 10 centros). En la demo todos los propietarios tienen consentimiento de WhatsApp; en real se respeta el que haya dado cada uno.

## Promotora — precio por promoción (ediciones 21c, 24-oct-2026)
- **Importe por promoción adicional:** propuesto +1.500 € de alta y +90 €/mes, con 2 promociones incluidas en el paquete base (12.000 € + 650 €/mes en el centro del tramo). Con 4 promociones: 24.960 € el primer año. ¿Vale, o el base incluye solo 1 promoción? Se cambia en `zaguan/repo/server/dominio/precio.ts`.
- **Fotos de la promoción de Madrid** (Valdebebas Parque): usa fotos de interiores de las otras promociones de la demo. Para el vídeo convendría una infografía propia (render del edificio) o fotos libres de Madrid.
- **AMLR:** Promora ya pide el medio de cobro al registrar cada pago y Diligens lee las compraventas (`GET /api/v1/compraventas`). El enlace en vivo se activa con `make enlazar-promora` en Diligens.

- **Ediciones 21c (24-oct):** Cobria — reventa 70-110 €/mes y retorno prudente por defecto (ya decidido; tanda 24a). Clínica llena grupo — se acepta el descuento por volumen; más de 13 clínicas a medida con tope de 40.000 € (ya decidido). Promotora — el paquete base incluye **2 promociones** y cada adicional suma **1.500 € + 90 €/mes**. Fotos de Valdebebas: render propio en la fase de vídeos.
- **Compras con IA (27-oct):** nombre comercial **Acopia** (sin choques en la búsqueda; confirmar OEPM/EUIPO con el primer cliente). El ahorro se cuenta frente a la última compra (la cifra más defendible). Integraciones pendientes (endpoint de materiales por OF en Sensobox, clave en Conectores ERP, conector en Timonel —hecho el 27-oct en Gobernalle—, plantilla de condiciones de compra en Escritia) van a la tanda 22. Sin 3D: justificado (compras no tiene objeto físico).
- **Margina → Rindia** (27-oct, Rafa: «Margina suena a marginal»).
- **Mando → Gobernalle (tanda 24b, 27-oct):** «Timonel» **choca**: en TMview hay una marca española **TIMONEL registrada para software y servicios informáticos** (M4111327, clases 9, 16, 41 y 42, Universidad de Jaén), y además «TIMONEL CONSULTING» y «T TIMONEL» en la clase 35 (gestión de empresas). Se elige **«Gobernalle»**, la palabra clásica del timón del barco (el que lleva el rumbo): **0 marcas** en TMview (España, EUIPO y OMPI) y ningún software con ese nombre en la web. Descartadas también Sextante (librería GIS conocida), Proa (más de mil marcas), Astrolabio y Singladura (marcas en la 35), Gobernia (solicitada en 35/42) y Timonia (demasiado cerca de TIMONEL). Repo renombrado a `codeintimes/gobernalle`; la carpeta sigue en `transversal/mando` y los nombres internos (volumen, variables, cookie) no cambian. Logo nuevo: rueda de timón dorada. Contraseña de la demo: `Gobernalle2026!`. Registrar la marca en la OEPM (clases 9 y 42) con el primer cliente.
- **Inspecta → Atisba (28-oct):** aprobado por el coordinador, OEPM/EUIPO con el primer cliente. Repo renombrado a `codeintimes/atisba` (tanda 22H); la carpeta sigue como `inspecta`.
- **Gobernalle conectado (27-oct):** Repone (roturas), Rindia (clientes que hacen perder dinero y margen; acción «aplica el pedido mínimo» con confirmación), Acopia (ahorro en compras) y Carbonia (CBAM). Decisiones: Carbonia pasa a una empresa demo propia, **Perfilería Llevant** (la de Carbonia), y sale de Envases Turia, porque los envases de plástico no pagan CBAM; Envases Turia gana Acopia. Carbonia se lee con la sesión de su usuario de finanzas hasta que publique un token de solo lectura. En Rindia hay dos «El Trinquet»: Gobernalle elige el que más pierde (Cafetería El Trinquet, Cullera) y lo dice con nombre y población antes de confirmar. «¿Por qué baja el margen en…?» responde con el margen de la empresa y sus fugas; por familia hace falta un endpoint nuevo en Rindia (apuntado en PLAN.md). Repone en Hortanova solo prevé una rotura esta semana (agua de 1,5 l en Paterna, 2.150 €): son sus datos reales; para el vídeo puede bastar, o se amplía su escenario.
- **Diligens Monitor (27-oct):** se aceptan los umbrales y plazos de partida (configurables por cada entidad); comunicación con el F19 español hasta que la AMLA publique el formato europeo; catálogo del SEPBLAC de 2018 hasta tener el texto de 2025; la licencia de reutilización de las listas de sanciones UE/ONU se revisa con un abogado antes del primer cliente; IA real con el primer cliente. Precio 15.000-25.000 € + 500-900 €/mes aceptado.
- **Energía de planta + CAE (27-oct, módulo de Planta 3D):** precio **+6.000-9.000 € de implantación + 150-250 €/mes** sobre el paquete planta (la cuota la propone el agente: validar con los comerciales). Se aplica la decisión del 24-oct: la **escena principal de Planta 3D pasa al horno HR-01 de Cerámicas Millars** (README y `docs/DEMO.md`), y el módulo usa el mismo horno para su «guau» (en vacío de madrugada, 18.435 €/año, sello CAE). Criterios prudentes: **solo generan CAE las medidas que ahorran energía final**; mover un turno a P6, escalonar arranques y ajustar la potencia salen «sin CAE»; apagar en vacío se marca **certificable como actuación singular** (con automatismo y verificador ENAC) y la fuga del compresor **«con condiciones»** (solo con inversión en secuenciador o variador; la reparación sola es mantenimiento). Precio del CAE 115-140 €/MWh (banda de intermediarios, editable). Peajes y cargos 2026 del BOE (Resolución CNMC 18-dic-2025, Orden TED/1524/2025) y excesos con la fórmula de la Circular 1/2025; **el precio de la energía y del gas es un contrato de ejemplo** que se cambia por el del cliente en el panel. La transposición del art. 11 de la Directiva 2023/1791 (10 y 85 TJ) **no está aprobada en España** (MITECO, 27-oct): el panel lo dice así. Gobernalle: endpoint de solo lectura `GET /api/v1/energia/semana` con clave `p3e_…`; **falta añadir el conector en el repo de Gobernalle** (no se ha tocado; patrón de `rindia.ts`, tanda 22). Antes del primer cliente: confirmar con un sujeto delegado la ficha o actuación singular de cada medida y la reducción del impuesto eléctrico que le toque.

## Resilienza «DORA completo» — 27-oct-2026
- Precio: **8.000-10.000 € + 2.900 €/año** (primer año 10.900-12.900 €). ¿Vale? Ya está en PRODUCTO.md y en el catálogo.
- Lista nacional: **806 entidades obligadas** de los registros oficiales (EBA para el BdE, CNMV, ESMA y EIOPA para la DGSFP), solo personas jurídicas y citando cada fuente; pantalla interna «Prospección nacional» (solo personal de Codeintime). ¿Lanzamos la campaña de LinkedIn en febrero de 2027 a esa lista? Para actualizarla: `npm run obligadas -w server`.
- Envío real: ningún supervisor tiene API; Resilienza deja el fichero exacto y los datos del trámite, y se presenta con el **certificado electrónico de la entidad** (modo `asistido`). Antes del primer cliente real: (1) BdE: pedir al CAU (cau@bde.es) el entorno de pruebas y validar el XBRL-XML; (2) DGSFP: confirmar el formato del Telemático 247 (supervision_DORA_dgsfp@economia.gob.es); (3) fijar en `.env` la ventana de marzo de 2027 cuando se publique (hoy «prevista», 1-29 de marzo). Detalle y fuentes en `registro-dora/repo/docs/ENVIO.md`.
- **Corregido un fallo**: Resilienza preparaba xBRL-CSV para el Banco de España, que pide XBRL-XML. Ya genera XBRL-XML (validado con Arelle contra la taxonomía de la EBA, 0 mensajes).
- Diligens Monitor: enlazado desde Integraciones; el acceso común es por el mismo correo. ¿Vendemos «DORA completo + Monitor» juntos a las entidades de pago? (No se ha tocado el repo de Diligens.)

## Paquete «Distribuidor sin teclear» — 27-oct-2026
- Precio único: **14.000-20.000 € + 700-900 €/mes** (Pedidia + Rumbix + Estibo + DocRuta) y **Completo 27.000-33.000 € + 1.100-1.300 €/mes** (+ Repone + Almacén 3D). ¿Vale? Está en el PRODUCTO.md de las cinco apps y en el catálogo.
- Demo con una sola empresa: Hortanova ya está en Estibo (cuarto cliente, sin cambiar la demo de los otros tres), Rumbix, Repone, Cobria y Conectores ERP. **Pendiente: Pedidia** (su demo sigue con Hidrotermia; se midió en más de medio día: ~420 entradas por el canal real con IA, fotos y notas de voz). ¿Lo encargamos como tarea propia? También DocRuta (su demo es Transportes Turia, un transportista).
- El panel de retorno de Rumbix en la demo de Hortanova usa ahora la parte de Rumbix en el paquete (2.500 € + 250 €/mes). Reparto orientativo del resto en la sección del paquete de cada PRODUCTO.md.
- **Ediciones 21d (27-oct):** precios de Resilienza (8.000-10.000 € + 2.900 €/año) y del paquete Distribuidor (base 14-20 k€ + 700-900 €/mes; completo 27-33 k€ + 1.100-1.300 €/mes) aceptados. Hortanova en Pedidia: sí, como tarea aparte en la tanda 22 (integraciones). Entorno de pruebas del BdE, Telemático 247 de la DGSFP y ventana DORA 2027: con el primer cliente. Campaña de LinkedIn a las 806 obligadas: se prepara en la fase comercial y no se envía nada sin Rafa. **Nuevo paquete «Entidad financiera»: Resilienza + Diligens Monitor con un 15 % de descuento** sobre la suma (mismo comprador: responsable de cumplimiento).
- **Visita IA → Estandia (27-oct):** nombre comercial propuesto **Estandia** (estándar + IA; sin choques en la búsqueda web; confirmar OEPM/EUIPO con el primer cliente); carpeta y repo siguen como `visita-ia`. Precio **12.000-20.000 € de implantación + 30 €/tienda/mes** (20 € desde 300 tiendas, 40 € con IA de visión ilimitada y API). IA de visión con nucleo-ia (Claude en **Bedrock UE**) y, siempre, análisis local por regiones sin coste; fotos de demo **generadas** (sin personas ni marcas). Firma del acta con el método de Recibí (firma simple con evidencias). Plazos de las acciones por severidad: 24 h (precio, caducados, cartel caducado), 48 h (huecos, suciedad), 5 días (orden, uniforme, cristal). Royalties declarados frente a ventas: **no** en esta versión (queda para cuando un cliente lo pida). Conector de Gobernalle documentado en `docs/INTEGRACIONES.md` sin tocar su repo (otro agente trabajaba en él); falta darle de alta en nucleo-ia. Sin 3D (justificado en `docs/DEMO.md`).
- **Visita IA → Estandia (27-oct):** nombre aceptado (sin choques en la web; OEPM/EUIPO con el primer cliente). Precio aceptado (12.000-20.000 € + 30 €/tienda/mes; 20 € desde 300 tiendas). La herramienta en Gobernalle y el alta en nucleo-ia van a la tanda 22. Royalties: fuera de esta versión.

## Tanda 24c — Alquilia, Descuelga «alquiladora» y facturas al ERP (27-oct-2026)
Decisiones tomadas por el agente (se pueden cambiar):
- **Deuda vencida de Alquilia**: el 5 % se mide sobre lo facturado **ya vencido** (como el 10 % de antes). Queda en 57.507 € (74 facturas, 5,2 %). Se consigue cobrando tarde una parte de las impagadas con un generador aparte, para que la escena, el guion y el resto de cifras de la demo no cambien.
- **Reservas de Descuelga en Alquilia**: quedan como contrato **reservado** con la máquina ya bloqueada y la marca «Pendiente de confirmar» (no como presupuesto), para que nadie la alquile dos veces esa noche; el mostrador pulsa «Confirmar reserva». Si el constructor dicta una obra nueva, se da de alta con las coordenadas del municipio.
- **«Tijera de 10 m» = T12E**: Descuelga entiende la altura dicha como altura de plataforma y suma 2 m de altura de trabajo (así se nombran en los catálogos de alquiler), y lo explica al cliente. Si dice «altura de trabajo», ofrece la de 10 m.
- **Elevamed en Descuelga** es cliente directo (sin agencia), con plan Plus (300 €/mes) y valor por reserva de 280 € (una semana de tijera de 12 m) para el panel de retorno.
- **Facturas al ERP**: el número sigue siendo el de la app (Verifactu); el ERP le pone el suyo y guarda el nuestro como referencia. El cliente se da de alta por NIF si no existe. En Odoo el IVA por defecto es el de servicios («21% S»); en Business Central, los grupos IVA21/IVA10/IVA4/IVA0 y la cuenta 7050000, que se ajustan en el mapeo con el primer cliente.
- **Sage 50, Sage 200 y a3ERP** no escriben facturas por API (501 con la alternativa): se usa el libro CSV de la app. a3ERP sí documenta `POST /api/documento/FVS|FVC`, pero pide un artículo genérico y los tipos de IVA de la implantación: se activa con el primer cliente de a3.
- **Prueba de punta a punta Alquilia → Conectores ERP → Odoo** solo con el adaptador contra el Odoo real y el conector de Alquilia con un doble: no se ha creado una empresa «Elevamed» en el Odoo de la demo para no mezclarla con Hortanova.
- **Voces de la escena nueva** (Polly): sin generar; `make voces` el día de la grabación, como las demás.


## Remesia (encargo «Cobra Seguro») — 27-oct-2026
Decisiones tomadas por el agente (criterios de arriba: sin gastar, lo más prudente y creíble en demo):
- **Nombre: Remesia** (sin choques en la búsqueda web; descartados Baremia, Concertia, Cuadria, Coteja y Volantia). La
  carpeta y el repo siguen como `cobra-seguro`. Confirmar OEPM/EUIPO con el primer cliente.
- **Precio:** 15.000-30.000 € + 400-800 €/mes; demo 22.000 € + 600 €/mes (primer año 29.200 €). Centro adicional de un grupo:
  +6.000 € y +250 €/mes. El «recuperado frente a la cuota» usa la versión **prudente** (implantación + cuotas del año), como en Cobria.
- **Sin solapes:** Cobria no reclama a aseguradoras (se les reclama con carta formal y pruebas); Remesia le pasa la cartera
  de aseguradoras para la caja a 13 semanas. Pacientia se lee por su CSV.
- **No se han tocado** Pacientia (otro agente), Escritia (otro agente la estaba editando en ese momento) ni Timonel: quedan como
  tareas de integración (endpoint de actos en Pacientia, plantilla `reclamacion_aseguradora` y conector de Timonel), con el
  contrato en `cobra-seguro/repo/docs/INTEGRACIONES.md`. nucleo-ia sí: cliente de demo `cli_cobra_seguro` (0026d82).
- **Formatos y plazos de cada aseguradora:** no son públicos; se configuran por concierto (canal, formato, plazos de
  facturación, pago y reclamación). No se ha inventado ningún formato propietario.
- **Datos de salud:** minimización (solo lo necesario para facturar, criterio de la AEPD), roles y registro de auditoría.
- **IVA:** asistencia sanitaria exenta (E1) en la factura a la aseguradora; configurable por concepto si hay estética.
- **En directo para el vídeo:** la aseguradora acepta las reclamaciones de la escena en segundos (en la vida real, semanas).
- Pendiente de ti: nada bloqueante. Con el primer hospital, cargar sus conciertos reales y validar el canal de cada aseguradora.
- **Ediciones rápidas (27-oct):** precios aceptados — Admisiones 24/7: 12.000 € + 300 €/mes la primera sede, +2.000 € y +100 €/mes por sede, techo 20.000 € + 600 €/mes; Postventa llena: 12.000 € hasta 4 instalaciones, +1.500 € por instalación hasta 20.000 €, 350 €/mes + 50 €/mes por instalación; Veterinaria: 1.500 € de alta por centro y 400 €/mes por centro (300 € desde 10). Admisiones como app propia (no modo de Zaguán): aceptado.
- **Cobra Seguro → Remesia (27-oct):** nombre y precio aceptados (15.000-30.000 € + 400-800 €/mes). Endpoint de actos por aseguradora en Pacientia, plantilla de reclamación en Escritia y conector en Gobernalle → tanda 22.

## Tanda 24d — captcha de Ofertec, firma de PDF externos y contrato de encargo (27-oct-2026)
Decisiones tomadas por el agente (se pueden cambiar):
- **Captcha de Ofertec**: prueba de trabajo **propia** (SHA-256 firmada con HMAC por el servidor, de un solo uso, válida 30 min) en el **formato abierto de ALTCHA** (ALTCHA y altcha-lib son MIT; no se copia su código ni se añade dependencia), para poder pasar a su widget sin tocar el servidor. Invisible: el navegador la resuelve mientras el cliente configura; sin cookies, sin Google y sin cuentas. Se mantiene además el límite de 5 peticiones por hora por IP. Dificultad 60.000 (menos de un segundo); se cambia con `CAPTCHA_DIFICULTAD`.
- **Firma de PDF externos en Escritia**: mismo método que las plantillas (simple o avanzada con código, NIF y trazo; orden o paralelo; certificado de evidencias; PAdES; verificación pública). PDF cifrados o dañados se rechazan. Por la API v1 la firma es **avanzada** por defecto y la app puede recibir un aviso (`avisoUrl`, sin reintentos) o consultar el estado. Cuerpo JSON hasta 12 MB (unos 9 MB de PDF).
- **Conformia con Escritia**: firma quien pulsa «Firmar declaración» (el usuario con permiso de firma), con firma avanzada; la declaración queda «En firma» hasta que Escritia avisa o se pulsa «Comprobar la firma». Si se rechaza, vuelve a borrador. Se guarda la copia firmada en el idioma en que se firmó; los PDF en otros idiomas y por número de serie se siguen generando como antes. Sin Escritia, todo sigue igual.
- **Contrato de encargo (art. 28 RGPD)**: una sola plantilla `encargo_tratamiento` en Escritia para todas las apps (solo en castellano de momento: la traducción, después de que la revise el abogado). Encargado: la **SL española** (hasta que exista, el marcador «[Sociedad española de Codeintime, en constitución]», en `VERIFICA_ENCARGADO_*`). Por defecto: autorización **general** de subencargados con **15 días** de aviso, brechas en **48 h**, devolución de los datos en **30 días**, auditorías con **15 días** de preaviso.
- **Transcripción externa de Verifica = Amazon Transcribe en la UE** (mismo proveedor y facturación que Bedrock), así el único subencargado es AWS EMEA SARL. Si se elige otro, se añade a la lista.
- **Valores por app** (Descuelga, Recadia, Retoma, Anamnia, Alfabetiza, Diligens) en `escritia/repo/docs/ENCARGO-TRATAMIENTO.md`; solo Verifica lo tiene ya enlazado. Retoma y Anamnia marcan datos de salud (art. 9); Descuelga (Vapi) y Recadia/Retoma (Meta) llevan transferencias con garantías. **Pendiente del abogado:** revisar la plantilla, los plazos por defecto, la ubicación de Vapi y Zadarma y las listas PEP y de sanciones de Diligens.
- **Promora (medio de cobro)**: ya estaba hecho en la 21c (`34d7b89`); no se ha tocado.

## Tanda 24f — DDS de la EUDR en Facturnia y Carbonia con Enlace Fiscal y Lotea (27-oct-2026)
Decisiones tomadas por el agente (se pueden cambiar):
- **Facturnia lee la DDS por lote, como Enlace Fiscal**: un lote que Lotea no conoce es producto no afectado; Lotea parado no
  bloquea la factura. Se lee al guardar el borrador y otra vez al emitir. Lo escrito a mano no se pisa; el botón «Leer de Lotea»
  vuelve a leerlo. El número va en el PDF, en la descripción del registro Verifactu y en la Facturae.
- **Núcleo fiscal de Facturnia**: está desfasado (le falta UBL/B2B/ColaRemision de dcac241), pero la DDS no lo necesita: no se ha tocado.
- **Enlace Fiscal sin endpoint nuevo**: su `POST /api/v1/facturas` ya emite como la empresa dueña de la clave, que es justo el
  transitario. Carbonia pone serie `CB26-` y número correlativo; una factura por cliente y mes (no se duplica), IVA 21 %,
  vencimiento a 30 días. En la demo de Enlace Fiscal se ha dado de alta Tránsitos Grao (cliente directo, plan Verifactu 190 €/mes).
- **«Orden de compra» = entrada de Lotea**: Lotea no lleva pedidos de compra propios, sino entradas con albarán del proveedor.
  Se enlaza por número de entrada, albarán/pedido o lote, filtrando por la empresa del importador (código o NIF). La demo de
  Carbonia trae los enlaces ya leídos (Lotea no tiene a Perfilería Llevant); la última importación de octubre queda libre para
  enlazarla en directo. Si se quiere en vivo contra Lotea en el vídeo, hay que dar de alta a Perfilería Llevant en Lotea.
- **Autoridad CBAM en España**: MITECO, Oficina Española de Cambio Climático (RD 503/2024, art. 7.1.s; nota de Aduanas 02/2026).
  **No hay régimen sancionador español publicado** a 27-oct-2026: se aplica directamente el art. 26 del Reglamento (100 €/t
  actualizados con el IPC europeo por certificado no entregado; 3-5 veces si se importa sin ser declarante autorizado). No hemos
  encontrado publicada la cifra actualizada de 2026: en material comercial, decir «100 €/t actualizables», no una cifra exacta.

## Cotizia (encargo «Cotiza», cotización de transporte) — 28-oct-2026
Decisiones tomadas por el agente (criterios de DECISIONES TOMADAS: sin gastar, lo más prudente y creíble en demo):
- **Nombre: Cotizia** (cotiza + IA). «Cotiza» choca con una app de presupuestos de Shopify («Cotiza – Quote Generator», Viguza Labs) y «Fletia» está ocupada; «Cotizia» sin coincidencias exactas en la web. Carpeta y repo siguen como `cotiza`. Confirmar OEPM/EUIPO (clases 9, 39 y 42) con el primer cliente.
- **Precio:** 10.000-14.000 € + 250 €/mes (demo 12.000 € + 250 €/mes, primer año 15.000 €); +1.500 € por conexión con TMS/ERP (Conectores ERP) y +50 €/mes por cada 5 usuarios a partir de 10.
- **Puertos 5890-5899** (orden del coordinador; 5880-5882 son de Admisiones): web 5890, API 5891.
- **IA:** Claude en Bedrock UE por nucleo-ia (cliente de demo `cli_cotiza`, hecho); sin clave, lector propio en 5 idiomas que funciona igual en la demo.
- **Distancias:** Rumbix (OSRM) solo en la península cuando está configurado; fuera, red de carreteras propia calibrada (±5 %) y tabla marítima puerto a puerto. Contenedor desde otra población: sale por Valencia con acarreo.
- **Gasóleo:** dato público del Boletín Petrolero de la UE, editable a mano en Tarifas (sin descarga automática por ahora); cláusula por tarifa (precio de referencia y peso del gasóleo).
- **CO₂e:** ISO 14083 con factores por defecto del GLEC Framework (editables en el código).
- **Ofertec** no se ha tocado (otro agente trabajaba en ella): Cotizia lleva su propio motor de oferta; contrato del conector en `repo/docs/INTEGRACIONES.md`, **pendiente** para la tanda de integraciones.
- **DocRuta:** solo se añadió la clave `demo-cotiza-docruta` (e3df678); al ganar, eCMR si es internacional y DeCA si es nacional.
- **WhatsApp:** entrada en formato Meta; salida por el motor conversacional si está, si no por la Cloud API de Meta (decisión del 24-oct), si no a la bandeja de salida.
- **«Guau» con propuesta de juntar envíos:** la IA sugiere un solo camión cuando dos líneas van al mismo destino el mismo día (en la escena, Múnich ahorra 5.040 €). Se hace con un clic y crea versión nueva; nunca se aplica solo.
- Pendiente de ti: nada bloqueante. Con el primer cliente: cargar sus tarifas reales en Excel y conectar su buzón (IMAP o reenvío) y su WhatsApp.

## Suelo IA (módulo de Promora) — 28-oct-2026
Decisiones tomadas por el agente (criterios de DECISIONES TOMADAS: sin gastar, lo más prudente y creíble en demo):
- **Módulo dentro de Promora** (`/crm/suelo`), no app aparte: reutiliza el visor 3D, la base de datos y las promociones. Precio **+5.000-8.000 € de implantación sobre el paquete Promotora** (el de la ficha) y, propuesto, **+150 €/mes** por fuentes, IA y mantenimiento. ¿Vale la cuota?
- **Escena del vídeo en Paterna, sectores 2 y 8 (junto a La Canyada)**, no en Lloma Llarga: los solares vacíos de Lloma Llarga junto a la calle Melissa son **dotacionales** según la GVA (zona verde y docente), y Suelo IA los descarta. El solar de la escena es real (7081404YJ1778S, calle 524 nº 49, 3.311 m², ZND-RE); los parámetros urbanísticos son **de ejemplo** (ficha generada y rotulada como ficticia) y salen marcados en pantalla.
- **Cifras de la escena**: 40 viviendas, 5 plantas, margen objetivo 18 % sobre ventas, suelo máximo 2,08 M€ («2,1 M€») con precio de zona 2.880 €/m² (lo fija el director de suelo con testigos; el MIVAU estima 2.675 €/m² de obra nueva en Paterna) y coste de construcción 1.160 €/m² (PEM real de Mas del Rosari en Obrafy). Sin TIR en esta versión (la ficha la citaba): se añade si un cliente la pide.
- **Fuentes**: Catastro y GVA en vivo con caché de 7 días y copia de la zona de la demo para grabar sin red; el valor de referencia del Catastro **no** se usa (pide identificación por inmueble); la estadística de transacciones del MIVAU **no** (da número, no precio). Sin scraping de portales.
- **IA**: lector local con cita literal en la demo; nucleo-ia (Claude en Bedrock UE) con el primer cliente. Las fichas reales de cada ayuntamiento varían: con el primer cliente hay que probar 5-10 fichas suyas.
- **Usuario nuevo de la demo**: Vicent Llorens Martí, director de suelo (rol dirección).
- Al regenerar los textos se vio que 30 claves de Cartera y del medio de cobro (AMLR) estaban escritas a mano en los JSON: se pasaron al generador (`scripts/textos/g_cartera_amlr.py`) sin cambiar ninguna.
- Otras comunidades: solo está el conector de planeamiento de la GVA; para Madrid, Andalucía o Cataluña se lee la ficha en PDF (o se añade su geoportal con el primer cliente de allí).

## Cámara de EPI (módulo de Obradoc) — 28-oct-2026
Decisiones tomadas por el agente (criterios de arriba: sin gastar, lo más prudente y creíble en demo; se pueden cambiar):
- **Precio:** +4.000-7.000 € por obra (implantación, calibración de cámaras y zonas, cartel e información a la plantilla); cámaras del cliente o su instalador. La cuota de IA es casi nula: casco y chaleco se detectan en nuestro servidor; solo el arnés en zonas de altura pasa por Claude.
- **Modelos:** YOLOX-Tiny (Apache-2.0) para personas y GearGuardNet de Qualcomm (BSD-3-Clause) para casco y chaleco, en nucleo-ia (`npm run modelos`, 44 MB con huella). **Ultralytics YOLO descartado (AGPL).** Arnés: no hay modelo permisivo → Claude con la foto ya pixelada. Umbrales calibrados con tres fotos CC0; ajustar con las cámaras del primer cliente.
- **Bedrock UE no está conectado todavía:** `@anthropic-ai/bedrock-sdk` 1.1.0 exige `@anthropic-ai/sdk` 1.x y nucleo-ia va en 0.135. Pasar nucleo-ia al SDK 1.x y añadir el proveedor Bedrock (eu-west-1) es una tarea aparte para la tanda 22; hasta entonces, modo demo o API de Anthropic.
- **Privacidad y AI Act:** sin reconocimiento facial ni ninguna identificación (no se ha construido); caras y cabezas pixeladas; imágenes solo con incidencia o corrección, 7 días por defecto (máximo 30); detecciones por zona y hora, sin rankings ni sanciones. La **estadística por empresa** (con autónomos equivale a una por persona) queda **desactivada por defecto**. Base en `obradoc/repo/docs/EPI.md`. **Pendiente de un abogado con el primer cliente:** EIPD, evaluación documentada del art. 6.4 del AI Act y si hace falta el registro del art. 49.2 tras el ómnibus.
- **Avisos:** graves por WhatsApp (plantilla de Meta `alerta_epi_obra`, a aprobar al dar de alta el número) y correo; medias por correo; leves solo en el panel. Nuevo `POST /v1/notices` en el motor conversacional y cliente demo «turiallevant».
- **Información a trabajadores:** por la API v1 de Recibí con acuse (token de demo `rec_demo_obradoc_2026`); quien no use Recibí acusa en la puerta desde el móvil del encargado. Nuevo cliente `cli_obradoc` en nucleo-ia.
- **Demo:** imágenes generadas con Three.js (maniquíes sin rasgos) de la obra de Benimaclet; ninguna foto de personas reales. Pendiente para el vídeo: grabar en horario de obra tras `make directo`.
- No se han tocado Promora, Cotiza, Facturnia, Carbonia, Enlace Fiscal ni Lotea.

## Módulo Bodegas de Cooperia (cola abril n.º 17) — 28-oct-2026
Decisiones tomadas por el agente (se pueden cambiar):
- **Se construye como módulo de Cooperia** (menú «Bodega» en cualquier cooperativa con sección de uva), con Trazalia para la trazabilidad EPCIS (API v1 nueva de transformaciones y expediciones), no como app propia.
- **Demo como segunda cooperativa**: Vinícola del Magro, Coop. V. (Utiel, DOP Utiel-Requena; nombre inventado, sin resultados en la web), 300 socios, vendimia 2026 cerrada, en su propia base `cooperia_bodega` y puertos 5466/5467 (`make bodega`), para no tocar la demo de Riberenca.
- **Precio:** +4.000-7.000 € de implantación y +100-200 €/mes sobre Cooperia (demo: primer año 17.800 € con Cooperia).
- **INFOVI:** el esquema XML de carga no está publicado; se genera un XML propio por cuadros oficiales y un PDF con la plantilla, y la presentación es **simulada**. Con el primer cliente: pedir el XSD al CAU (cau_infovi@tragsa.es) y la clave de su instalación.
- **e-DA y SILICIE:** salidas a granel con código simulado con el formato del ARC; el envío real (certificado de la cooperativa en la AEAT) va con el primer cliente.
- **IVA de la uva para los socios en régimen general: 4 %** (fruta natural, LIVA art. 91.Dos.1.1º). Confirmar con la asesoría del primer cliente.
- **Temperaturas de fermentación simuladas** (sin sondas); con el primer cliente, lectura de sondas por Modbus/MQTT como el indicador de la báscula. Un depósito de la demo está siempre por encima de 28 °C para que la alerta salga en el vídeo.
- **Sin modelo de lenguaje**: la declaración tiene que ser exacta y reproducible; la «inteligencia» visible es el cálculo y la validación automáticos, el coupage con menciones del 85 % y las alertas. Justificado en `docs/DEMO-BODEGA.md`.

## Decisiones del coordinador sobre lo del 28-oct
- **Suelo IA, cuota:** sí a **+150 €/mes** (fuentes, IA y mantenimiento); va en el paquete Promotora como módulo.
- **Planta 3D, horno de Millars:** se queda **fuera de garantía** en la demo: la escena enseña una reparación que se cobra, que es dinero para el fabricante.
- **Bodega, IVA de la uva:** se mantiene el 4 % en la demo; confirmar con la asesoría del primer cliente antes de facturar de verdad.
- **Cámara EPI, Claude en Bedrock UE:** subir nucleo-ia al SDK 1.x de Anthropic en la tanda de integraciones; hasta entonces, API directa o modo demo.
- **Cooperia, «Mi vino» en la app del socio:** seis pestañas se quedan; si en móviles estrechos no caben, pasar una a «Más» al grabar.

## Atisba (encargo «Inspecta», calidad con visión) — 28-oct-2026
Decisiones tomadas por el agente (criterios de DECISIONES TOMADAS: sin gastar, lo más prudente y creíble en demo):
- **Nombre: Atisba** (de «atisbar»). «Inspecta» choca: Antares Vision Group vende «Inspecta», software de inspección por visión
  para envasado farmacéutico. Descartados «Avizora» (se confunde con Avizo Inspect de Thermo Fisher) y «Otea» (se confunde con
  Lotea). Sin coincidencias en la web; confirmar OEPM/EUIPO (clases 9 y 42) con el primer cliente. La carpeta sigue como `inspecta`; el repo es `codeintimes/atisba` desde la tanda 22H.
- **Precio: 15.000-30.000 € por línea** (demo 22.000 €) **+ 350 €/mes por línea**; estación adicional en la misma línea +6.000 €.
  Hardware aparte, del integrador socio (orientativo 4.000-15.000 € por punto).
- **Hardware: Codeintime no vende ni instala cámaras.** Integrador socio de la zona con comisión cruzada orientativa del 10 % (a cerrar
  con el primer socio). Se puede empezar sin cámara, con fotos de muestreo desde el móvil.
- **Modelo:** PatchCore propio (algoritmo publicado; implementación de referencia de Amazon con Apache-2.0) sobre ResNet-18 de torchvision
  (BSD-3), en CPU: aprende 60 piezas en ~40 s e inspecciona en ~0,3 s. No se usa anomalib (no hace falta y pesa) ni YOLO (AGPL).
  Pesos de ImageNet de torchvision: uso habitual en producto; si un cliente lo pide, se cambia por una red entrenada con datos propios.
- **Imágenes de demo generadas por código** (baldosas, tapones y botes); MVTec AD no sirve (no comercial). VisA (CC BY 4.0) queda como
  opción para pruebas con datos reales.
- **Umbral**: se calibra en la implantación con las fotos de prueba del cliente (justo por encima de la peor pieza buena); una grieta
  siempre es rechazo aunque puntúe bajo. Racha: P < 1/10.000 con el ritmo nominal de la ventana (10 min); en la demo, la 5.ª grieta.
- **Paro de línea**: Atisba marca la estación como parada, retiene el lote y avisa; la orden física al PLC la cablea el integrador
  (señal de rechazo/paro), no Atisba.
- **Integraciones hechas**: Planta 3D (API de proceso de solo lectura + estaciones de Atisba en la nave), Ritmia (`POST /api/integration/quality`:
  los rechazos bajan la calidad del OEE), nucleo-ia (`cli_atisba`). **Pendientes para la tanda de integraciones** (contrato en
  `inspecta/repo/docs/INTEGRACIONES.md`): Lotea (`POST /lx/api/calidad/retener/`, cuarentena del lote; no se tocó porque sus tests corren en
  su contenedor), Conformia (adjuntar la evidencia del lote al expediente CE), Gobernalle (herramienta `atisba.calidad`), máquinas de
  Millars en la demo de Sensobox.
  → Tanda 22H (28-oct): Conformia (9857ecb) y Gobernalle (54fe78e) hechas y probadas en vivo; Docker de Atisba construido y arrancado.
  Quedan Lotea (tras la tanda 22F) y las máquinas de Millars en Sensobox.
- Pendiente de ti: nada bloqueante.
- **Factura electrónica UBL, retención de garantía (tanda 22I):** se queda como nota y condición de pago, no como descuento: el IVA va sobre el precio completo (art. 78 LIVA) y así casa con Verifactu.
