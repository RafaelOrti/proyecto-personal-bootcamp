"""Facturas y cobros.

Cada hito del presupuesto genera su factura sola (empresa.yaml → automatizacion.pagos); el último
hito arranca el mantenimiento y el día 1 de cada mes salen las cuotas. Los cobros se revisan
cada día: a los 7 y 15 días se prepara el recordatorio (borrador: ningún correo sale sin que una
persona lo vea), a los 30 se avisa al CEO para llamar y a los 60 toca cortar el servicio.

Mientras la facturación legal la haga otro programa (fases 0-1: la SL de Antonio; Veri*factu
obliga a un programa que lo cumpla), `facturacion.modo: borrador` marca los PDF como borrador
para pasarlos a ese programa.
"""
import datetime as dt

from . import plantillas as P
from .base import (ARCHIVO, avisar, config, emisor, empresa_yaml, reglas, euros, fecha, guardar,
                   html_a_pdf, leer, siguiente_numero)
from .nube import subir

UE = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT",
      "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}


def iva_para(cliente):
    pais = (cliente.get("pais") or "ES").upper()
    if pais == "ES":
        return reglas()["iva"], ""
    if pais in UE:
        return 0.0, "Operación con inversión del sujeto pasivo (art. 196 Directiva 2006/112/CE)."
    return 0.0, "Operación no sujeta al IVA español (servicio prestado fuera de la UE)."


def del_equipo(nombre):
    """El 30 % es de los comerciales a comisión; quien cobra retribución (Miguel, Paula…) no se lleva comisión."""
    return any(nombre in t for t in reglas()["liquidacion"]["sueldos_por_fase"].values())


def cuota_plan(nombre):
    planes = empresa_yaml()["mantenimiento"]["planes"]
    i = planes["columnas"].index(nombre)
    texto = next(f["valores"][i] for f in planes["filas"] if f["que"] == "Cuota")
    return float(texto.split()[0].replace(".", ""))


def emitir(cliente, concepto, base, presupuesto=None, comercial=None, comisionable=False):
    filas = leer("facturas")
    num = siguiente_numero(filas, reglas()["prefijos"]["factura"], 4)
    hoy = dt.date.today()
    vence = hoy + dt.timedelta(days=reglas()["vence_dias"])
    tipo, nota = iva_para(cliente)
    iva = round(base * tipo, 2)
    total = round(base + iva, 2)
    em = emisor()
    borrador = (config().get("facturacion") or {}).get("modo", "borrador") == "borrador"
    pago = f"Transferencia a {em['iban']}" if em.get("iban") else "Transferencia bancaria"
    cuerpo = f"""
<p class="meta"><b>Factura {P.e(num)}</b> · Fecha: {fecha(hoy)} · Vence: {fecha(vence)}</p>
<div class="caja"><b>{P.e(cliente['nombre'])}</b><br>{P.e(cliente.get('nif', ''))}<br>{P.e(cliente.get('direccion', ''))}</div>
{P.tabla(['Concepto', 'Importe'], [(concepto, euros(base))], numericas=(1,))}
{P.tabla(['', ''], [('Base imponible', euros(base)), (f'IVA {int(tipo * 100)} %', euros(iva))], numericas=(1,),
         total=('Total', euros(total)))}
{('<p class="meta">' + P.e(nota) + '</p>') if nota else ''}
<p>Forma de pago: {P.e(pago)} · Referencia: {P.e(num)}</p>
<footer>{P.e(em['nombre'])} · {P.e(em.get('nif', ''))}</footer>"""
    pdf = html_a_pdf(P.documento("Factura", em, cuerpo, borrador=borrador),
                     ARCHIVO / "facturas" / str(hoy.year) / f"{num}.pdf")
    filas.append({"numero": num, "fecha": hoy.isoformat(), "vence": vence.isoformat(), "cliente": cliente,
                  "concepto": concepto, "base": base, "iva": iva, "total": total, "presupuesto": presupuesto,
                  "comercial": comercial, "comision": round(base * reglas()["comision"], 2) if comisionable and comercial and not del_equipo(comercial) else 0,
                  "cobrada": None, "avisos": []})
    guardar("facturas", filas)
    print(f"  {num} · {cliente['nombre']} · {concepto} · {euros(total)} → {pdf}")
    return num, total


def hito(num_pres, cual):
    presus = leer("presupuestos")
    p = next((x for x in presus if x["numero"] == num_pres), None)
    if not p:
        raise SystemExit(f"No existe el presupuesto {num_pres}")
    if cual in p["hitos_facturados"]:
        raise SystemExit(f"El hito «{cual}» de {num_pres} ya está facturado")
    paso = next((x for x in reglas()["pagos"] if x["hito"] == cual), None)
    if not paso:
        raise SystemExit(f"El hito «{cual}» no está en empresa.yaml → automatizacion.pagos")
    texto, parte = paso["texto"], paso["parte"]
    f, total = emitir(p["cliente"], f"{p['proyecto']} · {texto}", round(p["precio"] * parte, 2), num_pres,
                      p.get("comercial"), comisionable=True)
    p["hitos_facturados"].append(cual)
    if cual == reglas()["pagos"][0]["hito"]:
        p["estado"] = "firmado"
        leads = leer("leads")
        for l in leads:
            if l.get("presupuesto") == num_pres:
                l["estado"] = "firmado"
        guardar("leads", leads)
        (ARCHIVO / "clientes" / p["cliente"]["nombre"]).mkdir(parents=True, exist_ok=True)
    if cual == reglas()["pagos"][-1]["hito"]:
        p["estado"] = "entregado"
        p["mantenimiento_desde"] = dt.date.today().replace(day=1).isoformat()
    guardar("presupuestos", presus)
    en_drive = subir(silencioso=True)
    avisar(f"🧾 {f}: {p['cliente']['nombre']} · {texto} · {euros(total)}." + (" En Drive." if en_drive else ""))


def cuotas():
    """Día 1: una factura por cada mantenimiento activo. Idempotente: no repite el mes."""
    mes = dt.date.today().strftime("%Y-%m")
    presus = leer("presupuestos")
    hechas = []
    for p in presus:
        if p.get("estado") != "entregado" or p.get("baja_mantenimiento"):
            continue
        if mes in p.setdefault("cuotas_facturadas", []):
            continue
        f, total = emitir(p["cliente"], f"Mantenimiento plan {p['plan']} · {mes}", p.get("cuota") or cuota_plan(p["plan"]), p["numero"])
        p["cuotas_facturadas"].append(mes)
        hechas.append(f"{f} {p['cliente']['nombre']} {euros(total)}")
    guardar("presupuestos", presus)
    if hechas:
        subir(silencioso=True)
        avisar(f"🧾 Cuotas de {mes}: " + " · ".join(hechas))
    else:
        print("  No hay cuotas que facturar este mes.")


def marcar_cobrada(num, dia=None):
    filas = leer("facturas")
    for f in filas:
        if f["numero"] == num:
            f["cobrada"] = dia or dt.date.today().isoformat()
            guardar("facturas", filas)
            extra = f" · comisión de {f['comercial']}: {euros(f['comision'])}" if f.get("comision") else ""
            avisar(f"💶 Cobrada {num} ({f['cliente']['nombre']}, {euros(f['total'])}){extra}")
            return
    raise SystemExit(f"No existe la factura {num}")


CORREO = """Asunto: Factura {num} pendiente de pago

Hola {nombre}:

Te escribimos por la factura {num} del {fecha_f}, de {total}, que vencía el {vence_f}. {cuerpo}

Puedes pagarla por transferencia indicando la referencia {num}. Si ya la habéis pagado, ignora este mensaje.

Un saludo,
{firma}
"""


def revisar_cobros():
    """Cada día: decide qué toca con cada factura sin cobrar y lo deja preparado."""
    hoy = dt.date.today()
    filas = leer("facturas")
    em = emisor()
    resumen = []
    textos = {"corte": "🔴 toca cortar el servicio (lo decide el CEO)", "llamada": "🟠 el CEO llama al cliente",
              "recordatorio-2": "segundo recordatorio preparado", "recordatorio-1": "recordatorio preparado"}
    pasos = [(x["dias"], x["paso"], textos.get(x["paso"], x["paso"]))
             for x in sorted(reglas()["cobros"], key=lambda x: -x["dias"])]
    for f in filas:
        if f["cobrada"]:
            continue
        dias = (hoy - dt.date.fromisoformat(f["fecha"])).days
        for umbral, clave, texto in pasos:
            if dias >= umbral:
                if clave not in f["avisos"]:
                    f["avisos"].append(clave)
                    if clave.startswith("recordatorio"):
                        cuerpo = ("Seguramente se ha pasado por alto." if clave.endswith("1")
                                  else "Es el segundo aviso; te agradeceríamos el pago en los próximos días.")
                        d = ARCHIVO / "correos" / "borradores" / f"{f['numero']}-{clave}.txt"
                        d.parent.mkdir(parents=True, exist_ok=True)
                        d.write_text(CORREO.format(
                            num=f["numero"], nombre=f["cliente"]["nombre"], total=euros(f["total"]),
                            fecha_f=fecha(dt.date.fromisoformat(f["fecha"])),
                            vence_f=fecha(dt.date.fromisoformat(f["vence"])), cuerpo=cuerpo,
                            firma=em["nombre"]), encoding="utf-8")
                    resumen.append(f"{f['numero']} {f['cliente']['nombre']} ({euros(f['total'])}, {dias} días): {texto}")
                break
    guardar("facturas", filas)
    pendiente = [f for f in filas if not f["cobrada"]]
    print(f"  Sin cobrar: {len(pendiente)} facturas · {euros(sum(f['total'] for f in pendiente))}")
    for f in pendiente:
        print(f"   - {f['numero']} {f['cliente']['nombre']} {euros(f['total'])} · vence {f['vence']}")
    if resumen:
        subir(silencioso=True)
        avisar("Cobros de hoy:\n" + "\n".join(resumen) + "\nBorradores en archivo/correos/borradores/")
