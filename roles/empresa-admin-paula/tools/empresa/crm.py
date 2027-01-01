"""CRM comercial: oportunidades desde el primer contacto hasta la firma o la pérdida."""
import datetime as dt

from .base import avisar, guardar, leer, persona, roles_herramienta, rol, siguiente_numero

ESTADOS = ["nuevo", "reunion", "presupuesto", "firmado", "perdido"]


def solo_lo_suyo(filas, campo="comercial"):
    """Los comerciales a comisión solo ven lo que han traído ellos."""
    if roles_herramienta()[rol()].get("solo_lo_suyo"):
        return [f for f in filas if (f.get(campo) or "") == persona()]
    return filas


def nuevo(cliente, contacto, origen, comercial, nota, sector=""):
    filas = leer("leads")
    num = siguiente_numero(filas, "OP", 3)
    comercial = comercial or persona()
    filas.append({"numero": num, "fecha": dt.date.today().isoformat(), "cliente": cliente, "contacto": contacto,
                  "sector": sector, "origen": origen, "comercial": comercial, "estado": "nuevo",
                  "presupuesto": None, "notas": [f"{dt.date.today().isoformat()} · {nota}"] if nota else []})
    guardar("leads", filas)
    avisar(f"🆕 {num}: {cliente} ({origen}) · lo lleva {comercial}")
    print(f"  {num} · {cliente}")
    return num


def cambiar(num, estado, nota="", presupuesto=None):
    if estado not in ESTADOS:
        raise SystemExit(f"Estado no válido. Usa: {', '.join(ESTADOS)}")
    filas = leer("leads")
    for f in filas:
        if f["numero"] == num:
            f["estado"] = estado
            if presupuesto:
                f["presupuesto"] = presupuesto
            if nota:
                f["notas"].append(f"{dt.date.today().isoformat()} · {nota}")
            guardar("leads", filas)
            avisar(f"{num} {f['cliente']} → {estado}" + (f" · {nota}" if nota else ""))
            return
    raise SystemExit(f"No existe la oportunidad {num}")


def enlazar_presupuesto(cliente_nombre, num_pres):
    """Al hacer un presupuesto, la oportunidad abierta de ese cliente pasa sola a «presupuesto»."""
    filas = leer("leads")
    for f in filas:
        if f["cliente"].lower() in cliente_nombre.lower() and f["estado"] in ("nuevo", "reunion"):
            f["estado"], f["presupuesto"] = "presupuesto", num_pres
            guardar("leads", filas)
            return f["numero"]


def listar():
    filas = solo_lo_suyo(leer("leads"))
    for e in ESTADOS:
        grupo = [f for f in filas if f["estado"] == e]
        if grupo:
            print(f"{e.upper()} ({len(grupo)})")
            for f in grupo:
                print(f"   {f['numero']} {f['cliente']} · {f['origen']} · {f['comercial']}"
                      + (f" · {f['presupuesto']}" if f.get("presupuesto") else ""))
