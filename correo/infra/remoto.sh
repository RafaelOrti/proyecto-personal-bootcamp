#!/bin/bash
# Ejecuta un script en el servidor de correo por SSM (sin SSH ni claves).
# Uso: EMPRESA=velmek ./remoto.sh 'comandos'   o   ./remoto.sh < script.sh
EMPRESA="${EMPRESA:?indica EMPRESA=velmek o EMPRESA=tecnicode}"; PERFIL="${PERFIL:-clonchat}"; REGION="${REGION:-eu-west-1}"
ID=$(aws cloudformation describe-stacks --profile "$PERFIL" --region "$REGION" --stack-name "correo-$EMPRESA" \
  --query 'Stacks[0].Outputs[?OutputKey==`Instancia`].OutputValue' --output text)
if [ $# -gt 0 ]; then SCRIPT="$*"; else SCRIPT="$(cat)"; fi
PARAMS=$(python3 -c 'import json,sys; print(json.dumps({"commands":[sys.argv[1]],"executionTimeout":["900"]}))' "$SCRIPT")
CMD=$(aws ssm send-command --profile "$PERFIL" --region "$REGION" --instance-ids "$ID" \
  --document-name AWS-RunShellScript --parameters "$PARAMS" --query Command.CommandId --output text)
while :; do
  sleep 3
  EST=$(aws ssm get-command-invocation --profile "$PERFIL" --region "$REGION" --command-id "$CMD" --instance-id "$ID" --query Status --output text 2>/dev/null)
  case "$EST" in Success|Failed|TimedOut|Cancelled) break;; esac
done
aws ssm get-command-invocation --profile "$PERFIL" --region "$REGION" --command-id "$CMD" --instance-id "$ID" \
  --query '[StandardOutputContent,StandardErrorContent]' --output text
[ "$EST" = Success ]
