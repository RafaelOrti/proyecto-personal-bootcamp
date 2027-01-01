"""Operaciones: horas reales por proyecto, aviso de desvío e informe de avance para el cliente."""
import datetime as dt

from . import plantillas as P
from .base import ARCHIVO, avisar, emisor, guardar, html_a_pdf, leer, persona, reglas
from .crm import solo_lo_suyo
from .nube import subir


def presupuesto(num):
    p = next((x for x in leer("presupuestos") if x["numero"] == num), None)
    if not p:
        raise SystemExit(f"No existe el presupuesto {num}")
    return p


def horas_estimadas(p):
    """Horas vendidas con su colchón; salen de la entrada guardada del presupuesto."""
    import yaml
    entrada = ARCHIVO / "presupuestos" / p["numero"] / "entrada.yaml"
    datos = yaml.safe_load(entrada.read_text(encoding="utf-8"))
    return sum(float(t["horas"]) for t in datos["tareas"]) * (1 + reglas()["colchon"])


def apuntar(num, horas, quien, perfil, nota):
    p = presupuesto(num)
    filas = leer("horas")
    quien = quien or persona()
    filas.append({"fecha": dt.date.today().isoformat(), "proyecto": num, "quien": quien, "perfil": perfil,
                  "horas": float(horas), "nota": nota})
    guardar("horas", filas)
    hechas = sum(f["horas"] for f in filas if f["proyecto"] == num)
    previstas = horas_estimadas(p)
    print(f"  {num}: {hechas:.1f} h de {previstas:.0f} h previstas")
    limite = previstas * (1 + reglas()["desvio_horas_aviso"])
    if hechas > limite and (hechas - float(horas)) <= limite:  # avisa una vez, al cruzar el límite
        avisar(f"⚠️ {num} {p['proyecto']}: {hechas:.0f} h de {previstas:.0f} h previstas "
               f"(más del {reglas()['desvio_horas_aviso'] * 100:.0f} % de desvío). Revisar con el cliente.")


def resumen_proyectos():
    filas = solo_lo_suyo(leer("horas"), "quien")
    out = []
    for p in leer("presupuestos"):
        if p["estado"] not in ("firmado", "entregado"):
            continue
        hechas = sum(f["horas"] for f in filas if f["proyecto"] == p["numero"])
        out.append({"numero": p["numero"], "proyecto": p["proyecto"], "cliente": p["cliente"]["nombre"],
                    "estado": p["estado"], "hechas": hechas, "previstas": horas_estimadas(p),
                    "hitos": p.get("hitos_facturados", [])})
    return out


def avance(num, mes=None):
    """Informe mensual para la reunión de avance con el cliente."""
    mes = mes or dt.date.today().strftime("%Y-%m")
    p = presupuesto(num)
    filas = [f for f in leer("horas") if f["proyecto"] == num]
    del_mes = [f for f in filas if f["fecha"].startswith(mes)]
    hechas, previstas = sum(f["horas"] for f in filas), horas_estimadas(p)
    pagos = reglas()["pagos"]
    hitos = [(x["texto"], "hecho" if x["hito"] in p.get("hitos_facturados", []) else "pendiente") for x in pagos]
    trabajo = [(f["fecha"], f["nota"] or "—") for f in sorted(del_mes, key=lambda f: f["fecha"])]
    avance_pct = min(100, hechas / previstas * 100) if previstas else 0
    cuerpo = f"""<p class="meta">{P.e(p['cliente']['nombre'])} · {P.e(p['proyecto'])} · {P.e(mes)}</p>
<div class="kpi">Avance estimado<b>{avance_pct:.0f} %</b></div><div class="kpi">Horas este mes<b>{sum(f['horas'] for f in del_mes):.1f} h</b></div>
<h2>Hitos</h2>{P.tabla(['Hito', 'Estado'], hitos)}
<h2>Trabajo del mes</h2>{P.tabla(['Fecha', 'Qué se hizo'], trabajo) if trabajo else '<p>Sin entradas este mes.</p>'}"""
    pdf = html_a_pdf(P.documento("Informe de avance", emisor(), cuerpo),
                     ARCHIVO / "clientes" / p["cliente"]["nombre"] / f"avance-{num}-{mes}.pdf")
    subir(silencioso=True)
    print(f"  Avance {num} {mes}: {avance_pct:.0f} % · {pdf}")
    return pdf
