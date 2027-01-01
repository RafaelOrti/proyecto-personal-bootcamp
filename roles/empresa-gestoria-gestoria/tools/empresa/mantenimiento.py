"""Mantenimiento: tickets con plazos según gravedad, horas del plan con límites, horas extra y renovación con IPC."""
import datetime as dt

from .base import avisar, empresa_yaml, euros, guardar, leer, persona, reglas, siguiente_numero
from .facturas import emitir
from .nube import subir


def plan_de(p):
    planes = empresa_yaml()["mantenimiento"]["planes"]
    i = planes["columnas"].index(p["plan"])
    return {f["que"]: f["valores"][i] for f in planes["filas"]}


def horas_plan(p):
    """Horas incluidas al mes, máximo por semana y por día, y precio de la hora extra."""
    v = plan_de(p)
    n = lambda t: float(t.split()[0].replace(",", "."))
    return {"mes": n(v["Horas incluidas al mes"]), "semana": n(v["Máximo por semana"]),
            "dia": n(v["Máximo por día"]), "extra": n(v["Hora extra"])}


def proyecto(num):
    p = next((x for x in leer("presupuestos") if x["numero"] == num), None)
    if not p or p.get("estado") != "entregado":
        raise SystemExit(f"{num} no tiene mantenimiento activo (tiene que estar entregado)")
    return p


def abrir(num, texto, gravedad="normal"):
    p = proyecto(num)
    sev = {s["nivel"].lower(): s for s in empresa_yaml()["mantenimiento"]["severidad"]}
    if gravedad not in sev:
        raise SystemExit(f"Gravedad: {', '.join(sev)}")
    plazo = sev[gravedad][{"Básico": "basico", "Estándar": "estandar", "Pro": "pro"}[p["plan"]]]
    filas = leer("tickets")
    t = siguiente_numero(filas, "T", 3)
    filas.append({"numero": t, "proyecto": num, "cliente": p["cliente"]["nombre"], "fecha": dt.datetime.now().isoformat(timespec="minutes"),
                  "gravedad": gravedad, "plazo": plazo, "texto": texto, "estado": "abierto", "horas": [], "cerrado": None})
    guardar("tickets", filas)
    icono = "🔴" if gravedad in ("crítica", "grave") else "🎫"
    avisar(f"{icono} {t} {p['cliente']['nombre']} ({gravedad}, respuesta en {plazo}): {texto}")
    print(f"  {t} · plazo de respuesta {plazo}")
    return t


def apuntar(t, horas, aprobadas=False, nota=""):
    """Suma horas al ticket respetando los límites del plan; por encima, solo con el visto bueno del cliente."""
    filas = leer("tickets")
    tk = next((x for x in filas if x["numero"] == t), None)
    if not tk:
        raise SystemExit(f"No existe {t}")
    p = proyecto(tk["proyecto"])
    lim = horas_plan(p)
    hoy = dt.date.today()
    lunes = hoy - dt.timedelta(days=hoy.weekday())
    todas = [(h, x) for x in filas if x["proyecto"] == tk["proyecto"] for h in x["horas"] if not h.get("extra")]
    mes = sum(h["horas"] for h, _ in todas if h["fecha"].startswith(hoy.strftime("%Y-%m")))
    semana = sum(h["horas"] for h, _ in todas if dt.date.fromisoformat(h["fecha"]) >= lunes)
    dia = sum(h["horas"] for h, _ in todas if h["fecha"] == hoy.isoformat())
    libre = min(lim["mes"] - mes, lim["semana"] - semana, lim["dia"] - dia)
    dentro = max(0.0, min(horas, libre))
    fuera = round(horas - dentro, 2)
    if fuera and not aprobadas:
        motivo = "mes" if lim["mes"] - mes <= libre else "semana" if lim["semana"] - semana <= libre else "día"
        raise SystemExit(f"Se pasa del límite del plan {p['plan']} ({motivo}): caben {dentro:g} h. "
                         f"Pide el visto bueno del cliente a {fuera:g} h extra ({euros(lim['extra'])}/h) y repite con --aprobadas")
    quien = persona() or "técnico"
    if dentro:
        tk["horas"].append({"fecha": hoy.isoformat(), "horas": dentro, "quien": quien, "nota": nota})
    if fuera:
        tk["horas"].append({"fecha": hoy.isoformat(), "horas": fuera, "quien": quien, "nota": nota, "extra": True})
    guardar("tickets", filas)
    usado = mes + dentro
    print(f"  {t}: {dentro:g} h del plan" + (f" + {fuera:g} h extra" if fuera else "") + f" · mes: {usado:g} de {lim['mes']:g} h")
    if usado >= lim["mes"] * 0.8 > mes:
        avisar(f"⏱️ {p['cliente']['nombre']} ha usado el {usado / lim['mes'] * 100:.0f} % de sus horas del mes "
               f"({usado:g} de {lim['mes']:g} h). Avisar al cliente: lo que pase de ahí va a {euros(lim['extra'])}/h.")


def cerrar(t, nota=""):
    filas = leer("tickets")
    for x in filas:
        if x["numero"] == t:
            x["estado"], x["cerrado"] = "cerrado", dt.datetime.now().isoformat(timespec="minutes")
            guardar("tickets", filas)
            avisar(f"✅ {t} {x['cliente']} cerrado ({sum(h['horas'] for h in x['horas']):g} h)" + (f": {nota}" if nota else ""))
            return
    raise SystemExit(f"No existe {t}")


def facturar_extra(mes=None):
    """Fin de mes: factura las horas extra aprobadas por el cliente al precio de su plan."""
    mes = mes or dt.date.today().strftime("%Y-%m")
    filas = leer("tickets")
    presus = {p["numero"]: p for p in leer("presupuestos")}
    por_proyecto = {}
    for x in filas:
        for h in x["horas"]:
            if h.get("extra") and h["fecha"].startswith(mes) and not h.get("facturada"):
                por_proyecto.setdefault(x["proyecto"], []).append(h)
    if not por_proyecto:
        print(f"  Sin horas extra en {mes}.")
        return
    for num, horas in por_proyecto.items():
        p = presus[num]
        total_h = sum(h["horas"] for h in horas)
        precio = horas_plan(p)["extra"]
        f, total = emitir(p["cliente"], f"Horas extra de mantenimiento {mes}: {total_h:g} h × {euros(precio)}",
                          round(total_h * precio, 2), num)
        for h in horas:
            h["facturada"] = f
        avisar(f"🧾 {f}: horas extra de {p['cliente']['nombre']} · {euros(total)}")
    guardar("tickets", filas)
    subir(silencioso=True)


def renovaciones(hoy=None):
    """Cada día: avisa 30 días antes del aniversario y, el día del aniversario, sube la cuota con el IPC."""
    hoy = hoy or dt.date.today()
    ipc = reglas().get("ipc_renovacion", 0)
    presus = leer("presupuestos")
    from .facturas import cuota_plan
    cambios = False
    for p in presus:
        if p.get("estado") != "entregado" or not p.get("mantenimiento_desde"):
            continue
        inicio = dt.date.fromisoformat(p["mantenimiento_desde"])
        años = hoy.year - inicio.year
        if años < 1:
            continue
        aniversario = inicio.replace(year=hoy.year)
        cuota = p.get("cuota") or cuota_plan(p["plan"])
        nueva = round(cuota * (1 + ipc), 2)
        clave = f"{hoy.year}"
        avisos = p.setdefault("renovaciones", {})
        if 0 <= (aniversario - hoy).days <= 30 and avisos.get(clave) is None:
            avisos[clave] = "avisado"
            cambios = True
            avisar(f"📅 {p['cliente']['nombre']}: el {aniversario:%d/%m/%Y} se renueva el mantenimiento. "
                   f"Cuota {euros(cuota)} → {euros(nueva)} (IPC {ipc * 100:.1f} %). Avisar al cliente hoy.")
        if hoy >= aniversario and avisos.get(clave) != "aplicada":
            avisos[clave] = "aplicada"
            p["cuota"] = nueva
            cambios = True
            avisar(f"📅 {p['cliente']['nombre']}: nueva cuota {euros(nueva)} desde hoy.")
    if cambios:
        guardar("presupuestos", presus)
    else:
        print("  Sin renovaciones pendientes.")
