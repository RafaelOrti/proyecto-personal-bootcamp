"""Finanzas: liquidación del mes (cliente → SL → LLC → equipo), factura de la LLC a la SL y calendario fiscal."""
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


def equipo():
    """Quien cobra retribución fija (empresa.yaml → liquidacion.sueldos_por_fase): sus horas no se pagan aparte."""
    return {p for tabla in reglas()["liquidacion"]["sueldos_por_fase"].values() for p in tabla}


def coste_programadores(mes):
    """Horas reales del mes de los programadores × coste de mercado del perfil."""
    tarifas, fijos = costes_hora(), equipo()
    lineas = {}
    for f in leer("horas"):
        if f["fecha"].startswith(mes) and f.get("quien") not in fijos:
            clave = (f.get("quien") or "Programador", f.get("perfil") or next(iter(tarifas)))
            lineas[clave] = lineas.get(clave, 0.0) + f["horas"]
    return [(q, perfil, h, tarifas[perfil], round(h * tarifas[perfil], 2)) for (q, perfil), h in lineas.items()]


def escribir_csv(destino, pagos):
    with open(destino, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["beneficiario", "concepto", "importe"])
        for p in pagos:
            w.writerow([p["a"], p["concepto"], f"{p['importe']:.2f}".replace(".", ",")])


def liquidar(mes=None):
    """Día 5: reparte lo cobrado el mes anterior. Circuito cliente → SL → LLC → equipo:
    la SL paga el 30 % a los comerciales, la nómina del CEO y la factura de la LLC (horas de programadores +
    retribuciones del equipo); la LLC paga al equipo y a los programadores por Mercury. Solo se reparte lo cobrado."""
    mes = mes or mes_anterior()
    liq = reglas()["liquidacion"]
    fase = int(config().get("fase") or 1)
    nombre_llc = empresa_yaml()["llc"]["nombre"]
    cobradas = [f for f in leer("facturas") if (f["cobrada"] or "").startswith(mes)]
    cobrado = sum(f["base"] for f in cobradas)
    comisiones = {}
    for f in cobradas:
        if f.get("comision"):
            comisiones[f["comercial"]] = comisiones.get(f["comercial"], 0) + f["comision"]
    programadores = coste_programadores(mes)
    disponible = cobrado - sum(comisiones.values()) - sum(x[4] for x in programadores)

    # Sueldos de la fase, nunca por encima del máximo; si no llega, se reparte lo que haya en proporción.
    # Sin dividendos: lo que queda tras el impuesto se acumula en la empresa para reinvertir.
    tabla = liq["sueldos_por_fase"].get(fase) or liq["sueldos_por_fase"][max(liq["sueldos_por_fase"])]
    topes = {p: min(v, liq["sueldo_maximo"]) for p, v in tabla.items()}
    parte = min(1, max(0, disponible) / sum(topes.values())) if topes else 0
    sueldos = {p: math.floor(v * parte * 100) / 100 for p, v in topes.items()}   # a la baja: el céntimo va al fondo
    beneficio = disponible - sum(sueldos.values())
    impuesto = round(max(0, beneficio) * liq["impuesto_sociedades"], 2)
    reservas = round(beneficio - impuesto, 2)

    en_sl = set(liq.get("cobran_en_sl", ["CEO"]))
    pagos_llc = [{"a": p, "concepto": f"Retribución {mes}", "importe": v} for p, v in sueldos.items() if v > 0 and p not in en_sl]
    pagos_llc += [{"a": q, "concepto": f"{h:.1f} h {perfil} {mes}", "importe": i} for q, perfil, h, t, i in programadores]
    llc = round(sum(p["importe"] for p in pagos_llc), 2)
    pagos = [{"a": c, "concepto": f"Comisión 30 % {mes}", "importe": round(v, 2)} for c, v in comisiones.items()]
    pagos += [{"a": p, "concepto": f"Nómina {mes}", "importe": v} for p, v in sueldos.items() if v > 0 and p in en_sl]
    if llc:
        pagos.append({"a": nombre_llc, "concepto": f"Factura LLC {mes}", "importe": llc})
    num = f"LIQ-{mes}"
    filas = [x for x in leer("liquidaciones") if x["numero"] != num]   # rehacerla la sustituye
    filas.append({"numero": num, "mes": mes, "fase": fase, "cobrado": round(cobrado, 2), "llc": llc,
                  "comisiones": comisiones, "sueldos": sueldos, "beneficio": round(beneficio, 2),
                  "impuesto": impuesto, "reservas": reservas, "pagos": pagos, "pagos_llc": pagos_llc,
                  "preparada_por": persona() or "sistema", "estado": "lista"})
    guardar("liquidaciones", filas)
    if llc:
        factura_llc(mes, pagos_llc)

    tabla_pagos = lambda ps: P.tabla(['A quién', 'Concepto', 'Importe'], [(p['a'], p['concepto'], euros(p['importe'])) for p in ps], numericas=(2,))
    cuerpo = f"""<p class="meta">{P.e(num)} · fase {fase} · preparada por {P.e(persona() or 'el sistema')}</p>
{P.tabla(['', ''], [('Cobrado a clientes (sin IVA)', euros(cobrado)),
                    ('− 30 % de los comerciales', euros(sum(comisiones.values()))),
                    ('− Factura de la LLC (equipo y programadores)', euros(llc)),
                    ('− Nómina del CEO', euros(sum(v for p, v in sueldos.items() if p in en_sl))),
                    ('Beneficio antes de impuestos', euros(beneficio)),
                    (f"− Impuesto de sociedades (≈ {liq['impuesto_sociedades'] * 100:.0f} %)", euros(impuesto))],
         numericas=(1,), total=('Al fondo de la empresa para reinvertir', euros(reservas)))}
<h2>1 · Transferencias de la SL (banco de la SL)</h2>{tabla_pagos(pagos)}
<h2>2 · Pagos de la LLC (Mercury), con lo que le paga la SL</h2>{tabla_pagos(pagos_llc)}"""
    html_a_pdf(P.documento(f"Liquidación {mes}", emisor(), cuerpo), ARCHIVO / "liquidaciones" / f"{num}.pdf")
    destino = ARCHIVO / "liquidaciones" / f"{num}-transferencias.csv"
    escribir_csv(destino, pagos)
    escribir_csv(ARCHIVO / "liquidaciones" / f"{num}-llc-mercury.csv", pagos_llc)
    subir(silencioso=True)
    print(f"  {num}: cobrado {euros(cobrado)} · SL paga {euros(sum(p['importe'] for p in pagos))} "
          f"(LLC {euros(llc)}) · al fondo {euros(reservas)}")
    avisar(f"📒 {num}: transferencias de la SL listas (liquidaciones/{destino.name}) y pagos de la LLC por Mercury "
           f"(liquidaciones/{num}-llc-mercury.csv).")
    return num


def factura_llc(mes, pagos_llc):
    """La LLC factura a la SL el trabajo del mes, sin IVA español; sale de la liquidación."""
    filas = [f for f in leer("facturas_llc") if f["mes"] != mes]   # rehacer la liquidación rehace su factura
    anteriores = [f for f in leer("facturas_llc") if f["mes"] == mes]
    num = anteriores[0]["numero"] if anteriores else \
        f"LLC-{mes[:4]}-{len([f for f in filas if f['numero'].startswith('LLC-' + mes[:4])]) + 1:03d}"
    lineas = [[("Servicios profesionales · " if p["concepto"].startswith("Retribución") else "Desarrollo de software · ")
               + p["a"] + (" · " + p["concepto"].rsplit(" ", 1)[0] if " h " in p["concepto"] else ""), p["importe"]] for p in pagos_llc]
    total = round(sum(x[1] for x in lineas), 2)
    llc = config().get("llc") or {}
    em = {"nombre": empresa_yaml()["llc"]["nombre"], "nif": llc.get("ein", ""), "direccion": llc.get("direccion", "")}
    sl = emisor()
    cuerpo = f"""<p class="meta"><b>Invoice / Factura {P.e(num)}</b> · {fecha(dt.date.today())} · trabajo de {P.e(mes)}</p>
<div class="caja">Para: <b>{P.e(sl['nombre'])}</b><br>{P.e(sl.get('nif', ''))}<br>{P.e(sl.get('direccion', ''))}</div>
{P.tabla(['Servicio', 'Importe'], [(c, euros(i)) for c, i in lineas], numericas=(1,), total=('Total', euros(total)))}
<p class="meta">Operación sin IVA español: inversión del sujeto pasivo, la autorrepercute el destinatario.</p>"""
    html_a_pdf(P.documento("Factura LLC", em, cuerpo), ARCHIVO / "facturas-llc" / f"{num}.pdf")
    filas.append({"numero": num, "mes": mes, "total": total, "lineas": lineas})
    guardar("facturas_llc", filas)
    avisar(f"🧾 {num}: la LLC factura a la SL {euros(total)} por el trabajo de {mes}.")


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
