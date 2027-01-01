# Campañas de correo en frío — Codeintime

Sistema de envío para todos los productos. Creado 14-sep-2026.

## Uso

```bash
python3 enviar.py --lista                    # estado de todas las campañas
python3 enviar.py -c verifactu               # simulacro: enseña qué mandaría
python3 enviar.py -c verifactu --enviar      # envía de verdad
python3 enviar.py -c verifactu --enviar --semana 2
```

Sin `--enviar` no sale nada. Ctrl+C se puede en cualquier momento: lo enviado
queda registrado y al relanzar sigue por donde iba.

## Las campañas

| Carpeta | Producto | A quién |
|---|---|---|
| `verifactu` | Adaptación a Verifactu | Pymes que facturan con ERP propio o antiguo |
| `facturas-gestorias` | Contalia AI | **Asesorías y gestorías** — una vale por decenas de pymes |
| `facturas-pymes` | Contalia AI | Pymes con volumen de facturas de proveedor |
| `rrhh` | Synchronex | Empresas de 20-250 empleados |
| `inspecheck-metal` | Inspecheck | Metal, plástico, proveedores de automoción |
| `inspecheck-agro` | Inspecheck | Agroalimentario, control por lotes |
| `inspecheck-instalaciones` | Inspecheck | Mantenimiento: PCI, extintores, ascensores, clima |
| `kit-digital` | Canal | Agentes digitalizadores adheridos |
| `agencias` | Subcontratación (marca blanca) | **Agencias y consultoras de 2-60 personas** que venden proyectos y les falta equipo. Lista: directorio Sortlist, correos sacados de cada web (15-sep-2026, 281 contactos) |
| `gestorias-verifactu` | Canal Verifactu, 10 % de comisión | Asesorías y gestorías con clientes que facturan con ERP propio o programa antiguo. **Falta lista.csv** |
| `rescate` | Auditoría de software a medida sin quien lo mantenga (490 €) | Pymes industriales y de distribución de la C. Valenciana con un programa propio antiguo. Lista sacada de directorios de asociaciones sectoriales con `recolectar-empresas.py` (19-sep-2026, 18 contactos filtrados a mano). **Pendiente de que Rafa apruebe el correo y el precio** |

## Cómo añadir destinatarios

Cada campaña tiene su `c/<campaña>/lista.csv`:

```csv
nombre,empresa,email
Javier,Mecanizados Soler SL,j.soler@mecanizadossoler.es
```

Direcciones sacadas de la web de la empresa o de LinkedIn. **Nunca inventadas**
con el patrón `nombre.apellido@`: los rebotes duros son lo que más rápido quema
la reputación del remitente.

## El cupo diario es de cada buzón, no de la campaña

Desde el 19-sep-2026 se envía desde **dos buzones**: `rafael.oriol@` y `info@`
(lista `BUZONES` en `enviar.py`, contraseñas en `~/.secrets/zoho_smtp` y
`~/.secrets/zoho_smtp_info`). Cada uno tiene su propio calentamiento, contado
desde su primer envío, y su propio tope diario; las campañas comparten la suma.
Los seguimientos salen siempre del mismo buzón que el primer contacto
(`remitentes.log` guarda quién escribió a quién). Las respuestas llegan todas a
`info@` por el Reply-To.

| Semana del buzón | Correos/día por buzón | Espera entre envíos |
|---|---|---|
| 1 | 5 | 25-45 min |
| 2 | 8 | 30-55 min |
| 3 | 10 | 30-60 min |
| 4 en adelante | 12 | 30-60 min |

**Por qué tan poco (22-sep-2026):** Zoho Free frenó `rafael.oriol@` con
`550 5.4.6 Unusual sending activity` tras 10 correos en 35 minutos. Lo que
tolera es goteo a lo largo del día, no tandas. Un freno se apunta en
`bloqueos.log` y ese buzón queda apartado hasta el día siguiente; el otro sigue.
El proceso se para solo a las 18:00. Para más volumen hace falta otro proveedor
de envío (dominio secundario + buzones de pago), no subir estos números.

La semana se calcula sola (`semana_buzon`); `--semana N` la fuerza para todos.

## Seguimientos sin IMAP (plan Free)

El script solo manda seguimientos si `respondidos.txt` se ha revisado hace
≤ 4 días (`REVISION_MAX_DIAS`). Tras mirar info@ y rafael.oriol@ en el webmail:

```bash
./revisado                       # nadie nuevo ha respondido
./revisado a@x.com b@y.com       # estos han respondido: no reciben más toques
./respondio --baja c@z.com       # pide no recibir nada más
```

## Protecciones contra el spam

- Espaciado **aleatorio**, nunca fijo
- Calentamiento progresivo del buzón
- Solo horario laboral; avisa si no es martes-jueves
- Uno a uno, sin CCO
- Texto plano: sin enlaces, sin imágenes, sin píxel de seguimiento
- **Tres asuntos por campaña**, elegido al azar en cada envío
- **Comprobación de MX** del dominio antes de enviar

Base ya verificada: SPF, DKIM y DMARC de `codeintime.com` correctos.

## Reglas que hay que cumplir a mano

- **Quien diga que no va a `bajas.txt`** (en la raíz, global a todas las campañas)
  y no recibe nada nunca más. No es opcional.
- **Nadie recibe dos campañas.** El script excluye a todo el que ya fue escrito en
  cualquier otra, por eso `bajas.txt` y los `enviados.log` son globales.
- **Vigila los rebotes.** Si en una tanda de 10 vuelven 2 o más, para y revisa la
  lista antes de seguir.
- **Una campaña por semana.** Mezclar dos no deja saber cuál funciona.

## Configuración

```
From:     rafael.oriol@codeintime.com
Reply-To: info@codeintime.com
SMTP:     smtp.zoho.eu:465 (SSL)
Clave:    ~/.secrets/zoho_smtp
```

La clave es la **contraseña del buzón** `rafael.oriol@codeintime.com`, no una contraseña
de aplicación. Si se cambia en Zoho hay que actualizar el fichero, o todo falla con
`535 Authentication Failed`. Para saber si la guardada se ha quedado vieja, probarla en
el login web de accounts.zoho.eu: Zoho distingue entre contraseña incorrecta y
"You've entered an old password".

**IMAP y POP no existen en el plan Mail Free** (Zoho: "This feature is not available for
your account"). Por eso el script no puede saber quién ha respondido y solo envía primeros
contactos. Hasta que se pase a un plan de pago, los seguimientos hay que decidirlos a mano:
mirar el buzón y marcar con `./respondio correo@empresa.com` a quien conteste.

Los textos largos y las variantes de seguimiento están en
[`../inspecheck-correos.md`](../inspecheck-correos.md) (seguimientos, respuestas
a objeciones y petición de referidos sirven para todas las campañas).

## Envío programado

Desde el 15-sep-2026 el envío lo lanza un **temporizador de systemd de usuario**,
no cron: `~/.config/systemd/user/campanas-envio.timer` → `campanas-envio.service`.
Corre **martes a jueves a las 8:00** con `enviar.py --auto --enviar` y escribe en
`envios.log`. Es `Persistent=true`: si a las 8 el portátil estaba apagado o
suspendido, se lanza al encenderlo (el script comprueba por su cuenta que sea
día laborable y horario de 8 a 18). `Linger=yes`, así que no hace falta sesión
abierta.

    systemctl --user list-timers campanas-envio.timer   # cuándo toca
    systemctl --user start campanas-envio.service       # forzar una tanda ahora
    tail -f envios.log                                  # ver qué está saliendo

El cron de las 7:30 del recolector de digitalizadores sigue en `crontab -l`.
