#!/bin/bash
# Recolecta contactos nuevos para las campañas. Lo lanza recolector.timer (lun-vie 7:30).
#
# Todos los días: catálogo de Acelera Pyme (digitalizadores) → c/kit-digital/lista.csv.
#   Avanza 10 páginas cada día y guarda por dónde va, para no repetir siempre las mismas.
#
# Los lunes, además: directorios de asociaciones empresariales de la Comunidad
#   Valenciana → c/rescate/lista.csv. Una fuente distinta cada semana, en rotación
#   (fedacova, avia, avep, ascer, coeval, cev). Añadido el 25-sep-2026: antes esto se
#   lanzaba a mano y escribía en un CSV "pendiente de aprobación" que nadie aprobaba.
#   Las direcciones salen siempre de la web de cada empresa y se comprueba el MX, así
#   que van directas a la lista. Quien ya recibió algo o está en bajas.txt se excluye.
cd "$(dirname "$0")" || exit 1

MARCA=.pagina-actual
PAG=$(cat "$MARCA" 2>/dev/null || echo 0)
echo "=== $(date '+%F %H:%M') · Acelera Pyme desde la página $PAG ==="
/usr/bin/python3 recolectar-digitalizadores.py --desde "$PAG" --paginas 10
echo $((PAG + 10)) > "$MARCA"

if [ "$(date +%u)" = "1" ] || [ "$1" = "--empresas" ]; then
    FUENTES=(fedacova avia avep ascer coeval cev)
    MARCA_F=.fuente-actual
    IDX=$(cat "$MARCA_F" 2>/dev/null || echo 0)
    F=${FUENTES[$((IDX % ${#FUENTES[@]}))]}
    echo
    echo "=== $(date '+%F %H:%M') · asociaciones: $F → c/rescate/lista.csv ==="
    timeout 900 /usr/bin/python3 recolectar-empresas.py --fuentes "$F" --salida c/rescate/lista.csv
    echo $((IDX + 1)) > "$MARCA_F"
fi

# Los miércoles: agencias de Reino Unido, EE. UU. e Irlanda (DesignRush) →
#   c/agencies-intl/lista.csv. Una página más de cada categoría cada semana;
#   el recolector guarda por dónde va en .pagina-intl. Añadido el 29-sep-2026.
if [ "$(date +%u)" = "3" ] || [ "$1" = "--intl" ]; then
    echo
    echo "=== $(date '+%F %H:%M') · agencias en inglés (DesignRush) ==="
    timeout 1200 /usr/bin/python3 recolectar-agencias-intl.py --paginas 1
fi

# Los lunes: empresas que están contratando programadores (hilo mensual «Who is
#   hiring?» de Hacker News) → c/hiring-intl/lista.csv. Añadido el 29-sep-2026.
#   Se lee el hilo del mes cada lunes; lo ya recogido no se repite.
if [ "$(date +%u)" = "1" ] || [ "$1" = "--hn" ]; then
    echo
    echo "=== $(date '+%F %H:%M') · empresas contratando (Hacker News) ==="
    timeout 900 /usr/bin/python3 recolectar-hn.py --meses 1
fi
