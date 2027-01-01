# Aplicar la plantilla a otra empresa

El código y los comandos no cambian. Solo cambia `empresa.yaml`.

1. Copia el repositorio (o crea uno nuevo desde la plantilla en la organización de GitHub).
2. En `empresa.yaml` → `empresas`, duplica el bloque de la empresa y cambia:
   - `id`, `nombre`, `actividad`, `participaciones`
   - `catalogo` y `costes_referencia` (lo que vende y lo que le cuesta)
   - `automatizacion`: comisión, margen, colchón, precio mínimo, perfiles, pagos por hitos,
     planes de mantenimiento por importe, IVA, vencimiento, pasos de cobro y prefijos de numeración
   - `roles` y sus KPI (el informe mensual los usa)
3. En `config.local.yaml`: `empresa: <id nuevo>`, el emisor que factura, el remoto de Drive y el
   webhook de Cliq.
4. `./install.sh` en el equipo del CEO de esa empresa.
5. Prueba: `./empresa presupuesto ejemplos/presupuesto.yaml` y `./empresa informe`.

Lo que no se automatiza y queda para las personas está en `empresa.yaml` → `sistema.trabajo_humano`:
hacer y comprobar el trabajo (técnico), entender al cliente (comercial) y la visión y los contactos
(dirección).
