"""Informe mensual: qué ha entrado, qué falta por cobrar y dónde mejorar, frente a los KPI del CEO."""
import datetime as dt
import math

from . import plantillas as P
from .base import ARCHIVO, avisar, config, emisor, empresa_yaml, euros, html_a_pdf, leer, reglas
from .nube import subir


def objetivo_mes():
    """Facturación objetivo de la fase actual (empresa.yaml → evolucion.mes_tipo)."""
    fase = (config().get("fase") or 1)
    mt = empresa_yaml()["evolucion"]["mes_tipo"]
    fila = next(f for f in mt["filas"] if f["concepto"].startswith("Cobrado a clientes"))
    i = max(0, min(int(fase) - 1, len(fila["valores"]) - 1))
    return fila["valores"][i]


def generar(mes=None):
    if mes is None:  # por defecto, el mes anterior (el informe sale el día 10)
        primero = dt.date.today().replace(day=1)
        mes = (primero - dt.timedelta(days=1)).strftime("%Y-%m")
    facturas, presus = leer("facturas"), leer("presupuestos")
    del_mes = [f for f in facturas if f["fecha"].startswith(mes)]
    cobradas = [f for f in facturas if (f["cobrada"] or "").startswith(mes)]
    hoy = dt.date.today()
    vencidas = [f for f in facturas if not f["cobrada"] and dt.date.fromisoformat(f["vence"]) < hoy]
    pendientes = [f for f in facturas if not f["cobrada"]]
    p_mes = [p for p in presus if p["fecha"].startswith(mes)]
    firmados = [p for p in p_mes if "firma" in p.get("hitos_facturados", [])]

    facturado = sum(f["base"] for f in del_mes)
    cobrado = sum(f["base"] for f in cobradas)
    comisiones = sum(f["comision"] for f in cobradas)
    margen = sum(p["margen_pct"] for p in p_mes) / len(p_mes) if p_mes else None
    objetivo = objetivo_mes()
    m_obj = reglas()["margen"] * 100

    kpis = [
        ("Facturación frente al plan", f"{euros(facturado)} de {euros(objetivo)}", facturado >= objetivo),
        (f"Margen medio ≥ {m_obj:.0f} %", f"{margen:.1f} %" if margen is not None else "sin presupuestos", (margen or 0) >= m_obj),
        ("Cobros vencidos a 0", f"{len(vencidas)} · {euros(sum(f['total'] for f in vencidas))}", not vencidas),
    ]
    mejoras = []
    if facturado < objetivo:
        falta = objetivo - facturado
        if p_mes:
            medio = sum(p["precio"] for p in p_mes) / len(p_mes)
            n = math.ceil(falta / medio)
            mejoras.append(f"Faltan {euros(falta)} para el plan: {n} {'firma' if n == 1 else 'firmas'} más "
                           f"al precio medio de este mes ({euros(medio)}).")
        else:
            mejoras.append(f"Faltan {euros(falta)} para el plan y no ha entrado ningún presupuesto este mes.")
    if margen is not None and margen < m_obj:
        mejoras.append(f"El margen medio baja del {m_obj:.0f} %: revisar descuentos y horas estimadas.")
    if vencidas:
        mejoras.append(f"{len(vencidas)} facturas vencidas: el CEO llama esta semana a "
                       + ", ".join(sorted({f['cliente']['nombre'] for f in vencidas})) + ".")
    if p_mes and len(firmados) / len(p_mes) < 1 / 3:
        mejoras.append(f"Cierre de {len(firmados)} de {len(p_mes)} presupuestos, por debajo de 1 de cada 3.")
    if not mejoras:
        mejoras.append("Todo dentro de objetivos este mes.")

    k_html = "".join(f'<div class="kpi">{P.e(n)}<b class="{"ok" if ok else "mal"}">{P.e(v)}</b></div>' for n, v, ok in kpis)
    cuerpo = f"""<p class="meta">Mes {P.e(mes)} · generado el {hoy.strftime('%d/%m/%Y')}</p>
{k_html}
<h2>Números del mes</h2>
{P.tabla(['', ''], [('Facturado (sin IVA)', euros(facturado)), ('Cobrado (sin IVA)', euros(cobrado)),
                    ('Comisiones a pagar', euros(comisiones)),
                    ('Pendiente de cobro total', euros(sum(f['total'] for f in pendientes))),
                    ('Presupuestos hechos / firmados', f'{len(p_mes)} / {len(firmados)}')], numericas=(1,))}
<h2>Qué mejorar</h2><ul>{''.join('<li>' + P.e(m) + '</li>' for m in mejoras)}</ul>"""
    pdf = html_a_pdf(P.documento(f"Informe {mes}", emisor(), cuerpo), ARCHIVO / "informes" / f"informe-{mes}.pdf")
    subir(silencioso=True)
    texto = (f"📊 Informe {mes}: facturado {euros(facturado)} de {euros(objetivo)} · cobrado {euros(cobrado)} · "
             f"vencidas {len(vencidas)}.\n" + "\n".join("• " + m for m in mejoras))
    print(texto)
    print(f"PDF: {pdf}")
    avisar(texto)
