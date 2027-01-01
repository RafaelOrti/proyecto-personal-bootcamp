# CODEINTIME LLC — ficha de la compañía

Datos extraídos de los documentos originales (SS-4 firmado, carta CP 575 del IRS y Operating Agreement
firmado), verificados el 23-sep-2026.

## Identificación

| Dato | Valor |
|---|---|
| Denominación legal | **CODEINTIME LLC** |
| Estado de constitución | **Wyoming** (Wyoming Limited Liability Company Act, Título 17 cap. 29) |
| Fecha de constitución | **8 de julio de 2025** (presentación de los Articles of Organization) |
| EIN | **61-2272641** |
| Acreditación del EIN | Carta **CP 575 G** del IRS (Cincinnati OH), de 30 de julio de 2025 |
| *Name control* ante el IRS | CODE |
| Clasificación federal | Foreign-Owned U.S. Disregarded Entity, **1 miembro** |
| Miembro único / responsible party | Rafael Oriol Ortí Carrió, declarado **FOREIGN** (sin SSN ni ITIN) |
| Dirección | 407 Lincoln Road, Suite 708 — Miami Beach, FL 33139 (Miami-Dade County) |
| Cierre del ejercicio | Diciembre |
| Actividad declarada | Software development |
| Empleados previstos (SS-4, línea 13) | **0** |
| Gestora que tramitó el EIN | Andrea Donoso (designee del SS-4), Albuquerque NM |

Ojo con un detalle del manual: la dirección de la compañía es de Florida, pero la compañía **es de
Wyoming**. El calendario estatal que aplica es el de Wyoming, no el de Florida.

## Documentos que tenemos

| Documento | Dónde está |
|---|---|
| SS-4 firmado (solicitud de EIN) | `~/Downloads/SS-4 SOLICITUD EIN.pdf` |
| Carta CP 575 del IRS | `~/Downloads/Codeintime LLC___EIN.pdf` |
| Operating Agreement firmado | `~/Downloads/OP AG WYOMING_signed.pdf` |
| Extractos bancarios (csv) | `~/Downloads/codeintime-llc-transactions-*.csv` |

## Documentos que faltan en el expediente

El manual llama a esto "el expediente mínimo" y pide tenerlo todo bajo control propio, no en el área
privada de quien constituyó la compañía:

- **Articles of Organization** sellados por el Estado de Wyoming.
- **Datos del agente registrado** en Wyoming: quién es, hasta cuándo está pagado, a qué dirección
  llega la correspondencia oficial.
- **Certificado de good standing** actualizado (lo piden bancos, plataformas y algunos clientes).
- Justificante del **annual report de Wyoming** presentado en 2026.
- Resoluciones internas de apertura de cuentas.

Lo sensato es reunir todo eso en esta misma carpeta y pedir a quien constituyó la compañía lo que no
esté.

## Calendario que aplica a esta compañía

| Fecha | Obligación |
|---|---|
| **1 de julio** de cada año | **Annual report de Wyoming** + license tax (mínimo 60 $, o el 0,02 % de los activos situados en Wyoming si fuera mayor). Vence el primer día del mes de aniversario. |
| **15 de abril** de cada año | Formulario **5472 + 1120 pro forma** ante el IRS, con los movimientos del año anterior. Obligatorio aunque no se facture. Multa de hasta 25.000 $. |
| Cada trimestre | Conciliación de extractos, clasificación de gastos, archivo de facturas y contratos. |
| Enero | Cierre: reunir extractos y determinar los activos a 31 de diciembre. |

**Aviso**: Wyoming no cobra recargo por retraso, pero **a los 60 días del vencimiento disuelve
administrativamente la compañía**. El primer annual report de Codeintime venció el **1 de julio de
2026**, con lo que el plazo de gracia terminó a principios de septiembre. Hay que confirmar que se
presentó; si no, se reactiva desde `wyobiz.wyo.gov` con el trámite de *Reinstatement*.

Consulta del estado y del good standing: `https://wyobiz.wyo.gov/Business/FilingSearch.aspx`
(buscar por "CODEINTIME"). El sitio bloquea consultas automatizadas, hay que entrar a mano.

## BOI / FinCEN: ya no aplica

La declaración de beneficiarios reales de la Corporate Transparency Act **ya no obliga a Codeintime**.
FinCEN aprobó el 11 de agosto de 2026 la norma definitiva (en vigor desde el 14 de agosto de 2026) que
deja la obligación únicamente para entidades constituidas fuera de EEUU y registradas allí. Las
sociedades creadas en EEUU, como esta, quedan exentas de forma permanente.
