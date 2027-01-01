#!/bin/bash
# Crea o actualiza la infraestructura de una empresa.
# Uso: ./desplegar.sh velmek velmek.com      (PERFIL y REGION por variable de entorno)
# Si el servidor ya existe conserva su imagen, asi una actualizacion nunca lo sustituye.
set -e
cd "$(dirname "$0")"
EMPRESA="${1:?empresa}"; DOMINIO="${2:?dominio}"; PERFIL="${PERFIL:-clonchat}"; REGION="${REGION:-eu-west-1}"
IMAGEN=$(aws ec2 describe-instances --profile "$PERFIL" --region "$REGION" \
  --filters "Name=tag:aws:cloudformation:stack-name,Values=correo-$EMPRESA" Name=instance-state-name,Values=running,stopped \
  --query 'Reservations[0].Instances[0].ImageId' --output text 2>/dev/null)
if [ -z "$IMAGEN" ] || [ "$IMAGEN" = None ]; then
  IMAGEN=$(aws ssm get-parameter --profile "$PERFIL" --region "$REGION" \
    --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-arm64 --query Parameter.Value --output text)
fi
aws cloudformation deploy --profile "$PERFIL" --region "$REGION" --stack-name "correo-$EMPRESA" \
  --template-file correo.yaml --capabilities CAPABILITY_NAMED_IAM \
  --parameter-overrides "Empresa=$EMPRESA" "Dominio=$DOMINIO" "Imagen=$IMAGEN"
aws cloudformation describe-stacks --profile "$PERFIL" --region "$REGION" --stack-name "correo-$EMPRESA" \
  --query 'Stacks[0].Outputs[].[OutputKey,OutputValue]' --output text
