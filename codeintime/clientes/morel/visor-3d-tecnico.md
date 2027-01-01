# Visor 3D para Morel — enfoque técnico

> Cómo se construye la plataforma de §7.bis de [`CONTEXTO.md`](CONTEXTO.md).
> Escrito: 2026-08-10. Morel **ya tiene los modelos 3D**.

---

## 1. Pipeline del modelo — el 80% del trabajo

El archivo llega de SketchUp / Revit / 3ds Max, pensado para renderizar, no para web.

1. **Importar en Blender y limpiar**: fuera geometría que no se ve nunca (interiores de muros,
   caras ocultas, duplicados). Suele quitar la mitad del peso.
2. **Reducir polígonos de forma selectiva**: agresivo en lo lejano, conservador en las piezas
   de Morel, que son las que hay que lucir.
3. **Hornear la iluminación a texturas (lightmaps)**. Clave para la calidad visual: la luz se
   calcula una vez en local y llega ya pintada. Nada de sombras en tiempo real en un iPad.
4. **Exportar a glTF/GLB comprimido**: Draco (geometría) + KTX2/Basis (texturas).
   **Objetivo: 3–8 MB por escena** frente a los 200–600 MB del original.

> Si este paso está bien hecho, todo lo demás va fluido. Si no, no hay servidor que lo salve.
> Estimación: **15–40 h** según el estado del archivo de origen.

## 2. Visor

**Next.js + React Three Fiber** (Three.js para React). Three.js corre en el navegador: la RAM
y la GPU las gasta el dispositivo del cliente, no el servidor.

Funcionalidades, por valor comercial:

| Función | Por qué se vende |
|---------|------------------|
| Órbita, zoom, desplazamiento | Base |
| **Vistas predefinidas** ("recepción", "suite", "lobby") con transición de cámara | Convierte el visor en presentación guiada — lo que Pablo necesita delante de su cliente |
| **Puntos interactivos sobre las piezas** → ficha de producto | Conecta con el catálogo de morel.art: misma pieza, misma página |
| **Cambio de acabados en vivo** (latón, roble, mármol) | El momento "toma" de la reunión; es literalmente su argumento de venta |
| **AR en iPad/iPhone** (pieza a escala real en la sala) | Casi gratis con `model-viewer` de Google, que usa el AR nativo de iOS |
| Enlace privado con clave | Presentaciones a cliente final |

## 3. Entrega al cliente final

Un enlace en el navegador, sin instalar nada. iPad, portátil y móvil.

> ⚠️ **PWA con caché offline.** Si Pablo presenta en Casablanca con el wifi de un hotel, un
> visor que carga 8 MB por escena puede dejarle en ridículo. Con PWA, la primera carga queda
> guardada en el dispositivo y luego funciona sin conexión. Poco trabajo extra, y es la
> diferencia entre una presentación impecable y una rueda girando delante de su cliente.

## 4. Infraestructura

- Web en **Cloudflare Pages** o Vercel.
- Modelos en **Cloudflare R2** + CDN → **egreso gratis**, lo que elimina el riesgo de coste
  por transferencia (ver `CONTEXTO.md` §7.bis, coste real 20–40 €/mes).
- Versión con panel: CMS ligero donde suben modelo, fotos y textos de cada proyecto.
  **Sin panel, el "1.000 € por proyecto nuevo" no sale rentable** — cada proyecto costaría
  demasiadas horas propias.

## 5. Primer paso antes de comprometer fecha

**Prueba de concepto con un modelo real.** Pasar el archivo de muestra por el pipeline y
abrirlo **en el iPad de Pablo, no en un portátil de desarrollo**. Un modelo que va perfecto en
un Mac se arrastra en un iPad de hace cuatro años.

Si la prueba pasa, el resto es trabajo conocido y la fecha de finales de septiembre es viable.
