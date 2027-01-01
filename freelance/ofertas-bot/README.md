# Bots de ofertas — se aplica solo, Telegram es para las respuestas

**Regla desde el 15 sep 2026:** Rafa no quiere que le lleguen ofertas para
aplicar él. Los bots aplican y Telegram queda reservado a **las respuestas**.
`jobboards.py` ya no avisa de ninguna oferta: encola para `autoapply_email.py`.
El resumen diario del bot de LinkedIn también se ha callado (solo avisa si se
ha averiado, porque entonces deja de aplicar en silencio).

## Por qué vía se aplica realmente

| Vía | Estado | Cobertura |
|---|---|---|
| **LinkedIn Easy Apply** (`../linkedin-bot/`) | ✅ **funcionando**, 253 candidaturas enviadas | la única que hoy aplica sola |
| **Email + CV** (`autoapply_email.py`) | ✅ **enviando**: sale por el Zoho de Codeintime, 10:30 y 18:30 | baja: comprobado el 15 sep que Freelancer, WWR, LinkedIn y HN **no publican email**, solo el suyo propio (`jane@freelancer.com`) |
| **Pujar en Freelancer.com** | ❌ sin automatizar | ahí están los encargos de verdad; requiere login y las pujas gratis son limitadas |

Los encargos buenos a los que no se puede escribir se guardan en
`data/sin_via.jsonl` para no perderlos mientras se decide cómo atacarlos.

## Aviso de respuestas (`checker.py`)

Es lo único que llega a Telegram. Avisa cuando el correo:
1. viene de alguien a quien escribimos (`candidaturas_enviadas.jsonl`),
2. o es un `Re:` a nuestro asunto de candidatura,
3. o es una plataforma freelance hablando de una oportunidad concreta,
4. o trae señales claras (`tu candidatura`, `interview`, `prueba técnica`…).

Los **rechazos automáticos no despiertan a nadie**: se cuentan y salen en un
resumen diario. Servicio `ofertas-gmail.service`, creado y **sin arrancar hasta
que se active IMAP en Zoho**.

## El correo: Zoho de Codeintime, no Gmail (15 sep 2026)

Idea de Rafa para no depender de una app password de Google. Comprobado ese día:

- **SMTP `smtp.zoho.eu:465` con `rafael.oriol@codeintime.com`: funciona ya.**
  Las candidaturas salen desde ahí, con el CV adjunto y firmando como
  Codeintime, que además encaja con que factura por la LLC. Clave en
  `~/.secrets/zoho_smtp` (la misma que usan las campañas de marketing).
- **IMAP: devuelve `You are yet to enable IMAP for your account`.** No es
  limitación del plan gratuito, es un ajuste apagado de fábrica: se activa en
  Zoho Mail → Ajustes → Correo → IMAP (y en la consola de administración si lo
  pide). En cuanto esté, arranca `ofertas-gmail.service` y ya hay avisos.

Config en `.env`: `SMTP_*` e `IMAP_*`. Si se quitan, se vuelve al Gmail.

**Pendiente para no perder respuestas antiguas:** las 253 candidaturas que mandó
el bot de LinkedIn responden al Gmail personal, no a Codeintime. Un reenvío
automático de Gmail hacia `rafael.oriol@codeintime.com` (se configura desde la
web de Gmail, sin app password) las mete en el mismo buzón vigilado.

---

# Criterio de filtrado

**Criterio (sept 2026):** el sueldo no filtra, filtra la forma de trabajar.
Interesa lo 100 % remoto y orientado a entregables: freelance, por proyecto,
media jornada, async-first, horario flexible. Se descarta lo híbrido, lo
presencial y lo que vive de reuniones diarias, aunque pague mucho más.

El filtro está en `../criterios.py` y lo comparten los tres bots.

## Los dos carriles (15 sep 2026)

Hasta esta fecha no llegaba ni un encargo freelance, solo empleo de plantilla
remoto. Dos causas, las dos arregladas:

1. **Las fuentes no tenían encargos.** Los ocho portales son bolsas de empleo
   remoto. En un ciclo de 188 ofertas solo 5 decían "freelance" en el título, y
   4 de esas eran de oficios descartados (redactor, comercial, abogado).
   → Se añaden **Freelancer.com** (RSS por palabra clave, con presupuesto) y el
   **hilo mensual de freelance de Hacker News**, que sí publican encargos.
2. **El filtro premiaba "remoto", no "freelance".** Bastaban dos expresiones
   como *fully remote* o *flexible hours* para pasar, y además `autónomo`
   casaba dentro de **"autonomously"** y `budget`/`contract` salen en cualquier
   oferta de plantilla. Por eso llegaban "Head of Engineering" y "DevOps Senior".

Ahora cada oferta cae en un carril (`criterios.carril`):

| Carril | Qué es | Cómo llega |
|---|---|---|
| **ENCARGO** | marketplace de proyectos, o señal dura de contratación (freelance, B2B, *independent contractor*, por proyecto, *retainer*, alta como autónomo) | van todos, hasta `MAX_SENDS_PER_CYCLE` |
| **empleo remoto** | plantilla remota orientada a objetivos | solo con `score >= MIN_SCORE_EMPLEO` y máximo `MAX_EMPLEO_PER_CYCLE` por ciclo |

La señal freelance se busca **amplia en título y etiquetas** y **estricta en la
descripción**: son 9.000 caracteres donde "budget" o "contract" no significan nada.

## Piezas

| Pieza | Qué hace | Estado |
|---|---|---|
| `jobboards.py` | Lee 10 fuentes cada hora, las separa en encargo/empleo y avisa a Telegram | **activo** (`ofertas-jobboards.service`) |
| `autoapply_email.py` | Envía la candidatura con CV a las ofertas que publican email | listo, **falta la app password de Gmail** |
| `checker.py` | Vigila el Gmail y reenvía correos de 33 plataformas freelance | listo, **falta la app password de Gmail** |
| `../linkedin-bot/autoapply.py` | Se apunta solo en LinkedIn Easy Apply, leyendo la descripción antes | **activo** (`linkedin-autoapply.timer`, 09:15) |

Fuentes de `jobboards.py`:

- **Encargos:** Freelancer.com (RSS por 10 palabras clave del stack, con
  presupuesto) y Hacker News (*Freelancer? Seeking freelancer?*, mensual).
- **Hacker News «Who is hiring»** (`src_hn_hiring`): es de donde salen casi
  todos los emails de contacto. Se localiza la story del mes y se bajan SUS
  comentarios; buscando la palabra "REMOTE" suelta caían los del hilo gemelo
  *Who wants to be hired?*, que son **otros candidatos**, y les habríamos
  mandado el CV de Rafa. Ver `SE_OFRECE` y `SOLO_FUERA` en el código.
- **Empleo remoto:** RemoteOK, Remotive, We Work Remotely, Jobicy, Himalayas,
  Working Nomads, Arbeitnow y LinkedIn Jobs (guest).

Probados y descartados por bloqueo (403/429): Upwork, Workana, Reddit r/forhire,
Guru y Truelancer. Codeur.com responde pero publica en francés.

## Dónde corre

En este PC, con systemd de usuario. **Ya no hay EC2**: el de forja-imperio se
retiró de AWS y el despliegue con Docker quedó obsoleto.

```bash
systemctl --user status ofertas-jobboards.service     # bot de portales
systemctl --user list-timers candidaturas-email.timer # emails 10:30 y 18:30
systemctl --user list-timers linkedin-autoapply.timer # LinkedIn 09:15
tail -f jobboards.log
```

## Lo que falta para que los emails salgan solos

1. Crear una contraseña de aplicación en https://myaccount.google.com/apppasswords
   (requiere verificación en 2 pasos activa).
2. Pegarla en `.env` → `GMAIL_APP_PASSWORD=`.
3. Arrancar el vigilante de correo: `systemctl --user enable --now ofertas-gmail.service`.

Sin eso, `jobboards.py` sigue avisando por Telegram y encolando candidaturas en
`data/candidaturas_pendientes.jsonl`, pero no se envía ningún email.

## Ajustes

En `.env`:

| Variable | Por defecto | Para qué |
|---|---|---|
| `MIN_SCORE_EMPLEO` | 4 | listón del carril empleo; subirlo calla más plantilla |
| `MAX_EMPLEO_PER_CYCLE` | 3 | cuánta plantilla como mucho por ciclo |
| `MIN_BUDGET` | 100 | USD mínimos por proyecto en Freelancer.com |
| `MIN_HOURLY` | 15 | USD/hora mínimos |
| `MAX_SENDS_PER_CYCLE` | 12 | tope de encargos por ciclo |
| `MIN_SCORE` | 2 | scoring antiguo, lo sigue usando el bot de LinkedIn |

Los encargos con presupuesto en moneda de carrera a la baja (INR, PKR…) se
descartan enteros, igual que los de "profit share" y los trabajos de
universidad (`thesis`, `TFG`, `homework`), que son plaga en Freelancer.com.


## Desde el correo de Codeintime solo salen ENCARGOS (16 sep 2026)

El remitente es `rafael.oriol@codeintime.com`, y una empresa no se postula a un
empleo por cuenta ajena: quedaba incoherente. Así que por correo solo se escribe
a los del **carril freelance**, y el tono es el de una empresa que se ofrece para
el proyecto ("Disponible para vuestro proyecto… me puedo encargar… concretamos
presupuesto"), no el de un candidato pidiendo trabajo.

El **empleo remoto se sigue atacando por LinkedIn**, que va con la cuenta
personal de Rafa. Ahí sí encaja. No se pierde nada, solo cambia el canal.

Efecto lateral: el volumen de correo baja, porque casi todo lo que publica email
es empleo (el hilo «Who is hiring»). Se asume a cambio de coherencia.

## El correo que se manda

- **En inglés o en castellano** según la oferta (`en_espanol()`): casi todas
  estas son de fuera y mandarlas en español es tirar la candidatura.
- **Asunto saneado** (`titulo_limpio()`): el "título" de una oferta de HN es el
  comentario entero, así que sin limpiarlo el asunto salía "Candidatura —
  SEEKING FREELANCER | SWITZERLAND | REMOTE www..." y parecía spam, con el
  dominio de Codeintime de por medio. Si no se saca un puesto decente, asunto
  genérico.
- Sale de `rafael.oriol@codeintime.com` con el CV adjunto, firmando con la
  empresa. Tope `MAX_EMAILS` por tanda, dos tandas al día.
- Se descartan los puestos atados a EEUU (`SOLO_FUERA`) y a quien se está
  ofreciendo en vez de contratando.


## Leer las respuestas: imposible con Zoho Free (19 sep 2026)

Verificado entrando como Super Administrator (`info@`). Textual del panel:

| Dónde | Qué dice |
|---|---|
| Ajustes del buzón → IMAP | *"This feature is not available for your account!"* |
| Ajustes del buzón → POP | *"available exclusively with the paid plans"* |
| Mail Settings → Access Restrictions | *"This feature is available only for paid plans"* |

No es que esté apagado: no existe en el plan. El mensaje de IMAP al conectar
(`you are yet to enable IMAP... contact your administrator`) es engañoso.
Reenviar `rafael.oriol@` a `info@` no lo resuelve: `info@` tampoco se puede leer.

**Solución (19 sep 2026): leer el WEBMAIL con el navegador.** No hace falta IMAP
ni pagar nada. `checker_web.py` abre la bandeja de `info@` con la sesión guardada
en `~/.cache/zoho-admin/chrome-profile` y saca remitente y asunto de cada hilo
(`div.zmList[id^=t]`). Servicio `respuestas-web.service`, cada 15 minutos.

**No abre ningún correo**: se queda en el listado, para no marcarlos como leídos
ni tocar el buzón. Con remitente y asunto basta para avisar.

Las reglas de qué es una respuesta están en `reglas_respuestas.py`, compartidas
con el viejo `checker.py` (que sigue ahí por si algún día hay IMAP). Se filtran
los avisos de Zoho, los rebotes, los feeds y el spam comercial de agencias que le
venden a Codeintime. Los rechazos se cuentan y no despiertan a nadie.

Si caduca la sesión del navegador, avisa por Telegram y espera una hora.
