#!/bin/bash
# Mudanza de una empresa a un servidor nuevo (otra cuenta o la misma).
# Uso: ./mudar.sh ORIGEN DESTINO DOMINIO NOMBRE
#   ej. misma cuenta, ensayo:  ./mudar.sh velmek ensayo velmek.com Velmek
#   ej. otra cuenta:           PERFIL_DESTINO=nueva ./mudar.sh velmek velmek velmek.com Velmek
# Requisito: la pila correo-DESTINO ya desplegada con infra/correo.yaml.
set -euo pipefail
cd "$(dirname "$0")"
ORI="$1"; DES="$2"; DOMINIO="$3"; NOMBRE="$4"
PO="${PERFIL_ORIGEN:-clonchat}"; PD="${PERFIL_DESTINO:-$PO}"; REGION=eu-west-1
CO=$(aws sts get-caller-identity --profile "$PO" --query Account --output text)
CD=$(aws sts get-caller-identity --profile "$PD" --query Account --output text)
BO="correo-$ORI-$CO-$REGION"; BD="correo-$DES-$CD-$REGION"
T=$(mktemp -d)

echo "1/4 Copia reciente en el servidor de origen"
PERFIL="$PO" EMPRESA="$ORI" ./remoto.sh '/usr/local/bin/copia-correo' >/dev/null

echo "2/4 Copiar el cubo $BO -> $BD"
aws s3 sync "s3://$BO" "$T" --profile "$PO" --only-show-errors
aws s3 sync "$T" "s3://$BD" --profile "$PD" --only-show-errors
rm -rf "$T"

echo "3/4 Restaurar en el servidor nuevo"
{ echo "export EMPRESA='$DES'"; cat restaurar.sh; } | PERFIL="$PD" EMPRESA="$DES" ./remoto.sh

echo "4/4 Poner en marcha"
{ echo "export EMPRESA='$DES' DOMINIO='$DOMINIO' NOMBRE='$NOMBRE'"; cat configurar.sh; } | PERFIL="$PD" EMPRESA="$DES" ./remoto.sh | grep -E '^(SERVIDOR|cuenta|panel|webmail|envios)'
