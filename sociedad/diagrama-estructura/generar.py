#!/usr/bin/env python3
"""Genera estructura-3-opciones.drawio (Velmek / Tecnicode). Base: original-2026-12-17.drawio de Rafa."""
import xml.etree.ElementTree as ET

VERDE = "rounded=1;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;"
ROJO = "rounded=1;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;"
GRIS = "rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#666666;fontColor=#333333;"
PELIGRO = "rounded=1;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;align=left;verticalAlign=top;spacing=10;"
NUM = "rounded=1;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;align=left;verticalAlign=top;spacing=10;"
DUDA = "rounded=1;whiteSpace=wrap;html=1;dashed=1;fillColor=#fff2cc;strokeColor=#d6b656;align=left;spacing=8;"
TXT = "text;html=1;whiteSpace=wrap;strokeColor=none;fillColor=none;align=center;verticalAlign=top;"
ACTOR = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;"
CARRIL = "swimlane;whiteSpace=wrap;html=1;startSize=36;fontSize=15;fontStyle=1;align=left;spacingLeft=12;rounded=1;swimlaneFillColor=#ffffff;"
FLECHA = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"

root = ET.Element("root")
ET.SubElement(root, "mxCell", id="0")
ET.SubElement(root, "mxCell", id="1", parent="0")
n = [1]

def caja(texto, x, y, w, h, estilo=VERDE, padre="1"):
    n[0] += 1
    i = f"c{n[0]}"
    c = ET.SubElement(root, "mxCell", id=i, value=texto, style=estilo, vertex="1", parent=padre)
    ET.SubElement(c, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h)).set("as", "geometry")
    return i

def flecha(a, b, texto="", padre="1", estilo=FLECHA):
    n[0] += 1
    c = ET.SubElement(root, "mxCell", id=f"c{n[0]}", value=texto, style=estilo, edge="1", parent=padre, source=a, target=b)
    ET.SubElement(c, "mxGeometry", relative="1").set("as", "geometry")

def comerciales(x, y, padre):
    a = caja("Comerciales", x, y, 30, 60, ACTOR, padre)
    caja("truco de LinkedIn<br><br>contactar a los que teníamos contrato con la SL", x - 45, y + 85, 125, 80, TXT, padre)
    return a

def lista(titulo, lineas):
    return f"<b>{titulo}</b><br><br>" + "<br><br>".join("• " + l for l in lineas)

ANCHO = 1790
XP, WP, XN, WN = 1110, 340, 1470, 300   # columnas de peligros y de números

# ---------- Título y leyenda ----------
caja("<b>VELMEK / TECNICODE · cómo entra y cómo se reparte el dinero · 4 opciones</b>", 40, 30, 900, 40,
     "text;html=1;whiteSpace=wrap;strokeColor=none;fillColor=none;align=left;fontSize=20;")
caja("Verde = sociedad o paso en España", 1110, 30, 230, 34, VERDE)
caja("Rojo = fuera de España (zona de riesgo)", 1350, 30, 250, 34, ROJO)
caja("Amarillo = peligros", 1610, 30, 110, 34, PELIGRO.replace("align=left;verticalAlign=top;", ""))

# ---------- Punto de partida ----------
p = caja("PUNTO DE PARTIDA", 40, 90, ANCHO, 250, CARRIL)
mm = caja("Mercado mundial<br>=<br>CACA", 40, 70, 130, 60, GRIS, p)
me = caja("Mercado España<br>=<br>Posibilidades", 210, 70, 130, 60, GRIS, p)
au = caja("Autónomo", 410, 70, 120, 60, VERDE, p)
jm = caja("José María", 625, 60, 30, 60, ACTOR, p)
caja("Ya paga autónomo y me ha comentado que el mantenimiento de la SL es casi igual.<br>"
     "Solo hay que pagar la creación: 1,5k (podemos sacar efectivo de Codeintime; son 3k más).",
     520, 150, 250, 90, TXT, p)
vs = caja("VELMEK<br>SL", 860, 70, 130, 60, VERDE, p)
co = comerciales(1120, 60, p)
flecha(me, au, padre=p); flecha(au, jm, padre=p); flecha(jm, vs, padre=p); flecha(co, vs, padre=p)

# ---------- Opción 1 ----------
o1 = caja("OPCIÓN 1 · Vender con las marcas, facturar por Velmek SL y pasar a Tecnicode LLC la parte de los 3", 40, 370, ANCHO, 370, CARRIL)
c1 = comerciales(55, 80, o1)
t1 = caja("TECNICODE<br>MARCA", 170, 65, 120, 55, VERDE, o1)
v1 = caja("VELMEK<br>MARCA", 170, 125, 120, 55, VERDE, o1)
s1 = caja("<b>VELMEK SL</b><br>factura al cliente<br>(José María)", 370, 75, 170, 90, VERDE, o1)
l1 = caja("<b>TECNICODE<br>LLC</b>", 620, 90, 130, 60, ROJO, o1)
q1 = caja("<b>70 % (tras el 30 % comercial)</b><br>se divide entre los 5<br>a partes iguales", 370, 200, 170, 70, VERDE, o1)
k1 = caja("José María y Garín: 2/5<br>su parte se queda en Velmek", 370, 280, 170, 40, GRIS, o1)
r1 = caja("<b>A la LLC van 3/5 del 70 %</b><br>la parte de Rafa, Christian y Miguel<br><br>"
          "Variante: Garín se queda fuera, José María entra como project manager y nosotros cobramos nuestra parte por la LLC.",
          810, 55, 270, 150, DUDA, o1)
flecha(c1, t1, padre=o1); flecha(t1, s1, "VENDER", o1); flecha(v1, s1, padre=o1)
flecha(s1, l1, "1 · FACTURA", o1); flecha(l1, r1, padre=o1); flecha(s1, q1, padre=o1); flecha(q1, k1, padre=o1)
caja(lista("PELIGROS", [
    "Velmek SL es de 5 socios: seguramente habría que dividirlo entre 5.",
    "La variante B deja fuera a Garín: conflicto con él y con José María.",
    "José María es el administrador: él responde de esas facturas a la LLC.",
    "Viviendo en España, lo que entra en la LLC se declara aquí igual. Sin declarar es lo más peligroso de todo el esquema.",
]), XP, 50, WP, 305, PELIGRO, o1)
caja(lista("CON 100.000 € DE VENTA (IVA aparte: 21.000 a Hacienda)", [
    "Comercial 30 %: 30.000 · quedan 70.000",
    "Entre 5: 14.000 por cabeza",
    "José María y Garín (2/5): 28.000, se queda en Velmek",
    "A la LLC (3/5): 42.000",
    "<b>TOTAL COSTES FIJOS: ~2.200 €/año</b> (LLC: renovación 1.700 + manager 499 $) → quedan 39.800",
    "Por cabeza (÷3): ~13.270, antes del impuesto personal de cada uno",
]), XN, 50, WN, 305, NUM, o1)

# ---------- Opción 2 ----------
o2 = caja("OPCIÓN 2 · Operar por Velmek SL, guardar la parte de Tecnicode y montar después Tecnicode SL (la lleva Miguel)", 40, 770, ANCHO, 470, CARRIL)
c2 = comerciales(55, 100, o2)
t2 = caja("TECNICODE<br>MARCA", 170, 85, 120, 55, VERDE, o2)
v2 = caja("VELMEK<br>MARCA", 170, 145, 120, 55, VERDE, o2)
s2 = caja("<b>VELMEK SL</b><br><br>21 % IVA: no se cuenta<br>Sociedades: 25 % del beneficio<br><br>30 % COMERCIAL<br>15 % VELMEK<br>55 % GUARDADO PARA TECNICODE",
          360, 50, 190, 190, VERDE, o2)
m2 = caja("<b>MANTENIMIENTO</b><br>Se pagan servidores.<br>El beneficio se queda guardado en la empresa.<br><br>ESPERAR HASTA GANAR 2K",
          360, 265, 190, 140, VERDE, o2)
g2 = caja("55 % guardado<br><br>TECNICODE ES PROVEEDOR DE VELMEK", 610, 95, 140, 100, VERDE, o2)
ts2 = caja("<b>TECNICODE SL</b><br>(Miguel)", 810, 115, 120, 60, VERDE, o2)
d2 = caja("DEJAR EL DINERO", 975, 60, 110, 50, VERDE, o2)
a2 = caja("SE VAN CREANDO OTRAS SL", 975, 125, 110, 50, VERDE, o2)
b2 = caja("SECTOR INMOBILIARIO", 975, 185, 110, 50, VERDE, o2)
h2 = caja("<b>HOLDING</b><br>recibe el dinero: ~1,25 %<br>(el IRPF llega al sacarlo a tu cuenta)", 950, 250, 150, 85, VERDE, o2)
py = caja("PARAGUAY", 810, 255, 120, 50, ROJO, o2)
l2 = caja("<b>TECNICODE<br>LLC</b>", 810, 345, 120, 60, ROJO, o2)
flecha(c2, t2, padre=o2); flecha(t2, s2, padre=o2); flecha(v2, s2, padre=o2)
flecha(s2, g2, padre=o2); flecha(s2, m2, padre=o2); flecha(g2, ts2, "2", o2); flecha(m2, ts2, padre=o2)
flecha(ts2, d2, padre=o2); flecha(d2, a2, padre=o2); flecha(a2, b2, padre=o2); flecha(b2, h2, padre=o2)
flecha(ts2, py, padre=o2); flecha(py, l2, padre=o2)
caja(lista("PELIGROS", [
    "Lo guardado en Velmek es de Velmek (5 socios) hasta que se traspase: hace falta un papel firmado.",
    "Si Velmek cierra el año sin una factura real de Tecnicode, paga el 25 % también por ese 55 %.",
    "Pasarlo después a Tecnicode SL exige facturas por trabajo real y a precio de mercado. Scala (Rosa, 9-nov) ya avisó de esto mismo con la SL de Ari.",
    "Ceder clientes y mantenimientos: contrato de cesión y permiso de cada cliente.",
    "Rojo (Paraguay → LLC): viviendo en España se declara aquí igual.",
]), XP, 50, WP, 405, PELIGRO, o2)
caja(lista("CON 100.000 € DE VENTA (IVA aparte: 21.000 a Hacienda)", [
    "Comercial 30.000 · Velmek 15.000 · guardado 55.000",
    "<b>TOTAL COSTES FIJOS: 0 €</b> para Tecnicode durante el puente (los de la SL los cubre Velmek con su 15 %)",
    "Sin Tecnicode SL que facture: Sociedades 13.750 en Velmek → quedan 41.250, de los 5 socios",
    "Repartido como dividendo de Velmek: Rafa 9.625 · Christian 6.190 · Miguel 6.190 · José María y Garín 19.250",
    "En la cuenta de cada uno: Rafa ~7.720 · Christian ~5.010 · Miguel ~5.010",
    "Con Tecnicode SL ya creada: números de la opción 3",
]), XN, 50, WN, 405, NUM, o2)

# ---------- Opción 3 ----------
o3 = caja("OPCIÓN 3 · Empezar ya con Tecnicode SL (Velmek queda fuera)", 40, 1270, ANCHO, 470, CARRIL)
c3 = comerciales(55, 80, o3)
cl = caja("CLIENTE", 170, 85, 110, 60, VERDE, o3)
t3 = caja("TECNICODE<br>MARCA", 330, 85, 120, 60, VERDE, o3)
ts3 = caja("<b>TECNICODE SL</b><br>Miguel administrador<br>Rafa 51 % socio", 510, 70, 170, 90, VERDE, o3)
d3 = caja("DEJAR EL DINERO", 740, 90, 110, 50, VERDE, o3)
a3 = caja("SE VAN CREANDO OTRAS SL", 905, 50, 180, 45, VERDE, o3)
b3 = caja("SECTOR INMOBILIARIO", 905, 105, 180, 45, VERDE, o3)
h3 = caja("<b>HOLDING</b><br>recibe el dinero: ~1,25 %<br>(el IRPF llega al sacarlo a tu cuenta)", 905, 160, 180, 80, VERDE, o3)
flecha(c3, cl, padre=o3); flecha(cl, t3, padre=o3); flecha(t3, ts3, padre=o3); flecha(ts3, d3, padre=o3)
flecha(d3, a3, padre=o3); flecha(d3, b3, padre=o3); flecha(d3, h3, padre=o3)
caja("Velmek queda fuera: no factura ni cobra nada de estas ventas.", 470, 180, 260, 40, TXT, o3)
caja("<b>EJEMPLO DE UN MES (tus números)</b>", 40, 300, 400, 26, TXT.replace("align=center", "align=left"), o3)
e = [caja("Cliente paga<br><b>12K</b> + % comerciales", 40, 335, 150, 60, GRIS, o3),
     caja("Entran<br><b>10K</b>", 220, 335, 110, 60, GRIS, o3),
     caja("<b>600</b><br>autónomo de Miguel", 360, 335, 140, 60, GRIS, o3),
     caja("<b>6K</b> equipo<br>2K por cabeza × 3", 530, 335, 150, 60, GRIS, o3),
     caja("<b>3K beneficio</b><br>750 Hacienda (25 %)<br>2.250 en la empresa", 710, 335, 170, 60, GRIS, o3)]
for a, b in zip(e, e[1:]):
    flecha(a, b, padre=o3)
caja("Mantenimiento:<br><b>1K</b> · <b>500</b>", 910, 335, 175, 60, GRIS, o3)
caja("Los 2K por cabeza salen por nómina o factura: cada uno paga su IRPF.", 530, 405, 350, 40, TXT.replace("align=center", "align=left"), o3)
caja(lista("PELIGROS Y COSTES", [
    "Cuesta desde el primer día aunque no haya ventas: crear ~1,5k, gestoría y el autónomo de Miguel (~600/mes).",
    "Miguel es el administrador y responde él: pacto de socios firmado que recoja tu 51 %.",
    "Con el 51 %, si trabajas en ella puede tocarte autónomo: preguntarlo al gestor.",
    "A favor: no hay traspasos después, nada rojo, y posible 15 % de Sociedades los dos primeros años con beneficio (confirmar).",
]), XP, 50, WP, 395, PELIGRO, o3)
caja(lista("CON 100.000 € DE VENTA (IVA aparte: 21.000 a Hacienda)", [
    "<b>TOTAL COSTES FIJOS: ~10.500 € el año 1</b> (crear 1.500 + gestoría 1.800 + autónomo de Miguel 7.200). Después ~9.000 €/año",
    "Comercial 30.000 · Tecnicode SL 70.000 (sin el 15 % de Velmek)",
    "70.000 − 10.500 − Sociedades 14.875 → quedan 44.625",
    "Por cabeza (÷3): 14.875 → ~11.870 en su cuenta",
    "Si se queda en la SL o en el holding: sin IRPF",
]), XN, 50, WN, 395, NUM, o3)

# ---------- Opción 4 ----------
o4 = caja("OPCIÓN 4 · Tecnicode SL y los tres cobramos como autónomos (cada uno factura su trabajo a la SL)", 40, 1770, ANCHO, 420, CARRIL)
c4 = comerciales(55, 80, o4)
cl4 = caja("CLIENTE", 170, 85, 110, 60, VERDE, o4)
t4 = caja("TECNICODE<br>MARCA", 330, 85, 120, 60, VERDE, o4)
ts4 = caja("<b>TECNICODE SL</b><br>Miguel administrador", 510, 70, 170, 90, VERDE, o4)
vs4 = caja("<b>VELMEK SL</b><br>(José María)", 510, 215, 170, 55, VERDE, o4)
au4 = [caja(f"<b>{x}</b><br>autónomo", 760, y, 130, 48, VERDE, o4) for x, y in (("Rafa", 45), ("Christian", 103), ("Miguel", 161))]
pg = caja("<b>Cada uno paga</b><br>cuota de autónomo<br>su gestoría<br>su IRPF", 940, 70, 145, 110, GRIS, o4)
flecha(c4, cl4, padre=o4); flecha(cl4, t4, padre=o4); flecha(t4, ts4, padre=o4)
flecha(ts4, vs4, "factura real cada mes<br>si una vende lo de la otra", o4, FLECHA + "startArrow=classic;startFill=1;")
for a in au4:
    flecha(ts4, a, padre=o4); flecha(a, pg, padre=o4)
caja("La SL reparte casi todo en facturas de los tres: apenas le queda beneficio y apenas paga Sociedades.", 510, 300, 575, 40, TXT.replace("align=center", "align=left"), o4)
caja(lista("PELIGROS Y COSTES", [
    "Cuota de autónomo sin descuentos: ~315 €/mes cada uno (3.780/año), haya ventas o no.",
    "Gestoría: SL ~1.800/año, más ~600/año por cada autónomo.",
    "Los tres de alta y facturando trabajo real cada mes, a precio de mercado (socio y SL son partes vinculadas).",
    "Se paga IRPF por la escala general: sale más alto que el dividendo para quien ya tiene sueldo.",
    "A favor: todo en España, se cotiza y el dinero llega cada mes.",
]), XP, 50, WP, 345, PELIGRO, o4)
caja(lista("CON 100.000 € DE VENTA (IVA aparte: 21.000 a Hacienda)", [
    "<b>TOTAL COSTES FIJOS: ~16.440 € el año 1</b>: SL 3.300 (crear 1.500 + gestoría 1.800) + 4.380 por cabeza × 3 (autónomo 3.780 + gestoría 600). Después ~14.940 €/año",
    "VENDE VELMEK, 55.000: − 3.300 → 51.700 en facturas → 17.230 por cabeza − 4.380 = 12.850 antes de IRPF",
    "VENDE TECNICODE DIRECTO, 70.000: 66.700 → 22.230 por cabeza − 4.380 = 17.850 antes de IRPF",
    "Con IRPF del 37 %: ~8.100 y ~11.250 en la cuenta de cada uno",
]), XN, 50, WN, 345, NUM, o4)

mx = ET.Element("mxfile", host="app.diagrams.net")
d = ET.SubElement(mx, "diagram", name="Page-1", id="UYkbAHHjiOem3lFtnxSH")
g = ET.SubElement(d, "mxGraphModel", grid="1", page="0", gridSize="10", guides="1", tooltips="1", connect="1",
                  arrows="1", fold="1", pageScale="1", pageWidth="1870", pageHeight="1720", math="0", shadow="0")
g.append(root)
ET.indent(mx)
ET.ElementTree(mx).write("estructura-3-opciones.drawio", encoding="utf-8", xml_declaration=False)
print("ok", n[0], "celdas")
