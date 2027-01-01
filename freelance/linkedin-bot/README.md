# Bot de auto-solicitud en LinkedIn — solo trabajo por objetivos

Se apunta solo a ofertas de LinkedIn con "Solicitud sencilla" (Easy Apply).

**Criterio desde sept 2026:** da igual lo que pague. Solo solicita lo que es
100 % remoto **y** orientado a entregables: freelance, por proyecto, media
jornada, async-first, horario flexible, equipo distribuido. Descarta todo lo
híbrido o presencial y todo lo que huela a cultura de reuniones (dailies,
ceremonias scrum, core hours, disponibilidad permanente).

No filtra solo por el título: **abre cada oferta, despliega la descripción
completa y la puntúa** con `../criterios.py` antes de decidir. Lo que no llega
a la puntuación mínima se registra como `no_encaja` con el motivo.

## Uso

```bash
python3 autoapply.py --dry-run --pages 1     # qué solicitaría y con qué score
python3 autoapply.py --headed                # con ventana visible
python3 autoapply.py --min-score 2           # más exigente
```

Requisito: que no haya otro Chrome usando el perfil del MCP
(`~/.cache/chrome-devtools-mcp/chrome-profile`). El servicio lo cierra solo.

## Automático

`linkedin-autoapply.timer` (systemd de usuario) a las 09:15, con
`--max 15 --pages 1 --min-score 1 --max-inspect 60`. Resumen diario a Telegram.

```bash
systemctl --user list-timers linkedin-autoapply.timer
tail -f cron.log
```

## Respuestas de formulario

En `ANSWERS` dentro de `autoapply.py`: 35 000 € brutos si preguntan salario,
45 €/h si preguntan tarifa, y un pitch que dice explícitamente que trabaja por
objetivos y puede facturar vía Codeintime. No inventa experiencia: si piden C1
o un stack que no domina, responde que no y la empresa descarta.

## Archivos

- `log.jsonl` — historial de todo (solicitado, descartado y por qué).
- `autoapply.py.bak-*` — versión anterior (criterio de dos niveles main/complementary).


## Arreglos del 18 sep 2026

Repasando por qué no llegaban respuestas, salieron tres fallos que costaban la
mitad de las candidaturas freelance (20 perdidas de 40):

1. **Respuestas absurdas en el formulario.** A "how many years of work
   experience do you have with GitHub?" contestaba
   `https://github.com/RafaelOrti`, porque la regla de GitHub se evaluaba antes
   que la de cantidad. Eso es lo que leía la empresa. Ahora una pregunta de
   cantidad manda sobre todo lo demás.
2. **59 candidaturas perdidas con "browser has been closed".** El bot usaba el
   perfil de Chrome del MCP, así que cualquier otro uso del navegador lo mataba
   a media solicitud. Ahora tiene el suyo (`~/.cache/linkedin-bot/chrome-profile`,
   copiado del anterior para conservar la sesión).
3. **Botones solo en español.** Buscaba "Enviar solicitud" / "Siguiente", y
   LinkedIn sirve ofertas en inglés: se quedaba en `no_advance_button`. Ahora
   reconoce también Submit application / Review / Next, y espera a que el modal
   termine de montarse antes de rendirse.


## Conexión con el buscador de portales (22 sep 2026)

`jobboards.py` encontraba ofertas **freelance de LinkedIn** y las apuntaba en
`ofertas-bot/data/sin_via.jsonl` porque LinkedIn no publica email y no se les
podía escribir. Ahí morían: 108 acumuladas, 87 aún vivas. Mientras, este bot
buscaba por su cuenta con sus propias queries. Eran dos bots incomunicados.

Ahora este bot carga esa cola **antes** de sus búsquedas, en cada pasada:

```bash
python3 autoapply.py --solo-cola --max 30   # solo la cola, sin buscar
python3 autoapply.py                        # cola primero, luego sus búsquedas
```

El timer lo hace solo (`--desde-cola` apunta ahí por defecto). Se aplica en
tandas de 30 por pasada: 87 de golpe dispararía los límites de LinkedIn.
