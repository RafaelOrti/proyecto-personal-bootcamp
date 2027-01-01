#!/bin/bash
# Abre los borradores de la empresa (dejados el 15-nov-2026 para el lunes)
export DISPLAY=${DISPLAY:-:0}
google-chrome /home/rafa/empresa/sociedad/borradores/pdf/0{1,2,3,4,5,6}-*.pdf >/dev/null 2>&1 &
