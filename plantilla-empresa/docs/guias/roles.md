# Qué hace cada rol con la herramienta

| Rol | Quién | Puede | Su panel |
|---|---|---|---|
| Administrador (socios) | Rafa, Paula | Todo | Dirección, finanzas, comercial y operaciones |
| CEO | CEO nuevo (mientras tanto, Paula) | Todo | Igual que los socios |
| Jefe comercial | Miguel | Oportunidades, presupuestos, firma, material de venta, transcribir reuniones | Comercial |
| Jefe de operaciones | Christian | Horas, avance para el cliente, hitos, presupuestos técnicos | Operaciones |
| Comercial a comisión | Ari y los que entren | Sus oportunidades | Solo lo suyo, sin márgenes internos |
| Programador | Bolsa de programadores | Apuntar sus horas | Solo sus horas |
| Gestoría | Desde la fase 2 | Informe y calendario fiscal (solo lectura) | Finanzas |

Los permisos están en `empresa.yaml` → `sistema.roles_herramienta`. Cambiar a una persona de rol es
darle el paquete de ese rol (`./empresa paquete <rol> --persona <nombre>`); el permiso va con el rol.

Pagos: la liquidación del día 5 deja el CSV de transferencias (incluido el 30 % de cada comercial) y el CEO lo sube al banco.
