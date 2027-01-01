#!/bin/bash
# Firma de empresa en TODO correo que sale (webmail, Thunderbird, movil, scripts).
# Uso: ./firmas.sh <empresa> <dominio>      p. ej. ./firmas.sh velmek velmek.com
# Copia firmas-servidor/hook.py y ../firmas/<empresa>-<buzon>.html al servidor,
# arranca el contenedor "firmas" y registra el gancho (MTA Hook) en Stalwart.
# Se puede repetir: para cambiar una firma, editar su .html y volver a lanzarlo.
set -e
E=${1:?empresa}; D=${2:?dominio}; B="$(cd "$(dirname "$0")/.." && pwd)"
envia(){ echo "mkdir -p \$(dirname $2); echo $(gzip -9c "$1" | base64 -w0) | base64 -d | gunzip > $2" | EMPRESA=$E "$B/infra/remoto.sh" >/dev/null; }
envia "$B/infra/firmas-servidor/hook.py" /opt/correo/firmas-servidor/hook.py
for f in "$B"/firmas/$E-*.html; do n=$(basename "$f" .html); envia "$f" "/opt/correo/firmas/${n#$E-}@$D.html"; echo "firma ${n#$E-}@$D"; done
EMPRESA=$E "$B/infra/remoto.sh" <<'REMOTO'
cd /opt/correo; . ./claves.env; . ./avisos.env
rm -f firmas.yml
if ! grep -q '^  firmas:' docker-compose.yml; then
python3 - <<'PY'
s=open('docker-compose.yml').read()
b='''  firmas:
    image: python:3.13-alpine
    container_name: firmas
    restart: unless-stopped
    command: ["python3", "/app/hook.py"]
    volumes:
      - /opt/correo/firmas-servidor:/app:ro
      - /opt/correo/firmas:/firmas:ro

'''
i=s.index('  listmonk-db:'); open('docker-compose.yml','w').write(s[:i]+b+s[i:])
PY
fi
docker compose up -d firmas >/dev/null 2>&1; docker restart firmas >/dev/null; sleep 3
docker logs firmas 2>&1 | tail -1
export STALWART_URL=http://127.0.0.1:8080 STALWART_USER=admin@$DOMINIO STALWART_PASSWORD="$P_ADMIN"
if ! stalwart-cli query MtaHook --json | grep -q 'firmas:8099'; then
  stalwart-cli create MtaHook --json '{"url":"http://firmas:8099/","stages":{"data":true},"enable":{"match":{"0":{"if":"!is_empty(authenticated_as)","then":"true"}},"else":"false"},"tempFailOnError":false,"timeout":20000,"maxResponseSize":104857600,"allowInvalidCerts":false}' >/dev/null
  docker compose restart stalwart >/dev/null 2>&1; sleep 12   # el gancho solo se carga al reiniciar
  echo "gancho creado"
else echo "gancho ya existia"; fi
docker ps --format '{{.Names}} {{.Status}}' | grep -E 'firmas|stalwart'
REMOTO
