# Estrategia Codeintime · octubre–diciembre 2026

> Derivada del estudio de competencia del 19-sep-2026
> (`competencia-estudio-ataque-sep-2026.md`). Este documento decide **qué se
> hace y qué no**, y cómo se mide. Estado de ejecución al final.

---

## 1. La frase

**Codeintime es el que arregla lo que otros dejaron a medias.**

No compite por el proyecto nuevo de IA contra consultoras con 650 proyectos y
169 reseñas. Se queda con dos cosas que ellas no pueden atender: el trabajo por
debajo de su suelo de precio, y los clientes a los que su proveedor dejó
tirado.

## 2. Por qué esta y no otra

| Criterio | Cómo lo cumple |
|---|---|
| No depende de que Rafa venda | El dolor ya existe; el correo lo filtra solo. Nadie tiene que crear necesidad |
| No depende de la LLC | Ni Kit Digital directo, ni licitaciones, ni homologaciones |
| No necesita reseñas ni marca | Se entra por auditoría técnica a precio cerrado, o por canal |
| Aprovecha lo que ya existe | Sistema de campañas montado, 340 contactos ya cargados, equipo con capacidad |
| Genera caja recurrente | Toda entrada acaba en cuota mensual, no en proyecto suelto |
| Tiene reloj | Verifactu: 1-ene-2027 sociedades, 1-jul-2027 autónomos |

## 3. Los tres frentes (una sola caja)

### Frente A — Canal: vender capacidad a quien ya tiene el cliente
*Estado: en marcha.* Agencias (281 contactos, 5 enviados), gestorías Verifactu
(59, 0 enviados), digitalizadores Kit Digital (59, 5 enviados).
**Bloqueo:** falta la tarifa/hora. Sin ella la campaña de agencias no cierra.

### Frente B — Rescate de software huérfano
*Estado: creado hoy, pendiente de aprobación de Rafa.*
Empresas cuyo programa lo hizo alguien que ya no está, cuyo proveedor fue
absorbido por un grupo grande, o que no pueden tocar su sistema sin pagar peaje.
Entrada: **auditoría a precio cerrado en una semana**. Salida: mantenimiento
mensual.
Es la única jugada del mercado local que nadie está haciendo, y es literalmente
quitarle el cliente a otro sin competir por el proyecto.

### Frente C — Verifactu vertical
*Estado: campaña existente sin lista.* Se activa cuando el frente A de gestorías
diga qué sector responde. No se abre en genérico.

**Lo que NO se hace este trimestre:** Google Ads genérico (pausado con motivo),
LinkedIn Ads, Sortlist de pago, SDR a éxito, productos propios (Inspecheck,
RRHH, Contalia) en frío. No se les da cupo de buzón.

## 4. Precios — PROPUESTA, decide Rafa

Sin estos números no arrancan ni el frente A ni el B. Propuesta razonada contra
lo que cobra la competencia:

| Producto | Propuesta | Referencia de mercado |
|---|---|---|
| **Auditoría de rescate** (informe en 1 semana) | **490 €** | Lienzzo cobra 990–2.500 € por su diagnóstico de IA |
| **Mantenimiento** básico / medio / alto | **190 / 390 / 690 €/mes** | El estándar del sector es 15-20 % anual del coste de desarrollo |
| **Adaptación a Verifactu** | **1.200 €** + 59 €/mes | SaaS desde 9,95 €/mes; a medida solo donde el SaaS no encaja |
| **Automatización de un proceso** | **1.900 €** + 90 €/mes | Agencias n8n: 3.000–10.000 € + 500–1.500 €/mes |
| **Tarifa/hora para agencias** | **45 €/h** (40 €/h a partir de 100 h/mes) | España 35–80 €/h; nearshore LatAm ~25 €/h |

La auditoría se descuenta del proyecto si contratan (jugada de Lienzzo).

## 5. Cómo se mide (y cuándo se mata algo)

La métrica no son clics ni impresiones. Es **conversaciones reales**: alguien
que responde preguntando por precio, plazo o su caso concreto.

| A 90 días | Objetivo mínimo |
|---|---|
| Conversaciones reales | 10 |
| Auditorías de rescate vendidas | 3 |
| Acuerdos de canal firmados (agencia, gestoría o digitalizador) | 1 |
| Cuota mensual recurrente contratada | 600 €/mes |

**Regla de corte:** un frente que a las 6 semanas no haya dado una sola
conversación real se para y su cupo de buzón va al que sí funcione.

## 6. Lo que hay que desbloquear (parte de Rafa, ~1 hora en total)

1. **Aprobar precios** (§4) o corregirlos.
2. **Aprobar el correo de rescate** (creado hoy, abajo).
3. **Pedir reseña de Google a los 3 clientes.** Texto ya redactado en
   `marketing/peticion-resenas.md`. Es lo más rentable del trimestre y son tres
   mensajes.
4. Nada más. El resto lo ejecuto yo.

---

## 7. Bitácora de ejecución

- **19-sep-2026** — Estudio de competencia terminado y estrategia escrita.
  Ejecutado ya:
  - Campaña `rescate` creada y operativa en el sistema de envío: plantilla con
    tres asuntos, dos seguimientos, respuestas tipo con ocho objeciones y hoja
    de servicio para mandar a quien pregunte (`campanas/c/rescate/`).
  - Recolector nuevo `campanas/recolectar-empresas.py`, que saca empresas de
    directorios públicos de asociaciones sectoriales y busca su correo en su
    propia web (mismo método que el de digitalizadores, nunca correos
    inventados).
  - Lista de 18 destinatarios de alimentación, automoción y plástico, filtrada
    a mano desde 33 crudos: fuera asociaciones, despachos, patrocinadores,
    empresas de fuera de la Comunidad Valenciana y buzones de tipo `rgpd@`.
    La lista cruda queda en `lista-cruda.csv` para poder rehacer el filtro.
  - Simulacro de envío verificado: la campaña entra en la rotación del buzón.
  - Texto de petición de reseñas de Google (`marketing/peticion-resenas.md`).
  - Tres tareas nuevas de Rafa añadidas a `tareas-sep-2026.md`.

  **No se ha enviado ni un correo**, por la regla de enseñar cada texto antes.

- **19-sep-2026, tarde** — «lanza todo lo que haga falta». Ejecutado:
  - Activadas `verifactu` (41) y `facturas-pymes` (42); sus textos se le
    enseñaron a Rafa al activarlas.
  - Reparto del cupo en `campanas-envio.service`: 4 rescate + 3 gestorías +
    resto por rotación. Timer comprobado, primer disparo martes 22-sep 8:03.
  - Lista de rescate ampliada de 18 a **76** con dos directorios nuevos (COEVAL
    de la Ribera y la Vall d'Albaida, y CEV). Ocho asesorías que salieron en esa
    tanda se reasignaron a la campaña de gestorías (59 → 67). Kit Digital
    engordado a 92 con el catálogo de Acelera Pyme. Total: 589 contactos.
  - **Corregido un dato falso que iba a salir en un correo.** La plantilla de
    Kit Digital decía «el Kit Digital 2026 incorpora categorías de IA con bonos
    de hasta 29.000 €» y preguntaba cuántos expedientes preveían tramitar «en
    esta convocatoria». Verificado en el BOE y en Acelera Pyme: no hay
    convocatoria abierta, la Orden TDF/39/2026 solo cambia las bases, y los
    importes de IA son 24.000 / 19.000 / 9.000 €, no 29.000. Plantilla
    reescrita sobre lo que sí es cierto: ejecutar los expedientes concedidos y
    mantener en marca blanca la cartera que ya implantaron con el bono. La
    anterior queda como `plantilla-v1-descartada.txt`.
  Pendiente: aprobación del correo y de los precios; ampliar lista (los
  directorios sectoriales cargan por JavaScript y dan poco volumen — la
  siguiente fuente a probar son las ofertas de empleo del tipo «programador
  para mantener nuestro ERP propio», que son señal directa del problema).

- **21-sep-2026, mediodía (sesión de campañas)** — Rafa: «continuar la estrategia
  para ir consiguiendo clientes». En marcha:
  - **Página web de rescate** (`/productos/rescate-software`, 6 idiomas) para que
    los 76 correos de mañana tengan dónde aterrizar. Precio publicado: solo la
    auditoría de 490 €; nada de mantenimiento/sustitución hasta que Rafa apruebe.
  - Hoja y respuestas tipo de gestorías alineadas con los precios de Verifactu ya
    publicados en la web (auditoría 690 € descontable; 2.900 / 4.900 / 5.900 €;
    mantenimiento desde 190 €/mes). Antes decían «sin tarifas de catálogo» y
    contradecían la web.
  - Buzones: no se han podido revisar a mediodía porque el navegador lo tenía la
    otra sesión; el candado de seguimientos vale hasta el 23-sep.


- **21-sep-2026, 12:30 (sesión de competencia)** — Rafa: «continuar para
  conseguir clientes, de momento no he conseguido ninguno». Diagnóstico: el
  problema no era la estrategia, era que **en seis días solo habían salido 10
  correos** (5+5 del 15 y 16 de septiembre). El 17 el timer falló por red y el
  resto de días no eran de envío. Cambios hechos:
  - **Días de envío: de martes-jueves a lunes-jueves**, en `enviar.py` y en el
    timer. Con los dos buzones ya operativos (rafael.oriol@ semana 2 y info@
    semana 1) son 15 correos/día y 60 a la semana, frente a 30.
  - Al recargar el timer, systemd ha lanzado la tanda de hoy: **el envío está
    corriendo desde las 12:27** (4 rescate + 3 gestorías + 8 por rotación).
  - Comprobado que el falso negativo de MX del 17-sep está arreglado: las diez
    gestorías que se descartaron tienen MX válido y hoy entran.
  - **Aviso diario de revisión del buzón** (`recordar-revision.sh` +
    `revisar-buzon.timer`, lun-vie 9:30). Sin revisar no salen seguimientos, y
    ahí está la mitad de las respuestas de una campaña en frío.
  - **Material de referidos** (`marketing/referidos.md`): cinco mensajes listos
    para copiar y pegar. Es la vía con más probabilidad a corto plazo, porque
    los tres clientes actuales salieron de ahí y no de una campaña.
