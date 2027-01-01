"""Finanzas: liquidación del mes con dos llaves, factura de la LLC a la SL y calendario fiscal."""
import csv
import math
import datetime as dt

from . import plantillas as P
from .base import (ARCHIVO, avisar, config, emisor, empresa_activa, empresa_yaml, euros, fecha, guardar,
                   html_a_pdf, leer, persona, reglas)
from .nube import subir
from .presupuesto import costes_hora


def mes_anterior():
    return (dt.date.today().replace(day=1) - dt.timedelta(days=1)).strftime("%Y-%m")


def coste_llc(mes):
    """Horas reales del mes × coste de mercado del perfil: es lo que la LLC factura a la SL."""
    tarifas = costes_hora()
    filas = [f for f in leer("horas") if f["fecha"].startswith(mes)]
    lineas = {}
    for f in filas:
        perfil = f.get("perfil") or next(iter(tarifas))
        lineas.setdefault(perfil, 0.0)
        lineas[perfil] += f["horas"]
    return [(perfil, h, tarifas[perfil], round(h * tarifas[perfil], 2)) for perfil, h in lineas.items()]


def liquidar(mes=None):
    """Día 5: reparte lo cobrado el mes anterior según las reglas de la fase y deja los pagos preparados."""
    mes = mes or mes_anterior()
    r, liq = reglas(), reglas()["liquidacion"]
    fase = int(config().get("fase") or 1)
    cobradas = [f for f in leer("facturas") if (f["cobrada"] or "").startswith(mes)]
    cobrado = sum(f["base"] for f in cobradas)
    comisiones = {}
    for f in cobradas:
        if f.get("comision"):
            comisiones[f["comercial"]] = comisiones.get(f["comercial"], 0) + f["comision"]
    llc = sum(x[3] for x in coste_llc(mes))
    disponible = cobrado - sum(comisiones.values()) - llc

    # Sueldos de la fase, nunca por encima del máximo; si no llega, se reparte lo que haya en proporción.
    # Sin dividendos: lo que queda tras el impuesto se acumula en la empresa para reinvertir.
    tabla = liq["sueldos_por_fase"].get(fase) or liq["sueldos_por_fase"][max(liq["sueldos_por_fase"])]
    topes = {p: min(v, liq["sueldo_maximo"]) for p, v in tabla.items()}
    parte = min(1, max(0, disponible) / sum(topes.values())) if topes else 0
    sueldos = {p: math.floor(v * parte * 100) / 100 for p, v in topes.items()}   # a la baja: el céntimo va al fondo
    beneficio = disponible - sum(sueldos.values())
    impuesto = round(max(0, beneficio) * liq["impuesto_sociedades"], 2)
    reservas = round(beneficio - impuesto, 2)

    pagos = [{"a": c, "concepto": f"Comisión {mes}", "importe": round(v, 2)} for c, v in comisiones.items()]
    pagos += [{"a": p, "concepto": f"Retribución {mes}", "importe": v} for p, v in sueldos.items() if v > 0]
    if llc:
        pagos.append({"a": empresa_yaml()["llc"]["nombre"], "concepto": f"Factura LLC {mes}", "importe": round(llc, 2)})
    num = f"LIQ-{mes}"
    filas = [x for x in leer("liquidaciones") if x["numero"] != num or x["estado"] == "aprobada"]
    if any(x["numero"] == num for x in filas):
        raise SystemExit(f"{num} ya está aprobada; no se rehace.")
    filas.append({"numero": num, "mes": mes, "fase": fase, "cobrado": round(cobrado, 2), "llc": round(llc, 2),
                  "comisiones": comisiones, "sueldos": sueldos, "beneficio": round(beneficio, 2),
                  "impuesto": impuesto, "reservas": reservas, "pagos": pagos,
                  "preparada_por": persona() or "sistema", "estado": "preparada", "aprobada_por": None})
    guardar("liquidaciones", filas)

    cuerpo = f"""<p class="meta">{P.e(num)} · fase {fase} · preparada por {P.e(persona() or 'el sistema')}</p>
{P.tabla(['', ''], [('Cobrado a clientes (sin IVA)', euros(cobrado)),
                    ('− Comisiones', euros(sum(comisiones.values()))),
                    ('− Factura de la LLC (horas reales)', euros(llc)),
                    ('− Retribuciones', euros(sum(sueldos.values()))),
                    ('Beneficio antes de impuestos', euros(beneficio)),
                    (f"− Impuesto de sociedades (≈ {liq['impuesto_sociedades'] * 100:.0f} %)", euros(impuesto))],
         numericas=(1,), total=('Al fondo de la empresa para reinvertir', euros(reservas)))}
<h2>Pagos preparados (necesitan la segunda llave)</h2>
{P.tabla(['A quién', 'Concepto', 'Importe'], [(p['a'], p['concepto'], euros(p['importe'])) for p in pagos], numericas=(2,))}"""
    html_a_pdf(P.documento(f"Liquidación {mes}", emisor(), cuerpo), ARCHIVO / "liquidaciones" / f"{num}.pdf")
    subir(silencioso=True)
    print(f"  {num}: cobrado {euros(cobrado)} · pagos {euros(sum(p['importe'] for p in pagos))} · al fondo {euros(reservas)}")
    avisar(f"📒 {num} preparada: {len(pagos)} pagos por {euros(sum(p['importe'] for p in pagos))}. "
           f"Falta la segunda llave: ./empresa aprobar-pagos {num} (otra persona)")
    return num


def aprobar_pagos(num):
    """Segunda llave: aprueba quien no preparó. Deja el CSV de transferencias para el banco."""
    filas = leer("liquidaciones")
    l = next((x for x in filas if x["numero"] == num), None)
    if not l:
        raise SystemExit(f"No existe {num}")
    if l["estado"] == "aprobada":
        raise SystemExit(f"{num} ya está aprobada por {l['aprobada_por']}")
    yo = persona()
    if not yo:
        raise SystemExit("Pon tu nombre en config.local.yaml → persona para poder aprobar pagos.")
    if yo == l["preparada_por"]:
        raise SystemExit(f"Dos llaves: {yo} preparó {num} y no puede aprobarla. Tiene que hacerlo otra persona.")
    l["estado"], l["aprobada_por"], l["aprobada_el"] = "aprobada", yo, dt.date.today().isoformat()
    guardar("liquidaciones", filas)
    destino = ARCHIVO / "liquidaciones" / f"{num}-transferencias.csv"
    with open(destino, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["beneficiario", "concepto", "importe"])
        for p in l["pagos"]:
            w.writerow([p["a"], p["concepto"], f"{p['importe']:.2f}".replace(".", ",")])
    subir(silencioso=True)
    avisar(f"✅ {num} aprobada por {yo}. Transferencias listas para el banco: liquidaciones/{destino.name}")


def factura_llc(mes=None):
    """Último día del mes: la LLC factura a la SL las horas reales, sin IVA español."""
    mes = mes or dt.date.today().strftime("%Y-%m")
    lineas = coste_llc(mes)
    if not lineas:
        print(f"  Sin horas apuntadas en {mes}: no hay factura de la LLC.")
        return
    filas = leer("facturas_llc")
    num = f"LLC-{mes[:4]}-{len([f for f in filas if f['numero'].startswith('LLC-' + mes[:4])]) + 1:03d}"
    if any(f["mes"] == mes for f in filas):
        raise SystemExit(f"La factura de la LLC de {mes} ya existe")
    total = round(sum(x[3] for x in lineas), 2)
    llc = config().get("llc") or {}
    em = {"nombre": empresa_yaml()["llc"]["nombre"], "nif": llc.get("ein", ""), "direccion": llc.get("direccion", "")}
    sl = emisor()
    cuerpo = f"""<p class="meta"><b>Invoice / Factura {P.e(num)}</b> · {fecha(dt.date.today())} · horas de {P.e(mes)}</p>
<div class="caja">Para: <b>{P.e(sl['nombre'])}</b><br>{P.e(sl.get('nif', ''))}<br>{P.e(sl.get('direccion', ''))}</div>
{P.tabla(['Servicio de desarrollo', 'Horas', '€/h', 'Importe'],
         [(f'Desarrollo de software · perfil {p}', f'{h:.1f}', euros(t), euros(i)) for p, h, t, i in lineas],
         numericas=(1, 2, 3), total=('Total', '', '', euros(total)))}
<p class="meta">Operación sin IVA español: inversión del sujeto pasivo, la autorrepercute el destinatario.</p>"""
    html_a_pdf(P.documento("Factura LLC", em, cuerpo), ARCHIVO / "facturas-llc" / f"{num}.pdf")
    filas.append({"numero": num, "mes": mes, "total": total, "lineas": [list(x) for x in lineas]})
    guardar("facturas_llc", filas)
    subir(silencioso=True)
    avisar(f"🧾 {num}: la LLC factura a la SL {euros(total)} por las horas de {mes}.")


def calendario(dias_aviso=10):
    """Cada día: avisa de los plazos fiscales que vencen en los próximos días (una vez cada uno)."""
    hoy = dt.date.today()
    hechos = leer("avisos_fiscales")
    proximos = []
    for x in reglas()["calendario_fiscal"]:
        mm, dd = map(int, x["fecha"].split("-"))
        cuando = dt.date(hoy.year, mm, dd)
        if cuando < hoy:
            cuando = dt.date(hoy.year + 1, mm, dd)
        faltan = (cuando - hoy).days
        proximos.append((faltan, cuando, x))
    proximos.sort(key=lambda t: t[0])
    nuevos = []
    for faltan, cuando, x in proximos:
        clave = f"{cuando.isoformat()} {x['que']}"
        if faltan <= dias_aviso and clave not in hechos:
            hechos.append(clave)
            nuevos.append(f"{fecha(cuando)} ({faltan} días) · {x['quien']}: {x['que']}")
    guardar("avisos_fiscales", hechos)
    for faltan, cuando, x in proximos[:5]:
        print(f"   {fecha(cuando)} · faltan {faltan} días · {x['quien']}: {x['que']}")
    if nuevos:
        avisar("🗓️ Plazos fiscales cerca:\n" + "\n".join(nuevos))
    return proximos


def trimestre_actual(hoy=None):
    hoy = hoy or dt.date.today()
    t = (hoy.month - 1) // 3   # el trimestre que se declara es el anterior al actual
    return f"{hoy.year - 1}-4T" if t == 0 else f"{hoy.year}-{t}T"


def impuestos(trimestre=None):
    """Resumen del trimestre para el 303 y el 349, listo para la gestoría (o para Paula en las fases 0-1)."""
    trimestre = trimestre or trimestre_actual()
    año, t = int(trimestre[:4]), int(trimestre[5])
    meses = {f"{año}-{m:02d}" for m in range(3 * t - 2, 3 * t + 1)}
    fac = [f for f in leer("facturas") if f["fecha"][:7] in meses]
    from .facturas import UE
    es = [f for f in fac if (f["cliente"].get("pais") or "ES").upper() == "ES"]
    ue = [f for f in fac if (f["cliente"].get("pais") or "ES").upper() in UE]
    fuera = [f for f in fac if f not in es and f not in ue]
    llc = [f for f in leer("facturas_llc") if f["mes"] in meses]
    base_llc = sum(f["total"] for f in llc)
    iva_llc = round(base_llc * reglas()["iva"], 2)   # inversión del sujeto pasivo: se repercute y se soporta a la vez
    filas = [("Ventas en España: base", euros(sum(f["base"] for f in es))),
             (f"IVA repercutido {reglas()['iva'] * 100:.0f} %", euros(sum(f["iva"] for f in es))),
             ("Entregas a empresas de la UE (349, sin IVA)", euros(sum(f["base"] for f in ue))),
             ("Servicios fuera de la UE (sin IVA)", euros(sum(f["base"] for f in fuera))),
             ("Servicios de la LLC (inversión del sujeto pasivo): base", euros(base_llc)),
             ("IVA autorrepercutido y deducible de la LLC (se compensa)", euros(iva_llc))]
    op349 = {}
    for f in ue:
        clave = (f["cliente"]["nombre"], f["cliente"].get("nif", ""))
        op349[clave] = op349.get(clave, 0) + f["base"]
    cuerpo = f"""<p class="meta">Trimestre {P.e(trimestre)} · {len(fac)} facturas emitidas · falta añadir el IVA de los gastos (facturas recibidas)</p>
{P.tabla(['Modelo 303', 'Importe'], filas, numericas=(1,), total=('IVA a ingresar por ventas (antes de gastos)', euros(sum(f['iva'] for f in es))))}
<h2>Modelo 349: clientes de la UE</h2>
{P.tabla(['Cliente', 'NIF-IVA', 'Base'], [(n, nif, euros(b)) for (n, nif), b in op349.items()], numericas=(2,)) if op349 else '<p>Sin operaciones con la UE.</p>'}
<h2>Facturas del trimestre</h2>
{P.tabla(['Factura', 'Fecha', 'Cliente', 'Base', 'IVA'], [(f['numero'], f['fecha'], f['cliente']['nombre'], euros(f['base']), euros(f['iva'])) for f in fac], numericas=(3, 4))}"""
    pdf = html_a_pdf(P.documento(f"Impuestos {trimestre}", emisor(), cuerpo), ARCHIVO / "impuestos" / f"impuestos-{trimestre}.pdf")
    subir(silencioso=True)
    avisar(f"🏛️ Resumen de IVA {trimestre} listo para la gestoría: IVA de ventas {euros(sum(f['iva'] for f in es))}, "
           f"UE {euros(sum(f['base'] for f in ue))}.")
    print(f"  {pdf}")
    return pdf


def kpi_semanal():
    """Lunes: los KPI de cada rol de empresa.yaml con su valor real, en un solo aviso."""
    hoy = dt.date.today()
    mes = hoy.strftime("%Y-%m")
    fac, presus, leads = leer("facturas"), leer("presupuestos"), leer("leads")
    tickets, horas = leer("tickets"), leer("horas")
    from .informe import objetivo_mes
    from .operaciones import resumen_proyectos
    facturado = sum(f["base"] for f in fac if f["fecha"].startswith(mes))
    vencidas = [f for f in fac if not f["cobrada"] and dt.date.fromisoformat(f["vence"]) < hoy]
    p_mes = [p for p in presus if p["fecha"].startswith(mes)]
    margen = sum(p["margen_pct"] for p in p_mes) / len(p_mes) if p_mes else None
    firmados = [p for p in p_mes if p["estado"] in ("firmado", "entregado")]
    comerciales = {l["comercial"] for l in leads if l["estado"] in ("nuevo", "reunion", "presupuesto")}
    proyectos = resumen_proyectos()
    desviados = [p for p in proyectos if p["previstas"] and p["hechas"] > p["previstas"] * (1 + reglas()["desvio_horas_aviso"])]
    graves = [t for t in tickets if t["gravedad"] in ("crítica", "grave") and t["estado"] == "abierto"
              and (dt.datetime.now() - dt.datetime.fromisoformat(t["fecha"])).total_seconds() > 48 * 3600]
    ok = lambda b: "✅" if b else "❌"
    lineas = [
        "Dirección",
        f"  {ok(facturado >= objetivo_mes())} Facturación del mes: {euros(facturado)} de {euros(objetivo_mes())}",
        f"  {ok(margen is None or margen >= reglas()['margen'] * 100)} Margen medio: {'—' if margen is None else f'{margen:.1f} %'}",
        f"  {ok(not vencidas)} Cobros vencidos: {len(vencidas)}",
        "Comercial",
        f"  {ok(len(comerciales) >= 3)} Comerciales con oportunidades vivas: {len(comerciales)} (objetivo 3)",
        f"  {ok(len(p_mes) >= 2)} Propuestas este mes: {len(p_mes)} (objetivo 2)",
        f"  {ok(not p_mes or len(firmados) * 3 >= len(p_mes))} Cierre: {len(firmados)} de {len(p_mes)}",
        "Operaciones",
        f"  {ok(not desviados)} Proyectos con desvío de horas > {reglas()['desvio_horas_aviso'] * 100:.0f} %: {len(desviados)}",
        f"  {ok(not graves)} Incidencias graves abiertas > 48 h: {len(graves)}",
        f"  Horas apuntadas esta semana: {sum(h['horas'] for h in horas if dt.date.fromisoformat(h['fecha']) >= hoy - dt.timedelta(days=hoy.weekday())):g} h",
    ]
    texto = "📈 KPI de la semana\n" + "\n".join(lineas)
    print(texto)
    avisar(texto)
