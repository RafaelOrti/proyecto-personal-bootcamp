# Promotora que vende de noche · Guiones de vídeo

Paquete: **Zaguán** (comercial virtual con IA, atender) + **Promora** (CRM y web con visor 3D, vender) + **Repasa**
(postventa LOE, entregar), con el **control AMLR de Diligens** de serie.
Demo común: **Terraval Homes** (Terraval Promociones Residenciales, S.L., València, ficticia), la misma promotora en las
cuatro apps: 4 promociones y 168 viviendas (Jardins de Campanar, Mas del Rosari en Paterna, Mirador de l'Albir y
**Residencial Valdebebas Parque en Madrid**).
Sin grabar todavía. Guiones detallados de cada app: `promora/repo/docs/DEMO.md`, `zaguan/repo/README.md` (escena de las
23:40), `repasa/repo/README.md` y `banca-seguros/diligens/repo/docs/DEMO.md` (módulo AMLR).

## Preparación (las dos piezas)

| App | Arranque | Antes de grabar | Dirección | Usuario (contraseña) |
|---|---|---|---|---|
| Promora | `cd promora/repo && make dev` | `make directo` | http://localhost:5500/crm (Cartera: `/crm/cartera`) · web http://localhost:5500 | `marta.ferrer@terravalhomes.es` (`Promora2026!`) |
| Zaguán | con Promora en marcha, `cd zaguan/repo && make dev` | `make directo` (después del de Promora) | http://localhost:5640 · escena http://localhost:5640/escena | `marta.ferrer@terravalhomes.es` (`Zaguan2026!`) |
| Repasa | `cd repasa/repo && make dev` | `make en-directo` | http://localhost:5510 | `nuria.castello@terravalhomes.es` · tablet `jordi.peris@terravalhomes.es` · gremio `lucia.bellver@fontaneriapatraix.es` · compradora FR `celine.martin@orange.fr` (`Repasa2026!`) |
| Diligens (AMLR) | `cd ../../banca-seguros/diligens/repo && make dev` y `make enlazar-promora` | `make directo` | http://localhost:5190 › AMLR 2027 | `pilar.gomez@terravalhomes.es` (`Diligens2026!`) |

Rutas relativas a `/home/rafa/projects/codeintime/sectores/construccion-inmobiliaria/`. Navegador a 1440×900 (como las
capturas de `promora/capturas`), interfaz en español. Al acabar, parar cada app.

---

## 1. Vídeo de 30 segundos

Objetivo: que un director comercial de una promotora pida la demo. Música suave y nocturna, locución tranquila, cifras
grandes en pantalla.

| Tiempo | Pantalla | Qué se ve | Locución |
|---|---|---|---|
| 0:00-0:04 | Zaguán · escena (`/escena`), reloj a las 23:40 | El reloj grande marca 23:40; entra un mensaje de Idealista en noruego | «Son las 23:40. Un comprador de Oslo pregunta por un ático.» |
| 0:04-0:11 | Zaguán · escena | La respuesta sale en noruego en 1 segundo; aparecen la puntuación y la cita del sábado en el piso piloto | «Zaguán le contesta en su idioma, en un segundo, con los precios reales, y le da cita para el sábado.» |
| 0:11-0:18 | Promora · Cartera | Las cifras cuentan hacia arriba y aparecen las cuatro promociones en 3D, Valdebebas Parque (Madrid) la primera | «Por la mañana, dirección ve toda la cartera en 3D: lo vendido, las reservas y lo que se atendió de noche.» |
| 0:18-0:22 | Promora · web, visor 3D de la promoción | El edificio gira; las viviendas cambian de color según su estado | «El comprador elige su vivienda en el edificio, con su color real.» |
| 0:22-0:27 | Repasa · portal del comprador en francés | Céline toca el plano de la cocina, sube la foto; la incidencia pasa a «cerrada» con la foto del gremio | «Y cuando recibe las llaves, la incidencia se abre en el plano y el gremio la cierra con foto.» |
| 0:27-0:30 | Cierre con el logo | «Promotora que vende de noche» y el contacto | «Promotora que vende de noche. Atender, vender y entregar, a cualquier hora.» |

Rótulos en pantalla: «1 segundo · 10 idiomas» (0:06) · «4 promociones en 3D» (0:14) · «Garantía LOE 1 · 3 · 10 años» (0:24) ·
«Desde el 2.º año, una venta paga la cuota» (0:28).

---

## 2. Demo de 3 minutos

Hilo: un comprador de la promoción, del primer mensaje a la última garantía. La misma promotora en las cuatro apps.

### Problemas que resuelve en pantalla (antes → después)
1. **El lead de la noche se enfría** (primera respuesta de 232 minutos de media en la demo) → Zaguán responde en menos de un
   minuto y agenda la visita (escenas 1-2).
2. **Dirección sin la cartera a la vista** (un Excel por promoción) → la Cartera en 3D (escena 3).
3. **Vivienda enseñada ya reservada** → el edificio 3D con el estado real, en la web y en el CRM (escena 4).
4. **Pagos a cuenta sin control del aval** (Ley 38/1999) → plan de pagos con alerta (escena 5).
5. **Antiblanqueo a mano** (AMLR, 10-jul-2027) → cada compraventa revisada sola (escena 6).
6. **Postventa por WhatsApp y fotos sueltas** → incidencia en el plano, clasificada por garantía LOE y cerrada con foto
   (escena 7).

### Escenas

| Tiempo | App y pantalla | Qué se hace | Locución |
|---|---|---|---|
| 0:00-0:12 | Promora · web pública de Terraval Homes | Portada con el buscador y las promociones | «Terraval Homes tiene cuatro promociones en venta, en Valencia, la Costa Blanca y Madrid. Así vende de día y de noche.» |
| 0:12-0:45 | Zaguán · escena (momento «guau» 1) | Pulsar **Empezar**: Ingrid Solberg escribe en noruego a las 23:40; Zaguán responde en 1 s, pregunta presupuesto, forma de pago y plazo, ofrece los huecos reales del sábado, agenda la visita en Promora y pasa el lead a la comercial con el resumen | «Un lead de Idealista a las 23:40, en noruego. Zaguán contesta en un segundo con los datos reales de la promoción, cualifica como un buen comercial y agenda la visita en el piso piloto. La comercial lo encuentra todo hecho por la mañana.» |
| 0:45-1:00 | Zaguán · conversación con fuentes | Abrir una respuesta y enseñar la fuente de cada cifra (CRM, recurso y hora) | «Cada precio y cada fecha salen del CRM, con su fuente. Si una cifra no está, no se envía.» |
| 1:00-1:30 | Promora · Cartera (momento «guau» 2) | Entrar como Marta; menú **Cartera**: cuentan las cifras (más de 26 millones vendidos, 75 de 168 viviendas), aparecen las cuatro promociones en 3D con Valdebebas Parque la primera; a la derecha, «Esta noche, con Zaguán»: James Whitaker, 23:40, respondido en 60 s, videollamada el sábado; clic en James y su ficha | «Dirección abre la Cartera: las cuatro promociones en 3D, lo vendido y las reservas de cada mes. Y lo que pasó anoche: un comprador de Londres atendido en inglés y con videollamada el sábado.» |
| 1:30-1:50 | Promora · web, ficha de la promoción con el visor 3D | Girar el edificio, filtrar por planta, pulsar una vivienda libre y abrir el recorrido 3D del ático en alemán | «El comprador gira el edificio y ve cada vivienda en su color real. Ninguna reservada se enseña como libre.» |
| 1:50-2:10 | Promora · ficha del comprador › reserva y plan de pagos | Enseñar la reserva firmada en la tablet y el plan de pagos con el aval; **Registrar pago** pide el medio de cobro | «La reserva se firma en la tablet y el plan de pagos avisa antes de que lo cobrado supere lo garantizado.» |
| 2:10-2:30 | Diligens · AMLR 2027 › Panel AMLR | Cuenta atrás al 10-jul-2027 y anillo de preparación; con `make directo`, entra Albir Horizon Invest en ámbar; abrir, leer el motivo y pulsar **Sin indicios** con la justificación | «Cada compraventa pasa sola por el control del Reglamento antiblanqueo. Esta, a nombre de una sociedad: el responsable identifica al titular real y la cierra con un clic.» |
| 2:30-2:52 | Repasa · portal de Céline (FR) y panel de postventa | Céline toca el plano de la cocina y abre la incidencia con foto en francés; en el panel, la incidencia sale clasificada en la garantía de 1 año, asignada a fontanería con plazo; Lucía la cierra desde el móvil con la foto del arreglo | «Llega la entrega. La compradora abre la incidencia en el plano, en francés. Repasa la clasifica según la LOE, la manda al gremio con plazo y el gremio la cierra con la foto.» |
| 2:52-3:00 | Cierre con el logo | «Promotora que vende de noche» y el contacto | «Promotora que vende de noche: atender, vender y entregar cada vivienda, a cualquier hora. Pídanos la demo con una de sus promociones.» |

### Detalles para que salga a la primera
- `make directo` en Promora deja libre la agenda de visitas; el de Zaguán pone el reloj de la demo a las 23:40 durante 3
  horas. En `/escena`, **Repetir** vuelve a lanzar la conversación desde cero; `?auto=1` la empieza sola a los 2,5 s.
- `make en-directo` en Repasa pone las citas, plazos y entregas relativos a hoy.
- `make directo` en Diligens vuelve a traer las compraventas de Albir Horizon (ámbar) y Northbridge (rojo).
- Para grabar en otro idioma: `make seed LANG=de` en Promora, `make demo LANG_DEMO=de` en Repasa y `make seed LANG=de` en
  Diligens; Zaguán ya conversa en 10 idiomas.
- Variante para Madrid (Daniel van der Vlag o Lorenzo en Barcelona): abrir la escena 1:00-1:30 con Valdebebas Parque y el
  comprador de Londres atendido por Irene Castaño, la comercial de Madrid.

### Módulo Suelo IA (añadido opcional, 30 s más)
Solo si en la sala está el director de suelo. Guion completo en `promora/repo/docs/DEMO-SUELO.md` (usuario
`vicent.llorens@terravalhomes.es`, `Promora2026!`, `/crm/suelo`): un círculo en Paterna, los solares que se pueden
comprar, la ficha leída con IA, el edificio de cinco plantas en 3D y el valor máximo del suelo; un clic y es una promoción.
