# Despliegue y operación

## Entornos

| | Producción | Pruebas |
|---|---|---|
| Dirección | https://empresa.3-250-235-148.sslip.io | https://pruebas-empresa.3-250-235-148.sslip.io |
| Datos | los reales de la empresa | datos de ejemplo (AQO y Morel con firmas, horas y cobros simulados) |
| Automatizaciones | cobros, cuotas, liquidación, renovaciones, informes… | ninguna |
| Cliq y Drive | sí, cuando estén configurados | nunca: en pruebas nada sale fuera |
| Aviso en pantalla | no | banda naranja «ENTORNO DE PRUEBAS» |
| Copias de los datos | cada noche y antes de cada despliegue (14 días) | cada noche (14 días) |

Los dos viven en el mismo servidor (EC2 personal, no el de Aktrion), cada uno en su carpeta:
`~/empresa/<entorno>/app` (código), `datos` y `copias`. Servicios `empresa-produccion` y `empresa-pruebas`.

## Cómo se cambia algo

1. Se cambia el código en local y se pasa la prueba completa: `.venv/bin/python tests/prueba_completa.py`.
2. Se guarda en git (`git commit`). Sin commit no se puede desplegar.
3. `./deploy/desplegar.sh pruebas` y se revisa en la web de pruebas.
4. `./deploy/desplegar.sh produccion`. Solo funciona si pruebas tiene esa misma versión; vuelve a pasar
   la prueba completa, copia los datos de producción, despliega, comprueba que responde y deja la etiqueta
   `produccion-<versión>` en git.

La versión desplegada se ve al pie de la web y en `/salud`.

## Volver atrás

- **Código**: `git checkout produccion-<versión anterior>`, después `./deploy/desplegar.sh pruebas` y
  `./deploy/desplegar.sh produccion`. Al terminar, `git checkout main`.
- **Datos**: en el servidor, `cd ~/empresa/produccion && sudo systemctl stop empresa-produccion &&
  mv datos datos-mal && tar xzf copias/<copia>.tgz && sudo systemctl start empresa-produccion`.

## Datos de pruebas

`./deploy/desplegar.sh pruebas --datos-de-prueba` repone los datos de ejemplo cuando se han ensuciado.

## Usuarios

En el servidor, dentro de `~/empresa/<entorno>/app`: `./empresa usuario alta <usuario> --nombre <Nombre> --rol <rol>`,
`./empresa usuario baja <usuario>`, `./empresa usuario lista`. Cada entorno tiene su archivo de usuarios.
Una baja corta la sesión y el conector de Claude Code de esa persona al momento.

## Revisar qué pasa

- Registro de la web: `sudo journalctl -u empresa-produccion -n 100`
- Automatizaciones: `~/empresa/produccion/cron.log`
- Estado: `curl https://empresa.3-250-235-148.sslip.io/salud`

## Si cambia la IP del servidor

La dirección lleva la IP. Si cambia, se lanza `IP_GUIONES=<nueva-ip-con-guiones> HOST=ubuntu@<nueva-ip> ./deploy/desplegar.sh pruebas`
(y luego producción); el script añade los bloques nuevos de Caddy. Lo ideal es poner un dominio propio y una IP fija.
