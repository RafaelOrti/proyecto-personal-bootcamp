# Mejoras web codeintime.com

Análisis de https://www.codeintime.com/ — 2026-07-29.

> **Contexto clave:** un cliente buscó la marca, no encontró rastro fiable y desconfió.
> El análisis confirma que **la causa es la web (presencia), no el registro de marca ni la
> falta de SL**. La confianza se arregla aquí, y es barato.

## Hosting (para referencia técnica)
- **AWS CloudFront** (CDN de AWS); web en **Next.js**, servida probablemente vía **AWS Amplify**
  o **S3 + CloudFront**. POP de entrega: Madrid (MAD53).
- **DNS gestionado por Cloudflare** (NS: damian/emily.ns.cloudflare.com) apuntando a CloudFront.
- Cuenta/región de AWS y repo exacto: pendiente de revisar CON acceso seguro (aws configure /
  gh), NUNCA con claves pegadas en chat. Repo probablemente en la org de GitHub del equipo.

## Por qué la web genera desconfianza a un cliente español
- Idioma principal **inglés**, teléfono **+1 786 (Miami)**, sede "Worldwide / Remote First"
  → parece empresa americana genérica, no alguien cercano y real. (Enlaza con la fricción de
  la LLC del informe de validación.)
- **Sin equipo visible** (ni nombres ni caras).
- **Sin testimonios reales**, pero con cifras "100+ proyectos" y "100% plazos" → números
  redondos sin prueba = más sospecha, no menos.
- **Sin enlaces a redes sociales** → quien busca la marca no encuentra rastro (= el problema
  exacto del cliente que desconfió).

## Mejoras por prioridad

### 🔴 Crítico / urgente
1. **Verificar las certificaciones (ISO 27001, SOC 2, AWS, Google Cloud, Meta).** Si NO están
   certificadas de verdad → QUITARLAS YA. Afirmarlas sin tenerlas es publicidad engañosa y
   destruye la credibilidad si un cliente lo verifica. (Pendiente: confirmar cuáles son reales.)
2. **Bug de maquetación:** el listado de tecnologías aparece DUPLICADO. Arreglar.
3. **Cifras "100+/100%":** respaldarlas con casos reales o bajarlas a algo creíble.

### 🟠 Confianza (arregla el problema del cliente; barato)
4. **Poner caras y nombres:** equipo real (Rafa, Christian, Miguel, Dani), aunque sean pocos.
5. **Testimonios reales con nombre:** reutilizar los de NoMoreDev (Marta, Diego, Joan).
6. **Idioma español primero** si el cliente objetivo es español (que abra en ES, no EN).
7. **Enlazar la página de empresa de LinkedIn** (la que se va a crear) → dar rastro localizable.

### 🟡 Pulido (septiembre)
- FAQ y/o blog para SEO y autoridad.
- Formulario de contacto con más contexto (no solo "How can we help you?").

## Nota
Nada de esto es de agosto salvo, si aplica, **quitar certificaciones falsas** (riesgo) y el
**bug de duplicado** (5 min). El resto: checklist para septiembre.
