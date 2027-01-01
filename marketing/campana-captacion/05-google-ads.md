# Google Ads — montaje completo (Fase 2, solo si Fase 1 valida)

**No encender hasta que de las 5 reuniones haya salido ≥1 PoC.**

## Configuración de la campaña (ads.google.com)

| Ajuste | Valor |
|---|---|
| Tipo | Búsqueda (SOLO búsqueda — desmarcar Display y partners) |
| Ubicación | Comunidad Valenciana + Madrid — "presencia: personas EN la ubicación" |
| Idioma | Español |
| Presupuesto | 20 €/día |
| Puja | "Maximizar clics" con CPC máx. 4 € las 2 primeras semanas; luego "Maximizar conversiones" |
| Extensiones | Llamada (teléfono) y enlace a #hablamos (el formulario) |
| URL final | codeintime.com/productos/facturas |

⚠️ Al crear la cuenta, Google intentará colarte "campaña inteligente" y
"expansión de display". NO. Búsqueda pura, configuración manual.
⚠️ Hay 400 € de crédito para anunciantes nuevos ("Reclama tu crédito" en la
ficha) — actívalo, es un mes casi gratis.

## Grupo de anuncios 1 — Facturas (el estrella)

⚠️ CORREGIDO 14/8: este grupo tenía las palabras del agente de **ventas**, que
no está construido. Mandar tráfico ahí traía leads de lo que no puedes entregar.
El estrella es facturas (`01-oferta.md`), así que las palabras son de facturas.

Palabras clave (concordancia de frase, pegar tal cual):
```
"automatizar facturas"
"digitalizar facturas proveedor"
"programa para contabilizar facturas"
"leer facturas automaticamente"
"ocr facturas empresa"
"automatizar contabilidad pyme"
"pasar facturas a la gestoria"
```

### Grupo 1-bis — Ventas (NO encender todavía)
Las palabras que estaban aquí (`"responder clientes automaticamente"`,
`"chatbot whatsapp para empresas"`, `"agente ia atencion al cliente"`…) quedan
guardadas para cuando el agente de ventas exista. Su página
(`/productos/ventas`) ya está hecha y dice "a medida", así que si algún día se
encienden, el destino ya existe.

## Grupo de anuncios 2 — Automatización general

```
"automatizar procesos con ia"
"inteligencia artificial para empresas"
"automatizacion pymes"
"empresa automatizacion ia valencia"
"consultoria inteligencia artificial pyme"
"software a medida valencia"
```

## Palabras negativas (nivel campaña, pegar tal cual)

```
gratis, curso, cursos, master, empleo, trabajo, sueldo, que es, como funciona,
tutorial, gratis online, pdf, ejemplos, tfg, tfm, opiniones, chatgpt gratis,
descargar, open source
```

## Anuncios (3 variantes por grupo; Google rota solo)

⚠️ CORREGIDO 14/8: los anuncios A y C hablaban de "clientes sin contestar",
que es el producto de ventas. Reescritos hacia facturas, que es lo que hay.

**Anuncio A — dolor**
- Título 1: ¿Una tarde al mes con facturas?
- Título 2: Se leen y clasifican solas
- Título 3: Funcionando en 2 semanas
- Descripción: Facturas y tickets listos para tu gestoría, sin picar nada a mano. 1.500 € precio cerrado. Ingenieros en Valencia.

**Anuncio B — precio cerrado**
- Título 1: Automatiza tus facturas con IA
- Título 2: 2 semanas · 1.500 € cerrado
- Título 3: Si no funciona, no lo pagas
- Descripción: Ingenieros en Valencia. Con tus facturas reales, sin humo. Demo de 20 minutos y decides.

**Anuncio C — prueba social**
- Título 1: IA que ya funciona en pymes
- Título 2: 142 facturas al mes, sin picar
- Título 3: Demo gratis de 20 minutos
- Descripción: Lee facturas, tickets y fotos de WhatsApp, y lo deja en el formato que pida tu gestoría. Sin permanencia.

## Rutina del lunes (20 min — la hace Dani; Miguel ya no está en el equipo)

1. Ads → Palabras clave → **Términos de búsqueda**: mirar qué buscó la gente de verdad
2. Lo que no encaje → añadir como negativa
3. Anotar en `06-seguimiento.md`: gasto semana, clics, formularios
4. NADA MÁS. No tocar pujas ni anuncios los primeros 15 días.

## Semáforo (revisar a las 4 y a las 12 semanas)

| Métrica | Bien | Mal |
|---|---|---|
| CPC medio | < 3 € | > 5 € → revisar palabras |
| Formularios/mes | ≥ 4 | 0-1 → problema de landing, no de Ads |
| Conversaciones serias en 12 semanas | ≥ 2 | < 2 → APAGAR (regla de corte) |
