#!/usr/bin/env bash
# Sube material-comercial/ (por sector y app) a la carpeta de Drive de Rafa.
# La primera vez abre el navegador para entrar con la cuenta de Google dueña de la carpeta.
set -euo pipefail

CARPETA="$HOME/empresa/aplicaciones/material-comercial"
REMOTO="material-drive"
DRIVE_ID="1FIRJ6P6SKi6P9CW1sL47jMEe2jJaj9dJ"   # carpeta de Drive indicada por Rafa (1-nov-2026)

export PATH="$HOME/bin:$PATH"
if ! command -v rclone >/dev/null; then
  echo "Instalando rclone en ~/bin..."
  mkdir -p "$HOME/bin"
  tmp=$(mktemp -d)
  curl -fsSL -o "$tmp/rclone.zip" https://downloads.rclone.org/rclone-current-linux-amd64.zip
  unzip -q "$tmp/rclone.zip" -d "$tmp"
  cp "$tmp"/rclone-*-linux-amd64/rclone "$HOME/bin/rclone"
  chmod +x "$HOME/bin/rclone"
  rm -rf "$tmp"
fi

if ! rclone listremotes | grep -qx "$REMOTO:"; then
  echo "Se va a abrir el navegador: entra con la cuenta de Google dueña de la carpeta y acepta."
  rclone config create "$REMOTO" drive scope=drive root_folder_id="$DRIVE_ID"
fi

echo "Subiendo $CARPETA → Drive..."
rclone copy "$CARPETA" "$REMOTO:" \
  --exclude "*.sh" --exclude ".*" \
  --transfers 4 --progress

echo
echo "Hecho. En Drive:"
rclone lsd "$REMOTO:"
