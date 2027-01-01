# Fabricante 24/7 · Guiones de vídeo

Paquete: **Ofertec con configurador 3D** (vender) + **Conformia** (marcado CE y CRA) + **Averix** (servicio técnico con IA).
Demo común: **Fornival Hornos Industriales** (Quart de Poblet, ficticia), la misma empresa en las tres apps.
Sin grabar todavía. Los guiones detallados de cada app están en `ofertec/repo/docs/DEMO-CONFIGURADOR.md`,
`conformia/repo/docs/DEMO.md` y `averix/repo/README.md` (demo de 10 minutos).

## Preparación (las dos piezas)

| App | Arranque | Antes de grabar | Dirección | Usuario (contraseña) |
|---|---|---|---|---|
| Ofertec + configurador | `cd ofertec/repo && make dev` | `make en-directo` | http://localhost:5680/configurador | `sergi.monzo@fornival.demo` (`Ofertec2026!`) |
| Conformia | `cd conformia/repo && make dev` | `make en-directo` | http://localhost:5560 · QR: http://localhost:5560/i/FT1200-24-0187 | `nuria.castello@conformia.demo` (`Conformia2026!`) |
| Averix | `cd averix/repo && make dev` | `make en-directo` | http://localhost:5690 | `laia.esteve@fornival.demo` y `inmaculada.ferrandis@fornival.demo` (`Averix2026!`) |

Rutas relativas a `/home/rafa/projects/codeintime/sectores/industria-manufactura/`. Pantalla 1920×1080, interfaz en
español. Al acabar, `make parar` en cada una.

---

## 1. Vídeo de 30 segundos

Objetivo: que un director general de un fabricante de maquinaria pida la demo. Música industrial suave, locución
tranquila, cifras grandes en pantalla.

| Tiempo | Pantalla | Qué se ve | Locución |
|---|---|---|---|
| 0:00-0:04 | Configurador 3D, horno túnel FT de 2 cámaras | El horno gira despacio; el pan avanza por la cinta | «Su cliente quiere el horno con una cámara más.» |
| 0:04-0:11 | Configurador: cámaras de 2 a 3, energía a gas | La tercera cámara crece, aparecen las llamas azules, el precio cuenta hacia arriba hasta unos 255.000 € | «El horno crece en pantalla y el precio sale con sus tarifas.» |
| 0:11-0:14 | «Generar oferta» | Los cuatro pasos con check y el PDF con vistas 3D y lista de materiales | «Y la oferta, con un clic.» |
| 0:14-0:19 | Conformia: declaración UE en francés y placa con CE y QR | La placa aparece con el QR; el QR abre la página del manual | «Cada máquina sale con su marcado CE del nuevo Reglamento, en la lengua del cliente.» |
| 0:19-0:26 | Averix: WhatsApp de la panadería de Lyon | Llega la foto de la alarma E-217; Averix lee código y serie y responde en francés con la página 13 del manual | «Y si a las seis de la mañana salta una alarma en Lyon, la respuesta llega en francés, con su manual.» |
| 0:26-0:30 | Cierre con el logo | «Fabricante 24/7» y el contacto | «Fabricante 24/7. Vender, certificar y atender, a cualquier hora.» |

Rótulos en pantalla: «De 2-3 días a minutos» (0:11) · «5 idiomas» (0:16) · «4.220 €/mes de horas recuperadas» (0:27).

---

## 2. Demo de 3 minutos

Hilo: la vida de un horno de Fornival, de la oferta a la primera avería. Un solo número de serie de principio a fin.

### Problemas que resuelve en pantalla (antes → después)
1. **Oferta de máquina a medida en 2-3 días** → el configurador la da en minutos (escenas 1-2).
2. **Expediente CE del Reglamento sin unir a los números de serie** → expediente, declaración y placa con QR (escena 3).
3. **Vulnerabilidad en el software con 24 horas para avisar** → cuenta atrás y alerta en un clic (escena 4).
4. **SAT repitiendo lo mismo y técnicos de viaje** → WhatsApp con IA y parte automático (escenas 5-6).
5. **Saber del técnico senior que no está escrito** → chat técnico y panel de retorno (escena 7).

### Escenas

| Tiempo | App y pantalla | Qué se hace | Locución |
|---|---|---|---|
| 0:00-0:15 | Ofertec · Configurador 3D › «Horno túnel modular FT» | Entrar como Sergi; abrir «Configurar en 3D». El horno de 2 cámaras gira; precio 144.187 €, plazo 10 semanas | «Fornival fabrica hornos industriales en Quart de Poblet y vende a panaderías de toda Europa. Esta es su forma de hacer ofertas.» |
| 0:15-0:45 | Configurador (momento «guau») | Cliente «Forn de Pa Ribera»; cámaras de 2 a 3; energía a gas (llamas y rampa de gas); cinta de salida con ventiladores. Probar la cinta de teflón: bloqueada con la explicación en lenguaje llano | «El comercial configura el horno delante del cliente. Una cámara más, quemadores de gas, cinta de salida: el horno crece y el precio se recalcula con las tarifas y los márgenes de Fornival. Si una combinación no es posible, lo explica.» |
| 0:45-1:05 | Configurador › «Generar oferta» | Cuatro pasos con check y el PDF de la oferta con vistas 3D, partidas y lista de materiales; «Abrir la oferta» | «Un clic y la oferta técnica y económica está lista, con las vistas, las cotas y la lista de materiales. Lo que antes eran dos o tres días de oficina técnica.» |
| 1:05-1:30 | Conformia · Panel de Fornival › FC-10 › «Declaración UE y placa» | Señalar los modelos listos y en curso; pulsar «PDF FR» y «Placa en PDF» | «La máquina vendida tiene su expediente CE del nuevo Reglamento. Conformia saca la declaración en la lengua del cliente y la placa con el marcado CE y el QR.» |
| 1:30-1:45 | Conformia · Página del QR (pestaña nueva) | Abrir `/i/FT1200-24-0187`, elegir «Français» | «El cliente escanea la placa y descarga el manual de su número de serie. El mismo que usa el servicio técnico.» |
| 1:45-2:00 | Conformia · cambiar a Planatec › notificación CRA | Aviso rojo; «Abrir la notificación»; «Enviar alerta temprana»; la cuenta pasa a 72 h | «Y si el software de una máquina tiene una vulnerabilidad explotada, la cuenta atrás de 24 horas está en pantalla y la alerta sale con un clic.» |
| 2:00-2:30 | Averix · WhatsApp demo (Laia), cliente «FR · Boulangerie Industrielle Lefèvre» | Pulsar la foto `pantalla-e217-fr.jpg`: Averix lee E-217 y FT1200-24-0187, responde en francés con 3 pasos y la página 13, el esquema de la revisión 3 y los pasos de técnico retenidos. Escribir «Non, toujours la même alarme»: se abre el parte con garantía hasta el 12-mar-2027 y el recambio PRS-0450 | «Seis de la mañana en Lyon. La panadería manda la foto de la alarma. Averix lee el código y el número de serie y responde en francés con los pasos de su manual y la página. Si no se resuelve, abre el parte con la garantía y el recambio exacto de su revisión.» |
| 2:30-2:50 | Averix · Chat técnico y Panel (Inmaculada) | Preguntar «¿Qué cambió en la revisión 3 del cuadro eléctrico?» y abrir la cita; pasar al panel: resueltas sin técnico, viajes evitados, retorno | «Los técnicos preguntan a la base de la empresa y reciben la respuesta con el boletín y la página. Y dirección ve cada mes las horas y los viajes que se ahorran.» |
| 2:50-3:00 | Cierre con el logo | «Fabricante 24/7» y el contacto | «Fabricante 24/7: vender, certificar y atender cada máquina, a cualquier hora. Pídanos la demo con uno de sus modelos.» |

### Detalles para que salga a la primera
- El botón **Demo** de la barra del 3D (o `?guion=1`) reproduce solo los cambios de la escena 0:15-0:45.
- `make en-directo` en Averix deja limpia la conversación de Claire Lefèvre para mandar la foto delante de la cámara; en
  Conformia deja la alerta de Planatec sin enviar y el reloj a 5 horas de conocimiento.
- Para grabar en otro idioma: `make seed IDIOMA=de` en Averix y Conformia, y el selector de idioma arriba a la derecha.
