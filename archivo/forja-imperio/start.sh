#!/usr/bin/env bash
# Arranca La Forja del Imperio: MongoDB (Docker) + backend + frontend.
# Uso: ./start.sh   (Ctrl+C para parar backend y frontend; Mongo sigue en Docker)
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "▸ Levantando MongoDB (Docker)…"
docker compose -f "$DIR/docker-compose.yml" up -d

echo "▸ Instalando dependencias si hace falta…"
[ -d "$DIR/server/node_modules" ] || (cd "$DIR/server" && npm install)
[ -d "$DIR/client/node_modules" ] || (cd "$DIR/client" && npm install)

echo "▸ Arrancando backend (:4100) y frontend (:5273)…"
(cd "$DIR/server" && npm run dev) &
SERVER_PID=$!
(cd "$DIR/client" && npm run dev) &
CLIENT_PID=$!

trap "echo; echo '▸ Parando…'; kill $SERVER_PID $CLIENT_PID 2>/dev/null" INT TERM
echo
echo "  La Forja en marcha:  http://localhost:5273"
echo "  (MongoDB sigue en Docker aunque pares esto; para pararla: docker compose down)"
echo
wait
