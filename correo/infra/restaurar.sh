#!/bin/bash
# Restaura la copia de una empresa en un servidor recien desplegado. Se ejecuta
# DENTRO del servidor nuevo (lo lanza ./mudar.sh). Antes hay que haber copiado el
# cubo viejo al nuevo (mensajes/ y copias/).
# Variables de entrada: EMPRESA (nombre de la pila nueva, p. ej. velmek)
set -euo pipefail
: "${EMPRESA:?}"
REGION=eu-west-1
CUENTA=$(aws sts get-caller-identity --query Account --output text)
CUBO="correo-${EMPRESA}-${CUENTA}-${REGION}"
IMG=stalwartlabs/stalwart:v1

if [ ! -x /usr/local/bin/stalwart-cli ]; then
  curl -fsSL -o /tmp/cli.tar.xz \
    https://github.com/stalwartlabs/cli/releases/download/v2.0.2/stalwart-cli-aarch64-unknown-linux-musl.tar.xz
  mkdir -p /tmp/cli && tar -xJf /tmp/cli.tar.xz -C /tmp/cli
  install -m755 "$(find /tmp/cli -type f -name stalwart-cli)" /usr/local/bin/stalwart-cli
fi

mkdir -p /opt/correo && cd /opt/correo
if [ -f docker-compose.yml ]; then docker compose down >/dev/null 2>&1 || true; fi
docker rm -f stalwart-rescate >/dev/null 2>&1 || true
rm -rf etc data log copia roundcube listmonk caddy

aws s3 cp "s3://$CUBO/copias/ultima.tgz" /tmp/copia.tgz --only-show-errors
tar xzf /tmp/copia.tgz -C /opt/correo
. ./claves.env

docker pull -q $IMG >/dev/null
ID_U=$(docker run --rm --entrypoint id $IMG -u); ID_G=$(docker run --rm --entrypoint id $IMG -g)
mkdir -p data log
chown -R "$ID_U:$ID_G" etc data log copia

# 1) cuentas, carpetas y configuracion
docker run --rm -v /opt/correo/etc:/etc/stalwart -v /opt/correo/data:/var/lib/stalwart -v /opt/correo/copia:/copia \
  --entrypoint stalwart $IMG --config /etc/stalwart/config.json --import /copia >/dev/null

# 2) en modo rescate (sin servicio de correo): apuntar al cubo y a las claves nuevas
docker run -d --name stalwart-rescate --init -e STALWART_RECOVERY_MODE=1 \
  -e STALWART_RECOVERY_ADMIN="rescate:${P_RESCATE}" -p 127.0.0.1:8080:8080 \
  -v /opt/correo/etc:/etc/stalwart -v /opt/correo/data:/var/lib/stalwart $IMG >/dev/null
sleep 12
export STALWART_URL=http://127.0.0.1:8080 STALWART_USER=rescate STALWART_PASSWORD="$P_RESCATE"
SECRETO=$(aws secretsmanager get-secret-value --region $REGION --secret-id "correo/${EMPRESA}" --query SecretString --output text)
CLAVE_ID=$(echo "$SECRETO" | jq -r .id)
export CLAVE_SEC=$(echo "$SECRETO" | jq -r .secreto)
stalwart-cli update BlobStore --json "$(jq -nc --arg b "$CUBO" --arg k "$CLAVE_ID" --arg s "$CLAVE_SEC" \
  '{bucket:$b,accessKeyId:{"@type":"Value",value:$k},secretKey:{"@type":"Value",secret:$s}}')" >/dev/null
CLAVE_SMTP=$(python3 - <<'PY'
import hmac, hashlib, base64, os
def f(k, m): return hmac.new(k, m.encode(), hashlib.sha256).digest()
k = f(("AWS4" + os.environ["CLAVE_SEC"]).encode(), "11111111")
for m in ("eu-west-1", "ses", "aws4_request", "SendRawEmail"): k = f(k, m)
print(base64.b64encode(b"\x04" + k).decode())
PY
)
RUTA=$(stalwart-cli query MtaRoute --json | jq -r 'select(.name=="ses").id')
stalwart-cli update MtaRoute "$RUTA" --json "$(jq -nc --arg u "$CLAVE_ID" --arg p "$CLAVE_SMTP" \
  '{auth:{"@type":"Basic",username:$u,secret:{"@type":"Value",secret:$p}}}')" >/dev/null
docker rm -f stalwart-rescate >/dev/null

# 3) listas y campanas de listmonk
mkdir -p listmonk/pg
docker run -d --name pg-rescate -e POSTGRES_USER=listmonk -e POSTGRES_PASSWORD="$P_PG" -e POSTGRES_DB=listmonk \
  -v /opt/correo/listmonk/pg:/var/lib/postgresql/data postgres:17-alpine >/dev/null
for i in $(seq 1 30); do docker exec pg-rescate pg_isready -U listmonk >/dev/null 2>&1 && break; sleep 2; done
sleep 3
docker exec -i pg-rescate psql -U listmonk -q listmonk < listmonk.sql >/dev/null
docker rm -f pg-rescate >/dev/null

rm -rf copia listmonk.sql /tmp/copia.tgz
echo "RESTAURADO en $CUBO. Ahora se lanza configurar.sh para dejarlo en marcha."
