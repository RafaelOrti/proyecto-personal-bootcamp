# Estructura societaria y fiscal

Es el esquema que usan la mayoría de los emprendedores en España que montan varias empresas:
**una holding arriba y una SL por cada negocio**. Todo es legal, todo se declara, y se paga
lo mínimo que permite la ley.

## El esquema

```
Rafa 50 %  ·  Paula 50 %
        │
   Holding SL  (administradora: Paula)
        │ 60 %
   ┌────┴────────────┬──────────────────┐
Empresa 1 SL     Empresa 2 SL      Empresa 3 SL …
(+ CEO 15 %, bolsa 10 %, reserva 15 %)
```

## Dónde está el ahorro (legal)

| Palanca | Qué hace | Base legal |
|---|---|---|
| **Holding** | Los dividendos y las plusvalías que la holding recibe de sus empresas tributan solo sobre el 5 %. El dinero sube a la holding prácticamente entero y se reinvierte en la siguiente empresa sin pasar por el IRPF de los socios. | Art. 21 LIS |
| **Tipo reducido de microempresa** | Las empresas que facturan menos de 1 millón pagan menos del 25 % general en el impuesto de sociedades, y el tipo baja cada año hasta 2027. | Ley 7/2024 |
| **Reserva de capitalización** | Dejar el beneficio dentro de la empresa reduce la base del impuesto. | Art. 25 LIS |
| **Reserva de nivelación** | Reduce la base de hoy para compensar posibles pérdidas futuras. | Art. 105 LIS |
| **Patent box** | Las rentas de un software propio registrado (CRM, Portal Doc) tributan con una reducción del 60 %. | Art. 23 LIS |
| **Deducción por innovación tecnológica** | Parte del gasto de desarrollar producto propio se descuenta de la cuota. | Art. 35 LIS |
| **Sueldo justo, resto en la sociedad** | Los socios cobran solo lo que necesitan. Lo demás se queda en la sociedad, que tributa mucho menos que el tramo alto del IRPF. | — |
| **Empresa emergente** | Las empresas de producto innovador certificadas por ENISA pagan un 15 % durante 4 años. Útil para empresas futuras de la fábrica con producto propio. | Ley 28/2022 |

## IVA

| Cliente | Factura |
|---|---|
| Empresa en España | 21 % de IVA. Se ingresa la diferencia con el IVA soportado cada trimestre (modelo 303). |
| Empresa en otro país de la UE | Sin IVA, inversión del sujeto pasivo (modelo 349). |
| Empresa fuera de la UE | Sin IVA español. |

El IVA no es un coste: la empresa lo cobra y lo entrega a Hacienda. Lo que importa es que
cada factura recibida de proveedores lleve su IVA para poder descontarlo.

## La LLC: paga al equipo

El circuito es **cliente → SL → LLC → equipo**:

- La SL cobra al cliente con IVA y se queda con su margen y su impuesto de sociedades.
- La LLC hace el desarrollo y factura a la SL ese trabajo a precio de mercado, sin IVA español (la
  SL lo autorrepercute por inversión del sujeto pasivo y no le cuesta nada).
- La LLC paga a Rafa, Paula, Christian, Miguel y los programadores por Mercury o Revolut Business.
  Quien no es dueño de la LLC le factura como autónomo en España.
- El CEO cobra su nómina desde la SL.

Reglas para que sea legal:

1. La LLC factura solo trabajo real; nunca se pasa el beneficio de la SL a la LLC (eso sería una
   sociedad pantalla).
2. Contrato de servicios entre la SL y la LLC, y documentación de operaciones vinculadas cada año.
3. El beneficio de la LLC tributa en el IRPF de sus dueños (atribución de rentas). No es un ahorro:
   es la forma de pagar al equipo.

## Cómo se llega desde hoy

| Fase | Situación |
|---|---|
| 0-1 | La actividad empieza dentro de la SL de Antonio con un contrato de cuentas en participación. La partícipe es la **holding**, no Rafa ni Paula como personas, y el dinero entra directamente en la sociedad. |
| 2 | Con ≈15.000 €/mes facturados se constituye **Empresa 1 SL**, propiedad de la holding, y los clientes pasan a ella. |
| 3+ | Cada empresa nueva es otra SL de la holding, con su CEO y sus porcentajes. |

## Rafa no firma

- Los socios de una SL no figuran públicamente en el Registro Mercantil; solo los
  administradores.
- Paula es la administradora de la holding. Cada empresa tiene como administrador a su CEO o a
  la propia holding, representada por Paula.
- Rafa es socio al 50 % y decide en la junta, pero no firma, no opera cuentas y no aparece
  como administrador.

## Qué revisa el asesor antes de constituir

1. Constitución de la holding y estatutos (mayorías, entrada y salida de socios).
2. Contrato de cuentas en participación entre la SL de Antonio y la holding.
3. Tipo de sociedades aplicable a Empresa 1 en su primer año.
4. Pacto de socios de cada empresa con el CEO: consolidación en 4 años, salida buena y mala.
5. Encaje de la LLC con el IRPF de Rafa (atribución de rentas y modelo 720 si procede).
