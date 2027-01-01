# Mudar el correo a otra cuenta de AWS

Se hace empresa por empresa con `infra/mudar.sh`. Ensayado el 29-dic-2026
restaurando Velmek en un servidor nuevo de la misma cuenta: buzones, mensajes,
contraseñas, webmail y listas de listmonk llegaron intactos.

1. **Desplegar la plantilla en la cuenta nueva** (`NUEVA` = perfil de destino):

   ```bash
   cd infra
   PERFIL=NUEVA ./desplegar.sh velmek velmek.com
   ```

2. **SES en la cuenta nueva**: verificar el dominio (tres registros CNAME nuevos
   en el DNS; los del subdominio de campañas `news.` los da `desplegar.sh`) y pedir a AWS la salida del modo de prueba. Es lo único que tarda:
   pedirlo unos días antes.

3. **Lanzar la mudanza**. Hace una copia reciente en el origen, copia el cubo
   (mensajes y copias), restaura en el servidor nuevo y lo deja en marcha:

   ```bash
   PERFIL_DESTINO=NUEVA ./mudar.sh velmek velmek velmek.com Velmek
   ```

4. **DNS**: cambiar los registros A de `mail`, `webmail` y `envios` a la IP nueva
   y volver a lanzar `PERFIL=NUEVA ./instalar.sh velmek velmek.com Velmek` para
   que pida los certificados con los nombres reales.

5. Comprobar entrada y salida y, pasados unos días, borrar la pila vieja.

Entre el paso 3 y el 4 el correo que llegue al servidor viejo no pasa al nuevo:
conviene hacer los dos seguidos, en un rato de poco tráfico.

Lo que el ensayo no cubrió: el paso entre dos cuentas distintas (la copia del cubo
usa un perfil para leer y otro para escribir) y SES en la cuenta nueva.
