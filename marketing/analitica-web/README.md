# Analítica de codeintime.com

Sistema propio de analítica, **sin cookies, sin banner y sin ralentizar la web**.
Sustituye a Google Analytics, que obligaría a volver a poner el aviso de cookies.

## Ver el informe

    ./informe.sh              # últimos 7 días, sin las visitas de Rafa
    ./informe.sh 30           # últimos 30 días
    ./informe.sh --anuncios   # solo quien llegó desde Google Ads
    ./informe.sh --todo       # incluye también las visitas propias

El informe termina con un **diagnóstico automático**: avisa si la gente se va
sin tocar nada, si la web va lenta para los usuarios reales, si hay errores de
JavaScript, si una sección concreta se come los abandonos o si ven el formulario
y no lo rellenan. Y avisa cuando hay menos de 30 visitas, que es cuando los
porcentajes todavía no significan nada.

## Qué mide

### Cómo llegan y qué ven
| Evento | Para qué |
|---|---|
| `pagina_vista` | De dónde viene, a qué página, con qué pantalla y conexión |
| `seccion_vista` | Qué partes de la página llegan a ver |
| `seccion_tiempo` | Cuántos segundos se quedan en cada una |
| `scroll_25/50/75/100`, `scroll_max` | Hasta dónde bajan |
| `abandono` | **La última sección antes de irse: dónde se paran** |

### Si la web va bien para ellos (métricas de Google, en usuarios reales)
| Evento | Bien | Mal |
|---|---|---|
| `lcp` · tarda en verse lo principal | < 2500 ms | > 4000 ms |
| `inp` · tarda en responder a un clic | < 200 ms | > 500 ms |
| `cls` · se mueve el contenido al cargar | < 0,1 | > 0,25 |
| `ttfb` · tarda el servidor | < 800 ms | > 1800 ms |

Esto es lo que Google usa para posicionar, y se mide con el móvil y la conexión
reales de quien visita, no en un laboratorio.

### Si se frustran
| Evento | Qué significa |
|---|---|
| `rabia` | 3+ clics seguidos en el mismo sitio: algo parece pulsable y no responde |
| `clic_muerto` | Clic en algo que no es enlace ni botón: quizá debería serlo |
| `error_js` | Un fallo de JavaScript. **Puede impedir que el formulario envíe** |

### Si convierten
| Evento | Qué significa |
|---|---|
| `form_visto` | El formulario apareció. Distingue "no lo rellenan" de "no lo ven" |
| `form_empezado` | Escribieron y no enviaron. **La señal más útil que hay** |
| `clic` | Dónde pinchan, con el texto |
| `primera_interaccion` | Cuánto tardan en tocar algo |
| `rebote` | Se fueron sin tocar nada y en menos de 10 s |
| `salida` | Cuánto estuvieron |

## Las secciones de una página de solución

En orden: `portada`, `ley-aviso`, `captura`, `que-hace`, `como-funciona`,
`ley-detalle`, `para-quien`, `precio`, `formulario`, `otras-soluciones`.

Se nombran con `data-seccion` en `components/product/page-shell.tsx`. Si se añade
una sección nueva, hay que ponerle su `data-seccion` o no se medirá.

Cómo leer el abandono:

- Muchos en `portada` → el titular o la tarjeta no convencen.
- Muchos en `captura` → la imagen del producto no ayuda.
- Muchos en `precio` → el precio frena.
- Llegan a `formulario` y no escriben → falla la promesa del último paso.

## Por qué no ralentiza

1. **Los eventos viajan en tandas**, no de uno en uno: una visita hace 2 o 3
   peticiones en vez de 30.
2. Se mandan con `sendBeacon`, que el navegador encola fuera del hilo principal
   y entrega aunque se cierre la pestaña.
3. La tanda se programa con `requestIdleCallback`: sale cuando el navegador está
   ocioso, nunca compitiendo con el pintado o con un scroll.
4. Todos los escuchadores son pasivos y los observadores, nativos del navegador.
   No hay ninguna librería externa.

Medido tras montarlo: página de facturas 336 ms de LCP, portada 536 ms (mediana
de tres cargas en local). El código añade unos 4 KB comprimidos.

## Por qué no hace falta consentimiento

No se guarda **nada** en el navegador: ni cookie, ni localStorage, ni
sessionStorage. El identificador de sesión vive en una variable de JavaScript y
se pierde al recargar. El artículo 22.2 de la LSSI solo exige consentimiento si
se almacena o se accede a información en el terminal del usuario.

La contrapartida: quien vuelve otro día cuenta como visita nueva.

La IP se guarda truncada (sin el último octeto), así que no identifica a nadie.

## Visitas propias

Las visitas desde la IP de Rafa se marcan con `interno: 1` y el informe las
descarta. La IP está en la variable de entorno `IPS_INTERNAS` de la Lambda
(hoy `178.237.238.0`). **Es una IP doméstica y puede cambiar**; si el informe
empieza a contar visitas suyas, actualizarla:

    aws lambda update-function-configuration --region eu-west-1 \
      --function-name codeintime-web-analitica \
      --environment "Variables={IPS_INTERNAS=<nuevo prefijo>.0}"

## Dónde está el código

- `apps/platform/lib/analitica.ts` — envío en tandas
- `apps/platform/components/analitica.tsx` — qué se mide, montado en el layout
- Lambda `codeintime-web-analitica` (eu-west-1) → CloudWatch Logs
- Ruta `POST /evento` en el API Gateway `rbyedkmhsa`

Coste: prácticamente cero. CloudWatch Logs es gratis hasta 5 GB al mes y las
invocaciones caben de sobra en el millón gratuito de Lambda.
