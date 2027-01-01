# Publicar y programar en LinkedIn (Velmek y Tecnicode company)

Montado el 27-dic-2026.

- Sesión que administra las páginas: perfil de Chrome «Profile 8» (cuenta de LinkedIn «Rafael Carrió»). Los perfiles Tecnicode y Velmek NO tienen sesión de LinkedIn.
- Páginas: Velmek = 146982366; Tecnicode company = 147077895 (la que tiene seguidores y oferta de empleo); Tecnicode = 147000900 (sin uso).
- Puente: `python3 ../instagram/puente.py` (Chrome pide permiso de depuración en cada conexión: lo acepta Rafa). `tab.txt` = targetId de una pestaña de LinkedIn del Profile 8.
- `pub.py <velmek|tecnicode> <índice> [--fich archivo.json] [--seco] [--prog DD/MM/AAAA HH:MM]`: publica o programa con el programador propio de LinkedIn. Verifica texto, imágenes y autora antes de pulsar.
- Ojo: no recargar la pestaña con un borrador y el diálogo de fecha abiertos: el renderizador se cuelga. Mejor pestaña nueva por publicación (Target.createTarget con el browserContextId del perfil).
- `svc.py` / `svc2.py`: sección «Servicios» de la página (publicada el 27-dic en las dos).
- `ig.py` / `ig.jsonl`: texto de los enlaces del grupo de WhatsApp «My staff» (reanudable).

## Estado de la cola (27-dic-2026)

- `publicaciones-instagram-nuevas.json`: Velmek 0 publicada el 27-dic, 1-8 programadas del 28-dic al 4-ene a las 9:30. Tecnicode 0 publicada el 27-dic, 1-6 programadas del 28-dic al 2-ene a las 10:00.
- `publicaciones-tanda3.json`: PROGRAMADAS el 27-dic. Tecnicode 0-13 del 3 al 16-ene a las 10:00. Velmek lotea, ofertec, compras-ia y estibo del 5 al 8-ene a las 9:30. Conformia (marcado CE), carbonia (CBAM) y repone quedan sin programar hasta que Rafa lo vea con sus socios.
- Cola agotada: Velmek el 8-ene, Tecnicode el 16-ene. Toca redactar tanda nueva antes.
- `pub.py` abre una pestaña nueva por publicación (usa `ctx.txt` = browserContextId del Profile 8, cambia en cada arranque de Chrome). `prog.py <velmek|tecnicode>` lista lo programado.

## Ficha de las páginas (27-dic-2026, tarde)

- Correo oficial: `info@tecnicode.com` (Zoho) e `info@velmek.com` (Cloudflare lo reenvía al Gmail de Velmek; solo recibe). El antiguo `hola@tecnicode.com` ya no se usa en ningún sitio.
- Sede: Velmek = Paterna (Valencia); Tecnicode = Valencia. Enfoque: Comunidad Valenciana.
- `edit_res.py <cid> <archivo.txt>`: cambia el «Resumen» (hay que fijar el valor con el setter nativo, `Input.insertText` no entra). Tras guardar sale el diálogo «Comparte los cambios»: «No, gracias».
- `ubic.py <cid> <ciudad> <provincia>`: ubicación sin calle. `svc_desc.py <url-servicios> <texto>`: descripción de la sección de servicios. `media.py <velmek|tecnicode>`: ejemplos de trabajo (máximo 8, ya subidos los 8 de cada una).
- Servicios: Tecnicode `linkedin.com/services/page/a2828b3496b156a393`; Velmek `linkedin.com/services/page/0a810a3496b152295b`.
- `tab.txt` y `ctx.txt` cambian cada vez que se reabre la ventana del Profile 8.
- Tamaño de empresa: 11-50 en las dos páginas desde el 29-dic-2026 (lo pidió Rafa; `tam.py <cid> 11-50`). LinkedIn enseña al lado los empleados reales.

## Invitaciones a seguir (27-dic-2026)

- Rafa pidió enviarlas siempre al máximo. La cuenta que administra las páginas (Profile 8) solo tiene 8 contactos y los 8 ya están invitados en Tecnicode (41/50 créditos sin usar; se renuevan cada mes). No hay a quién invitar hasta que administre las páginas una cuenta con contactos.
- En Velmek el diálogo de invitar está bloqueado: LinkedIn pide «Resumen» en el idioma predeterminado (español) y el formulario guarda el texto en la casilla de inglés. El lápiz de la tabla de idiomas no abre nada por CDP.
- Diálogo: `…/admin/dashboard/?invite=true`.

## Perfil personal clonado (29-dic-2026)

- Origen: cuenta de raorcar3@gmail.com (perfil de Chrome «Profile 4»), `linkedin.com/in/rafael-oriol-o-2b1543179`, más de 500 contactos.
- Destino: cuenta de rafaeloriolorticarrio@gmail.com (perfil de Chrome por defecto), `linkedin.com/in/rafael-carrió-722a99450`, nombre «Rafael Carrió». Copiado: foto, «Acerca de», 8 puestos, 4 títulos, 10 aptitudes. Añadido a petición de Rafa: «Cofundador y CEO» en Tecnicode company y en Velmek desde nov-2026 (fecha real, no antedatada) y fondo con los dos logos (`clon/fondo.png`).
- Scripts: `li.py` (ayudantes), `pos.py` (puestos), `edu.py` (formación); datos en `clon/`. Los formularios van en `<perfil>/edit/forms/position/new/`, `…/education/new/`, `…/summary/new/`, `<perfil>/details/skills/edit/forms/new/`. Foto y fondo: se captura el `input[type=file]` parcheando `HTMLInputElement.prototype.click`.
- La cuenta nueva no ve nombres ni botón «Conectar» en las búsquedas (salen como «Miembro de LinkedIn») mientras no tenga red propia: no se pueden mandar invitaciones a desconocidos desde ella.
- Servicios: Velmek tiene ya los 10 que admite LinkedIn (añadidos Diseño 3D y Desarrollo de aplicaciones en la nube); Tecnicode ya tenía 10.
- Tanda 4 (enfoque valenciano): `publicaciones-tanda4.json` en cada carpeta. Velmek 25, programadas desde el 9-ene a las 9:30.

## Pestaña reutilizada (29-dic-2026)

`pub.py` y `prog.py` ya no abren una pestaña nueva con `Target.createTarget` + `browserContextId`
(fallaba con «Failed to find browser context» tras unas pocas llamadas). Ahora usan siempre la
pestaña de `tab.txt` y no la cierran. Consecuencia: **solo un script a la vez** sobre el Profile 8
(`pub.py`, `prog.py`, `edit_res.py`, `svc_desc.py` comparten pestaña). `tanda.py` ya no llama a
`reabrir.sh`; usarlo a mano solo si la ventana se ha cerrado.

`prog.py` solo lista las 10 primeras programadas: para verlas todas hay que desplazar el diálogo
hasta el final varias veces (la lista carga de 10 en 10). No pulsar «Mostrar más»: abre una sola publicación.

Cola a 29-dic-2026: Velmek una diaria 9:30 hasta el 2-feb-2027; Tecnicode una diaria 10:00 hasta el
20-feb-2027 (tanda 4). LinkedIn solo deja programar unos 3 meses vista.

## Estado a 29-dic-2026 (tarde)

- Colas verificadas con `cola.py` (lista completa, sin duplicados): **Velmek** 61 programadas, diaria 9:30, 30-dic → 28-feb-2027. **Tecnicode** 89 programadas, diaria 10:00, 30-dic → 28-mar-2027.
- Tanda 5: `tecnicode-linkedin/publicaciones-tanda5.json` (36, apps nuevas del catálogo) y `velmek-linkedin/publicaciones-tanda5.json` (26; la versión de 30 está en `publicaciones-tanda5-completa.json`: faltan foto para camaras-frigorificas, energia, secadero y clasificacion).
- Fotos de Velmek tanda 5: fotos reales de Pexels (licencia libre), origen en `velmek-linkedin/gen/tanda5-fuentes-pexels.json`. El generador de Bedrock (Stability) está retirado: `gen.py` ya no funciona.
- Perfil personal «Rafael Carrió»: `pers.py <idx> <DD/MM/AAAA> <HH:MM>` sobre `personal/publicaciones.json` (editor nuevo /sharing/compose, pestaña `dst.txt`). Programadas idx 0-4 (5, 7, 12, 14 y 19-ene, 8:45). **Pendientes idx 5-9** (previsto 21, 26, 28-ene, 2 y 4-feb): LinkedIn corta con «límite de publicaciones de hoy» a las 5; reintentar otro día.
- `pub.py`: nunca navegar con un borrador abierto (lo cierra con Descartar); si sale «Leave site?» se cancela. `tanda.py`: «NO PROGRAMADO» ya no cuenta como éxito. `puente.py`: corregido el cuelgue por respuestas tardías.

## Minicámara de ensayo postcosecha (29-dic-2026)

- Página de Velmek: publicada el 29-dic con `velmek-linkedin/publicacion-postcosecha.json` (4 fotos, enlace a velmek.com/postcosecha).
- Perfil «Rafael Carrió»: `personal/publicaciones.json` idx 10 (`minicamara-postcosecha`) **sin publicar**: LinkedIn dio «límite de publicaciones de hoy». Reintentar otro día con `pers.py 10 <fecha> <hora>` y después ponerla como destacada.
- Nunca publicar nada desde la cuenta de raorcar3 (regla de Rafa).

- **Resumen de página (30-dic):** el campo «Resumen» está en la pestaña **Detalles** (`editPageActiveTab=details`). Con `=info` el textarea existe pero mide 0 px y «Guardar» no lo persiste: por eso el de Velmek estuvo vacío en español. `edit_res.py` ya usa `details`. Perfil «Rafael Carrió»: quitado el puesto de Aktrion; límites diarios de cuenta nueva: 5 publicaciones programadas y 1 comentario.
- **Resumen por idioma (corrección):** en Velmek el «Resumen» de Detalles se vaciaba al guardar porque la página tiene dos idiomas. Se rellena en **Editar página → Más → Idiomas → lápiz de «Español (predeterminado)» → Descripción → Guardar** (clic real + `Input.insertText`). Verificar siempre en la tabla de Idiomas que no ponga «Vacío».
- **Pestaña propia (29-dic):** Rafa usa la ventana de Conectian (Profile 8) mientras trabajo: compartir `tab.txt` hizo que textos fueran a campos equivocados. Para editar páginas usar `tab-mia.txt` (pestaña abierta con `window.open` desde la suya, con `userGesture`). `idioma.py <cid> <English|Español> <lema> <archivo> [--nuevo] [--defecto]` edita cada idioma y aborta si no ve la tabla. Textos: `res-velmek.txt`, `res-velmek-en.txt`, `res-tecnicode.txt`, `res-tecnicode-en.txt`. `cap.py` captura solo mi pestaña.

## Segunda página «Tecnicode» (147000900) — 29-dic
- Rafa pidió que tenga lo mismo que «Tecnicode company». Clave `tecnicode2` en `pub.py`, `cola.py` y `prog.py`; la pestaña se elige con la variable `TAB` (por defecto `tab.txt`; usar `TAB=tab-mia.txt`).
- Idiomas hechos con `idioma.py 147000900 …` (Español predeterminado + English, mismos lemas y descripciones que la company).
- `sync2.py <ini> <fin>` copia la cola programada de la company (mismas fechas, 10:00); registro en `sync2.log`. La tanda 4 se toma de `publicaciones-tanda4.json` (sin enfoque local).
- Si la pestaña propia se congela (Runtime.evaluate no responde y no hay aviso): cerrarla con `Target.closeTarget` y abrir otra con `window.open` + `userGesture` desde la de `tab.txt`.

## Anuncios de empleo: qué cuenta gestiona cada uno (30-dic-2026)

LinkedIn da un anuncio gratuito por cuenta personal, no por página. Los solicitantes solo los ve la cuenta que publicó.
- Velmek `4502707211`: cuenta de Conectian (Profile 8). Gestión: `linkedin.com/hiring/jobs/4502707211/applicants/`.
- Tecnicode (página 147000900, `company/tecnicode`) `4507318378`: perfil «Rafael Carrió» (Chrome por defecto), publicado el 30-dic, gratis, avisos a info@tecnicode.com, tres preguntas de la oferta, rechazo automático desactivado.
- Tecnicode company `4502701829`: publicado desde otra cuenta que no está en este equipo; desde aquí da «unauthorized».
- Para abrir pestaña propia en un perfil: `window.open` con `userGesture` desde una pestaña suya (`Target.createTarget` con `browserContextId` falla).
