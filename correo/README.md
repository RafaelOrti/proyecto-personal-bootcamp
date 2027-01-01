# Correo de Velmek y Tecnicode

Un servidor de correo por empresa (Stalwart), en la cuenta de AWS de clonchat
(772390956930, Irlanda). Cada uno tiene su panel, sus buzones y su cubo de S3.

| | Velmek | Tecnicode |
|---|---|---|
| Pila de CloudFormation | `correo-velmek` | `correo-tecnicode` |
| IP fija | 46.137.125.80 | 54.74.163.43 |
| Nombre del servidor | mail.velmek.com | mail.tecnicode.com |
| Cubo de S3 | correo-velmek-772390956930-eu-west-1 | correo-tecnicode-772390956930-eu-west-1 |

- Los mensajes se guardan en S3 (prefijo `mensajes/`), sin tope de espacio.
- Todo lo que sale va por Amazon SES (50.000 envíos al día en esta cuenta).
- Copia diaria a las 03:30 UTC de cuentas y configuración en `copias/` del cubo
  (se guardan 30 días). Durante la copia el servidor para unos segundos.
- Accesos: [ACCESOS.md](ACCESOS.md). Registros DNS: carpeta [dns/](dns/).
- Mudanza a otra cuenta: [MIGRAR.md](MIGRAR.md).

## Qué hay en cada servidor

- **Stalwart**: buzones, alias, reenvíos, IMAP y SMTP. Panel en `mail.…/admin`.
- **Webmail (Roundcube)** en `webmail.…`.
- **Envío masivo (listmonk)** en `envios.…/admin`, saliendo por SES.
- **Caddy** delante: pide y renueva solo los certificados de las tres webs.
  El de IMAP y SMTP lo pide el propio Stalwart.

Los nombres `mail.`, `webmail.` y `envios.` de cada dominio apuntan ya a su
servidor (DNS en Cloudflare, sin proxy). Los nombres con la IP (`*.sslip.io`)
siguen funcionando como respaldo.

## Archivos

- `infra/correo.yaml`: plantilla de CloudFormation (servidor, IP, cubo, permisos, alarmas, rebotes).
- `infra/desplegar.sh velmek velmek.com`: crea o actualiza esa infraestructura sin sustituir el servidor.
- `infra/configurar.sh`: configura todo dentro del servidor. Se puede repetir.
- `infra/instalar.sh velmek velmek.com Velmek tecnicode.com correo-de-avisos`: lanza la configuración
  (los dos últimos datos son el dominio vecino que vigila y quién recibe los avisos).
- `infra/reenvio.sh`: reenvía `info@` a un Gmail guardando el original.
- `infra/mudar.sh` y `infra/restaurar.sh`: mudanza a otro servidor o cuenta.
- `infra/remoto.sh`: ejecuta órdenes en el servidor (`EMPRESA=velmek ./remoto.sh 'docker ps'`).

## Crear buzones

En el panel (`/admin`), con la cuenta `admin@`: Cuentas → nueva. Los alias y los
reenvíos se ponen en la ficha de cada cuenta.

## Estado (29-dic-2026)

- DNS hecho en los dos dominios: nombres, DKIM, SPF, DMARC (`p=none`) y
  verificación de SES. Enviar hacia fuera funciona (probado contra Gmail).
- **Los dos dominios reciben ya en su servidor** (MX `mail.<dominio>`), probado
  desde Gmail. Zoho quitado del DNS de tecnicode.com y Email Routing de Cloudflare
  desactivado en velmek.com.
- Lo que no tiene buzón propio cae en `info@` (buzón de recogida).
- `info@` de cada dominio guarda el original y reenvía una copia al Gmail de la
  empresa (`infra/reenvio.sh`). La copia sale con remitente `info@` y con la
  respuesta dirigida a quien escribió, porque SES solo deja salir correo nuestro.
- Stalwart firma con una sola clave DKIM (RSA): SES rechaza los mensajes con
  dos firmas.
- Autenticación medida el 29-dic con un correo real de cada `info@`: SPF alineado
  (`envio.<dominio>` como dominio de rebote en SES), las dos firmas DKIM del
  dominio (la de SES y la del servidor) y DMARC, todo en «pass». La firma del
  servidor cubre solo From, To y Subject, porque SES reescribe Message-ID y Date
  y con ellos llegaba rota (`configurar.sh` lo deja así).
- Firmas de cada persona cargadas en el webmail (carpeta `firmas/`).
- **Formularios de las webs**: velmek.com y tecnicode.com envían por el propio
  servidor (JMAP en `mail.<dominio>/jmap/`) con la cuenta `web@`, y el mensaje
  llega a `info@`. La clave de `web@` está en `/opt/correo/claves.env` (`P_WEB`)
  y como secreto `CLAVE_CORREO` de cada Worker. Antes salían por Cloudflare
  Email, que solo entrega a direcciones verificadas y fallaba. Probados el 29-dic.

## Cuidado automático

- **Caídas**: dos alarmas de CloudWatch por servidor lo recuperan o reinician
  solos. Además cada servidor comprueba cada 5 minutos el suyo y el del otro
  dominio (webmail, buzones, envío, certificados, disco y programas) y manda un
  correo al fallar y al arreglarse (`/usr/local/bin/vigila-correo`; el
  destinatario está en `/opt/correo/avisos.env`).
- **Actualizaciones**: parches de seguridad del sistema cada día y versión nueva
  de los programas cada domingo a las 04:15 UTC, después de la copia
  (`/usr/local/bin/actualiza-correo`).
- **Cuenta de rescate apagada**: solo se enciende mientras corre
  `instalar.sh`, o a mano en el servidor con `rescate-correo on` / `off`.
  La clave del panel (`admin@`) ya no se repone al reinstalar.
- **Campañas**: listmonk envía desde `novedades@news.<dominio>`, subdominio con
  su propia firma en SES, para que una mala campaña no manche el correo normal.
  Las respuestas caen en `info@`. Rebotes y quejas vuelven solos a listmonk
  (SES → SNS → `envios.<dominio>/webhooks/service/ses`): un rebote definitivo o
  una queja bloquea esa dirección.

## Pendiente

- Subir DMARC a `p=quarantine` tras unas semanas sin incidencias.
- Probar una campaña real de listmonk con una lista pequeña propia.

## Firma en todo correo saliente (30-dic-2026)

El servidor añade la firma de empresa a cualquier correo que salga de un buzón con firma, se envíe desde el webmail, Thunderbird, el móvil o un programa.

- Cómo: Stalwart llama en la fase DATA a un servicio propio (contenedor `firmas`, `infra/firmas-servidor/hook.py`) solo para remitentes autenticados. Si el mensaje ya lleva la firma (webmail), no la duplica; en las respuestas la pone encima del texto citado.
- Firmas: `firmas/<empresa>-<buzón>.html`. Para cambiar una o añadir un buzón: editar o crear el archivo y lanzar `infra/firmas.sh <empresa> <dominio>`.
- No firma: `web@` (formularios), `novedades@news.` (campañas), los reenvíos de `info@`, mensajes cifrados o firmados digitalmente e invitaciones de calendario.
- Si el servicio falla, el correo sale igual, sin firma (`tempFailOnError=false`). Registro: `docker logs firmas`.
- Límites: un correo que solo sea HTML sin parte de texto lleva la firma sin imágenes; la copia de «Enviados» que guarda Thunderbird o el móvil no muestra la firma (el destinatario sí la recibe).
