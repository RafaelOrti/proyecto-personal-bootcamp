# Despliegue — La Forja del Imperio

App desplegada en **AWS EC2** (cuenta `772390956930`, región `eu-west-1`), todo en una
sola instancia con `docker compose` (app + MongoDB). Es lo más barato para algo persistente.

## Infra

| Recurso | Valor |
|---------|-------|
| Instancia | `i-02cc4832476b89acc` (t3.micro, Amazon Linux 2023, 16 GB gp3) |
| IP fija (Elastic IP) | `54.77.88.225` → **http://54.77.88.225/** |
| Security group | `forja-imperio-sg` (`sg-04e7740f89c212fc0`): 80 abierto a todos, 22 solo a la IP del que despliega |
| Key pair | `forja-imperio-key` (privada NO versionada; guardada aparte) |
| Región | `eu-west-1` |

Coste aproximado: **~9 USD/mes** (t3.micro ~7,5 + 16 GB disco ~1,3; la Elastic IP es
gratis mientras esté asociada a la instancia en marcha).

## Redesplegar tras cambios (NO borra datos)

Desde el portátil, con la clave privada:

```bash
KEY=ruta/a/forja-imperio-key.pem
IP=54.77.88.225
# 1. subir el código (sin node_modules/.git)
tar czf - -C .. --exclude='forja-imperio/node_modules' --exclude='forja-imperio/.git' \
  --exclude='forja-imperio/*/node_modules' --exclude='forja-imperio/*/dist' forja-imperio \
  | ssh -i $KEY ec2-user@$IP 'rm -rf ~/forja-imperio && tar xzf - -C ~/'
# 2. reconstruir y relevantar
ssh -i $KEY ec2-user@$IP 'cd ~/forja-imperio && sudo docker compose -f docker-compose.prod.yml up -d --build'
```

Los datos viven en el volumen Docker `forja-imperio_forja-mongo-data` y **persisten**
entre redeploys.

## ⚠️ Seed = borra datos

```bash
ssh -i $KEY ec2-user@$IP 'cd ~/forja-imperio && sudo docker compose -f docker-compose.prod.yml exec -T app node dist/seed.js'
```

Solo para empezar de cero: **borra** todos los boards y recarga las 5 regiones.

## Parar / arrancar / apagar el gasto

```bash
# parar la app (la instancia sigue facturando)
ssh -i $KEY ec2-user@$IP 'cd ~/forja-imperio && sudo docker compose -f docker-compose.prod.yml stop'
# apagar la instancia (deja de facturar cómputo; el disco y la EIP sí siguen)
aws ec2 stop-instances --region eu-west-1 --instance-ids i-02cc4832476b89acc
# encender de nuevo
aws ec2 start-instances --region eu-west-1 --instance-ids i-02cc4832476b89acc
```

## Pendiente de pulir
- HTTPS (ahora es HTTP): requiere un dominio + certificado (p. ej. Caddy/nginx + Let's Encrypt).
- Dominio propio (subdominio de nomoredev.com) apuntando a la Elastic IP.
- Autenticación (ahora es abierto: cualquiera con la IP ve/edita).
