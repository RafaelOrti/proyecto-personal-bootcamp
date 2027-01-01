#!/usr/bin/env bash
# Instalación en Ubuntu. Deja listas las automatizaciones del rol en este equipo.
set -e
cd "$(dirname "$(readlink -f "$0")")"

[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q pyyaml icalendar recurring-ical-events
if [ "$1" = "--reuniones" ]; then
  .venv/bin/pip install -q faster-whisper icalendar recurring-ical-events && echo "✓ Transcripción de reuniones instalada (./empresa transcribir grabacion.mp4)"
  exit 0
fi

if [ ! -f config.local.yaml ]; then   # los paquetes por rol ya traen el suyo
  cp config.ejemplo.yaml config.local.yaml
  read -rp "Rol en la empresa (socios/ceo/comercial/tecnico) [ceo]: " ROL
  sed -i "s/^rol: .*/rol: ${ROL:-ceo}                  # socios · ceo · comercial · tecnico/" config.local.yaml
  echo "→ Rellena los datos de 'emisor' en config.local.yaml."
fi

command -v google-chrome >/dev/null || command -v chromium >/dev/null || echo "⚠ Instala Google Chrome o Chromium para generar los PDF."
command -v rclone >/dev/null || echo "⚠ Instala rclone para subir a Drive: sudo apt install rclone (guía en docs/guias/nube.md)."

ROL=$(grep '^rol:' config.local.yaml | awk '{print $2}')
if [ "$ROL" = "ceo" ] || [ "$ROL" = "socios" ]; then
  read -rp "¿Programar las automatizaciones diarias en este equipo? (s/n) [s]: " CRON
  if [ "${CRON:-s}" = "s" ]; then
    DIR=$(pwd)
    ( crontab -l 2>/dev/null | grep -v "$DIR/empresa" ;
      echo "0 9 * * 1-5 $DIR/empresa cobros >> $DIR/archivo/cron.log 2>&1"
      echo "30 8 1 * * $DIR/empresa cuotas >> $DIR/archivo/cron.log 2>&1"
      echo "0 9 10 * * $DIR/empresa informe >> $DIR/archivo/cron.log 2>&1"
      echo "0 9 * * * $DIR/empresa calendario >> $DIR/archivo/cron.log 2>&1"
      echo "5 9 * * * $DIR/empresa renovaciones >> $DIR/archivo/cron.log 2>&1"
      echo "0 8 * * 1 $DIR/empresa kpi >> $DIR/archivo/cron.log 2>&1"
      echo "0 9 10 1,4,7,10 * $DIR/empresa impuestos >> $DIR/archivo/cron.log 2>&1"
      echo "30 20 28-31 * * [ \"\$(date -d tomorrow +\%d)\" = 01 ] && $DIR/empresa horas-extra >> $DIR/archivo/cron.log 2>&1"
      echo "0 7 5 * * $DIR/empresa liquidacion >> $DIR/archivo/cron.log 2>&1"
      echo "0 20 28-31 * * [ \"\$(date -d tomorrow +\%d)\" = 01 ] && $DIR/empresa factura-llc >> $DIR/archivo/cron.log 2>&1"
      echo "0 23 * * * $DIR/empresa subir >> $DIR/archivo/cron.log 2>&1" ) | crontab -
    mkdir -p archivo
    echo "✓ Cron: cobros L-V 9:00 · plazos fiscales a diario · cuotas día 1 · liquidación día 5 · informe día 10 · factura LLC y horas extra el último día · renovaciones a diario · KPI los lunes · IVA del trimestre los días 10 · copia a Drive cada noche."
  fi
fi
if grep -q "calendarios: \[\]" config.local.yaml 2>/dev/null || ! grep -q "^reuniones:" config.local.yaml; then
  echo "→ Para grabar solas las reuniones, pon tu calendario en config.local.yaml → reuniones y vuelve a ejecutar ./install.sh"
else
  read -rp "¿Grabar automáticamente las reuniones del calendario en este equipo? (s/n) [s]: " REU
  if [ "${REU:-s}" = "s" ]; then
    mkdir -p ~/.config/systemd/user
    cat > ~/.config/systemd/user/empresa-reuniones.service <<UNIT
[Unit]
Description=Graba las reuniones de la empresa
[Service]
WorkingDirectory=$(pwd)
ExecStart=$(pwd)/empresa vigilar-reuniones --bucle
Restart=always
RestartSec=30
[Install]
WantedBy=default.target
UNIT
    systemctl --user daemon-reload && systemctl --user enable --now empresa-reuniones.service
    echo "✓ Grabación automática activa (systemctl --user status empresa-reuniones)."
  fi
fi
echo "✓ Listo. Prueba: ./empresa -h  ·  En Claude Code: /presupuesto, /facturar, /cobros, /informe, /material"
