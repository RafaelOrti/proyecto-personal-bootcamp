# Registros en plataformas freelance

⚠️ Este archivo contiene contraseñas en texto plano. Pásalas a un gestor de contraseñas cuando puedas y borra este archivo.

Email de registro en todas: rafaeloriolorticarrio@gmail.com
Contraseña generada (misma base para todas, cámbiala si quieres): `Rf!eUoRs3b9oGIPe19`

| Plataforma | Estado | Pendiente |
|---|---|---|
| Shakers (app.shakersworks.com) | ✅ registrado 28-ago-2026, perfil completado (45 €/h, 120 h/mes, remoto, foto, bio) | verificar email si llega correo; esperar validación del equipo de Shakers |
| Malt (malt.es) | ⛔ bloqueado por CAPTCHA de Cloudflare | Rafa: marcar "Verify you are human" en la pestaña abierta de malt.es |
| LinkedIn modo freelance | pendiente | lo activas tú desde tu cuenta (Sección "Open to work" → freelance) |
| Lemon.io | 🕐 formulario enviado 28-ago-2026 (sin contraseña aún, usa magic link/Google) | revisar Gmail: correo de verificación de Lemon.io; luego completar perfil y vetting (entrevista en inglés) |
| Gun.io | 🕐 email de registro enviado 28-ago-2026 | Rafa: abrir el enlace del correo de Gun.io y seguir el alta |

Datos usados en Shakers: freelance que factura (vía LLC), Full Stack Developer destacada + ML/IA Engineer + Fractional CTO, 8 años nivel experto con gestión de equipos, skills: TypeScript, Python, JavaScript, SQL, React, NodeJS, FastAPI, TensorFlow, Redux, Scikit-learn, OpenCV, AWS, Docker, Kubernetes, MongoDB. Ubicación: Alicante (C. Valenciana), solo remoto. Idiomas: ES/CA nativos, EN profesional.


## Estado 28-ago-2026 (2ª tanda)

| Plataforma | Estado | Falta |
|---|---|---|
| freelancermap | formulario completo (datos, Mr., Dénia 03700, España) | Rafa: marcar reCAPTCHA "I'm not a robot" y pulsar "Complete registration" (pestaña abierta) |
| Contra | formulario completo (nombre + email) | Rafa: marcar "Verify you are human" y pulsar Continue (pestaña abierta) |
| Malt | bloqueado en Cloudflare | Rafa: marcar "Verify you are human" (pestaña abierta) y avisar a Claude |

## Bot de ofertas → Telegram (EC2 trading-agent)

- Instalado en `ubuntu@3.250.235.148` (`~/ofertas-bot/`, servicio systemd `ofertas-bot`, SIN arrancar).
- Vigila Gmail y reenvía a Telegram correos de Malt/Shakers/Lemon/Gun.io/Contra/freelancermap/LinkedIn.
- Falta que Rafa consiga: (1) token de @BotFather, (2) /start al bot, (3) contraseña de aplicación de Gmail (https://myaccount.google.com/apppasswords).
- Con eso: rellenar `~/ofertas-bot/.env` y `sudo systemctl enable --now ofertas-bot`.
- Nota: regla añadida al SG `sg-0469900ec3306efba`: puerto 22 abierto también a 90.167.174.37/32 (IP actual de casa).

## Estado 28-ago-2026 (3ª tanda — "regístrame en todos los sitios posibles")

| Plataforma | Estado | Falta |
|---|---|---|
| **Arc.dev** | ✅ COMPLETO: cuenta + perfil publicado en arc.dev/@rafaeloorticarrio (foto, 9 skills, bio, experiencia y proyectos parseados del CV, 60 $/h, 25 h/semana, freelance, actively looking) | nada |
| **Braintrust** | ✅ cuenta creada (misma contraseña) | Rafa: verificar email; luego completar perfil (Claude puede) |
| **PeoplePerHour** | 🕐 cuenta creada; la solicitud de freelancer no se guarda hasta verificar email | Rafa: verificar email y avisar → Claude rellena la solicitud (45 £/h, ya tiene el flujo) |
| **Guru.com** | ⚠️ formulario no acepta clic automatizado (reCAPTCHA invisible) | Rafa: entrar con "Sign in with Google" en guru.com/registeraccount.aspx |
| **Workana** | ⛔ Cloudflare Turnstile | Rafa: marcar "Verify you are human" (pestaña abierta) |
| Twago | ❌ ya no existe (redirige a Talent-Pool) | descartada |

Bot de Telegram ampliado: ahora vigila también arc.dev, usebraintrust.com, workana.com, peopleperhour.com y guru.com. Activo en el EC2.

## Estado 28-ago-2026 (4ª tanda — más sitios)

| Plataforma | Estado | Falta |
|---|---|---|
| **Manfred** (getmanfred.com) | ✅ cuenta creada (misma contraseña) | Rafa: verificar email; luego completar perfil (Claude puede) |
| **Wellfound** (startups, remoto) | ✅ cuenta creada; código de verificación enviado al email | Rafa: pasar el código a Claude o meterlo en la pestaña |
| **Codementor** (mentorías + freelance, cuenta compartida con Arc) | 🕐 solicitud de mentor a mitad (paso 3/6) | Rafa: en la pestaña, conectar GitHub o LinkedIn (OAuth con tu sesión) y seguir |
| **Freelancer.com** | ⚠️ YA TENÍAS cuenta con este email | Rafa: recuperar contraseña si no la recuerdas |

Bot de Telegram ampliado otra vez: + getmanfred.com, wellfound.com, codementor.io, freelancer.com.

## Estado 31-ago-2026 — Bot de portales de empleo remoto (jobboards-bot)

- Nuevo servicio `jobboards-bot` en el mismo EC2 (`ubuntu@3.250.235.148`, clave `~/.ssh/trading-agent.pem`), activo y enabled.
- Script: `ofertas-bot/jobboards.py` (copia local aquí, desplegado en `~/ofertas-bot/jobboards.py`).
- Vigila cada hora, sin login: **RemoteOK, Remotive, We Work Remotely, Jobicy y LinkedIn Jobs** (endpoint guest: ofertas remotas de las últimas 24 h en la UE, queries "full stack developer", "react node developer", "machine learning engineer").
- Filtra por perfil (React/Node/TS/Python/IA/CV, excluye PHP/Java/.NET/móvil/QA) y por región (descarta "US only", "Asia only", etc.).
- Manda a Telegram máx. 10 ofertas/ciclo, dedup en `jobboards_state.json` (separado del `state.json` del bot de Gmail).
- Ojo systemd: `EnvironmentFile` machaca `Environment=`, por eso usa vars propias `JOBBOARDS_STATE_FILE` y `JOBBOARDS_POLL_SECONDS`.
- SG `sg-0469900ec3306efba`: añadida IP de casa actual 85.52.230.189/32 al puerto 22 (la IP cambia; si el SSH falla, volver a añadirla).

## Estado 31-ago-2026 — linkedin-bot (auto-apply Easy Apply) ✅ ACTIVO

- Carpeta: `linkedin-bot/` (autoapply.py + README). Usa la sesión de LinkedIn ya iniciada en el perfil del Chrome automatizado (cuenta **raorcar3@gmail.com**, cookie válida hasta ago-2027).
- Busca ofertas remotas + "Solicitud sencilla" + última semana (Node/React/TS primero, luego DevOps, IA/Python; incluye contrato por obra/por objetivos con `f_JT=C`), responde formularios con datos reales (55.000 € expectativa, inglés B2 → No a C1, No a tecnologías fuera de stack, No a presencial/híbrido) y envía.
- **Timer systemd de usuario `linkedin-autoapply.timer`, diario 09:15 con `Persistent=true`** (si el portátil está suspendido, la pasada se ejecuta al despertar — el cron original se perdía las pasadas y se quitó el 02-sep). Máx. 20 solicitudes/día, log en `linkedin-bot/log.jsonl`, salida en `linkedin-bot/cron.log`, resumen por Telegram.
- **Candado SOLO REMOTO (02-sep):** además del filtro de búsqueda `f_WT=2`, el bot comprueba la cabecera de cada oferta y descarta las que digan híbrido/presencial/on-site (estado `not_remote` en el log).
- Primeras solicitudes 31-ago: Capitole (Senior SW Engineer), Team Lead Node.js/AWS, Zartis (Senior Backend Gen AI), Forsyth Barnes (Staff Backend) + pasada completa en curso.

### LinkedIn — pendiente de Rafa
- Las respuestas llegan a **raorcar3@gmail.com** y a Mensajes de LinkedIn. El ofertas-bot del EC2 vigila el otro Gmail → para avisos automáticos de respuestas: crear app password de raorcar3@gmail.com (myaccount.google.com/apppasswords) y pasársela a Claude para añadir esa cuenta al bot.
- Activar "Open to work" (remoto, freelance/contrato) desde tu cuenta.
