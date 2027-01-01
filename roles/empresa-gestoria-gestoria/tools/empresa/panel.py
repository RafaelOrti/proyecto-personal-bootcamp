"""Panel de cada rol: una página local con lo que ese rol necesita ver, generada desde el registro."""
import datetime as dt

from . import plantillas as P
from .base import ARCHIVO, empresa_activa, euros, leer, persona, reglas, rol, roles_herramienta
from .crm import ESTADOS, solo_lo_suyo
from .operaciones import resumen_proyectos

CSS = """
:root { --fondo:#f5f7fb; --tarjeta:#fff; --texto:#1d2433; --suave:#5b6475; --borde:#e3e6ee; --acento:#1f4fd1; --ok:#1a7f37; --mal:#c62828; --aviso:#b26a00; }
@media (prefers-color-scheme: dark) { :root { --fondo:#11151d; --tarjeta:#1a1f2b; --texto:#e7eaf0; --suave:#9aa3b5; --borde:#2a3142; --acento:#6c93ff; --ok:#4cc26b; --mal:#ff6b6b; --aviso:#f0a940; } }
* { box-sizing: border-box; }
body { margin:0; font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; background:var(--fondo); color:var(--texto); }
header { padding:20px 24px; border-bottom:1px solid var(--borde); background:var(--tarjeta); display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; }
header h1 { margin:0; font-size:20px; } header p { margin:2px 0 0; color:var(--suave); font-size:13px; }
main { max-width:1200px; margin:0 auto; padding:20px 16px 48px; }
section { margin-bottom:28px; } h2 { font-size:15px; text-transform:uppercase; letter-spacing:.06em; color:var(--suave); margin:0 0 10px; }
.kpis { display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; }
.kpi { background:var(--tarjeta); border:1px solid var(--borde); border-radius:10px; padding:14px; }
.kpi span { color:var(--suave); font-size:12px; } .kpi b { display:block; font-size:22px; margin-top:4px; font-variant-numeric:tabular-nums; }
.ok { color:var(--ok); } .mal { color:var(--mal); } .aviso { color:var(--aviso); }
.tabla { background:var(--tarjeta); border:1px solid var(--borde); border-radius:10px; overflow-x:auto; }
table { width:100%; border-collapse:collapse; font-size:13.5px; } th, td { text-align:left; padding:9px 12px; border-bottom:1px solid var(--borde); white-space:nowrap; }
th { color:var(--suave); font-weight:600; font-size:12px; } td.n, th.n { text-align:right; font-variant-numeric:tabular-nums; }
.columnas { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px; }
.col { background:var(--tarjeta); border:1px solid var(--borde); border-radius:10px; padding:12px; }
.col h3 { margin:0 0 8px; font-size:13px; color:var(--suave); } .ficha { border:1px solid var(--borde); border-radius:8px; padding:8px; margin-bottom:6px; font-size:13px; }
.barra { height:8px; background:var(--borde); border-radius:4px; overflow:hidden; min-width:120px; } .barra i { display:block; height:100%; background:var(--acento); }
.barra.mal i { background:var(--mal); } .vacio { color:var(--suave); font-size:13px; padding:12px; }
"""


def tabla(cab, filas, numericas=()):
    if not filas:
        return '<div class="tabla"><p class="vacio">Nada todavía.</p></div>'
    th = "".join(f'<th class="{"n" if i in numericas else ""}">{P.e(c)}</th>' for i, c in enumerate(cab))
    tr = "".join("<tr>" + "".join(f'<td class="{"n" if i in numericas else ""}">{c}</td>' for i, c in enumerate(f)) + "</tr>"
                 for f in filas)
    return f'<div class="tabla"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def kpi(nombre, valor, clase=""):
    return f'<div class="kpi"><span>{P.e(nombre)}</span><b class="{clase}">{P.e(valor)}</b></div>'


def sec_direccion():
    from .finanzas import calendario
    hoy = dt.date.today()
    mes = hoy.strftime("%Y-%m")
    fac, presus, leads = leer("facturas"), leer("presupuestos"), leer("leads")
    facturado = sum(f["base"] for f in fac if f["fecha"].startswith(mes))
    cobrado = sum(f["base"] for f in fac if (f["cobrada"] or "").startswith(mes))
    vencidas = [f for f in fac if not f["cobrada"] and dt.date.fromisoformat(f["vence"]) < hoy]
    abiertos = [p for p in presus if p["estado"] in ("enviable", "pendiente-ceo")]
    margen = sum(p["margen_pct"] for p in presus) / len(presus) if presus else 0
    m_obj = reglas()["margen"] * 100
    pend_ceo = [p for p in presus if p["estado"] == "pendiente-ceo"]
    liq = [l for l in leer("liquidaciones") if l["estado"] == "preparada"]
    plazos = calendario(dias_aviso=-1)[:4]
    html = '<section><h2>Dirección</h2><div class="kpis">'
    html += kpi("Facturado este mes", euros(facturado)) + kpi("Cobrado este mes", euros(cobrado))
    html += kpi("Vencido sin cobrar", euros(sum(f["total"] for f in vencidas)), "mal" if vencidas else "ok")
    html += kpi(f"Margen medio (objetivo {m_obj:.0f} %)", f"{margen:.1f} %", "ok" if margen >= m_obj else "mal")
    html += kpi("Presupuestos abiertos", f"{len(abiertos)} · {euros(sum(p['precio'] for p in abiertos))}")
    html += kpi("Oportunidades vivas", str(len([l for l in leads if l["estado"] in ("nuevo", "reunion", "presupuesto")])))
    html += "</div>"
    pend = [(f'<b>{P.e(p["numero"])}</b>', P.e(p["cliente"]["nombre"]), euros(p["precio"]), f'<span class="mal">{p["margen_pct"]} %</span>',
             f'<code>./empresa aprobar {P.e(p["numero"])}</code>') for p in pend_ceo]
    pend += [(f'<b>{P.e(l["numero"])}</b>', "Liquidación", euros(sum(x["importe"] for x in l["pagos"])), "—",
              f'<code>./empresa aprobar-pagos {P.e(l["numero"])}</code>') for l in liq]
    html += '<h2 style="margin-top:18px">Pendiente de tu aprobación</h2>' + tabla(["", "Qué", "Importe", "Margen", "Cómo"], pend, (2,))
    html += '<h2 style="margin-top:18px">Próximos plazos fiscales</h2>' + tabla(
        ["Fecha", "Faltan", "Quién", "Qué"], [(c.strftime("%d/%m/%Y"), f"{d} días", x["quien"], P.e(x["que"])) for d, c, x in plazos])
    return html + "</section>"


def sec_finanzas():
    hoy = dt.date.today()
    fac = sorted(leer("facturas"), key=lambda f: f["fecha"], reverse=True)
    pend = [f for f in fac if not f["cobrada"]]
    filas = []
    for f in pend:
        dias = (hoy - dt.date.fromisoformat(f["fecha"])).days
        clase = "mal" if dias >= 30 else "aviso" if dias >= 7 else ""
        filas.append((P.e(f["numero"]), P.e(f["cliente"]["nombre"]), P.e(f["concepto"][:48]), euros(f["total"]),
                      f'<span class="{clase}">{dias} días</span>'))
    liqs = [(P.e(l["numero"]), euros(l["cobrado"]), euros(sum(x["importe"] for x in l["pagos"])), euros(l["reservas"]),
             P.e(l["estado"] + (f" · {l['aprobada_por']}" if l.get("aprobada_por") else ""))) for l in leer("liquidaciones")]
    llc = [(P.e(f["numero"]), P.e(f["mes"]), euros(f["total"])) for f in leer("facturas_llc")]
    fondo = sum(l["reservas"] for l in leer("liquidaciones") if l["estado"] == "aprobada")
    return ('<section><h2>Finanzas · fondo de la empresa</h2><div class="kpis"><div class="kpi"><span>Acumulado para reinvertir '
            '(sin dividendos)</span><b>' + euros(fondo) + '</b></div></div>'
            + '<h2 style="margin-top:18px">Cobros pendientes</h2>' + tabla(["Factura", "Cliente", "Concepto", "Total", "Emitida hace"], filas, (3,))
            + '<h2 style="margin-top:18px">Liquidaciones</h2>' + tabla(["", "Cobrado", "Pagos", "Al fondo", "Estado"], liqs, (1, 2, 3))
            + '<h2 style="margin-top:18px">Facturas de la LLC a la SL</h2>' + tabla(["", "Mes", "Total"], llc, (2,))
            + '<h2 style="margin-top:18px">Últimas facturas</h2>' + tabla(
                ["Factura", "Fecha", "Cliente", "Total", "Cobrada"],
                [(P.e(f["numero"]), f["fecha"], P.e(f["cliente"]["nombre"]), euros(f["total"]),
                  '<span class="ok">' + f["cobrada"] + "</span>" if f["cobrada"] else "—") for f in fac[:12]], (3,))
            + "</section>")


def sec_comercial():
    leads = solo_lo_suyo(leer("leads"))
    presus = solo_lo_suyo(leer("presupuestos"))
    cols = ""
    for e in ESTADOS:
        fichas = "".join(f'<div class="ficha"><b>{P.e(l["cliente"])}</b><br><span style="color:var(--suave)">{P.e(l["origen"])} · {P.e(l["comercial"])}'
                         + (f' · {P.e(l["presupuesto"])}' if l.get("presupuesto") else "") + "</span></div>"
                         for l in leads if l["estado"] == e)
        cols += f'<div class="col"><h3>{e.capitalize()} ({sum(1 for l in leads if l["estado"] == e)})</h3>{fichas or "<span class=vacio>—</span>"}</div>'
    externo = roles_herramienta()[rol()].get("solo_lo_suyo")   # el margen interno no lo ve un comercial a comisión
    pres = [(P.e(p["numero"]), P.e(p["cliente"]["nombre"]), P.e(p["proyecto"][:40]), euros(p["precio"]))
            + (() if externo else (f'<span class="{"ok" if p["margen_pct"] >= reglas()["margen"] * 100 else "mal"}">{p["margen_pct"]} %</span>',))
            + (P.e(p["estado"]),)
            for p in sorted(presus, key=lambda p: p["fecha"], reverse=True)]
    cab = ["", "Cliente", "Proyecto", "Precio"] + ([] if externo else ["Margen"]) + ["Estado"]
    com = {}
    for f in solo_lo_suyo(leer("facturas")):
        if f.get("comision"):
            c = com.setdefault(f["comercial"], [0, 0])
            c[1 if f["cobrada"] else 0] += f["comision"]
    comis = [(P.e(k), euros(v[1]), euros(v[0])) for k, v in com.items()]
    return ('<section><h2>Comercial · oportunidades</h2><div class="columnas">' + cols + "</div>"
            + '<h2 style="margin-top:18px">Presupuestos</h2>' + tabla(cab, pres, (3, 4))
            + '<h2 style="margin-top:18px">Comisiones</h2>' + tabla(["Comercial", "Ya cobrables", "Pendientes de que pague el cliente"], comis, (1, 2))
            + "</section>")


def sec_operaciones():
    filas = []
    for p in resumen_proyectos():
        pct = p["hechas"] / p["previstas"] * 100 if p["previstas"] else 0
        filas.append((P.e(p["numero"]), P.e(p["cliente"]), P.e(p["proyecto"][:40]),
                      f'<div class="barra {"mal" if pct > 100 else ""}"><i style="width:{min(pct, 100):.0f}%"></i></div>',
                      f'{p["hechas"]:.0f} / {p["previstas"]:.0f} h', P.e(", ".join(p["hitos"]) or "—"), P.e(p["estado"])))
    horas = sorted(solo_lo_suyo(leer("horas"), "quien"), key=lambda h: h["fecha"], reverse=True)[:15]
    ult = [(h["fecha"], P.e(h["proyecto"]), P.e(h["quien"]), f'{h["horas"]:.1f} h', P.e(h["nota"] or "")) for h in horas]
    return ('<section><h2>Operaciones · proyectos en marcha</h2>'
            + tabla(["", "Cliente", "Proyecto", "Horas", "", "Hitos facturados", "Estado"], filas, (4,))
            + '<h2 style="margin-top:18px">Últimas horas apuntadas</h2>' + tabla(["Fecha", "Proyecto", "Quién", "Horas", "Qué"], ult, (3,))
            + "</section>")


SECCIONES = {"direccion": sec_direccion, "finanzas": sec_finanzas, "comercial": sec_comercial, "operaciones": sec_operaciones}


def generar(abrir=True):
    r = roles_herramienta()[rol()]
    cuerpo = "".join(SECCIONES[s]() for s in r["panel"])
    quien = persona() or ", ".join(r.get("personas", []))
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Panel · {P.e(r['nombre'])}</title><style>{CSS}</style></head><body>
<header><div><h1>{P.e(empresa_activa()['nombre'])}</h1><p>Panel de {P.e(r['nombre'])} · {P.e(quien)}</p></div>
<p>Actualizado {dt.datetime.now().strftime('%d/%m/%Y %H:%M')}</p></header><main>{cuerpo}</main></body></html>"""
    destino = ARCHIVO / "paneles" / f"panel-{rol()}{('-' + persona().lower().replace(' ', '-')) if persona() else ''}.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")
    print(f"  Panel: {destino}")
    if abrir:
        from .base import abrir as abrir_en_sistema
        abrir_en_sistema(destino)
    return destino
