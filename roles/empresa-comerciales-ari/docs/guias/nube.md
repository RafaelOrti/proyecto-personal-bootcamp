# Google Drive: que todo se suba solo

Se hace una vez, en el equipo donde corren las automatizaciones (5 minutos).

1. Cuenta de Google **a nombre de la empresa** (no personal).
2. `sudo apt install rclone`
3. `rclone config` → `n` (nuevo) → nombre `drive-empresa` → tipo `drive` → Enter en todo lo demás →
   «Use auto config?» `y` → se abre el navegador, entra con la cuenta de la empresa y acepta.
4. En `config.local.yaml`:
   ```yaml
   nube:
     rclone_remoto: drive-empresa
     carpeta: Empresa
   ```
5. Prueba: `./empresa subir`. Desde ahí, cada presupuesto, factura e informe se sube solo y el cron
   hace una copia completa cada noche.

En Drive se comparte la carpeta `Empresa/` por áreas: Dirección ve todo, Comercial `presupuestos/` y
`material/`, Técnica `clientes/`. El sistema solo copia: nunca borra nada en Drive.
