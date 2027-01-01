"""HTML de los documentos. Un solo estilo para presupuestos, facturas e informes."""
from html import escape

CSS = """
@page { size: A4; margin: 18mm 16mm; }
* { box-sizing: border-box; }
body { font-family: 'Helvetica Neue', Arial, sans-serif; color: #1d2433; font-size: 10.5pt; line-height: 1.45; margin: 0; }
header { display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 3px solid #1f4fd1; padding-bottom: 10px; margin-bottom: 18px; }
header .emisor { font-size: 9pt; color: #555; }
header .emisor b { font-size: 12pt; color: #1d2433; }
h1 { font-size: 20pt; margin: 0 0 4px; color: #1f4fd1; }
h2 { font-size: 12pt; margin: 22px 0 8px; color: #1f4fd1; }
.meta { font-size: 9.5pt; color: #444; }
table { width: 100%; border-collapse: collapse; margin: 6px 0; }
th { text-align: left; background: #eef2fc; font-size: 9pt; padding: 6px 8px; }
td { padding: 6px 8px; border-bottom: 1px solid #e3e6ee; vertical-align: top; }
td.n, th.n { text-align: right; white-space: nowrap; }
tr.total td { font-weight: bold; border-top: 2px solid #1d2433; border-bottom: none; font-size: 11.5pt; }
.caja { background: #f6f8fd; border-left: 4px solid #1f4fd1; padding: 10px 14px; margin: 10px 0; }
.borrador { position: fixed; top: 40%; left: 8%; transform: rotate(-30deg); font-size: 64pt; color: rgba(200,40,40,.12); font-weight: bold; }
footer { margin-top: 28px; font-size: 8.5pt; color: #777; border-top: 1px solid #e3e6ee; padding-top: 8px; }
.kpi { display: inline-block; vertical-align: top; width: 31%; margin: 0 1% 10px 0; padding: 10px; border: 1px solid #e3e6ee; border-radius: 6px; }
.kpi b { display: block; font-size: 15pt; }
.ok { color: #1a7f37; } .mal { color: #c62828; }
"""


def e(x):
    return escape(str(x))


def documento(titulo, emisor, cuerpo, borrador=False):
    datos = "<br>".join(e(x) for x in (emisor.get("nif"), emisor.get("direccion"), emisor.get("email")) if x)
    marca = '<div class="borrador">BORRADOR</div>' if borrador else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<style>{CSS}</style></head><body>{marca}
<header><div><h1>{e(titulo)}</h1></div><div class="emisor"><b>{e(emisor['nombre'])}</b><br>{datos}</div></header>
{cuerpo}</body></html>"""


def tabla(cabecera, filas, numericas=(), total=None):
    th = "".join(f'<th class="{"n" if i in numericas else ""}">{e(c)}</th>' for i, c in enumerate(cabecera))
    tr = ""
    for f in filas:
        tr += "<tr>" + "".join(f'<td class="{"n" if i in numericas else ""}">{e(c)}</td>' for i, c in enumerate(f)) + "</tr>"
    if total:
        tr += '<tr class="total">' + "".join(
            f'<td class="{"n" if i in numericas else ""}">{e(c)}</td>' for i, c in enumerate(total)) + "</tr>"
    cab = f"<thead><tr>{th}</tr></thead>" if any(cabecera) else ""
    return f"<table>{cab}<tbody>{tr}</tbody></table>"
