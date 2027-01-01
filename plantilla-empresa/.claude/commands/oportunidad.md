---
description: Registra o mueve una oportunidad comercial desde una frase normal
argument-hint: <cliente, quién lo trae y qué quiere>
---
Interpreta $ARGUMENTS:
- Cliente nuevo → `./empresa lead "<cliente>" --contacto "…" --origen "…" --sector "…" --nota "<qué quiere>"`
- Cambio de estado («reunión hecha con X», «X lo deja») → `./empresa lead-estado OP-… <reunion|presupuesto|firmado|perdido> --nota "…"`
Para el número, `./empresa leads`. Responde en una línea.
