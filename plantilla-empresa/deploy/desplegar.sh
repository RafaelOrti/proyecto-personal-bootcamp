#!/usr/bin/env bash
# Despliegue: ./deploy/desplegar.sh pruebas | produccion [--datos-de-prueba]
#
# - Solo se despliega lo que está en git (la última versión guardada), nunca cambios a medias.
# - A producción solo llega una versión que ya está en pruebas y que pasa la prueba completa.
# - Antes de tocar producción se hace una copia de sus datos; después se comprueba que responde.
# - --datos-de-prueba (solo en pruebas): repone los datos de ejemplo.
set -euo pipefail
ENTORNO=${1:-}; OPCION=${2:-}
HOST=${HOST:-ubuntu@3.250.235.148}
CLAVE=${CLAVE:-$HOME/.ssh/trading-agent.pem}
IP_GUIONES=${IP_GUIONES:-3-250-235-148}
DATOS_PRUEBA=${DATOS_PRUEBA:-$HOME/empresa/datos/prueba-empresa-1}
case "$ENTORNO" in
  produccion) DOMINIO="empresa.$IP_GUIONES.sslip.io";         PUERTO=8770; CRON=si ;;
  pruebas)    DOMINIO="pruebas-empresa.$IP_GUIONES.sslip.io"; PUERTO=8771; CRON=no ;;
  *) echo "Uso: $0 pruebas|produccion [--datos-de-prueba]"; exit 1 ;;
esac
cd "$(dirname "$(readlink -f "$0")")/.."
SSH="ssh -i $CLAVE -o ConnectTimeout=15 $HOST"

[ -z "$(git status --porcelain)" ] || { echo "✗ Hay cambios sin guardar en git. Haz commit antes de desplegar."; git status --short; exit 1; }
COMMIT=$(git rev-parse --short HEAD)
VERSION="$(date +%Y.%m.%d)-$COMMIT"

if [ "$ENTORNO" = produccion ]; then
  EN_PRUEBAS=$(curl -fsS "https://pruebas-empresa.$IP_GUIONES.sslip.io/salud" | python3 -c "import json,sys; print(json.load(sys.stdin)['version'].split('-')[-1])" || true)
  [ "$EN_PRUEBAS" = "$COMMIT" ] || { echo "✗ Pruebas tiene la versión «$EN_PRUEBAS» y quieres subir «$COMMIT». Despliega antes en pruebas y revísalo."; exit 1; }
  echo "→ Prueba completa antes de producción…"
  .venv/bin/python tests/prueba_completa.py > /tmp/empresa-prueba.log 2>&1 || { tail -20 /tmp/empresa-prueba.log; echo "✗ La prueba completa falla: no se despliega."; exit 1; }
  tail -1 /tmp/empresa-prueba.log
fi

echo "→ Subiendo $VERSION a $ENTORNO"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
git archive HEAD | tar -x -C "$TMP"
echo "$VERSION" > "$TMP/VERSION"
$SSH "mkdir -p empresa/$ENTORNO/app"
rsync -az --delete -e "ssh -i $CLAVE" \
  --exclude .venv --exclude config.local.yaml --exclude usuarios.yaml --exclude sesiones.json \
  "$TMP/" "$HOST:empresa/$ENTORNO/app/"
if [ "$OPCION" = --datos-de-prueba ]; then
  [ "$ENTORNO" = pruebas ] || { echo "✗ Los datos de prueba solo van a pruebas."; exit 1; }
  $SSH "rm -rf empresa/pruebas/datos && mkdir -p empresa/pruebas/datos"
  rsync -az -e "ssh -i $CLAVE" "$DATOS_PRUEBA/" "$HOST:empresa/pruebas/datos/"
fi
$SSH "ENTORNO=$ENTORNO DOMINIO=$DOMINIO PUERTO=$PUERTO CRON=$CRON bash -s" < deploy/preparar-servidor.sh

for i in $(seq 1 20); do
  V=$(curl -fsS "https://$DOMINIO/salud" 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin)['version'])" 2>/dev/null || true)
  [ "$V" = "$VERSION" ] && break; sleep 1
done
[ "$V" = "$VERSION" ] || { echo "✗ $ENTORNO no responde con la versión nueva (responde «$V»). Revisa: $SSH sudo journalctl -u empresa-$ENTORNO -n 50"; exit 1; }
if [ "$ENTORNO" = produccion ]; then
  git tag -f "produccion-$VERSION" >/dev/null
fi
echo "✓ $ENTORNO en https://$DOMINIO · versión $VERSION"
