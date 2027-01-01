#!/usr/bin/env bash
set -euo pipefail

export PATH="/home/rafa/.local/bin:/home/rafa/.nvm/versions/node/v22.22.3/bin:/usr/bin:/bin:$PATH"

cd /home/rafa/personal

claude -p "$(cat /home/rafa/proyectos/sistema-organizacion/prompts/chequeo-diario.md)" \
  --allowedTools "Bash(date*) Bash(gh*) Read Write PushNotification mcp__google-calendar__list-events mcp__gmail-personal__search_emails mcp__gmail-codeintime__search_emails mcp__gmail-aicompany__search_emails" \
  --add-dir /home/rafa/proyectos \
  --model claude-sonnet-5
