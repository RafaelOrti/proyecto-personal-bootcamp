"""Presupuesto: de las tareas con horas sale el precio, los pagos y el plan de mantenimiento.

Todos los números salen de empresa.yaml → automatizacion: colchón, precio mínimo = coste ÷
(1 − comisión − margen), suelo, redondeo, pagos y plan según importe. Si el comercial propone un precio
por debajo del mínimo, el presupuesto queda pendiente del CEO; si no, sale solo.
"""
import datetime as dt
import math

import yaml

from . import plantillas as P
from .base import (ARCHIVO, avisar, emisor, empresa_activa, empresa_yaml, reglas, euros, fecha, guardar, html_a_pdf,
                   leer, punto_medio, siguiente_numero)
from .nube import subir


def costes_hora():
    refs = {c["concepto"]: c["valor"] for c in empresa_activa()["costes_referencia"]}
    return {perfil: punto_medio(refs[concepto]) for perfil, concepto in reglas()["perfiles"].items()}


def plan_para(precio):
    for tramo in reglas()["mantenimiento_por_importe"]:
        if tramo.get("hasta") is None or precio <= tramo["hasta"]:
            return tramo["plan"]


def calcular(datos):
    r = reglas()
    tarifas = costes_hora()
    horas = {p: 0.0 for p in tarifas}
    defecto = next(iter(tarifas))
    for t in datos["tareas"]:
        horas[t.get("perfil", defecto)] += float(t["horas"])
    mano = sum(horas[p] * tarifas[p] for p in horas)
    extras = datos.get("extras") or {}
    otros = sum(float(extras.get(k, 0)) for k in ("ia", "servidores", "licencias"))
    coste = mano * (1 + r["colchon"]) + otros
    minimo = coste / (1 - r["comision"] - r["margen"])
    propuesto = datos.get("precio")
    red = r.get("redondeo", 1)
    precio = math.ceil(max(minimo, r["precio_minimo"], propuesto or 0) / red) * red
    necesita_ceo = bool(propuesto) and propuesto < minimo
    if necesita_ceo:
        precio = math.ceil(propuesto / red) * red
    comision = precio * r["comision"]
    margen = precio - comision - coste
    return {
        "horas": horas, "tarifas": tarifas, "mano_obra": round(mano, 2), "colchon": round(mano * r["colchon"], 2),
        "otros": otros, "coste": round(coste, 2), "minimo": round(minimo, 2), "precio": precio,
        "comision": round(comision, 2), "margen": round(margen, 2), "margen_pct": round(margen / precio * 100, 1),
        "pagos": [(p["texto"], round(precio * p["parte"], 2)) for p in r["pagos"]], "plan": plan_para(precio),
        "necesita_ceo": necesita_ceo,
    }


def plan_mantenimiento(nombre):
    m = empresa_yaml()["mantenimiento"]["planes"]
    i = m["columnas"].index(nombre)
    return [(f["que"], f["valores"][i]) for f in m["filas"]
            if f["que"] in ("Cuota", "Horas incluidas al mes", "Respuesta a una consulta",
                            "Incidencia grave (no funciona)", "Copias de seguridad", "Permanencia")]


def html_cliente(num, datos, c):
    cli = datos["cliente"]
    hoy = dt.date.today()
    filas = [(t["tarea"],) for t in datos["tareas"]]
    cuerpo = f"""
<p class="meta"><b>{P.e(num)}</b> · {fecha(hoy)} · válido 30 días<br>
Para: <b>{P.e(cli['nombre'])}</b>{(' · ' + P.e(cli['nif'])) if cli.get('nif') else ''}</p>
<h2>{P.e(datos['proyecto'])}</h2>
{('<p>' + P.e(datos['descripcion']) + '</p>') if datos.get('descripcion') else ''}
<h2>Qué incluye</h2>{P.tabla(['Trabajo'], filas)}
{('<div class="caja">Plazo de entrega: <b>' + P.e(datos['plazo_semanas']) + ' semanas</b> desde la firma y el primer pago.</div>') if datos.get('plazo_semanas') else ''}
<h2>Precio</h2>
{P.tabla(['Pago', 'Importe (sin IVA)'], [(n, euros(v)) for n, v in c['pagos']], numericas=(1,),
         total=('Total del proyecto', euros(c['precio'])))}
<p class="meta">A los importes se les suma el IVA que corresponda.</p>
<h2>Mantenimiento recomendado: plan {P.e(c['plan'])}</h2>
{P.tabla(['', ''], plan_mantenimiento(c['plan']))}
<footer>Presupuesto preparado por {P.e(emisor()['nombre'])}. Al aceptarlo se firma el contrato con el plan de mantenimiento.</footer>
"""
    return P.documento("Presupuesto", emisor(), cuerpo)


def resumen_interno(num, datos, c):
    r = reglas()
    estado = "PENDIENTE DEL CEO (precio por debajo del mínimo)" if c["necesita_ceo"] else "listo para enviar"
    pct = lambda x: f"{x * 100:.0f} %"
    horas = "\n".join(f"| Horas {p} × {c['tarifas'][p]:.0f} €/h | {c['horas'][p]:.0f} h |" for p in c["tarifas"])
    return f"""# {num} · {datos['proyecto']} · {datos['cliente']['nombre']}

Estado: **{estado}**

| Concepto | Importe |
|---|---|
{horas}
| Mano de obra | {euros(c['mano_obra'])} |
| + {pct(r['colchon'])} de colchón | {euros(c['colchon'])} |
| + IA, servidores y licencias | {euros(c['otros'])} |
| **Coste total** | **{euros(c['coste'])}** |
| Precio mínimo (coste ÷ {str(round(1 - r['comision'] - r['margen'], 2)).replace('.', ',')}) | {euros(c['minimo'])} |
| **Precio final (sin IVA)** | **{euros(c['precio'])}** |
| → {pct(r['comision'])} comercial ({datos.get('comercial', 'sin comercial')}) | {euros(c['comision'])} |
| → coste | {euros(c['coste'])} |
| → margen de la empresa | {euros(c['margen'])} ({c['margen_pct']} %) |

Mantenimiento: plan {c['plan']}.
"""


def crear(ruta_entrada):
    datos = yaml.safe_load(open(ruta_entrada, encoding="utf-8"))
    c = calcular(datos)
    filas = leer("presupuestos")
    num = siguiente_numero(filas, reglas()["prefijos"]["presupuesto"], 3)
    carpeta = ARCHIVO / "presupuestos" / num
    pdf = html_a_pdf(html_cliente(num, datos, c), carpeta / f"{num}.pdf")
    (carpeta / "interno.md").write_text(resumen_interno(num, datos, c), encoding="utf-8")
    (carpeta / "entrada.yaml").write_text(yaml.safe_dump(datos, allow_unicode=True, sort_keys=False),
                                          encoding="utf-8")
    filas.append({
        "numero": num, "fecha": dt.date.today().isoformat(), "cliente": datos["cliente"],
        "proyecto": datos["proyecto"], "comercial": datos.get("comercial"), "precio": c["precio"],
        "coste": c["coste"], "margen_pct": c["margen_pct"], "plan": c["plan"],
        "estado": "pendiente-ceo" if c["necesita_ceo"] else "enviable", "hitos_facturados": [],
    })
    guardar("presupuestos", filas)
    from .crm import enlazar_presupuesto
    enlazar_presupuesto(datos["cliente"]["nombre"], num)
    en_drive = subir(silencioso=True)
    print(resumen_interno(num, datos, c))
    print(f"PDF para el cliente: {pdf}")
    if c["necesita_ceo"]:
        avisar(f"🟠 {num} ({datos['cliente']['nombre']}, {euros(c['precio'])}) necesita tu aprobación: "
               f"margen {c['margen_pct']} %. Aprobar: ./empresa aprobar {num}")
    else:
        avisar(f"🟢 {num} listo: {datos['proyecto']} para {datos['cliente']['nombre']}, {euros(c['precio'])} "
               f"(margen {c['margen_pct']} %)." + (" Ya está en Drive." if en_drive else ""))
    return num


def cambiar_estado(num, estado):
    filas = leer("presupuestos")
    for f in filas:
        if f["numero"] == num:
            f["estado"] = estado
            guardar("presupuestos", filas)
            avisar(f"{num} → {estado}")
            return f
    raise SystemExit(f"No existe el presupuesto {num}")
