#!/bin/bash
# Configura (o reconfigura) el servidor de una empresa ya desplegado.
# Uso: ./instalar.sh velmek velmek.com Velmek [dominio-vecino] [correo-de-avisos]
set -e
cd "$(dirname "$0")"
{ echo "export EMPRESA='$1' DOMINIO='$2' NOMBRE='$3' VECINO='${4:-}' AVISOS='${5:-}'"; cat configurar.sh; } | EMPRESA="$1" ./remoto.sh
