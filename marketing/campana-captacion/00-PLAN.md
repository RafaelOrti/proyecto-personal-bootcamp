# Campaña de captación — Codeintime (ago-nov 2026)

**Objetivo:** 2-3 clientes nuevos en 3 meses vía PoC de 1.500 €.
**Presupuesto total en riesgo:** ~2.800 € el trimestre.
**Regla de oro:** Rafa NO prospecta ni vende en frío. Solo hace la demo de 20 min.

---

## Checklist maestro (en orden, no saltar)

### Fase 0 — Preparación (esta semana, ~3 h)
- [x] Inventario confirmado: solo el **agente de facturas** está terminado → es el producto estrella (ver `01-oferta.md`)
- [x] Landing hecha, pero **no en `/automatizacion` ni en HTML suelto**: son cuatro
      páginas dentro de la propia web (Next), en `codeintime.com/productos/…`.
      La de facturas es la de la campaña. Cada una lleva su formulario y el aviso
      que llega al correo dice de qué página viene, así un "me interesa" a secas
      se puede atribuir. Están hechas y verificadas, **pendientes de publicar**.
- [x] Publicar las páginas. **HECHO 3-5 sep 2026** (web rediseñada y publicada; ver
      `~/projects/codeintimes/codeintime-web/TRASPASO-WEB.md`). ⚠️ El hosting es **AWS Amplify**
      (no Vercel): se publica al empujar a la rama `prod`, ~3 min. Formularios de contacto,
      producto y candidatura probados en producción el 5-sep (3 correos de prueba a info@).
- [ ] Rafa comprueba que el agente de facturas aguanta una demo en vivo (10 min)
- [ ] Rafa prepara la demo de 20 min con `04-demo-guion.md` (una vez, ensayada 2 veces)

### Fase 1 — Comprar reuniones (semanas 1-3, ~1.000 €)
- [ ] Enviar el email de `03-email-agencias-sdr.md` a las 3 agencias (30 min)
- [ ] Elegir la más barata que acepte pago por reunión celebrada (llamada de 30 min)
- [ ] Contratar SOLO la prueba de 5 reuniones. Nada de fee mensual ni 3 meses.
- [ ] Asistir a las 5 reuniones: demo + oferta. Sin negociar precio.
- [ ] Apuntar resultado de cada una en `06-seguimiento.md`

### Fase 2 — Google Ads (SOLO si Fase 1 valida: ≥1 PoC de 5 reuniones)
- [ ] Crear campaña siguiendo `05-google-ads.md` clic a clic (1 h — Rafa o Dani)
- [ ] Presupuesto 20 €/día (~600 €/mes), máximo 3 meses
- [ ] Lunes, 20 min: revisar términos de búsqueda y añadir negativas (Dani)

### En paralelo, sin dinero
- [ ] Terminar Aqo → activa a Iván como revendedor (LA acción comercial nº 1)
- [ ] Rematar verificación de la ficha de Google Business (quitar dirección de Dénia)
- [ ] Cuando haya 1er cliente por campaña: pedirle reseña en Google

---

## Reglas de corte (decididas hoy, no se renegocian cansado)

| Situación | Acción |
|---|---|
| 5 reuniones compradas → 0 PoC | NO encender Ads. Reformular oferta y repetir prueba. |
| Ads 12 semanas → menos de 2 conversaciones serias | Apagar Ads. Quedan Iván + ficha Google (0 €). |
| Un lead pide descuento en el PoC | No. 1.500 € es el precio. El que no paga 1.500 no pagaría 15.000. |
| Llegan más leads de los que podéis atender | Subir el PoC a 2.000 €, NO contratar a nadie. |

## Presupuesto

| Partida | Importe | Cuándo |
|---|---|---|
| 5 reuniones SDR | 750-1.500 € (una vez) | Semanas 1-3 |
| Google Ads | 600 €/mes × 3 | Solo si Fase 1 valida |
| Landing, ficha Google, demo | 0 € | Ya |

## Qué NO hacemos (decidido con datos, ver memoria del estudio ago-2026)
- LinkedIn Ads (mínimo viable 1.500 €/mes, CPL 150-400 €)
- Sortlist / Clutch (leads falsos, 50-1.000 €/lead)
- Agencia de marketing genérica, SEO, contenido semanal, Meta/Instagram
- Producto nuevo (la app RRHH de Aktrion queda aparcada: tema propiedad intelectual + energía)

  ⚠️ Pendiente de decidir: existe una página `/productos/rrhh` hecha, que vende
  "automatizamos RRHH a medida" con un pantallazo inventado, sin nada de la app
  de Aktrion. Técnicamente no expone su producto, pero `01-oferta.md` dice que
  RRHH "NO se vende ni se enseña". Mientras trabajes ahí, publicarla es el único
  punto del plan con riesgo laboral, no comercial. Está hecha y sin publicar.
