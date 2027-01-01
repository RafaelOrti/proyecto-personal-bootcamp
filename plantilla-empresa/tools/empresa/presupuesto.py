"""Presupuesto: de las tareas con horas sale el precio, los pagos y el plan de mantenimiento.

Todos los números salen de empresa.yaml → automatizacion: colchón, precio mínimo = coste ÷
(1 − comisión − margen), suelo, redondeo, pagos, plazo y plan según importe, y la comparación con los
precios de mercado. Si el comercial propone un precio por debajo del mínimo, sale igual y solo se avisa.
"""
import datetime as dt
import math
import re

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


def rango(texto):
    """«45 – 75 €/h» → (45.0, 75.0)"""
    nums = [float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d[\d.,]*", texto)]
    return nums[0], nums[-1]


def cuota(plan):
    return dict(plan_mantenimiento(plan))["Cuota"]


def mercado(horas_total, precio, plan):
    """Dónde cae el precio frente al mercado español (empresa.yaml → automatizacion.mercado)."""
    m = reglas().get("mercado")
    if not m:
        return None
    d_min, d_max = rango(m["desarrollo"])
    a_min, a_max = rango(m["mantenimiento_anual"])
    nuestra = rango(cuota(plan))[0] * 12
    return {"desarrollo": m["desarrollo"], "desarrollo_min": round(horas_total * d_min), "desarrollo_max": round(horas_total * d_max),
            "mantenimiento": m["mantenimiento_anual"], "mant_min": round(precio * a_min / 100), "mant_max": round(precio * a_max / 100),
            "mant_nuestra": nuestra}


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
    bajo_minimo = bool(propuesto) and propuesto < minimo   # se permite: solo se avisa, nadie tiene que aprobarlo
    if bajo_minimo:
        precio = math.ceil(propuesto / red) * red
    comision = precio * r["comision"]
    margen = precio - comision - coste
    horas_total = sum(horas.values()) * (1 + r["colchon"])
    personas = max(1, sum(1 for v in horas.values() if v))   # una persona por perfil
    plazo = int(datos.get("plazo_semanas") or math.ceil(horas_total / (r.get("horas_semana", 30) * personas)))
    plan = plan_para(precio)
    return {
        "horas": horas, "tarifas": tarifas, "mano_obra": round(mano, 2), "colchon": round(mano * r["colchon"], 2),
        "otros": otros, "coste": round(coste, 2), "minimo": round(minimo, 2), "precio": precio,
        "comision": round(comision, 2), "margen": round(margen, 2), "margen_pct": round(margen / precio * 100, 1),
        "pagos": [(p["texto"], round(precio * p["parte"], 2)) for p in r["pagos"]], "plan": plan,
        "bajo_minimo": bajo_minimo, "horas_total": round(horas_total, 1), "plazo_semanas": plazo,
        "mercado": mercado(horas_total, precio, plan),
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
    estado = "listo para enviar" + (" (precio por debajo del mínimo)" if c["bajo_minimo"] else "")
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

Plazo: {c['plazo_semanas']} semanas ({c['horas_total']:.0f} h con colchón). Mantenimiento: plan {c['plan']} ({cuota(c['plan'])}).
""" + (f"""
Mercado en España: desarrollo {euros(c['mercado']['desarrollo_min'])} – {euros(c['mercado']['desarrollo_max'])} ({c['mercado']['desarrollo']});
mantenimiento {euros(c['mercado']['mant_min'])} – {euros(c['mercado']['mant_max'])} al año ({c['mercado']['mantenimiento']} del desarrollo), el nuestro {euros(c['mercado']['mant_nuestra'])}.
""" if c["mercado"] else "")


def crear(ruta_entrada):
    datos = yaml.safe_load(open(ruta_entrada, encoding="utf-8"))
    c = calcular(datos)
    datos["plazo_semanas"] = c["plazo_semanas"]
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
        "estado": "enviable", "hitos_facturados": [],
    })
    guardar("presupuestos", filas)
    from .crm import enlazar_presupuesto
    enlazar_presupuesto(datos["cliente"]["nombre"], num)
    en_drive = subir(silencioso=True)
    print(resumen_interno(num, datos, c))
    print(f"PDF para el cliente: {pdf}")
    avisar(f"{'🟠' if c['bajo_minimo'] else '🟢'} {num} listo: {datos['proyecto']} para {datos['cliente']['nombre']}, "
           f"{euros(c['precio'])} (margen {c['margen_pct']} %"
           + (", por debajo del mínimo" if c["bajo_minimo"] else "") + ")." + (" Ya está en Drive." if en_drive else ""))
    return num

