#!/bin/bash
# Renderiza cada SVG de $1 a PNG en $2 con Chrome sin cabeza y fondo transparente.
# Ancho objetivo: 2400 px para horizontales/palabra, 1024 para iconos (lado).
set -e
IN="$1"; OUT="$2"; mkdir -p "$OUT"
PROFILE="$(dirname "$0")/chrome-profile-png"
for f in "$IN"/*.svg; do
  name=$(basename "$f" .svg)
  read w h < <(python3 -c "
import re,sys; s=open('$f').read(); m=re.search(r'viewBox=\"0 0 ([\d.]+) ([\d.]+)\"', s); print(m.group(1), m.group(2))")
  if [[ "$name" == *icono* ]]; then W=1024; else W=2400; fi
  H=$(python3 -c "print(round($W*$h/$w))")
  cat > "$OUT/_tmp.html" <<HTML
<!doctype html><html><body style="margin:0;background:transparent"><img src="file://$f" style="display:block;width:${W}px;height:${H}px"></body></html>
HTML
  timeout 60 google-chrome --headless=new --no-sandbox --disable-gpu --allow-file-access-from-files \
    --user-data-dir="$PROFILE" --hide-scrollbars --default-background-color=00000000 \
    --window-size=${W},${H} --screenshot="$OUT/$name.png" "file://$OUT/_tmp.html" >/dev/null 2>&1
  printf "%-28s %sx%s\n" "$name" "$W" "$H"
done
rm -f "$OUT/_tmp.html"
