# Bot de pujas en Freelancer.com

Puja solo en los encargos que encajan. Es la vía que faltaba: en Freelancer no
se puede aplicar por email, hay que pujar dentro de la plataforma.

Rafa no recibe aviso de ninguna puja (regla del 15 sep 2026: solo llegan las
respuestas). Solo avisa por Telegram si se agotan las pujas del mes o si se ha
perdido la sesión, porque eso sí necesita que él decida algo.

## Arrancarlo (una vez)

```bash
cd /home/rafa/empresa/freelance/freelancer-bot
python3 bid.py --login        # abre ventana: inicia sesión en Freelancer
systemctl --user enable --now freelancer-bid.timer
```

La sesión se guarda en `~/.cache/freelancer-bot/chrome-profile`, un perfil
propio: el bot de LinkedIn mata su Chrome al arrancar y con un perfil
compartido se pisarían.

## Comprobar qué haría, sin pujar

```bash
python3 bid.py --dry-run --max 3     # imprime la propuesta de cada encargo
python3 bid.py --headed --max 1      # con ventana visible
tail -f cron.log
```

## Cómo elige

Doble filtro con `../criterios.py`:

1. **Por el título**, al recoger los resultados de búsqueda. Los tags NO son la
   búsqueda a propósito: "python automation" lleva stack dentro y colaría
   cualquier cosa (llegó a pasar una reforma de obra).
2. **Por la descripción completa**, al abrir el encargo. Aquí caen los que no
   son su stack, los de presupuesto ridículo y los de moneda de carrera a la
   baja.

## La propuesta

Se redacta por encargo, nombrando su título y las tecnologías que detecta en la
descripción, y termina con una pregunta concreta. Una plantilla genérica no gana
nada: quien contrata recibe treinta iguales.

## Límites

- `--max 3` por pasada, con 20-45 s entre pujas (ritmo humano).
- El plan gratis da pocas pujas al mes; al agotarse, para y avisa una vez.
- Automatizar pujas va contra las condiciones de Freelancer. Decidido por Rafa
  el 15 sep 2026 con ese riesgo sobre la mesa.

## Archivos

- `log.jsonl` — cada encargo visto, su estado (`pujado`, `no_encaja`,
  `presupuesto_bajo`, `sin_cuota`…) y la propuesta enviada.
