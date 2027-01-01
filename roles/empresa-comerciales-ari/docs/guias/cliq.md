# Zoho Cliq: chat interno y avisos de las automatizaciones

1. En Zoho Cliq (misma cuenta Zoho del correo), crea los canales `#direccion`, `#comercial`,
   `#tecnica` y `#avisos`.
2. Perfil → **Bots & Tools → Webhook Tokens** → genera un token.
3. La URL del canal de avisos es:
   `https://cliq.zoho.eu/api/v2/channelsbyname/avisos/message?zapikey=TU_TOKEN`
4. Ponla en `config.local.yaml` → `cliq.webhook_url`.
5. Prueba: `./empresa avisar "Hola desde el sistema"`.

Sin webhook, los avisos salen por pantalla y en `archivo/cron.log`; nada se rompe.
