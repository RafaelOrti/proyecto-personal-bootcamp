#!/bin/bash
# Configura el servidor de correo de una empresa. Se ejecuta DENTRO del servidor
# (lo lanza ./instalar.sh por SSM). Se puede repetir sin romper nada.
# Variables de entrada: EMPRESA (velmek), DOMINIO (velmek.com), NOMBRE (Velmek)
# Opcionales: VECINO (dominio del otro servidor, para vigilarlo) y AVISOS (correo que recibe las alertas)
set -euo pipefail
: "${EMPRESA:?}" "${DOMINIO:?}" "${NOMBRE:?}"
VECINO="${VECINO:-}"; AVISOS="${AVISOS:-}"
REGION=eu-west-1
CUENTA=$(aws sts get-caller-identity --query Account --output text)
CUBO="correo-${EMPRESA}-${CUENTA}-${REGION}"
ANFITRION="mail.${DOMINIO}"

mkdir -p /opt/correo/etc /opt/correo/data
cd /opt/correo

# --- herramienta de administracion -------------------------------------------
if [ ! -x /usr/local/bin/stalwart-cli ]; then
  curl -fsSL -o /tmp/cli.tar.xz \
    https://github.com/stalwartlabs/cli/releases/download/v2.0.2/stalwart-cli-aarch64-unknown-linux-musl.tar.xz
  mkdir -p /tmp/cli && tar -xJf /tmp/cli.tar.xz -C /tmp/cli
  install -m755 "$(find /tmp/cli -type f -name stalwart-cli)" /usr/local/bin/stalwart-cli
fi

# --- claves (se generan una sola vez y se quedan en el servidor) --------------
umask 077
if [ ! -f claves.env ]; then
  for v in RESCATE ADMIN INFO; do echo "P_$v=$(openssl rand -base64 15 | tr '+/' 'xY')"; done > claves.env
fi
. ./claves.env
for v in ENVIOS PG; do grep -q "^P_$v=" claves.env || echo "P_$v=$(openssl rand -hex 14)" >> claves.env; done
. ./claves.env
umask 022
IP=$(curl -s -H "X-aws-ec2-metadata-token: $(curl -s -X PUT http://169.254.169.254/latest/api/token -H 'X-aws-ec2-metadata-token-ttl-seconds: 60')" http://169.254.169.254/latest/meta-data/public-ipv4)
PROV="${IP//./-}.sslip.io"          # nombres provisionales hasta que este el DNS
mkdir -p caddy/data caddy/config roundcube/db roundcube/config listmonk/pg listmonk/uploads

cat > caddy/Caddyfile <<CADDY
{
	email info@${DOMINIO}
}
# Panel de gestion y acceso de los programas de correo (JMAP, CalDAV...)
mail.${PROV}, mail.${DOMINIO} {
	tls {
		issuer acme {
			disable_http_challenge
		}
	}
	reverse_proxy stalwart:8080
}
http://mail.${PROV}, http://mail.${DOMINIO} {
	handle /.well-known/acme-challenge/* {
		reverse_proxy stalwart:8080
	}
	handle {
		redir https://{host}{uri}
	}
}
# Webmail
webmail.${PROV}, webmail.${DOMINIO} {
	reverse_proxy roundcube:80
}
# Envio masivo
envios.${PROV}, envios.${DOMINIO} {
	reverse_proxy listmonk:9000
}
CADDY

cat > roundcube/config/correo.inc.php <<'PHP'
<?php
$config['imap_conn_options'] = ['ssl' => ['verify_peer' => false, 'verify_peer_name' => false]];
$config['smtp_conn_options'] = ['ssl' => ['verify_peer' => false, 'verify_peer_name' => false]];
$config['smtp_user'] = '%u';
$config['smtp_pass'] = '%p';
$config['language'] = 'es_ES';
$config['timezone'] = 'Europe/Madrid';
$config['draft_autosave'] = 60;
$config['htmleditor'] = 1;            // redactar siempre en HTML (firmas con logo)
$config['identity_image_size'] = 128;  // KB admitidos para imagenes en la firma
PHP

mkdir -p firmas firmas-servidor   # los rellena infra/firmas.sh (firma en todo correo saliente)
cat > docker-compose.yml <<YAML
services:
  stalwart:
    image: stalwartlabs/stalwart:v1
    container_name: stalwart
    init: true
    restart: unless-stopped
    ports:
      - "25:25"
      - "465:465"
      - "993:993"
      - "4190:4190"
      - "127.0.0.1:8080:8080"
    volumes:
      - /opt/correo/etc:/etc/stalwart
      - /opt/correo/data:/var/lib/stalwart
      - /opt/correo/log:/var/log/stalwart

  caddy:
    image: caddy:2-alpine
    container_name: caddy
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /opt/correo/caddy/Caddyfile:/etc/caddy/Caddyfile:ro
      - /opt/correo/caddy/data:/data
      - /opt/correo/caddy/config:/config

  roundcube:
    image: roundcube/roundcubemail:latest-apache
    container_name: roundcube
    restart: unless-stopped
    environment:
      ROUNDCUBEMAIL_DEFAULT_HOST: "ssl://stalwart"
      ROUNDCUBEMAIL_DEFAULT_PORT: "993"
      ROUNDCUBEMAIL_SMTP_SERVER: "ssl://stalwart"
      ROUNDCUBEMAIL_SMTP_PORT: "465"
      ROUNDCUBEMAIL_USERNAME_DOMAIN: "${DOMINIO}"
      ROUNDCUBEMAIL_DB_TYPE: "sqlite"
      ROUNDCUBEMAIL_UPLOAD_MAX_FILESIZE: "25M"
      ROUNDCUBEMAIL_PLUGINS: "archive,zipdownload,managesieve"
    volumes:
      - /opt/correo/roundcube/db:/var/roundcube/db
      - /opt/correo/roundcube/config:/var/roundcube/config

  firmas:
    image: python:3.13-alpine
    container_name: firmas
    restart: unless-stopped
    command: ["python3", "/app/hook.py"]
    volumes:
      - /opt/correo/firmas-servidor:/app:ro
      - /opt/correo/firmas:/firmas:ro

  listmonk-db:
    image: postgres:17-alpine
    container_name: listmonk-db
    restart: unless-stopped
    environment:
      POSTGRES_USER: listmonk
      POSTGRES_PASSWORD: "${P_PG}"
      POSTGRES_DB: listmonk
    volumes:
      - /opt/correo/listmonk/pg:/var/lib/postgresql/data

  listmonk:
    image: listmonk/listmonk:latest
    container_name: listmonk
    restart: unless-stopped
    depends_on: [listmonk-db]
    command: [sh, -c, "sleep 5; ./listmonk --install --idempotent --yes --config '' && ./listmonk --upgrade --yes --config '' && ./listmonk --config ''"]
    environment:
      LISTMONK_app__address: "0.0.0.0:9000"
      LISTMONK_db__host: listmonk-db
      LISTMONK_db__port: "5432"
      LISTMONK_db__user: listmonk
      LISTMONK_db__password: "${P_PG}"
      LISTMONK_db__database: listmonk
      LISTMONK_db__ssl_mode: disable
      LISTMONK_ADMIN_USER: admin
      LISTMONK_ADMIN_PASSWORD: "${P_ENVIOS}"
      TZ: Europe/Madrid
    volumes:
      - /opt/correo/listmonk/uploads:/listmonk/uploads
YAML
chmod 600 docker-compose.yml

# La cuenta de rescate solo existe mientras dura esta configuracion (o si se
# enciende a mano con: rescate-correo on). Al terminar se apaga sola.
cat > /usr/local/bin/rescate-correo <<'SH'
#!/bin/bash
# rescate-correo on  -> enciende la cuenta de emergencia "rescate" (clave en /opt/correo/claves.env)
# rescate-correo off -> la apaga
cd /opt/correo; . ./claves.env
if [ "$1" = on ]; then
  umask 077
  printf 'services:\n  stalwart:\n    environment:\n      STALWART_RECOVERY_ADMIN: "rescate:%s"\n' "$P_RESCATE" > rescate.yml
  docker compose -f docker-compose.yml -f rescate.yml up -d stalwart >/dev/null 2>&1
else
  rm -f rescate.yml
  docker compose up -d stalwart >/dev/null 2>&1
fi
SH
chmod 700 /usr/local/bin/rescate-correo
trap '/usr/local/bin/rescate-correo off' EXIT
umask 077
printf 'services:\n  stalwart:\n    environment:\n      STALWART_RECOVERY_ADMIN: "rescate:%s"\n' "$P_RESCATE" > rescate.yml
umask 022
DC="docker compose -f docker-compose.yml -f rescate.yml"

docker pull -q stalwartlabs/stalwart:v1 >/dev/null
ID_U=$(docker run --rm --entrypoint id stalwartlabs/stalwart:v1 -u)
ID_G=$(docker run --rm --entrypoint id stalwartlabs/stalwart:v1 -g)
mkdir -p log
chown -R "$ID_U:$ID_G" etc data log

SECRETO=$(aws secretsmanager get-secret-value --region $REGION --secret-id "correo/${EMPRESA}" --query SecretString --output text)
CLAVE_ID=$(echo "$SECRETO" | jq -r .id)
export CLAVE_SEC=$(echo "$SECRETO" | jq -r .secreto)

export STALWART_USER=rescate STALWART_PASSWORD="$P_RESCATE"

# --- primer arranque: dominio, nombre del servidor y mensajes en S3 -----------
if [ ! -f etc/config.json ]; then
  PRIMERA=1
  $DC up -d stalwart >/dev/null 2>&1
  sleep 10
  export STALWART_URL=http://127.0.0.1:8080
  BLOB=$(jq -nc --arg b "$CUBO" --arg k "$CLAVE_ID" --arg s "$CLAVE_SEC" --arg r "$REGION" \
    '{"@type":"S3",bucket:$b,keyPrefix:"mensajes/",region:{"@type":"Custom",url:("https://s3."+$r+".amazonaws.com"),region:$r},accessKeyId:{"@type":"Value",value:$k},secretKey:{"@type":"Value",secret:$s}}')
  stalwart-cli update Bootstrap singleton \
    --field "defaultHostname=$ANFITRION" --field "defaultDomain=$DOMINIO" \
    --field requestTlsCertificate=false --field generateDkimKeys=true \
    --field "blobStore=$BLOB" >/dev/null
  docker compose restart stalwart >/dev/null 2>&1
  sleep 12
fi
$DC up -d --remove-orphans >/dev/null 2>&1
sleep 12
export STALWART_URL=http://127.0.0.1:8080
C="stalwart-cli"

DOM=$($C query Domain --json | jq -r --arg d "$DOMINIO" 'select(.name==$d).id')

# --- una sola firma DKIM (RSA): Amazon SES rechaza los mensajes con dos firmas ---
GESTION_DKIM=$($C get Domain "$DOM" --json | jq -c '.dkimManagement | .algorithms={"Dkim1RsaSha256":true}')
$C update Domain "$DOM" --json "$(jq -nc --argjson m "$GESTION_DKIM" '{dkimManagement:$m}')" >/dev/null
for s in $($C query DkimSignature --json | jq -r 'select(."@type"=="Dkim1Ed25519Sha256").id'); do $C delete DkimSignature --ids "$s" >/dev/null; done
# SES reescribe Message-ID y Date: si la firma propia los cubre, llega rota. Solo From, To y Subject.
for s in $($C query DkimSignature --json | jq -r 'select(."@type"=="Dkim1RsaSha256").id'); do
  $C update DkimSignature "$s" --json '{"headers":{"From":true,"To":true,"Subject":true}}' >/dev/null
done

# --- detras del proxy: IP real del visitante y red interna siempre permitida ----
$C update Http --field clientIpSource=xForwardedFor >/dev/null
if ! $C query AllowedIp --json | jq -e 'select(.address=="172.16.0.0/12")' >/dev/null; then
  $C create AllowedIp --json '{"address":"172.16.0.0/12","reason":"Red interna de Docker (proxy y webmail)"}' >/dev/null
fi
for b in $($C query BlockedIp --json | jq -r 'select(.address|startswith("172.")).id'); do
  $C delete BlockedIp --ids "$b" >/dev/null; REINICIAR=1
done
if [ -n "${REINICIAR:-}" ]; then docker compose restart stalwart >/dev/null 2>&1; sleep 15; fi

# --- certificado para IMAP y SMTP (Let's Encrypt, validado a traves del proxy) --
ACME=$($C query AcmeProvider --json | jq -r .id | head -1)
if [ -z "$ACME" ]; then
  ACME=$($C create AcmeProvider --json "$(jq -nc --arg m "info@$DOMINIO" '{description:"Let\u0027s Encrypt",challengeType:"Http01",contact:{($m):true}}')" | sed -n 's/^Created AcmeProvider \(.*\)$/\1/p')
fi
NOMBRES=$(jq -nc --arg a "mail.$PROV" '{($a):true}')
if getent hosts "mail.$DOMINIO" | grep -q "$IP"; then NOMBRES=$(echo "$NOMBRES" | jq -c --arg b "mail.$DOMINIO" '.+{($b):true}'); fi
$C update Domain "$DOM" --json "$(jq -nc --arg a "$ACME" --argjson n "$NOMBRES" '{certificateManagement:{"@type":"Automatic",acmeProviderId:$a,subjectAlternativeNames:$n}}')" >/dev/null

# --- cuenta de gestion (panel) y buzon info@ ----------------------------------
ADM=$($C query Account --json | jq -r 'select(.emailAddress|startswith("admin@")).id')
# La clave del panel solo se pone la primera vez: si luego se cambia, se respeta.
$C update Account "$ADM" --json "$(jq -nc --arg n "$NOMBRE" '{description:("Gestion del correo de "+$n),locale:"es-ES",timeZone:"Europe/Madrid"}')" >/dev/null
if [ -n "${PRIMERA:-}" ]; then
  $C update Account "$ADM" --json "$(jq -nc --arg p "$P_ADMIN" '{credentials:{"0":{"@type":"Password",secret:$p}}}')" >/dev/null
fi
if ! $C query Account --json | jq -e 'select(.emailAddress|startswith("info@"))' >/dev/null; then
  $C create Account/User --json "$(jq -nc --arg d "$DOM" --arg p "$P_INFO" --arg n "$NOMBRE" \
    '{name:"info",domainId:$d,roles:{"@type":"User"},description:$n,locale:"es-ES",timeZone:"Europe/Madrid",credentials:{"0":{"@type":"Password",secret:$p}}}')" >/dev/null
fi

# --- subdominio de campanas: lo que respondan a novedades@news.<dominio> cae en info@ ---
NEWS=$($C query Domain --json | jq -r --arg d "news.$DOMINIO" 'select(.name==$d).id')
if [ -z "$NEWS" ]; then
  $C create Domain --json "$(jq -nc --arg d "news.$DOMINIO" '{name:$d}')" >/dev/null
  NEWS=$($C query Domain --json | jq -r --arg d "news.$DOMINIO" 'select(.name==$d).id')
fi
INFO=$($C query Account --json | jq -r 'select(.emailAddress|startswith("info@")).id')
$C update Account "$INFO" --json "$(jq -nc --arg d "$NEWS" '{aliases:{"0":{name:"novedades",domainId:$d}}}')" >/dev/null || echo "AVISO: no se pudo crear el alias novedades@news.$DOMINIO"

# --- todo lo que sale va por Amazon SES ---------------------------------------
CLAVE_SMTP=$(python3 - <<'PY'
import hmac, hashlib, base64, os
def f(k, m): return hmac.new(k, m.encode(), hashlib.sha256).digest()
k = f(("AWS4" + os.environ["CLAVE_SEC"]).encode(), "11111111")
for m in ("eu-west-1", "ses", "aws4_request", "SendRawEmail"): k = f(k, m)
print(base64.b64encode(b"\x04" + k).decode())
PY
)
SES_HOST="email-smtp.${REGION}.amazonaws.com"
if ! $C query MtaRoute --json | jq -e 'select(.name=="ses")' >/dev/null; then
  $C create MtaRoute/Relay --json "$(jq -nc --arg u "$CLAVE_ID" --arg p "$CLAVE_SMTP" --arg h "$SES_HOST" \
    '{name:"ses",description:"Salida por Amazon SES",host:$h,port:587,protocol:"smtp",implicitTls:false,allowInvalidCerts:false,auth:{"@type":"Basic",username:$u,secret:{"@type":"Value",secret:$p}}}')" >/dev/null
fi
$C update MtaOutboundStrategy --json \
  "{\"route\":{\"match\":{\"0\":{\"if\":\"is_local_domain(rcpt_domain)\",\"then\":\"'local'\"}},\"else\":\"'ses'\"}}" >/dev/null

# --- envio masivo (listmonk): sale tambien por SES, en espanol -------------------
for i in $(seq 1 20); do docker exec listmonk-db psql -U listmonk -Atc "select 1 from settings limit 1" >/dev/null 2>&1 && break; sleep 3; done
URL_ENVIOS="https://envios.$PROV"
if getent hosts "envios.$DOMINIO" | grep -q "$IP"; then URL_ENVIOS="https://envios.$DOMINIO"; fi
SMTP_ACTUAL=$(docker exec listmonk-db psql -U listmonk -Atc "select value from settings where key='smtp'")
SMTP_NUEVO=$(echo "$SMTP_ACTUAL" | jq -c --arg u "$CLAVE_ID" --arg p "$CLAVE_SMTP" --arg h "$SES_HOST" \
  '[.[0] + {host:$h,port:587,enabled:true,username:$u,password:$p,auth_protocol:"login",tls_type:"STARTTLS",tls_skip_verify:false,max_conns:5,hello_hostname:""}]')
ajuste() {
  docker exec -i listmonk-db psql -U listmonk -q -v k="$1" -v v="$2" >/dev/null <<'SQL'
update settings set value = :'v'::jsonb where key = :'k';
SQL
}
ajuste smtp "$SMTP_NUEVO"
ajuste app.root_url "$(jq -nc --arg v "$URL_ENVIOS" '$v')"
# Las campanas salen de un subdominio aparte para no arriesgar el correo normal
ajuste app.from_email "$(jq -nc --arg v "$NOMBRE <novedades@news.$DOMINIO>" '$v')"
# Rebotes y quejas: Amazon SES avisa a listmonk y este deja de escribir a esa direccion
ajuste bounce.enabled true
ajuste bounce.webhooks_enabled true
ajuste bounce.ses_enabled true
ajuste bounce.actions '{"soft":{"count":2,"action":"none"},"hard":{"count":1,"action":"blocklist"},"complaint":{"count":1,"action":"blocklist"}}'
ajuste app.site_name "$(jq -nc --arg v "$NOMBRE" '$v')"
ajuste app.lang '"es"'
docker compose restart listmonk >/dev/null 2>&1

# --- copia diaria de la base de datos al cubo ---------------------------------
cat > /usr/local/bin/copia-correo <<SH
#!/bin/bash
# Exporta cuentas, carpetas y configuracion (los mensajes ya viven en S3).
set -e
D=/opt/correo/copia; rm -rf \$D; mkdir -p \$D; chown $ID_U:$ID_G \$D
cd /opt/correo
docker compose stop stalwart >/dev/null 2>&1
docker run --rm -v /opt/correo/etc:/etc/stalwart -v /opt/correo/data:/var/lib/stalwart -v \$D:/copia \\
  --entrypoint stalwart stalwartlabs/stalwart:v1 --config /etc/stalwart/config.json --export /copia >/dev/null
docker compose start stalwart >/dev/null 2>&1
docker exec listmonk-db pg_dump -U listmonk listmonk > /opt/correo/listmonk.sql
tar czf /opt/correo/copia.tgz -C /opt/correo copia etc claves.env docker-compose.yml caddy/Caddyfile roundcube listmonk/uploads listmonk.sql
aws s3 cp /opt/correo/copia.tgz s3://$CUBO/copias/\$(date +%F).tgz --only-show-errors
aws s3 cp /opt/correo/copia.tgz s3://$CUBO/copias/ultima.tgz --only-show-errors
rm -rf \$D /opt/correo/copia.tgz /opt/correo/listmonk.sql
SH
chmod 700 /usr/local/bin/copia-correo
echo "30 3 * * * root /usr/local/bin/copia-correo >> /var/log/copia-correo.log 2>&1" > /etc/cron.d/copia-correo

# --- actualizaciones automaticas ----------------------------------------------
# Sistema: parches de seguridad cada dia. Programas: version nueva cada domingo,
# justo despues de la copia; si el sistema lo pide, se reinicia el servidor.
echo latest > /etc/dnf/vars/releasever
rpm -q dnf-automatic >/dev/null 2>&1 || dnf -y -q install dnf-automatic >/dev/null 2>&1
rpm -q dnf-utils >/dev/null 2>&1 || dnf -y -q install dnf-utils >/dev/null 2>&1 || true
sed -i 's/^apply_updates.*/apply_updates = yes/; s/^upgrade_type.*/upgrade_type = security/' /etc/dnf/automatic.conf
systemctl enable --now dnf-automatic.timer >/dev/null 2>&1
cat > /usr/local/bin/actualiza-correo <<'SH'
#!/bin/bash
cd /opt/correo
date
docker compose pull -q && docker compose up -d && docker image prune -f >/dev/null
if command -v needs-restarting >/dev/null && ! needs-restarting -r >/dev/null 2>&1; then echo "reinicio pedido por el sistema"; shutdown -r +1; fi
SH
chmod 700 /usr/local/bin/actualiza-correo
echo "15 4 * * 0 root /usr/local/bin/actualiza-correo >> /var/log/actualiza-correo.log 2>&1" > /etc/cron.d/actualiza-correo

# --- vigilancia: este servidor se mira a si mismo y al del otro dominio --------
# Los avisos salen directos por Amazon SES, asi llegan aunque el correo este caido.
umask 077
cat > /opt/correo/avisos.env <<ENV
DOMINIO=$DOMINIO
VECINO=$VECINO
AVISOS=$AVISOS
SES_HOST=$SES_HOST
SES_USUARIO=$CLAVE_ID
SES_CLAVE=$CLAVE_SMTP
ENV
umask 022
cat > /usr/local/bin/vigila-correo <<'PY'
#!/usr/bin/env python3
# Comprueba cada 5 minutos el correo propio y el del servidor vecino.
# Avisa cuando algo falla dos veces seguidas y otra vez cuando se arregla.
import json, os, shutil, smtplib, socket, ssl, subprocess, sys, time
from email.message import EmailMessage
c = dict(l.strip().split("=", 1) for l in open("/opt/correo/avisos.env") if "=" in l)
ESTADO = "/var/lib/vigila-correo.json"
def puerto(host, port, tls=True):
    try:
        s = socket.create_connection((host, port), timeout=15)
        if tls:
            t = ssl.create_default_context().wrap_socket(s, server_hostname=host)
            dias = (ssl.cert_time_to_seconds(t.getpeercert()["notAfter"]) - time.time()) / 86400
            t.close()
            if dias < 10: return "el certificado caduca en %d dias" % dias
        else:
            if not s.recv(100).startswith(b"220"): return "no saluda"
            s.close()
        return None
    except Exception as e:
        return str(e)[:120]
fallos = {}
def mira(nombre, r):
    if r: fallos[nombre] = r
for d in filter(None, [c["DOMINIO"], c.get("VECINO")]):
    mira("webmail de %s (webmail.%s:443)" % (d, d), puerto("webmail." + d, 443))
    mira("buzones de %s (mail.%s:993)" % (d, d), puerto("mail." + d, 993))
    mira("envio de correo de %s (mail.%s:465)" % (d, d), puerto("mail." + d, 465))
uso = shutil.disk_usage("/"); lleno = 100 * uso.used / uso.total
if lleno > 85: fallos["disco de " + c["DOMINIO"]] = "ocupado al %d %%" % lleno
vivos = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, text=True).stdout.split()
for n in ("stalwart", "caddy", "roundcube", "listmonk", "listmonk-db"):
    if n not in vivos: fallos["programa %s de %s" % (n, c["DOMINIO"])] = "parado"
try: e = json.load(open(ESTADO))
except Exception: e = {"veces": {}, "avisado": []}
veces = {k: e["veces"].get(k, 0) + 1 for k in fallos}
nuevos = [k for k in veces if veces[k] >= 2 and k not in e["avisado"]]
arreglados = [k for k in e["avisado"] if k not in fallos]
avisado = [k for k in e["avisado"] if k in fallos] + nuevos
if (nuevos or arreglados) and c.get("AVISOS"):
    m = EmailMessage()
    m["From"] = "Vigilancia del correo <avisos@%s>" % c["DOMINIO"]; m["To"] = c["AVISOS"]
    m["Subject"] = ("FALLO en el correo: " + ", ".join(nuevos)) if nuevos else "Correo arreglado: " + ", ".join(arreglados)
    t = ["Aviso del servidor de correo de %s." % c["DOMINIO"], ""]
    t += ["FALLA: %s -> %s" % (k, fallos[k]) for k in nuevos]
    t += ["YA FUNCIONA: %s" % k for k in arreglados]
    m.set_content("\n".join(t))
    try:
        s = smtplib.SMTP(c["SES_HOST"], 587, timeout=30); s.starttls(); s.login(c["SES_USUARIO"], c["SES_CLAVE"]); s.send_message(m); s.quit()
    except Exception as x:
        print("no pude avisar:", x); avisado = e["avisado"]
json.dump({"veces": veces, "avisado": avisado}, open(ESTADO, "w"))
if "-v" in sys.argv: print(json.dumps({"fallos": fallos, "avisado": avisado}, ensure_ascii=False))
PY
chmod 700 /usr/local/bin/vigila-correo
echo "*/5 * * * * root /usr/local/bin/vigila-correo >> /var/log/vigila-correo.log 2>&1" > /etc/cron.d/vigila-correo

# --- resumen (sin claves) -----------------------------------------------------
echo "SERVIDOR $ANFITRION"
$C query Account --json | jq -r '"cuenta " + .emailAddress'
echo "panel    https://mail.$PROV/admin"
echo "webmail  https://webmail.$PROV"
echo "envios   https://envios.$PROV"
$C get MtaOutboundStrategy --json | jq -c .route.else
echo "--- DNS"
$C get Domain "$DOM" --json | jq -r .dnsZoneFile
