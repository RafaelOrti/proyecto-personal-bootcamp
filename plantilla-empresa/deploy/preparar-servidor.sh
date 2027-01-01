#!/usr/bin/env bash
# Se ejecuta EN el servidor (lo lanza desplegar.sh con ENTORNO, DOMINIO, PUERTO y CRON). Idempotente.
#   ~/empresa/<entorno>/app      código (lo sustituye cada despliegue)
#   ~/empresa/<entorno>/datos    datos de la empresa (nunca los toca un despliegue)
#   ~/empresa/<entorno>/copias   copias de los datos: cada noche y antes de cada despliegue
set -euo pipefail
BASE=$HOME/empresa/$ENTORNO
APP=$BASE/app; DATOS=$BASE/datos; COPIAS=$BASE/copias
SERVICIO=empresa-$ENTORNO
mkdir -p "$DATOS" "$COPIAS"

# De la primera instalación (una sola carpeta, con datos de prueba) a dos entornos
if [ -d "$HOME/empresa/app" ]; then
  sudo systemctl disable --now empresa-web 2>/dev/null || true
  sudo rm -f /etc/systemd/system/empresa-web.service
  mkdir -p "$HOME/empresa/pruebas"
  [ -f "$HOME/empresa/app/usuarios.yaml" ] && cp --update=none "$HOME/empresa/app/usuarios.yaml" "$HOME/empresa/usuarios-inicial.yaml"
  if [ -d "$HOME/empresa/datos" ] && [ -z "$(ls -A "$HOME/empresa/pruebas/datos" 2>/dev/null)" ]; then
    rm -rf "$HOME/empresa/pruebas/datos" && mv "$HOME/empresa/datos" "$HOME/empresa/pruebas/datos"
  fi
  [ -d "$HOME/empresa/copias" ] && mkdir -p "$HOME/empresa/pruebas/copias" && mv "$HOME/empresa/copias/"* "$HOME/empresa/pruebas/copias/" 2>/dev/null || true
  rm -rf "$HOME/empresa/app" "$HOME/empresa/datos" "$HOME/empresa/copias" "$HOME/empresa/cron.log"
fi

cd "$APP"
[ -x .venv/bin/python ] || { dpkg -s python3-venv >/dev/null 2>&1 || sudo apt-get install -y -qq python3-venv >/dev/null; python3 -m venv .venv; }
.venv/bin/pip install -q --disable-pip-version-check pyyaml icalendar recurring-ical-events
snap list chromium >/dev/null 2>&1 || sudo snap install chromium >/dev/null   # para los PDF
loginctl show-user "$USER" -p Linger 2>/dev/null | grep -q yes || sudo loginctl enable-linger "$USER"   # el snap necesita la sesión del usuario
chmod +x empresa

if [ ! -f config.local.yaml ]; then   # la primera vez; después se edita a mano en el servidor
  .venv/bin/python - "$DATOS" "$ENTORNO" <<'PY'
import sys, yaml
cfg = yaml.safe_load(open("config.ejemplo.yaml", encoding="utf-8"))
cfg.update({"rol": "admin", "persona": "Sistema", "fase": 1, "datos": sys.argv[1], "entorno": sys.argv[2]})
cfg["emisor"]["nombre"] = cfg["emisor"].get("nombre") or "Consultoría de programación"
open("config.local.yaml", "w", encoding="utf-8").write(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False))
PY
  chmod 600 config.local.yaml
fi
[ -f usuarios.yaml ] || { [ -f "$HOME/empresa/usuarios-inicial.yaml" ] && cp "$HOME/empresa/usuarios-inicial.yaml" usuarios.yaml && chmod 600 usuarios.yaml; } || true

# Copia de los datos antes de arrancar la versión nueva
[ -n "$(ls -A "$DATOS")" ] && tar czf "$COPIAS/antes-de-$(cat VERSION).tgz" -C "$BASE" datos

sudo tee "/etc/systemd/system/$SERVICIO.service" >/dev/null <<UNIT
[Unit]
Description=Empresa ($ENTORNO): web, comandos, simulador y conector de Claude Code
After=network.target
[Service]
User=$USER
WorkingDirectory=$APP
ExecStart=$APP/.venv/bin/python -m tools.empresa web --servidor --no-abrir --puerto $PUERTO
Restart=always
RestartSec=5
Environment=PYTHONUNBUFFERED=1
[Install]
WantedBy=multi-user.target
UNIT
sudo systemctl daemon-reload
sudo systemctl enable -q "$SERVICIO"
sudo systemctl restart "$SERVICIO"

if ! sudo grep -q "^$DOMINIO " /etc/caddy/Caddyfile; then
  printf '\n%s {\n\tencode gzip\n\treverse_proxy 127.0.0.1:%s\n\theader Strict-Transport-Security "max-age=31536000"\n}\n' "$DOMINIO" "$PUERTO" | sudo tee -a /etc/caddy/Caddyfile >/dev/null
  sudo caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1
  sudo systemctl reload caddy
fi

# Tareas programadas (hora de Madrid, la del servidor). Pruebas no tiene automatizaciones, solo producción.
E="$APP/empresa"; L="$BASE/cron.log"; FIN='[ "$(date -d tomorrow +\%d)" = 01 ] &&'
{
  crontab -l 2>/dev/null | grep -v -e "/empresa/app/" -e "/empresa/$ENTORNO/" || true
  echo "30 3 * * * tar czf $COPIAS/datos-\$(date +\%F).tgz -C $BASE datos && find $COPIAS -name '*.tgz' -mtime +14 -delete"
  if [ "$CRON" = si ]; then
    echo "0 9 * * 1-5 $E cobros >> $L 2>&1"
    echo "0 9 * * * $E calendario >> $L 2>&1"
    echo "5 9 * * * $E renovaciones >> $L 2>&1"
    echo "0 8 * * 1 $E kpi >> $L 2>&1"
    echo "30 8 1 * * $E cuotas >> $L 2>&1"
    echo "0 7 5 * * $E liquidacion >> $L 2>&1"
    echo "0 9 10 * * $E informe >> $L 2>&1"
    echo "0 9 10 1,4,7,10 * $E impuestos >> $L 2>&1"
    echo "30 20 28-31 * * $FIN $E horas-extra >> $L 2>&1"
    echo "0 23 * * * $E subir >> $L 2>&1"
  fi
} | crontab -

systemctl is-active "$SERVICIO" >/dev/null
