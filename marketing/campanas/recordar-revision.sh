#!/bin/bash
# Revisa los buzones por IMAP y SOLO avisa si hay algo que merezca tu atención.
#
# Antes (sin IMAP) esto era un recordatorio ciego: te decía todos los días que
# abrieras el webmail y marcaras a mano quién había respondido. Desde el
# 24-sep-2026 hay IMAP, así que respuestas.py lee los dos buzones, descarta
# rebotes y autorrespuestas, da de baja las direcciones muertas y deja
# respondidos.txt al día. Si no hay respuestas reales, no molesta.

cd "$(dirname "$0")" || exit 1

LOG=logs/revision.log
mkdir -p logs

salida=$(timeout 600 python3 respuestas.py --dar-de-baja 2>&1)
estado=$?

{
    echo "===== $(date '+%F %H:%M') (salida $estado) ====="
    echo "$salida"
} >> "$LOG"

if [ "$estado" -ne 0 ]; then
    notify-send --urgency=critical --icon=dialog-error \
        "Codeintime · no se pudo leer el correo" \
        "La revisión automática ha fallado. Mira $PWD/$LOG"
    exit 1
fi

# ¿Hay respuestas reales de campaña?
if echo "$salida" | grep -q "RESPUESTA(S) DE CAMPAÑA"; then
    detalle=$(echo "$salida" | sed -n '/RESPUESTA(S) DE CAMPAÑA/,/^$/p' | tail -n +2)
    notify-send --urgency=critical --icon=mail-unread \
        "Codeintime · ALGUIEN HA RESPONDIDO" \
        "$detalle

Están en info@codeintime.com. Contesta tú."
    exit 0
fi

# Sin respuestas: solo avisamos si se han dado bajas nuevas, y sin urgencia.
if echo "$salida" | grep -q "añadidas a bajas.txt"; then
    n=$(echo "$salida" | grep -c "^  [^ ]*@")
    notify-send --urgency=low --icon=mail-mark-junk \
        "Codeintime · lista limpiada" \
        "Se han dado de baja direcciones que ya no existen. Sin respuestas nuevas."
fi

exit 0
