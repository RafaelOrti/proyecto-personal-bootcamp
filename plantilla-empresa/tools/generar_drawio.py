"""Genera diagramas/plan-empresa.drawio a partir de empresa.yaml.

Uso: .venv/bin/python tools/generar_drawio.py [--preview]
Con --preview además dibuja cada página en diagramas/preview/*.png para revisarlas sin draw.io.
"""
import math
import pathlib
import re
import sys
from xml.sax.saxutils import escape

import yaml

BASE = pathlib.Path(__file__).resolve().parent.parent
D = yaml.safe_load((BASE / "empresa.yaml").read_text(encoding="utf-8"))
E1 = D["empresas"][0]
# Nombre con la hora: VS Code no recarga un .drawio abierto, así que cada versión va en un archivo nuevo.
SALIDA = BASE / "diagramas" / f"plan-empresa-{__import__('datetime').datetime.now():%Y%m%d-%H%M}.drawio"
ANCHO = 1160

COLORES = {
    "fabrica":  ("#e1d5e7", "#9673a6"),
    "empresa":  ("#dae8fc", "#6c8ebf"),
    "persona":  ("#d5e8d4", "#82b366"),
    "hacienda": ("#f8cecc", "#b85450"),
    "externo":  ("#f5f5f5", "#666666"),
    "llc":      ("#fff2cc", "#d6b656"),
    "sistema":  ("#ffe6cc", "#d79b00"),
    "cabecera": ("#c9d3df", "#6b7c93"),
    "nota":     ("#ffffff", "#999999"),
}
NOMBRES = {"comercial": "Comercial", "tecnico": "Técnico", "ceo": "CEO", "socios": "Socios (Rafa y Paula)",
           "sistema": "Sistema automático", "cualquiera": "Cualquiera del equipo", "comerciales": "Comerciales"}


SUELDO_MAX = 2000   # empresa.yaml → automatizacion.liquidacion.sueldo_maximo


def markup(texto):
    """Texto con <b>, <i> y saltos de línea → HTML de draw.io, escapando todo lo demás."""
    t = re.sub(r"&(?!amp;|lt;|gt;|quot;)", "&amp;", str(texto))
    t = re.sub(r"<(?!/?(?:b|i)>)", "&lt;", t)
    return t.replace("\n", "<br>")


def lineas(texto, ancho, tam=12):
    por_linea = max(8, int(ancho / (tam * 0.55)))
    limpio = re.sub(r"</?[bi]>", "", str(texto))
    return sum(max(1, math.ceil(len(l) / por_linea)) for l in limpio.split("\n"))


class Pagina:
    def __init__(self, nombre):
        self.nombre = nombre
        self.celdas, self.cajas, self.flechas, self.ops = [], {}, [], []
        self.alto = 827
        self.ancho = ANCHO
        self._n = 0

    def _id(self):
        self._n += 1
        return f"c{self._n}"

    def caja(self, clave, texto, x, y, w, h, tipo="empresa", discontinua=False, tam=12, alinear="center", forma=""):
        self.ops.append(("c", clave, texto, x, y, w, h, tipo, discontinua, tam, alinear, forma))
        relleno, borde = COLORES[tipo]
        letra = "#000000"
        base = "rhombus;" if forma == "rombo" else "rounded=1;arcSize=6;"
        estilo = (f"{base}whiteSpace=wrap;html=1;fillColor={relleno};strokeColor={borde};fontColor={letra};"
                  f"fontSize={tam};align={alinear};verticalAlign=middle;spacing=6;")
        if discontinua:
            estilo += "dashed=1;"
        cid = self._id()
        self.cajas[clave] = (cid, x, y, w, h, texto, tipo, discontinua)
        self.alto = max(self.alto, y + h + 40)
        self.ancho = max(self.ancho, x + w)
        valor = escape(markup(texto), {'"': "&quot;"})
        self.celdas.append(f'<mxCell id="{cid}" value="{valor}" style="{estilo}" vertex="1" parent="1">'
                           f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return clave

    def flecha(self, origen, destino, texto="", discontinua=False, extra=""):
        self.ops.append(("f", origen, destino, texto, discontinua, extra))
        cid = self._id()
        estilo = "edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;fontSize=11;labelBackgroundColor=#ffffff;" + extra
        if discontinua:
            estilo += "dashed=1;"
        self.flechas.append((origen, destino, texto))
        valor = escape(markup(texto), {'"': "&quot;"})
        self.celdas.append(f'<mxCell id="{cid}" value="{valor}" style="{estilo}" edge="1" parent="1" '
                           f'source="{self.cajas[origen][0]}" target="{self.cajas[destino][0]}">'
                           f'<mxGeometry relative="1" as="geometry"/></mxCell>')

    def xml(self, i):
        return (f'<diagram id="p{i}" name="{escape(self.nombre)}"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" '
                f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.ancho + 40}" '
                f'pageHeight="{self.alto}" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
                f'{"".join(self.celdas)}</root></mxGraphModel></diagram>')


# Puntos de salida y entrada para que las flechas no crucen el texto de las cajas.
LADO = "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"
SALTO = "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"


def apilar(nombre, titulo, subtitulo, funciones):
    """Junta varias páginas en una, una debajo de otra; el título de cada una queda como cabecera de bloque."""
    p = nueva(nombre, titulo, subtitulo)
    y0 = 80
    for n, f in enumerate(funciones):
        sub = f()
        alto = max(y + h for (_, _, y, _, h, *_) in sub.cajas.values())
        for op in sub.ops:
            if op[0] == "c":
                _, clave, texto, x, y, w, h, tipo, disc, tam, alinear, forma = op
                if clave == "titulo":
                    texto, tipo = texto.replace("\n", " · "), "fabrica"
                    h = 34
                p.caja(f"{n}-{clave}", texto, x, y - 10 + y0, w, h, tipo, disc, tam, alinear, forma)
            else:
                _, o, d, texto, disc, extra = op
                p.flecha(f"{n}-{o}", f"{n}-{d}", texto, disc, extra)
        y0 += alto + 40
    return p


def nueva(nombre, titulo, subtitulo, ancho=ANCHO - 20):
    p = Pagina(nombre)
    p.caja("titulo", f"<b>{titulo}</b>\n{subtitulo}", 20, 10, ancho, 54, "nota", tam=14)
    return p


def tabla(p, clave, columnas, filas, y=84, tipos=None, tam=11):
    """columnas: [(título, ancho)]; filas: listas de textos; tipos(fila, col, valor) → color."""
    x = 20
    for j, (t, w) in enumerate(columnas):
        p.caja(f"{clave}-h{j}", f"<b>{t}</b>", x, y, w - 6, 34, "cabecera", tam=tam)
        x += w
    y += 40
    for i, fila in enumerate(filas):
        h = max(34, max(lineas(v, w - 14, tam) for v, (_, w) in zip(fila, columnas)) * (tam + 5) + 12)
        x = 20
        for j, (v, (_, w)) in enumerate(zip(fila, columnas)):
            tipo = tipos(i, j, v) if tipos else ("persona" if j == 0 else "nota")
            p.caja(f"{clave}-{i}-{j}", v, x, y, w - 6, h, tipo, tam=tam, alinear="left" if j == 0 else "center")
            x += w
        y += h + 6
    return y


def pasos(p, lista, y0=90):
    for i, s in enumerate(lista):
        fila, col = divmod(i, 4)
        tipo = "sistema" if s.get("auto") else "persona"
        p.caja(f"s{i}", f"<b>{i + 1}. {s['paso']}</b>\n<i>{s['quien']}</i>\n{s['herramienta']}",
               20 + col * 290, y0 + fila * 220, 250, 120, tipo)
        if i:
            p.flecha(f"s{i - 1}", f"s{i}")
    y = y0 + math.ceil(len(lista) / 4) * 220
    p.caja("leyenda", "Naranja: lo hace el sistema (Claude Code y la aplicación) · Verde: lo hace una persona",
           20, y, ANCHO - 20, 34, "nota", tam=11)


def lista(items):
    return "\n".join(f"• {x}" for x in items)


# ------------------------------------------------------------------ páginas


def seccion(p, clave, texto, y, ancho=ANCHO - 20):
    p.caja(clave, f"<b>{texto}</b>", 20, y, ancho, 30, "empresa", tam=13, alinear="left")
    return y + 40


def pc(v):
    return (f"{v:.2f}".rstrip("0").rstrip(".").replace(".", ",")) + " %"


def eur(v):
    return f"{v:,.0f} €".replace(",", ".")


# ------------------------------------------------------------------ páginas



# ------------------------------------------------------------------ páginas (versión simple: 5 pestañas)

def zona(p, clave, texto, x, y, w, h, tipo):
    p.caja(f"zona-{clave}", "", x, y, w, h, tipo)
    p.caja(f"zona-{clave}-t", f"<b>{texto}</b>", x + 10, y + 8, 640, 28, tipo, tam=13, alinear="left")


def carriles(p, clave, nombres, y, alto=92, ancho=ANCHO - 20):
    pos = {}
    for i, n in enumerate(nombres):
        yy = y + i * alto
        p.caja(f"zona-{clave}{i}", f"<b>{n}</b>", 20, yy, ancho, alto - 6, "nota", tam=11, alinear="left")
        pos[n] = yy
    return pos, y + len(nombres) * alto


def fila_pasos(p, clave, pasos_, y, x0=40, w=150, dx=170, h=60):
    for i, (t, tipo) in enumerate(pasos_):
        p.caja(f"{clave}{i}", t, x0 + i * dx, y, w, h, tipo, tam=11)
        if i:
            p.flecha(f"{clave}{i - 1}", f"{clave}{i}", extra=LADO)


def mapa():
    W = 1720
    p = nueva("Mapa", "La empresa en una vista",
              "Quién es dueño · quién lleva cada área · cómo se trabaja y qué pasa si algo va mal · fases, objetivos y sueldos", ancho=W)
    zona(p, "d", "Dueños de la SL", 20, 80, W, 150, "fabrica")
    duenos = [("rp", "<b>Rafa + Paula</b>\nvía la LLC · <b>45 %</b>\n(50 % menos lo de Antonio)", "fabrica"),
              ("ch", "<b>Christian</b>\n<b>25 %</b> → 16,67 % con CEO", "persona"), ("mi", "<b>Miguel</b>\n<b>25 %</b> → 16,67 % con CEO", "persona"),
              ("ce", "<b>CEO</b> (desde la fase 2)\n<b>16,67 %</b> + 1.000 € al empezar", "persona"),
              ("an", "<b>Antonio</b> · <b>5 %</b>\npresta su SL al inicio; sale de la mitad de Rafa y Paula", "externo")]
    for i, (k, t, tipo) in enumerate(duenos):
        p.caja(k, t, 40 + i * 340, 125, 320, 80, tipo, tam=12)
    zona(p, "a", "Áreas y responsables", 20, 250, W, 170, "empresa")
    areas_ = [("Arquitectura de empresa", "<b>Rafa · siempre</b>\nestructura, productos, sistemas y legal", "fabrica"),
              ("Arquitectura de negocio", "<b>Paula · siempre</b>\nvisión de negocio y comercial, contactos y alianzas", "fabrica"),
              ("Dirección", "<b>Rafa → CEO</b>", "fabrica"), ("Finanzas", "<b>Paula → CEO</b>\nfacturas, cobros, pagos", "fabrica"),
              ("Ventas y marketing", "<b>Miguel</b>\n+ marketing y comerciales al crecer", "persona"),
              ("Operaciones", "<b>Christian</b>\n+ programadores al crecer", "persona"), ("Comerciales", "a comisión: <b>30 %</b>\na sueldo desde 500.000 €/año", "externo")]
    for i, (a, q, tipo) in enumerate(areas_):
        p.caja(f"ar{i}", f"<b>{a}</b>\n{q}", 40 + i * 240, 290, 225, 112, tipo, tam=12)

    zona(p, "t", "Cómo se trabaja (arriba, cada hito; debajo, qué pasa si algo va mal)", 20, 440, W, 360, "persona")
    hitos = [("<b>1 · Comercial</b>\ntrae el cliente", "externo"),
             ("<b>2 · Primera reunión</b>\nMiguel + Christian con el cliente, grabada", "persona"),
             ("<b>3 · IA</b>\npresupuesto, plazo, coste interno, plan de mantenimiento y contrato", "sistema"),
             ("<b>4 · Cliente firma</b>", "externo"),
             ("<b>5 · Cliente paga el 40 %</b>\n(no se empieza sin él)", "externo"),
             ("<b>6 · Comercial cobra</b>\nsu 30 % del total, de una vez", "persona"),
             ("<b>7 · Christian desarrolla</b>\ncon programadores y Claude Code; cada mes enseña el avance al cliente en persona", "persona"),
             ("<b>8 · Mitad del desarrollo</b>\nentrega parcial · cliente paga 30 % (todo para la empresa)", "externo"),
             ("<b>9 · Entrega final y cierre</b>\ncliente paga 30 % (todo para la empresa) · garantía 3 meses", "externo"),
             ("<b>10 · Mantenimiento</b>\ncuota mensual, sin comisión · lo resuelve la IA y Christian da el OK", "llc")]
    for i, (t, tipo) in enumerate(hitos):
        p.caja(f"h{i}", t, 40 + i * 168, 485, 155, 100, tipo, tam=11)
        if i:
            p.flecha(f"h{i - 1}", f"h{i}", extra=LADO)
    problemas = {
        2: "<b>Si baja del 40 % de margen</b>: la aplicación avisa, pero sale igual",
        3: "<b>Si no firma</b>: Miguel llama a los 7 días; a los 30 se archiva",
        4: "<b>Si no paga</b>: recordatorio a los 7 y 15 días, llamada a los 30",
        5: "<b>Si cancela</b> antes de terminar: el comercial devuelve la parte proporcional de su 30 %",
        6: "<b>Si pide cambios</b> fuera del alcance: presupuesto aparte. <b>Si hay retraso</b>: Christian avisa antes; si es culpa nuestra, se compensa con horas",
        7: "<b>Si no valida</b> la entrega parcial: reunión, lista de correcciones y paga al cerrarlas",
        8: "<b>Si hay un error</b>: se arregla gratis en la garantía; los graves en menos de 48 h",
        9: "<b>Si se queja</b>: Dirección le llama en 24 h. <b>Si pasa de horas</b>: aviso al 80 % y hora extra con su visto bueno. <b>Baja</b>: 30 días de preaviso",
    }
    for i, t in problemas.items():
        p.caja(f"x{i}", t, 40 + i * 168, 625, 155, 155, "hacienda", tam=10)
        p.flecha(f"h{i}", f"x{i}", discontinua=True, extra=SALTO)

    zona(p, "f", "Fases: lo que hay que facturar, a dónde va cada euro y lo que cobra cada uno", 20, 820, W, 330, "sistema")
    textos = [
        "<b>Fase 0 · meses 1-3 · montaje</b>\n\n• Facturación: 0 €\n• Sueldos: ninguno\n• Se factura desde la SL de Antonio\n\n"
        "<b>% de la SL</b>\n• Rafa y Paula 45 % · Antonio 5 %\n• Christian 25 % · Miguel 25 %",
        "<b>Fase 1 · meses 4-9</b>\n<b>100.000 €/año</b> (8.300 €/mes)\n\n• 30 % comerciales\n• 17 % programadores, servidores e IA (LLC)\n"
        "• 48 % sueldos (LLC): Rafa, Paula, Christian y Miguel hasta 1.000 €\n• 5 % beneficio → 1 % sociedades · 4 % fondo para reinvertir\n\n"
        "<b>% de la SL</b>\n• Rafa y Paula 45 % · Antonio 5 %\n• Christian 25 % · Miguel 25 %",
        "<b>Fase 2 · meses 10-15</b>\n<b>180.000 €/año</b> (15.000 €/mes)\n\n• 30 % comerciales\n• 17 % costes (LLC), con el 2.º programador a 1.000 €\n"
        "• 47 % sueldos: los cuatro hasta 1.500 € · CEO 1.000 €\n• 6,3 % beneficio → 1,3 % sociedades · 5 % fondo para reinvertir\n\n"
        "<b>% de la SL</b>\n• Rafa y Paula 45 % · Antonio 5 %\n• Christian, Miguel y CEO 16,67 % c/u\n• Se crea la SL propia; entra la gestoría",
        "<b>Fase 3 · meses 16-27</b>\n<b>276.000 €/año</b> (23.000 €/mes)\n\n• 30 % comerciales\n• 17 % costes (LLC): programadores a 1.000 € c/u\n"
        "• 43,5 % sueldos: Rafa, Paula, Christian, Miguel y CEO 2.000 €\n• 9,5 % beneficio → 1,9 % sociedades · 7,6 % fondo para reinvertir\n\n"
        "<b>% de la SL</b>\n• Rafa y Paula 45 % · Antonio 5 %\n• Christian, Miguel y CEO 16,67 % c/u\n• + comerciales y programadores",
        "<b>Fase 4 · mes 28+</b>\n<b>más de 276.000 €/año</b>\n\n• Mismo reparto: 30 % comerciales · 17 % costes\n• Sueldos: 2.000 € como máximo · sin dividendos\n"
        "• El día a día va solo; Rafa y Paula, arquitectura\n\n<b>% de la SL</b> (si entra alguien con el 10 %)\n• Rafa y Paula 40,5 % · Antonio 4,5 %\n"
        "• Christian, Miguel y CEO 15 % c/u\n• Persona nueva 10 %",
    ]
    for i, t in enumerate(textos):
        p.caja(f"fa{i}", t, 40 + i * 340, 865, 320, 265, "empresa", tam=11, alinear="left")
        if i:
            p.flecha(f"fa{i - 1}", f"fa{i}", extra=LADO)
    return p


def areas():
    p = nueva("Áreas y responsables", "Áreas y responsables",
              "Un solo nombre por área. La arquitectura se queda siempre con Rafa y Paula; el día a día pasa al CEO. Morado: Rafa o Paula · Verde: el equipo")
    filas = [
        ["Arquitectura de empresa", "Ideas de negocio, estructura interna, productos nuevos, sistemas y legal", "Rafa", "Rafa", "Rafa (siempre)"],
        ["Arquitectura de negocio", "Visión de negocio y comercial, contactos, alianzas, mercados", "Paula", "Paula", "Paula (siempre)"],
        ["Dirección", "Día a día, crecimiento, equipo", "Rafa", "Rafa + CEO", "CEO"],
        ["Finanzas", "Facturas, cobros y pagos: los hace el sistema; una persona revisa y aprueba", "Paula", "Paula + CEO, gestoría", "CEO + gestoría"],
        ["Ventas y marketing", "Comerciales, clientes hasta la firma, propuestas, material", "Miguel", "Miguel + 1 de marketing", "Miguel + equipo de marketing y comerciales"],
        ["Operaciones", "Desarrollo, entregas, mantenimiento", "Christian", "Christian + 2.º programador", "Christian + más programadores"],
    ]
    def tipo(i, j, v):
        if j == 0:
            return "empresa"
        if j in (2, 3, 4):
            return "fabrica" if ("Rafa" in v or "Paula" in v) else "persona"
        return "nota"
    y = tabla(p, "ar", [("Área", 220), ("Qué incluye", 380), ("Fases 0-1", 160), ("Fase 2", 200), ("Fase 3+", 220)], filas, tipos=tipo)
    p.caja("reg", "<b>Reglas de decisión</b>\n• Una propuesta sale sola siempre; si el margen baja del 40 %, la aplicación avisa.\n"
           "• Pagos: la liquidación deja el CSV de transferencias y el CEO lo sube al banco. Más de 1.000 € fuera de la liquidación: socios.\n"
           "• Los socios deciden lo estructural: CEO, porcentajes, presupuesto anual, en qué se reinvierte el fondo, capital, venta.",
           20, y + 14, ANCHO - 20, 100, "nota", alinear="left", tam=11)
    return p


# Comerciales a sueldo: fijo al mes, coste de empresa con la Seguridad Social y un pequeño incentivo sobre lo facturado.
COM_SUELDO, SS, INCENTIVO = 2500, 0.32, 0.05


def escenarios():
    # facturación, sueldo de cada socio que trabaja al mes, personas extra (marketing, administración) a 2.000 €/mes,
    # impuesto de sociedades y comerciales que harían falta a sueldo. Desde 500.000 € los comerciales van a sueldo.
    esc = [(100000, 1000, 0, 0.20, 1), (300000, 2000, 0, 0.20, 2), (500000, 2500, 1, 0.20, 2),
           (1000000, 3500, 3, 0.25, 4), (2000000, 5000, 8, 0.25, 7), (3000000, 6000, 12, 0.25, 10)]
    def e(v):
        return eur(round(v))
    cols_ = [("", 250)] + [(e(f) + " / año", 152) for f, *_ in esc]
    datos = []
    for f, sm, extra, tis, ncom in esc:
        sm = min(sm, SUELDO_MAX)                   # nadie cobra más de 2.000 € al mes
        ceo = f >= 300000
        a_sueldo = f >= 500000
        com_comision = round(0.30 * f)
        com_sueldo = round(ncom * COM_SUELDO * 12 * (1 + SS) + INCENTIVO * f)
        com = com_sueldo if a_sueldo else com_comision
        cos = round(0.17 * f)
        socios = 4 * sm * 12                       # Rafa, Paula, Christian y Miguel, por la LLC
        extras = extra * 2000 * 12                 # por la LLC
        ceo_c = round(sm * 12 * (1 + SS)) if ceo else 0   # CEO por nómina en la SL
        llc = socios + extras + cos
        sueldos = socios + extras + ceo_c
        ben = f - com - cos - sueldos
        isoc = round(ben * tis)
        res = ben - isoc                           # sin dividendos: todo al fondo para reinvertir
        datos.append(dict(f=f, iva=round(0.21 * f), com=com, com_comision=com_comision, com_sueldo=com_sueldo, ncom=ncom,
                          a_sueldo=a_sueldo, cos=cos, socios=socios, extras=extras, ceo_c=ceo_c, llc=llc, sue=sueldos, sm=sm,
                          extra=extra, ben=ben, isoc=isoc, res=res, ceo=ceo, tis=tis))
    return datos, cols_, e


def esquema(p, n, d, y):
    """El reparto de un año: clientes → SL → a dónde va cada euro, con el detalle de la LLC y del beneficio."""
    e = lambda v: eur(round(v))
    pct = lambda v: f"{v / d['f'] * 100:.0f} %"
    fase = {100000: "fase 1 · los cuatro con 1.000 € al mes, todavía sin CEO", 300000: "con CEO · comerciales a comisión",
            500000: "con CEO · comerciales a sueldo"}.get(d["f"], "con CEO · comerciales a sueldo · equipo propio de marketing y administración")
    y = seccion(p, f"x{n}-s", f"{e(d['f'])} al año sin IVA ({fase}) → beneficio {e(d['ben'])} ({pct(d['ben'])})", y)
    if d["a_sueldo"]:
        com = (f"<b>{e(d['com'])} → comerciales</b> ({pct(d['com'])})\n{d['ncom']} a sueldo: {e(COM_SUELDO)}/mes + Seguridad Social "
               f"+ {INCENTIVO * 100:.0f} % de incentivo · a comisión serían {e(d['com_comision'])}")
    else:
        com = f"<b>{e(d['com'])} → comerciales</b> (30 %)\nel 30 % de cada proyecto, pagado del primer cobro"
    medio = [("iva", f"<b>{e(d['iva'])} → Hacienda</b>\nel IVA: no es nuestro, se entrega cada trimestre", "hacienda", []),
             ("com", com, "persona", [])]
    hijos = [(f"<b>{q}</b> · {e(d['sm'] * 12)}/año ({e(d['sm'])}/mes)", "fabrica" if q in ("Rafa", "Paula") else "persona")
             for q in ("Rafa", "Paula", "Christian", "Miguel")]
    if d["extra"]:
        hijos.append((f"<b>{e(d['extras'])} → {d['extra']} personas</b> de marketing y administración (2.000 €/mes)", "persona"))
    hijos.append((f"<b>{e(d['cos'])} → programadores, servidores e IA</b> (17 %)", "externo"))
    medio.append(("llc", f"<b>{e(d['llc'])} → LLC</b> ({pct(d['llc'])})\nhace el desarrollo: factura {e(d['llc'])} y paga {e(d['llc'])}, "
                  "no se queda nada", "llc", hijos))
    if d["ceo"]:
        medio.append(("ceo", f"<b>{e(d['ceo_c'])} → CEO</b> por nómina en la SL\n{e(d['sm'] * 12)}/año ({e(d['sm'])}/mes) + Seguridad Social",
                      "persona", []))
    medio.append(("ben", f"<b>{e(d['ben'])} → beneficio</b> ({pct(d['ben'])})\nlo que queda en la SL", "empresa", [
        (f"<b>{e(d['isoc'])} → Hacienda</b> · impuesto de sociedades ({d['tis'] * 100:.0f} %)", "hacienda"),
        (f"<b>{e(d['res'])} → fondo de la empresa</b>\nsin dividendos: se reinvierte donde decidan los socios", "empresa")]))
    ym, yd = y, y
    for k, t, tipo, hs in medio:
        if not hs:
            p.caja(f"x{n}-{k}", t, 540, ym, 380, 70, tipo, tam=12)
            ym += 86
            continue
        alto_h = sum(70 if "\n" in h else 42 for h, _ in hs) + 10 * (len(hs) - 1)
        top = max(ym, yd + alto_h / 2 - 35)
        yh = max(yd, top + 35 - alto_h / 2)
        p.caja(f"x{n}-{k}", t, 540, top, 380, 70, tipo, tam=12)
        for i, (h, tipo_h) in enumerate(hs):
            hh = 70 if "\n" in h else 42
            p.caja(f"x{n}-{k}{i}", h, 990, yh, 420, hh, tipo_h, tam=11)
            p.flecha(f"x{n}-{k}", f"x{n}-{k}{i}", extra=LADO)
            yh += hh + 10
        ym, yd = top + 86, yh + 16
    fin = max(ym, yd)
    medio_y = (y + fin) / 2 - 60
    p.caja(f"x{n}-cli", f"<b>Clientes</b>\npagan {e(d['f'])}\n+ {e(d['iva'])} de IVA\n= <b>{e(d['f'] + d['iva'])}</b>", 20, medio_y, 200, 120, "externo", tam=13)
    p.caja(f"x{n}-sl", f"<b>SL</b>\ncobra {e(d['f'] + d['iva'])}\ny factura", 270, medio_y, 200, 120, "empresa", tam=13)
    p.flecha(f"x{n}-cli", f"x{n}-sl", extra=LADO)
    for k, *_ in medio:
        p.flecha(f"x{n}-sl", f"x{n}-{k}", extra=LADO)
    return fin + 10


def dinero():
    p = nueva("Dinero", "Dinero: a dónde va cada euro según lo que se factura",
              "Seis años de ejemplo, sin IVA. Hasta 300.000 € los comerciales van a comisión (30 %); desde 500.000 €, a sueldo. "
              "Meta: al menos un 30 % de beneficio al llegar al millón. Todo cuadra al euro", ancho=1390)
    datos, cols_, e = escenarios()
    y = 84
    for n, d in enumerate(datos):
        y = esquema(p, n, d, y) + 20
    y = seccion(p, "s8", "Comerciales: a comisión o a sueldo (lo que cuestan al año)", y, 1390)
    filas = [
        ["A comisión (30 % de lo facturado)"] + [e(d["com_comision"]) for d in datos],
        ["A sueldo (2.500 €/mes + Seguridad Social + 5 % de incentivo)"] + [f"{d['ncom']} comerciales\n{e(d['com_sueldo'])}" for d in datos],
        ["<b>Diferencia a favor del sueldo</b>"] + [f"<b>{e(d['com_comision'] - d['com_sueldo'])}</b>" for d in datos],
        ["<b>Se elige</b>"] + [("<b>a sueldo</b>" if d["a_sueldo"] else "<b>a comisión</b>") for d in datos],
    ]
    y = tabla(p, "cs", cols_, filas, y=y, tam=10,
              tipos=lambda i, j, v: "empresa" if j == 0 else ("hacienda" if i == 2 and "-" in v else ("persona" if i == 2 else "nota")))
    p.caja("cs-n", "Un comercial a sueldo cuesta unos 39.600 € al año (2.500 €/mes con la Seguridad Social) más el 5 % de lo que vende. "
           "Sale más barato que el 30 % en cuanto vende más de 160.000 € al año. Por debajo, la comisión es mejor: si no hay venta, no hay coste.",
           20, y + 6, 1390, 50, "nota", tam=11, alinear="left")
    y += 80
    lanes_d = ["Cliente", "SL", "Comercial", "LLC", "Equipo y proveedores", "Hacienda", "Socios de la SL"]
    y = bloque(p, "M", "Recorrido del dinero de un proyecto de 100.000 € en el tiempo (con comercial a comisión)", lanes_d, [
        ("1", "Cliente", 0, "Firma y paga el 40 %: 40.000 € + 8.400 € de IVA", "externo"),
        ("2", "SL", 1, "Factura F-AAAA con IVA: cobra 48.400 €", "empresa"),
        ("3", "Comercial", 2, "Cobra de una vez 30.000 € (30 % del total)", "persona"),
        ("4", "LLC", 3, "Cada mes factura el desarrollo: 65.000 € en total, sin IVA ni margen", "llc"),
        ("5", "SL", 4, "Paga a la LLC", "empresa"),
        ("6", "Equipo y proveedores", 5, "Sueldos 48.000 € por Mercury o Revolut; programadores, servidores e IA 17.000 €", "persona"),
        ("7", "Hacienda", 6, "Cada trimestre: IVA, 21.000 € en total (303)", "hacienda"),
        ("8", "Cliente", 7, "A mitad: paga 30 % (30.000 € + IVA), todo para la empresa", "externo"),
        ("9", "Cliente", 8, "Entrega y cierre: paga 30 % (30.000 € + IVA)", "externo"),
        ("10", "Cliente", 9, "Cada mes: cuota de mantenimiento, sin comisión", "externo"),
        ("11", "Hacienda", 10, "Julio: sociedades, 1.000 € sobre 5.000 € de beneficio", "hacienda"),
        ("12", "Socios de la SL", 11, "Junta: los 4.000 € se quedan en el fondo; deciden dónde reinvertirlos", "fabrica"),
    ], [("1", "2"), ("2", "3"), ("3", "4"), ("4", "5"), ("5", "6"), ("6", "7"), ("7", "8"), ("8", "9"), ("9", "10"),
        ("10", "11"), ("11", "12")], y, ancho=1700)
    p.caja("cancela", "<b>Si el cliente cancela</b> antes de terminar: el comercial devuelve la parte proporcional de su 30 % · "
           "<b>Si no paga</b>: no se avanza al siguiente hito hasta cobrar", 20, y + 6, 1700, 36, "hacienda", tam=11)
    y = seccion(p, "s0", "Resumen de los seis años (17 % de costes en la LLC; comerciales a comisión hasta 300.000 € y a sueldo desde 500.000 €)", y + 60)
    filas = [
        ["Clientes pagan (con IVA)"] + [e(d["f"] * 1.21) for d in datos],
        ["IVA → Hacienda"] + [e(d["iva"]) for d in datos],
        ["Comerciales"] + [e(d["com"]) for d in datos],
        ["17 % → LLC: programadores, servidores, IA"] + [e(d["cos"]) for d in datos],
        ["Sueldos (LLC; CEO por nómina con Seguridad Social)"] + [e(d["sue"]) for d in datos],
        ["  de ellos, personas extra (marketing, administración)"] + [f"{d['extra']} × 2.000 €/mes" if d["extra"] else "—" for d in datos],
        ["<b>Beneficio</b>"] + [f"<b>{e(d['ben'])}</b> ({d['ben'] / d['f'] * 100:.0f} %)" for d in datos],
        ["Impuesto de sociedades"] + [f"{e(d['isoc'])} ({d['tis'] * 100:.0f} %)" for d in datos],
        ["<b>Fondo de la empresa para reinvertir</b> (sin dividendos)"] + [f"<b>{e(d['res'])}</b>" for d in datos],
    ]
    def tipo_e(i, j, v):
        if j == 0:
            return "empresa"
        if i in (1, 7):
            return "hacienda"
        if i == 6:
            return "empresa"
        return "nota"
    y = tabla(p, "evo", cols_, filas, y=y, tam=10, tipos=tipo_e)
    p.caja("irpf", "Nadie cobra más de 2.000 € al mes y no hay dividendos: el beneficio se acumula en la empresa y los socios deciden dónde reinvertirlo. "
           "Los porcentajes (Christian, Miguel y el CEO, 25 % y 16,67 % con CEO) valen en una venta o una ampliación. Sociedades: ≈ 20 % hasta 1 millón y 25 % por encima. "
           "Los programadores fijos (1.000 €/mes) van dentro del 17 % de costes. Cada persona paga su IRPF por lo que cobra.",
           20, y + 6, ANCHO - 20, 60, "nota", tam=11, alinear="left")
    y = seccion(p, "s9", "Lo que cobra cada uno al año (sueldo, máximo 2.000 €/mes) y su porcentaje", y + 80)
    filas = [
        ["<b>Rafa</b>", "45 % con Paula"] + [e(d["sm"] * 12) for d in datos],
        ["<b>Paula</b>", "45 % con Rafa"] + [e(d["sm"] * 12) for d in datos],
        ["<b>Christian</b>", "25 % → 16,67 %"] + [e(d["sm"] * 12) for d in datos],
        ["<b>Miguel</b>", "25 % → 16,67 %"] + [e(d["sm"] * 12) for d in datos],
        ["<b>CEO</b>", "16,67 %"] + [(e(d["sm"] * 12) if d["ceo"] else "—") for d in datos],
        ["<b>Fondo de la empresa</b>", "de todos, según el %"] + [e(d["res"]) for d in datos],
        ["<b>Comerciales</b>", "30 % → a sueldo"] + [e(d["com"]) for d in datos],
    ]
    tabla(p, "cob", [("Quién", 150), ("% de la SL", 160)] + [(c, 152) for c, _ in cols_[1:]], filas, y=y, tam=10,
          tipos=lambda i, j, v: "empresa" if j == 0 else ("fabrica" if i < 2 else "nota"))
    return p


def cobra():
    ev = D["evolucion"]
    p = nueva("Lo que cobra cada uno", "Lo que cobra cada uno",
              "Según lo que factura la empresa al año, y cómo cambian sueldos y porcentajes en cada fase")
    datos, cols_, e = escenarios()
    y = seccion(p, "s0", "Sueldo al mes (máximo 2.000 €) y al año según la facturación; el resto, al fondo de la empresa", 80)
    filas = [
        ["<b>Rafa</b> (sueldo/mes · año)"] + [f"{e(d['sm'])}/mes\n<b>{e(d['sm'] * 12)}</b>" for d in datos],
        ["<b>Paula</b> (sueldo/mes · año)"] + [f"{e(d['sm'])}/mes\n<b>{e(d['sm'] * 12)}</b>" for d in datos],
        ["<b>Christian</b> (sueldo/mes · año)"] + [f"{e(d['sm'])}/mes\n<b>{e(d['sm'] * 12)}</b>" for d in datos],
        ["<b>Miguel</b> (sueldo/mes · año)"] + [f"{e(d['sm'])}/mes\n<b>{e(d['sm'] * 12)}</b>" for d in datos],
        ["<b>CEO</b> (sueldo/mes · año)"] + [(f"{e(d['sm'])}/mes\n<b>{e(d['sm'] * 12)}</b>" if d["ceo"] else "—") for d in datos],
        ["<b>Fondo de la empresa</b> (para reinvertir)"] + [e(d["res"]) for d in datos],
        ["<b>Comerciales</b> (30 %)"] + [e(d["com"]) for d in datos],
    ]
    y = tabla(p, "per", cols_, filas, y=y, tam=10,
              tipos=lambda i, j, v: "empresa" if j == 0 else ("fabrica" if i < 2 else "nota"))
    p.caja("nota", "Sin dividendos: nadie cobra más de 2.000 € al mes y el resto se acumula en la empresa para reinvertir donde decidan los socios.",
           20, y + 6, ANCHO - 20, 36, "nota", tam=11)
    cols = [("", 190)] + [(f.split(" · ")[0] + " · " + f.split(" · ")[1], 194) for f in ev["fases"]]
    y = seccion(p, "s1", "Cómo cambian los sueldos por fase (brutos al mes)", y + 56)
    filas = list(ev["sueldos"])
    y = tabla(p, "su", cols, [[r["quien"]] + r["valores"] for r in filas], y=y, tam=10,
              tipos=lambda i, j, v: "empresa" if j == 0 else ("fabrica" if filas[i]["quien"] in ("Rafa", "Paula") else "nota"))
    y = seccion(p, "s2", "Cómo cambian los porcentajes de la SL", y + 14)
    pf = [r for r in ev["porcentajes"] if r["quien"] != "Nueva persona clave (ejemplo)"]
    tabla(p, "po", cols, [[r["quien"]] + r["valores"] for r in pf], y=y, tam=10,
          tipos=lambda i, j, v: "empresa" if j == 0 else ("fabrica" if "Rafa" in pf[i]["quien"] else "nota"))
    return p


def bloque(p, clave, titulo, lanes, pasos_, enlaces, y, x0=190, dx=128, w=118, ancho=1620):
    """Carriles con pasos; cada flecha sale por la derecha y entra por arriba, abajo o la izquierda
    según dónde esté el destino, para que pase por huecos libres y no cruce cajas."""
    y = seccion(p, f"{clave}-s", titulo, y, ancho)
    pos, yfin = carriles(p, clave, lanes, y, alto=84, ancho=ancho)
    sitio = {}
    for k, lane, col, txt, tipo, *forma in pasos_:
        p.caja(f"{clave}{k}", txt, x0 + col * dx, pos[lane] + 9, w, 62, tipo, tam=10, forma=forma[0] if forma else "")
        sitio[k] = (lanes.index(lane), col)
    for e in enlaces:
        a, b, texto = (e + ("",))[:3]
        (la, ca), (lb, cb) = sitio[a], sitio[b]
        if ca == cb:
            estilo = "exitX=0.5;exitY=1;entryX=0.5;entryY=0;" if lb > la else "exitX=0.5;exitY=0;entryX=0.5;entryY=1;"
        elif la == lb:
            estilo = LADO
        else:
            estilo = "exitX=1;exitY=0.5;" + ("entryX=0.5;entryY=0;" if lb > la else "entryX=0.5;entryY=1;")
        p.flecha(f"{clave}{a}", f"{clave}{b}", texto, extra=estilo)
    return yfin


def trabajo():
    p = nueva("Trabajo", "Trabajo: del primer contacto al mantenimiento",
              "Cada paso con su responsable. Ejemplo con un proyecto de 13.500 €: el comercial cobra su 30 % entero del primer pago", ancho=1480)
    lanes = ["Cliente", "Comercial", "Miguel", "Christian y programadores", "Sistema (IA)", "Dirección (Rafa → CEO)"]
    y = bloque(p, "A", "1 · Venta y presupuesto", lanes, [
        ("1", "Comercial", 0, "Trae el cliente", "externo"),
        ("2", "Miguel", 1, "Primera reunión con el cliente, junto a Christian", "persona"),
        ("3", "Cliente", 2, "Explica lo que necesita", "externo"),
        ("4", "Christian y programadores", 2, "En la reunión con Miguel; se graba en vídeo", "persona"),
        ("5", "Sistema (IA)", 3, "Del vídeo saca tareas, horas y plazo", "sistema"),
        ("6", "Sistema (IA)", 4, "Coste interno = horas × €/h España + IA", "sistema"),
        ("7", "Sistema (IA)", 5, "Precio = coste × 3,33 (30 % comercial + 40 % margen)", "sistema"),
        ("8", "Sistema (IA)", 6, "Define el mantenimiento: plan Básico, Estándar o Pro según tamaño, horas y cuota", "sistema"),
        ("9", "Sistema (IA)", 7, "Presupuesto, plazo y contrato de proyecto + mantenimiento", "sistema"),
        ("10", "Sistema (IA)", 8, "Avisa si el margen baja del 40 %", "sistema"),
        ("12", "Miguel", 9, "Envía, explica el mantenimiento y cierra", "persona"),
        ("13", "Sistema (IA)", 10, "Registra si se gana o se pierde y por qué; ajusta los próximos precios", "sistema"),
    ], [("1", "2"), ("2", "4"), ("3", "4"), ("4", "5"), ("5", "6"), ("6", "7"), ("7", "8"), ("8", "9"), ("9", "10"),
        ("10", "12"), ("12", "13")], 80)
    y = bloque(p, "B", "2 · Proyecto, cobros y cierre", lanes, [
        ("1", "Cliente", 0, "Firma y paga el 40 % (5.400 €)", "externo"),
        ("2", "Sistema (IA)", 1, "Factura F-AAAA (Veri*factu) y cobra", "sistema"),
        ("3", "Comercial", 2, "Cobra de una vez el 30 % del total (4.050 €) de este primer pago", "persona"),
        ("4", "Christian y programadores", 3, "Arranque del proyecto", "persona"),
        ("5", "Christian y programadores", 4, "Desarrollo con Claude Code", "persona"),
        ("6", "Sistema (IA)", 4, "Prepara el resumen del mes", "sistema"),
        ("6b", "Miguel", 5, "Reunión mensual: Christian (con Miguel) enseña el avance al cliente", "persona"),
        ("7", "Cliente", 5, "Valida el hito y paga 30 % (4.050 €): todo para la empresa", "externo"),
        ("9", "Christian y programadores", 7, "Entrega final", "persona"),
        ("10", "Cliente", 8, "Firma la aceptación y paga 30 % (4.050 €): todo para la empresa", "externo"),
        ("12", "Christian y programadores", 9, "Cierre: documentación, accesos, garantía 3 meses", "persona"),
    ], [("1", "2"), ("2", "3"), ("3", "4"), ("4", "5"), ("5", "6"), ("6", "6b"), ("6b", "7"), ("7", "9"), ("9", "10"),
        ("10", "12")], y + 20)
    y = bloque(p, "C", "3 · Mantenimiento (automatizado con IA; Christian da siempre el OK)", lanes, [
        ("1", "Sistema (IA)", 0, "Empieza el plan del contrato", "sistema"),
        ("2", "Cliente", 1, "Paga la cuota el día 1", "externo"),
        ("3", "Cliente", 2, "Abre un ticket", "externo"),
        ("4", "Sistema (IA)", 3, "La IA clasifica, diagnostica y prepara la solución", "sistema"),
        ("5", "Christian y programadores", 4, "Christian revisa, prueba y da el OK (si no pasa, vuelve a la IA)", "persona"),
        ("6", "Sistema (IA)", 5, "Publica, avisa al cliente y descuenta horas; aviso al 80 %", "sistema"),
        ("7", "Cliente", 6, "Confirma. ¿Necesita más? Hora extra", "externo"),
        ("8", "Miguel", 7, "O nuevo proyecto: vuelve a la venta", "persona"),
    ], [("1", "2"), ("2", "3"), ("3", "4"), ("4", "5"), ("5", "6", "OK"), ("6", "7"), ("7", "8")], y + 20)
    y = bloque(p, "D", "4 · Si el cliente se queja, algo no le gusta o pide algo nuevo", lanes, [
        ("1", "Cliente", 0, "Se queja, algo no le gusta o pide algo nuevo", "externo"),
        ("2", "Sistema (IA)", 1, "Registra la petición y avisa", "sistema"),
        ("3", "Dirección (Rafa → CEO)", 2, "Le llama en menos de 24 h para escucharle", "empresa"),
        ("4", "Christian y programadores", 3, "¿Es un error nuestro?", "persona", "rombo"),
        ("5", "Christian y programadores", 4, "Se corrige gratis (garantía), según la gravedad", "persona"),
        ("6", "Sistema (IA)", 3, "La IA presupuesta el cambio como adenda al contrato", "sistema"),
        ("7", "Miguel", 5, "Se lo presenta al cliente", "persona"),
        ("8", "Cliente", 6, "¿Acepta?", "externo", "rombo"),
        ("9", "Christian y programadores", 7, "Se hace y se cobra aparte (40 / 30 / 30)", "persona"),
        ("10", "Sistema (IA)", 8, "Se queda como estaba; la IA registra el motivo", "sistema"),
    ], [("1", "2"), ("2", "3"), ("3", "4"), ("4", "5", "sí"), ("4", "6", "no"), ("6", "7"), ("7", "8"), ("8", "9", "sí"), ("8", "10", "no")], y + 20)
    y = bloque(p, "E", "5 · Si el cliente no firma o no paga", lanes, [
        ("1", "Cliente", 0, "No firma la propuesta", "externo"),
        ("2", "Miguel", 1, "Le llama a los 7 días", "persona"),
        ("3", "Sistema (IA)", 2, "A los 30 días se archiva y se registra el motivo", "sistema"),
        ("4", "Cliente", 4, "No paga una factura", "externo"),
        ("5", "Sistema (IA)", 5, "Recordatorio a los 7 y 15 días", "sistema"),
        ("6", "Dirección (Rafa → CEO)", 6, "Llamada a los 30 días; se pausa el trabajo", "empresa"),
        ("7", "Sistema (IA)", 7, "A los 60 días: corte del servicio y requerimiento formal", "sistema"),
        ("8", "Christian y programadores", 8, "Retraso nuestro: se avisa antes y se compensa con horas", "persona"),
    ], [("1", "2"), ("2", "3"), ("4", "5"), ("5", "6"), ("6", "7")], y + 20)
    mt = D["mantenimiento"]
    m = mt["planes"]
    y = seccion(p, "s4", "Mantenimiento: planes y nivel de servicio (va en el contrato junto al proyecto)", y + 20, 1480)
    y = tabla(p, "pl", [("", 300)] + [(c, 393) for c in m["columnas"]], [[f["que"]] + f["valores"] for f in m["filas"]], y=y,
              tipos=lambda i, j, v: "empresa" if j == 0 else "nota")
    y = seccion(p, "s5", "Tiempo máximo de respuesta según la gravedad", y + 14, 1480)
    y = tabla(p, "sev", [("Gravedad", 160), ("Qué es", 420), ("Básico", 300), ("Estándar", 300), ("Pro", 300)],
              [[f"<b>{x['nivel']}</b>", x["que"], x["basico"], x["estandar"], x["pro"]] for x in mt["severidad"]], y=y,
              tipos=lambda i, j, v: "hacienda" if j == 0 else "nota")
    y = seccion(p, "s6", "Cómo se atiende una petición", y + 14, 1480)
    for i, paso in enumerate(mt["proceso"]):
        p.caja(f"mp{i}", f"<b>{i + 1}</b> · {paso}", 20 + i * 245, y, 230, 70, "sistema" if i in (1, 3, 5) else "persona", tam=11)
        if i:
            p.flecha(f"mp{i - 1}", f"mp{i}", extra=LADO)
    y += 90
    p.caja("inc", f"<b>Incluye</b>\n{lista(mt['incluye'])}", 20, y, 725, 130, "persona", alinear="left", tam=11)
    p.caja("exc", f"<b>No incluye</b> (se presupuesta aparte)\n{lista(mt['excluye'])}", 775, y, 725, 130, "hacienda", alinear="left", tam=11)
    y = seccion(p, "s7", "Cláusulas del contrato de mantenimiento", y + 150, 1480)
    y = tabla(p, "con", [("", 60), ("Cláusula", 1420)], [[str(i + 1), c] for i, c in enumerate(mt["contrato"])], y=y)
    p.caja("carga", "<b>Carga</b>: 1 proyecto grande o 2 medianos por programador · mantenimiento ≤ 10 h por semana por técnico · "
           "si no cabe, se empieza más tarde o entra otro programador", 20, y + 10, 1480, 44, "nota", tam=11)
    return p


def ciclos():
    p = nueva("Ciclos", "Ciclos de la empresa", "Todo lo que se repite: cada fila es un ciclo y su último paso vuelve al primero")
    colores = ["persona", "persona", "llc", "llc", "llc", "llc", "hacienda", "persona", "fabrica", "empresa"]
    y = 80
    for n, c in enumerate(D["ciclos"]):
        p.caja(f"c{n}", f"<b>{c['ciclo']}</b>\n<i>{c['cada']}</i>", 20, y, 160, 70, "cabecera", tam=12)
        for i, paso in enumerate(c["pasos"]):
            p.caja(f"c{n}-{i}", paso, 200 + i * 140, y, 128, 70, colores[n], tam=10)
            if i:
                p.flecha(f"c{n}-{i - 1}", f"c{n}-{i}", extra=LADO)
        ult = len(c["pasos"]) - 1
        p.flecha(f"c{n}-{ult}", f"c{n}-0", "se repite", discontinua=True, extra="exitX=0.5;exitY=1;entryX=0.5;entryY=1;")
        y += 115
    return p


def detalles():
    pr = D["presupuesto"]
    p = nueva("Detalles", "Detalles de consulta", "Precios, facturas, contrato de mantenimiento y calendario")
    y = seccion(p, "s1", "Cómo se calcula un precio", 80)
    p.caja("form", "horas × coste por hora + IA + servidores = <b>coste</b> · coste × 3,33 = <b>precio mínimo</b> (30 % comercial + 40 % margen) · "
           "se usa el mayor entre ese precio y la lista · 40 % al firmar, 30 % en el hito, 30 % a la entrega", 20, y, ANCHO - 20, 50, "sistema", tam=11)
    ej = [e for e in pr["ejemplo"] if e["concepto"] in ("Coste total", "Precio final redondeado (sin IVA)", "→ 30 % para el comercial", "→ margen de la empresa (40 %)")]
    y = tabla(p, "ej", [("Ejemplo: 80 horas", 700), ("Importe", 460)], [[e["concepto"], eur(e["importe"])] for e in ej], y=y + 60)
    y = seccion(p, "s2", "Facturas", y + 14)
    reglas = [r for r in D["facturacion"]["reglas"] if r["que"] in ("Quién factura al cliente", "Cuándo", "IVA", "Vencimiento", "LLC → SL", "Equipo → LLC")]
    y = tabla(p, "fac", [("Qué", 260), ("Cómo", 900)], [[r["que"], r["como"]] for r in reglas], y=y)
    y = seccion(p, "s3", "Contrato de mantenimiento", y + 14)
    y = tabla(p, "con", [("", 60), ("Cláusula", 1100)], [[str(i + 1), c] for i, c in enumerate(D["mantenimiento"]["contrato"][:8])], y=y)
    y = seccion(p, "s4", "Calendario", y + 14)
    cal = ["Día 1: cuotas de mantenimiento", "Día 5: liquidación automática", "Día 10: pagos aprobados",
           "Trimestre: IVA (303) y retenciones (111)", "25 de julio: impuesto de sociedades", "15 de abril y 1 de julio: obligaciones de la LLC",
           "Cada trimestre: revisión con los socios"]
    for i, c in enumerate(cal):
        p.caja(f"cal{i}", c, 20 + (i % 4) * 290, y + (i // 4) * 50, 280, 42, "nota", tam=11)
    return p


TITULOS = {"presupuesto": "Presupuesto desde el vídeo", "precios": "Precios de España", "propuesta": "Propuesta y contrato",
           "facturar": "Facturar", "cobros": "Cobros", "liquidacion": "Liquidación", "pagos": "Pagos", "impuestos": "Impuestos",
           "avance-mensual": "Avance mensual", "altas-bajas": "Altas y bajas", "material-venta": "Material de venta",
           "informe-mensual": "Informe para los socios", "alta-cliente": "Alta de cliente", "cuotas": "Cuotas de mantenimiento",
           "horas-mantenimiento": "Horas de mantenimiento", "exceso-horas": "Horas extra", "factura-llc": "Factura de la LLC",
           "pagos-llc": "Pagos de la LLC", "renovacion": "Renovación", "calendario-fiscal": "Calendario fiscal",
           "copias": "Copias de seguridad", "kpi-semanal": "Indicadores semanales"}


def automatizacion():
    W = 1480
    si = D["sistema"]
    p = nueva("Automatización", "Automatización: cómo funciona la empresa por dentro",
              "Tres áreas (Dirección, Comercial y Operaciones), cada una con sus herramientas y su espacio en la aplicación. "
              "La aplicación y la IA hacen el trabajo repetitivo; las personas aprueban lo que mueve dinero o llega al cliente", ancho=W)
    tipos_dep = {"direccion": "fabrica", "comercial": "persona", "operaciones": "llc"}
    y = seccion(p, "s1", "Las tres áreas: quién está, con qué herramientas trabaja y qué aprueba", 80, W)
    for i, dp in enumerate(si["departamentos"]):
        x, t = 20 + i * 510, tipos_dep[dp["id"]]
        p.caja(f"d{i}", f"<b>{dp['nombre']}</b>\n{dp['quien']}", x, y, 460, 56, t, tam=13)
        p.caja(f"d{i}h", f"<b>Herramientas</b>\n{lista(dp['herramientas'])}", x, y + 70, 460, 140, t, tam=11, alinear="left")
        p.caja(f"d{i}a", f"<b>Aprueba</b>: {dp['aprueba']}", x, y + 224, 460, 56, "nota", tam=11)
        p.flecha(f"d{i}", f"d{i}h", extra=SALTO)
        p.flecha(f"d{i}h", f"d{i}a", extra=SALTO)
    y += 330
    p.caja("ia", "<b>IA</b>\nClaude Code y modelos de lenguaje: leen, estiman, redactan y preparan", 20, y, 320, 80, "sistema", tam=12)
    p.caja("app", f"<b>Aplicación interna</b> (este repositorio)\nusuarios, roles, CRM, proyectos, facturas, aprobaciones · {si['aplicacion']['acceso']}",
           380, y, 720, 80, "empresa", tam=13)
    p.caja("reg", "<b>Registro</b>\ntodo queda apuntado: qué se hizo, quién lo aprobó y cuándo", 1140, y, 360, 80, "nota", tam=12)
    p.flecha("app", "ia", extra="exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
    p.flecha("app", "reg", extra=LADO)
    for i in range(3):
        p.flecha(f"d{i}a", "app", extra=SALTO)
    y += 130
    integ = si["integraciones"]
    w = (W - 10 * (len(integ) - 1)) / len(integ)
    for i, n in enumerate(integ):
        p.caja(f"in{i}", f"<b>{n}</b>", round(20 + i * (w + 10)), y, round(w), 44, "externo", tam=11)
        p.flecha("app", f"in{i}", extra=SALTO)
    y = seccion(p, "s2", "La lógica de cada automatización", y + 80, W)
    flujo = [("e", "<b>1 · Pasa algo</b>\nreunión subida, firma, movimiento del banco o una fecha", "externo"),
             ("a", "<b>2 · La aplicación lo detecta</b>\ny lanza la automatización que toca", "empresa"),
             ("i", "<b>3 · La IA prepara</b>\nel presupuesto, la factura, el pago o el aviso", "sistema"),
             ("r", "<b>4 · ¿Cumple las reglas?</b>", "sistema")]
    for i, (k, t, tipo) in enumerate(flujo):
        p.caja(f"l{k}", t, 20 + i * 250, y + 20, 220, 90, tipo, tam=11, forma="rombo" if k == "r" else "")
        if i:
            p.flecha(f"l{flujo[i - 1][0]}", f"l{k}", extra=LADO)
    p.caja("lsi", "<b>Sí</b>: se hace sola y avisa\n(facturas, cobros, copias, avisos)", 1020, y, 220, 60, "persona", tam=11)
    p.caja("lno", "<b>No, o mueve dinero o llega al cliente</b>: va al responsable del área, que aprueba o corrige", 1020, y + 76, 220, 74, "hacienda", tam=11)
    p.caja("lfin", "<b>5 · Queda registrado</b>\ny cuenta para los indicadores", 1280, y + 30, 220, 80, "nota", tam=11)
    p.flecha("lr", "lsi", "sí", extra="exitX=1;exitY=0.5;entryX=0;entryY=0.5;")
    p.flecha("lr", "lno", "no", extra="exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
    p.flecha("lsi", "lfin", extra=LADO)
    p.flecha("lno", "lfin", extra=LADO)
    y = seccion(p, "s3", "Todas las automatizaciones, por área (naranja: van solas · verde: las aprueba una persona)", y + 180, W)
    for i, dp in enumerate(si["departamentos"]):
        autos = [a for a in si["automatizaciones"] if a["dep"] == dp["id"]]
        filas_ = math.ceil(len(autos) / 4)
        alto = 0
        for fi in range(filas_):
            fila = autos[fi * 4:fi * 4 + 4]
            textos = [f"<b>{TITULOS[a['id']]}</b>\n<i>Cuándo: {a['disparador']}</i>\n{a['que']}\nAprueba: {a['aprueba']}" for a in fila]
            h = max(lineas(t, 300, 10) for t in textos) * 15 + 16
            for j, (a, t) in enumerate(zip(fila, textos)):
                p.caja(f"au{a['id']}", t, 200 + j * 325, y + alto, 310, h, "sistema" if a["aprueba"] == "Automático" else "persona", tam=10)
            alto += h + 10
        p.caja(f"ad{i}", f"<b>{dp['nombre']}</b>\n{len(autos)} automatizaciones", 20, y, 165, alto - 10, tipos_dep[dp["id"]], tam=12)
        y += alto + 14
    y = seccion(p, "s4", "A qué tiene acceso cada uno en la aplicación (sí: ve y opera · ver: solo lectura · propias: solo lo suyo)", y + 10, W)
    nombres = {"socios": "Socios (Rafa y Paula)", "ceo": "Dirección (CEO)", "comercial": "Comercial (Miguel)",
               "tecnico": "Operaciones (Christian)", "comerciales": "Comerciales"}
    acc = si["accesos"]
    color = {"sí": "persona", "ver": "llc", "propias": "llc", "no": "hacienda"}
    y = tabla(p, "acc", [("Qué", 380)] + [(nombres[c], 220) for c in acc["columnas"]],
              [[r["recurso"]] + r["valores"] for r in acc["filas"]], y=y,
              tipos=lambda i, j, v: "empresa" if j == 0 else color.get(v, "nota"))
    p.caja("seg", "<b>Seguridad</b>: cada persona entra con usuario, contraseña y segundo paso por el móvil · las claves van en la configuración "
           "de cada equipo, nunca en el código · al cambiar de rol o salir, la aplicación cierra sus accesos sola · copia de todo cada noche",
           20, y + 6, W, 50, "nota", tam=11, alinear="left")
    return p


def herramientas():
    h = D["herramientas_por_fase"]
    p = nueva("Herramientas y costes", "Herramientas y lo que cuestan en cada fase",
              "Lo mínimo para funcionar, barato o gratis · precios orientativos al mes, sin IVA · la IA de cada proyecto la paga el cliente")
    y = seccion(p, "s1", "Qué se usa y cuánto cuesta al mes", 80)
    cols = [("Área", 130), ("Herramienta", 220), ("Para qué", 330)] + [(f, 115) for f in h["fases"]]
    gratis = ("0 €", "gratis", "incluido", "—")
    y = tabla(p, "her", cols, [[f["area"], f["herramienta"], f["para"]] + f["valores"] for f in h["filas"]], y=y, tam=10,
              tipos=lambda i, j, v: "persona" if j == 0 else "nota" if j < 3 else "empresa" if v.startswith(gratis) else "llc")
    x = 20 + 680
    p.caja("tot-l", "<b>Total al mes</b>", 20, y, 674, 40, "cabecera", tam=12, alinear="left")
    for i, t in enumerate(h["totales"]):
        p.caja(f"tot{i}", f"<b>{t}</b>", x + i * 115, y, 109, 40, "fabrica", tam=11)
    y = seccion(p, "s2", "Cada reunión se graba y se convierte en presupuesto sola", y + 60)
    for i, paso in enumerate(h["reuniones"]):
        p.caja(f"r{i}", f"<b>{i + 1}</b> · {paso}", 20 + i * 228, y, 212, 84, "sistema" if i else "persona", tam=10)
        if i:
            p.flecha(f"r{i - 1}", f"r{i}", extra=LADO)
    y += 104
    p.caja("nube", "<b>Nube a la que llega la IA</b>: Google Drive. Claude lo lee con su conector oficial y la herramienta sube sola "
           "presupuestos, facturas, informes y grabaciones con rclone · una cuenta de Google a nombre de la empresa, con el CEO de administrador",
           20, y, ANCHO - 20, 50, "nota", tam=11, alinear="left")
    return p


PAGINAS = [mapa, areas, dinero, trabajo, ciclos, automatizacion, herramientas]


def preview(paginas):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    carpeta = SALIDA.parent / "preview"
    carpeta.mkdir(exist_ok=True)
    for viejo in carpeta.glob("*.png"):
        viejo.unlink()
    for n, p in enumerate(paginas, 1):
        fig, ax = plt.subplots(figsize=(14, 14 * p.alto / 1200))
        ax.set_xlim(0, ANCHO + 20)
        ax.set_ylim(p.alto, 0)
        ax.axis("off")
        for _, x, y, w, h, texto, tipo, disc in p.cajas.values():
            relleno, borde = COLORES[tipo]
            ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=4", fc=relleno, ec=borde,
                                        ls="--" if disc else "-"))
            ax.text(x + 4, y + h / 2, re.sub(r"</?[bi]>", "", texto), ha="left", va="center", fontsize=5,
                    color="black", clip_on=True)
        for o, d, _ in p.flechas:
            _, x1, y1, w1, h1, *_ = p.cajas[o]
            _, x2, y2, w2, h2, *_ = p.cajas[d]
            ax.annotate("", (x2 + w2 / 2, y2 + h2 / 2), (x1 + w1 / 2, y1 + h1 / 2),
                        arrowprops=dict(arrowstyle="->", color="#555", lw=0.8, shrinkA=12, shrinkB=12))
        fig.savefig(carpeta / f"{n:02d}.png", dpi=90, bbox_inches="tight")
        plt.close(fig)


def solapes(p):
    cajas = [(k, v) for k, v in p.cajas.items() if "zona" not in k]  # zonas y carriles van debajo a propósito
    malos = []
    for i, (k1, (_, x1, y1, w1, h1, *_)) in enumerate(cajas):
        for k2, (_, x2, y2, w2, h2, *_) in cajas[i + 1:]:
            if x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1:
                malos.append((k1, k2))
    return malos


def main():
    paginas = [f() for f in PAGINAS]
    for i, p in enumerate(paginas, 1):
        p.nombre = f"{i} · {p.nombre}"
        for a, b in solapes(p):
            print(f"Aviso: en «{p.nombre}» se solapan {a} y {b}")
    SALIDA.parent.mkdir(exist_ok=True)
    for viejo in SALIDA.parent.glob("plan-empresa*.drawio"):
        viejo.unlink()
    cuerpo = "".join(p.xml(i) for i, p in enumerate(paginas, 1))
    SALIDA.write_text(f'<mxfile host="generar_drawio.py">{cuerpo}</mxfile>', encoding="utf-8")
    print(SALIDA)
    if "--preview" in sys.argv:
        preview(paginas)


if __name__ == "__main__":
    main()
