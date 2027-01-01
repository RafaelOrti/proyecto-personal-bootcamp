#!/usr/bin/env bash
# Sube empresa/Comerciales a la carpeta de Drive de Codeintime, con la misma estructura:
# Todos/<Idioma>/<herramienta>/ y Agentes/<Comercial>/<Sector>/<herramienta>/ (vídeo PC, vídeo móvil y dossier PDF).
#
# Uso: bash ~/empresa/Comerciales/subir_drive.sh
# - La primera vez instala rclone en ~/bin (sin sudo) y abre el navegador para entrar con la
#   cuenta de Google de Codeintime. Las siguientes veces sube directamente.
# - Usa «copy»: sube lo nuevo o cambiado y no borra nada de Drive. Se puede repetir sin miedo.
# - No sube los scripts (.py, .sh). Sí sube los Resumen-<comercial>.pdf, que son de uso interno.
set -euo pipefail

CARPETA="$HOME/empresa/Comerciales"
REMOTO="codeintime-drive"
DRIVE_ID="1gXP4J_-NsJDctCE-059DKN5WvbFkrzyt"   # carpeta de Drive donde va todo

# 1. rclone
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

# 2. Acceso a Google Drive (solo la primera vez: se abre el navegador)
if ! rclone listremotes | grep -qx "$REMOTO:"; then
  echo "Se va a abrir el navegador: entra con la cuenta de Google de Codeintime y acepta."
  rclone config create "$REMOTO" drive scope=drive root_folder_id="$DRIVE_ID"
fi

# 3. Subida
echo "Subiendo $CARPETA → Drive..."
rclone copy "$CARPETA" "$REMOTO:" \
  --exclude "*.py" --exclude "*.sh" --exclude "__pycache__/**" \
  --transfers 4 --progress

echo
echo "Hecho. En Drive:"
rclone lsd "$REMOTO:"
