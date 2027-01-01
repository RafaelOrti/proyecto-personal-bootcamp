"""Contrato del proyecto con su mantenimiento, desde las cláusulas de empresa.yaml."""
import datetime as dt

from . import plantillas as P
from .base import ARCHIVO, avisar, emisor, empresa_yaml, euros, fecha, html_a_pdf, leer, reglas
from .mantenimiento import plan_de
from .nube import subir


def contrato(num):
    p = next((x for x in leer("presupuestos") if x["numero"] == num), None)
    if not p:
        raise SystemExit(f"No existe el presupuesto {num}")
    if p["estado"] == "pendiente-ceo":
        raise SystemExit(f"{num} está pendiente de aprobación del CEO")
    em, cli, m = emisor(), p["cliente"], empresa_yaml()["mantenimiento"]
    plan = plan_de(p)
    pagos = [(x["texto"], euros(p["precio"] * x["parte"])) for x in reglas()["pagos"]]
    clausulas = "".join(f"<li>{P.e(c)}</li>" for c in m["contrato"] if "comisión" not in c)
    cuerpo = f"""<p class="meta">Contrato asociado al presupuesto {P.e(num)} · {fecha(dt.date.today())}</p>
<div class="caja"><b>Proveedor</b>: {P.e(em['nombre'])} {P.e(em.get('nif', ''))}<br>
<b>Cliente</b>: {P.e(cli['nombre'])} {P.e(cli.get('nif', ''))}</div>
<h2>1. Objeto</h2><p>Desarrollo de «{P.e(p['proyecto'])}» según el presupuesto {P.e(num)}, y su mantenimiento posterior.</p>
<h2>2. Precio y pagos</h2>{P.tabla(['Pago', 'Importe (sin IVA)'], pagos, numericas=(1,), total=('Total', euros(p['precio'])))}
<h2>3. Mantenimiento: plan {P.e(p['plan'])}</h2>
{P.tabla(['', ''], [(k, plan[k]) for k in ('Cuota', 'Horas incluidas al mes', 'Máximo por semana', 'Máximo por día', 'Horario de soporte', 'Respuesta a una consulta', 'Incidencia grave (no funciona)', 'Hora extra', 'Copias de seguridad', 'Permanencia')])}
<h2>4. Incluye</h2><ul>{''.join('<li>' + P.e(x) + '</li>' for x in m['incluye'])}</ul>
<h2>5. No incluye</h2><ul>{''.join('<li>' + P.e(x) + '</li>' for x in m['excluye'])}</ul>
<h2>6. Condiciones</h2><ol>{clausulas}</ol>
<table style="margin-top:40px"><tr><td style="width:50%;height:90px;vertical-align:bottom">Por el proveedor</td>
<td style="vertical-align:bottom">Por el cliente</td></tr></table>"""
    pdf = html_a_pdf(P.documento("Contrato de desarrollo y mantenimiento", em, cuerpo),
                     ARCHIVO / "clientes" / cli["nombre"] / f"contrato-{num}.pdf")
    subir(silencioso=True)
    avisar(f"📄 Contrato de {cli['nombre']} ({num}) listo para firmar.")
    print(f"  {pdf}")
    return pdf
