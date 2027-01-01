"""Prueba completa de la herramienta, de punta a punta y con un paquete instalado por cada rol.

Uso: .venv/bin/python tests/prueba_completa.py [--dejar]
Monta una empresa en una carpeta temporal, instala los paquetes de admin, CEO, comercial, operaciones,
comercial a comisión y gestoría, y recorre el ciclo entero con los presupuestos reales de AQO y Morel
(o con el de ejemplo si no están). Con --dejar no borra la carpeta, para revisar PDF y paneles.
"""
import csv
import datetime as dt
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[1]
JSON = Path.home() / "projects/codeintime/DOCUMENTACION/generación de documentación"
AQO, MOREL = JSON / "presupuestos/data/CT-2026-062.json", JSON / "plantilla-presupuestos/data/CT-2026-121.json"
ROLES = {"admin": "Paula", "ceo": "CEO", "comercial": "Miguel", "operaciones": "Christian",
         "comerciales": "Ari", "gestoria": "Gestoria"}

resultados = []


def ok(nombre, condicion, detalle=""):
    resultados.append((nombre, bool(condicion), detalle))
    print(f"  {'✓' if condicion else '✗'} {nombre}" + (f"  ← {detalle}" if detalle and not condicion else ""))


def preparar(tmp):
    base = tmp / "plantilla"
    base.mkdir()
    for x in ["empresa", "empresa.yaml", "install.sh", "config.ejemplo.yaml", "README.md"]:
        shutil.copy2(RAIZ / x, base / x)
    for x in ["tools", "ejemplos", "docs", ".claude"]:
        shutil.copytree(RAIZ / x, base / x, ignore=shutil.ignore_patterns("__pycache__"))
    (base / ".venv").symlink_to(RAIZ / ".venv")
    datos = tmp / "datos"
    cfg = yaml.safe_load((RAIZ / "config.ejemplo.yaml").read_text(encoding="utf-8"))
    cfg.update({"rol": "admin", "persona": "Rafa", "datos": str(datos), "fase": 1})
    cfg["emisor"].update({"nombre": "Consultoría de programación"})
    (base / "config.local.yaml").write_text(yaml.safe_dump(cfg, allow_unicode=True), encoding="utf-8")
    roles = tmp / "roles"
    roles.mkdir()
    for rol, persona in ROLES.items():
        r = subprocess.run([str(base / "empresa"), "paquete", rol, "--persona", persona, "--datos", str(datos)],
                           capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        z = next((base / "dist").glob(f"empresa-{rol}-*.zip"))
        with zipfile.ZipFile(z) as zz:
            zz.extractall(roles)
            nombre = zz.namelist()[0].split("/")[0]
        d = roles / nombre
        (d / ".venv").symlink_to(RAIZ / ".venv")
        os.chmod(d / "empresa", 0o755)
    return base, datos, roles


def runner(roles):
    dirs = {r: next(roles.glob(f"empresa-{r}-*")) for r in ROLES}

    def run(rol, *args, falla=False):
        r = subprocess.run([str(dirs[rol] / "empresa"), *map(str, args)], capture_output=True, text=True,
                           cwd=dirs[rol], timeout=120)
        salida = r.stdout + r.stderr
        if not falla and r.returncode:
            print(f"    !! {rol} {' '.join(map(str, args))}\n{salida}")
        return r.returncode, salida
    return run, dirs


def reg(datos, nombre):
    p = datos / "registro" / f"{nombre}.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else []


def editar(datos, nombre, fn):
    filas = reg(datos, nombre)
    fn(filas)
    (datos / "registro" / f"{nombre}.yaml").write_text(yaml.safe_dump(filas, allow_unicode=True, sort_keys=False), encoding="utf-8")


def es_pdf(p):
    return p.exists() and p.read_bytes()[:4] == b"%PDF"


def main():
    tmp = Path(tempfile.mkdtemp(prefix="prueba-empresa-"))
    base, datos, roles = preparar(tmp)
    run, dirs = runner(roles)
    hoy = dt.date.today()
    mes = hoy.strftime("%Y-%m")
    reales = AQO.exists() and MOREL.exists()
    print(f"Carpeta de prueba: {tmp}  ·  datos {'reales (AQO y Morel)' if reales else 'de ejemplo'}\n")

    print("Paquetes por rol")
    ok("seis paquetes instalados", all(d.exists() for d in dirs.values()))
    ok("el comercial no trae /cobros", not (dirs["comercial"] / ".claude/commands/cobros.md").exists())
    ok("operaciones trae /horas", (dirs["operaciones"] / ".claude/commands/horas.md").exists())
    ok("cada paquete con su rol", all(yaml.safe_load((d / "config.local.yaml").read_text())["rol"] == r for r, d in dirs.items()))

    print("\nComercial: oportunidades y presupuestos")
    run("comercial", "lead", "AQO PRODUCCIONES, S.L.", "--origen", "Paula", "--comercial", "Paula", "--contacto", "Iván")
    run("comercial", "lead", "MOREL", "--origen", "Ari vía Jovempa", "--comercial", "Ari")
    if reales:
        c1, s1 = run("operaciones", "importar", AQO, "--comercial", "Paula")
        c2, s2 = run("operaciones", "importar", MOREL, "--comercial", "Ari", "--sin-precio")
    else:
        c1, s1 = run("operaciones", "presupuesto", base / "ejemplos/presupuesto.yaml")
        c2, s2 = run("operaciones", "presupuesto", base / "ejemplos/presupuesto.yaml")
    presus = reg(datos, "presupuestos")
    ok("dos presupuestos creados", c1 == c2 == 0 and len(presus) == 2)
    if len(presus) < 2:
        return fin(tmp)
    p1, p2 = presus[0], presus[1]
    ok("presupuesto bajo el mínimo se puede enviar sin aprobación", p1["estado"] == "enviable", p1["estado"])
    ok("Morel con las reglas: margen ≥ 40 %", p2["margen_pct"] >= 40 and p2["estado"] == "enviable", p2)
    ok("precio = coste ÷ 0,30 redondeado", abs(p2["precio"] - (-(-p2["coste"] / 0.30 // 100) * 100)) < 1, p2)
    ok("PDF del presupuesto", es_pdf(datos / "presupuestos" / p2["numero"] / f"{p2['numero']}.pdf"))
    ok("la oportunidad pasa sola a «presupuesto»", all(l["estado"] == "presupuesto" for l in reg(datos, "leads")))
    c, s = run("comercial", "liquidacion", falla=True)
    ok("el comercial no puede liquidar", c and "no puede usar" in s)

    print("\nEl comercial cierra")
    c, s = run("comercial", "contrato", p2["numero"])
    ok("contrato en PDF", c == 0 and es_pdf(datos / "clientes" / p2["cliente"]["nombre"] / f"contrato-{p2['numero']}.pdf"))
    run("comercial", "firmado", p2["numero"])
    fac = reg(datos, "facturas")
    ok("factura del 40 % al firmar", len(fac) == 1 and abs(fac[0]["base"] - p2["precio"] * 0.4) < 0.01, fac)
    ok("IVA 21 % en España", abs(fac[0]["iva"] - fac[0]["base"] * 0.21) < 0.01)
    ok("comisión del 30 % para Ari", fac[0]["comercial"] == "Ari" and abs(fac[0]["comision"] - fac[0]["base"] * 0.3) < 0.01)
    ok("oportunidad en «firmado»", next(l for l in reg(datos, "leads") if l["presupuesto"] == p2["numero"])["estado"] == "firmado")
    c, s = run("comercial", "firmado", p2["numero"], falla=True)
    ok("no se factura dos veces el mismo hito", c and "ya está facturado" in s)

    print("\nOperaciones: horas, avance, hitos")
    previstas = sum(t["horas"] for t in yaml.safe_load((datos / "presupuestos" / p2["numero"] / "entrada.yaml").read_text())["tareas"]) * 1.2
    run("operaciones", "horas", p2["numero"], 10, "--nota", "Migración a CDN")
    run("operaciones", "horas", p2["numero"], 4, "--perfil", "middle", "--nota", "Francés y árabe")
    c, s = run("operaciones", "horas", p2["numero"], round(previstas * 1.25), "--nota", "Catálogo completo")
    ok("aviso al pasar del 20 % de desvío", "desvío" in s, s)
    c, s = run("operaciones", "avance", p2["numero"])
    ok("informe de avance en PDF", c == 0 and es_pdf(datos / "clientes" / p2["cliente"]["nombre"] / f"avance-{p2['numero']}-{mes}.pdf"))
    run("operaciones", "hito", p2["numero"], "intermedio")
    run("operaciones", "hito", p2["numero"], "entrega")
    p2 = next(p for p in reg(datos, "presupuestos") if p["numero"] == p2["numero"])
    ok("entregado y con mantenimiento", p2["estado"] == "entregado" and p2.get("mantenimiento_desde"))
    ok("tres hitos = 100 % del precio", abs(sum(f["base"] for f in reg(datos, "facturas")) - p2["precio"]) < 0.02)
    c, s = run("operaciones", "cobrada", "F-2026-0001", falla=True)
    ok("operaciones no puede marcar cobros", c and "no puede usar" in s)

    print("\nMantenimiento: cuotas, tickets y horas extra")
    run("ceo", "cuotas")
    c, s = run("ceo", "cuotas")
    cuotas = [f for f in reg(datos, "facturas") if f["concepto"].startswith("Mantenimiento")]
    ok("una cuota este mes y sin repetir", len(cuotas) == 1 and "No hay cuotas" in s)
    ok("la cuota no lleva comisión", cuotas[0]["comision"] == 0)
    c, s = run("operaciones", "ticket", p2["numero"], "El catálogo no carga en Japón", "--gravedad", "grave")
    t = reg(datos, "tickets")[0]
    ok("ticket con el plazo de su plan", c == 0 and t["plazo"], t)
    run("operaciones", "ticket-horas", t["numero"], 1)
    c, s = run("operaciones", "ticket-horas", t["numero"], 3, falla=True)
    ok("no deja pasar del límite sin visto bueno", c and "Se pasa del límite" in s, s)
    c, s = run("operaciones", "ticket-horas", t["numero"], 3, "--aprobadas")
    extra = sum(h["horas"] for h in reg(datos, "tickets")[0]["horas"] if h.get("extra"))
    ok("con visto bueno: lo que sobra queda como extra", c == 0 and extra > 0, s)
    run("operaciones", "ticket-cerrar", t["numero"])
    ok("ticket cerrado", reg(datos, "tickets")[0]["estado"] == "cerrado")
    run("ceo", "horas-extra")
    he = [f for f in reg(datos, "facturas") if f["concepto"].startswith("Horas extra")]
    ok("horas extra facturadas al precio del plan", len(he) == 1 and he[0]["base"] > 0, he)
    c, s = run("ceo", "horas-extra")
    ok("las horas extra no se facturan dos veces", "Sin horas extra" in s)

    print("\nFacturas a la UE y cobros")
    run("ceo", "factura", "--cliente", "Agentur Berlin GmbH", "--pais", "DE", "--nif", "DE123456789",
        "--concepto", "40 h marca blanca", "--importe", 2200)
    de = reg(datos, "facturas")[-1]
    ok("cliente de la UE sin IVA", de["iva"] == 0 and de["total"] == 2200)
    editar(datos, "facturas", lambda fs: fs[0].update(fecha=(hoy - dt.timedelta(days=65)).isoformat(),
                                                    vence=(hoy - dt.timedelta(days=50)).isoformat()))
    c, s = run("ceo", "cobros")
    f0 = reg(datos, "facturas")[0]
    ok("factura de hace 65 días: corte del servicio", f0["avisos"] == ["corte"], f0["avisos"])
    editar(datos, "facturas", lambda fs: fs[1].update(fecha=(hoy - dt.timedelta(days=8)).isoformat(), avisos=[]))
    run("ceo", "cobros")
    ok("a los 8 días: borrador de recordatorio", (datos / "correos/borradores" / f"{reg(datos, 'facturas')[1]['numero']}-recordatorio-1.txt").exists())
    c, s = run("ceo", "cobros")
    ok("no repite el recordatorio al día siguiente", "Cobros de hoy" not in s)
    for f in reg(datos, "facturas")[:2]:
        run("ceo", "cobrada", f["numero"])
    ok("cobros marcados", all(f["cobrada"] for f in reg(datos, "facturas")[:2]))

    print("\nLLC, liquidación y transferencias")
    c, s = run("comercial", "presupuesto", base / "ejemplos/presupuesto.yaml", falla=True)
    ok("el presupuesto lo hace operaciones, no el comercial", c and "no puede usar" in s)
    ok("quien cobra retribución no se lleva el 30 %", all(not f["comision"] for f in reg(datos, "facturas") if f["comercial"] in ("Paula", "Miguel")))
    run("ceo", "liquidacion", "--mes", mes)
    run("ceo", "liquidacion", "--mes", mes)   # rehacerla no duplica nada
    l = reg(datos, "liquidaciones")[0]
    llc = reg(datos, "facturas_llc")
    ok("la liquidación saca una sola factura LLC = lo que la LLC paga al equipo",
       len(llc) == 1 and abs(llc[0]["total"] - sum(p["importe"] for p in l["pagos_llc"])) < 0.01 and l["llc"] == llc[0]["total"], llc)
    ok("la SL paga a la LLC; el equipo cobra por la LLC, el CEO en la SL",
       not any(p["a"] in ("Rafa", "Paula", "Christian", "Miguel") for p in l["pagos"])
       and {p["a"] for p in l["pagos_llc"]} >= {p for p, v in l["sueldos"].items() if v > 0 and p != "CEO"}, l)
    ok("las horas de Christian no se pagan aparte de su retribución",
       sum(1 for p in l["pagos_llc"] if p["a"] == "Christian") <= 1)
    ok("CSV de Mercury para la LLC", (datos / "liquidaciones" / f"{l['numero']}-llc-mercury.csv").exists())
    cobrado = sum(f["base"] for f in reg(datos, "facturas") if (f["cobrada"] or "").startswith(mes))
    ok("liquidación cuadra (pagos + reservas + impuesto = cobrado)",
       abs(sum(p["importe"] for p in l["pagos"]) + l["reservas"] + l["impuesto"] - cobrado) < 0.05, l)
    ok("fase 1: nadie cobra más del tope", all(v <= 1000 for v in l["sueldos"].values()))
    ok("sin dividendos", "dividendo" not in l)
    comision = sum(f["comision"] or 0 for f in reg(datos, "facturas") if (f["cobrada"] or "").startswith(mes))
    pagado = sum(p["importe"] for p in l["pagos"] if p["concepto"].startswith("Comisión"))
    ok("el comercial cobra su 30 % de lo cobrado", comision > 0 and abs(pagado - comision) < 0.01, (comision, pagado))
    filas = list(csv.reader(open(datos / "liquidaciones" / f"{l['numero']}-transferencias.csv"), delimiter=";"))
    ok("la liquidación deja el CSV para el banco sin más pasos", len(filas) == len(l["pagos"]) + 1)

    print("\nRenovación con IPC")
    editar(datos, "presupuestos", lambda ps: [p.update(mantenimiento_desde=(hoy.replace(year=hoy.year - 1) + dt.timedelta(days=10)).isoformat())
                                              for p in ps if p["numero"] == p2["numero"]])
    c, s = run("ceo", "renovaciones")
    ok("aviso 30 días antes del aniversario", "se renueva" in s, s)
    editar(datos, "presupuestos", lambda ps: [p.update(mantenimiento_desde=(hoy.replace(year=hoy.year - 1) - dt.timedelta(days=1)).isoformat())
                                              for p in ps if p["numero"] == p2["numero"]])
    run("ceo", "renovaciones")
    nueva = next(p for p in reg(datos, "presupuestos") if p["numero"] == p2["numero"]).get("cuota")
    ok("cuota subida con el IPC", nueva and nueva > cuotas[0]["base"], nueva)

    print("\nGestoría, informes y KPI")
    c, s = run("gestoria", "impuestos", "--trimestre", f"{hoy.year}-{(hoy.month - 1) // 3 + 1}T")
    ok("resumen de IVA del trimestre", c == 0 and list((datos / "impuestos").glob("*.pdf")))
    c, s = run("gestoria", "informe", "--mes", mes)
    ok("informe mensual", c == 0 and es_pdf(datos / "informes" / f"informe-{mes}.pdf"))
    c, s = run("gestoria", "factura", "--cliente", "X", "--concepto", "y", "--importe", 1, falla=True)
    ok("la gestoría no puede facturar", c and "no puede usar" in s)
    c, s = run("ceo", "kpi")
    ok("KPI de la semana", c == 0 and "Operaciones" in s)
    c, s = run("ceo", "calendario")
    ok("calendario fiscal", c == 0 and "faltan" in s)

    print("\nPaneles")
    for rol in ROLES:
        c, s = run(rol, "panel", "--no-abrir")
        ok(f"panel de {rol}", c == 0)
    ari = next((datos / "paneles").glob("panel-comerciales-*.html")).read_text()
    ok("Ari no ve márgenes ni a AQO", "Margen" not in ari and "AQO" not in ari)
    ceo = next((datos / "paneles").glob("panel-ceo-*.html")).read_text()
    ok("el CEO ve dirección, finanzas, comercial y operaciones",
       all(x in ceo for x in ("Dirección", "Finanzas", "Comercial", "Operaciones")))

    print("\nWeb y simulador")
    sys.path.insert(0, str(RAIZ))
    from tools.empresa import web
    nombres = [c["nombre"] for g in web.comandos(web.local()) for c in g["comandos"]]
    ok("la web ofrece los comandos del rol, sin los de grabar", "liquidacion" in nombres and "grabar" not in nombres)
    for op in ({"pais": "ES", "comercial": "Ari", "senior": 50, "middle": 32, "rebaja": True, "desvio": True,
                "extra": True, "cobro": "tarde", "fase": 1},
               {"pais": "US", "comercial": "", "senior": 30, "middle": 0, "rebaja": False, "desvio": False,
                "extra": False, "cobro": "impago", "fase": 2}):
        evs = list(web.Simulacion(op).pasos())
        malos = [e["titulo"] for e in evs if e["tipo"] == "paso" and not e["ok"]]
        fin_ = evs[-1]
        ok(f"simulación {op['pais']} · {op['cobro']} · fase {op['fase']}: todos los pasos bien", not malos and fin_["tipo"] == "fin", malos)
        l = fin_["liquidaciones"][op["fase"]]
        ok(f"  reparto cuadra en las tres fases ({op['pais']})", all(abs(sum(p["importe"] for p in x["pagos"]) + x["reservas"] + x["impuesto"]
                                                                        - x["cobrado"]) < 0.05 for x in fin_["liquidaciones"].values()))
        ok(f"  {'impago: la última factura queda pendiente' if op['cobro'] == 'impago' else 'todo cobrado'}",
           sum(not f["cobrada"] for f in fin_["facturas"]) == (1 if op["cobro"] == "impago" else 0))
    ok("en ninguna fase nadie cobra más de 2.000 € ni se tira del fondo por sueldos",
       all(v <= 2000 for x in fin_["liquidaciones"].values() for v in x["sueldos"].values())
       and all(x["reservas"] >= 0 or sum(x["sueldos"].values()) == 0 for x in fin_["liquidaciones"].values()))
    ok("cliente de fuera de la UE sin IVA en la simulación", all(f["iva"] == 0 for f in fin_["facturas"]))

    print("\nServidor: usuarios, permisos y conector de Claude Code")
    import json as js, urllib.error, urllib.request
    # el servidor arranca desde la empresa temporal: nada toca los datos de este equipo
    import re, socket, time
    def alta(u, n, r):
        salida = subprocess.run([str(base / "empresa"), "usuario", "alta", u, "--nombre", n, "--rol", r],
                                capture_output=True, text=True).stdout
        return re.search(r"contraseña: (\S+) · token de Claude Code: (\S+)", salida).groups()
    clave_ari, token_ari = alta("ari", "Ari", "comerciales")
    clave_rafa, token_rafa = alta("rafa", "Rafa", "admin")
    ok("contraseña cifrada en usuarios.yaml", clave_rafa not in (base / "usuarios.yaml").read_text())
    with socket.socket() as so:
        so.bind(("127.0.0.1", 0)); puerto = so.getsockname()[1]
    srv = subprocess.Popen([str(base / "empresa"), "web", "--servidor", "--no-abrir", "--puerto", str(puerto)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = f"http://127.0.0.1:{puerto}"
    for _ in range(50):
        try:
            socket.create_connection(("127.0.0.1", puerto), timeout=0.2).close(); break
        except OSError:
            time.sleep(0.1)

    def pedir(ruta, datos=None, cabeceras=None, opener=None, json_=True):
        cuerpo = js.dumps(datos).encode() if (datos is not None and json_) else (datos.encode() if datos else None)
        req = urllib.request.Request(url + ruta, data=cuerpo, headers={"Content-Type": "application/json", **(cabeceras or {})})
        try:
            r = (opener or urllib.request.build_opener(urllib.request.HTTPRedirectHandler())).open(req, timeout=120)
            return r.status, r.read().decode()
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode()

    c, t = pedir("/api/comandos")
    ok("sin sesión no se ve nada", c == 401)
    c, t = pedir("/salud")
    ok("/salud responde sin datos de la empresa", c == 200 and set(js.loads(t)) == {"ok", "entorno", "version"})
    c, t = pedir("/login", "usuario=rafa&clave=mal", json_=False)
    ok("contraseña mala rechazada", c == 401)

    def sesion(u, k):
        """La cookie es Secure (en el servidor va por HTTPS): aquí se lee a mano."""
        import http.client
        h = http.client.HTTPConnection("127.0.0.1", puerto)
        h.request("POST", "/login", f"usuario={u}&clave={k}", {"Content-Type": "application/x-www-form-urlencoded"})
        resp = h.getresponse()
        galleta = resp.getheader("Set-Cookie", "").split(";")[0]
        return {"Cookie": galleta}, resp.status

    cab_ari, st = sesion("ari", clave_ari)
    ok("Ari entra con su contraseña", st == 303 and cab_ari["Cookie"].startswith("sesion="))
    c, t = pedir("/api/comandos", cabeceras=cab_ari)
    nombres = [x["nombre"] for g in js.loads(t) for x in g["comandos"]]
    ok("Ari solo ve sus comandos", sorted(nombres) == ["lead", "leads", "panel"], nombres)
    c, t = pedir("/api/comando", {"cmd": "liquidacion", "valores": {}}, cab_ari)
    ok("Ari no puede liquidar ni desde la web", js.loads(t)["codigo"] == 1)
    c, t = pedir("/api/archivos", cabeceras=cab_ari)
    ok("Ari no ve archivos", js.loads(t) == [])
    c, t = pedir("/f/real/" + next((datos / "facturas").rglob("*.pdf")).relative_to(datos).as_posix(), cabeceras=cab_ari)
    ok("Ari no puede abrir una factura aunque sepa la dirección", c == 404)
    c, t = pedir("/api/simular", {}, cab_ari)
    ok("Ari no tiene simulador", c == 403)
    c, t = pedir("/api/comando", {"cmd": "leads", "valores": {}}, {**cab_ari, "Origin": "https://otra-web.com"})
    ok("una web ajena no puede lanzar comandos", c == 403)
    cab_rafa, _ = sesion("rafa", clave_rafa)
    c, t = pedir("/api/archivos", cabeceras=cab_rafa)
    ok("Rafa (admin) ve las facturas", any(f["carpeta"] == "facturas" for f in js.loads(t)))
    c, t = pedir("/api/calcular", {"entrada": {}}, cab_ari)
    ok("Ari no tiene calculadora de proyectos", c == 403)
    entrada = yaml.safe_load(open(base / "ejemplos/presupuesto.yaml", encoding="utf-8"))
    entrada.pop("plazo_semanas")
    c, t = pedir("/api/calcular", {"entrada": entrada}, cab_rafa)
    r = js.loads(t)
    ok("calculadora: precio, plazo, facturas con IVA y mercado sin guardar nada",
       c == 200 and r["plazo_semanas"] > 0 and abs(sum(p["base"] for p in r["pagos"]) - r["precio"]) < 0.01
       and r["pagos"][0]["iva"] > 0 and r["mercado"]["desarrollo_max"] > 0, r)
    antes = len(reg(datos, "presupuestos"))
    c, t = pedir("/api/proyecto", {"entrada": entrada}, cab_rafa)
    r = js.loads(t)
    nombres = [a["nombre"] for a in r.get("archivos", [])]
    ok("proyecto nuevo: presupuesto y contrato en PDF de una vez",
       c == 200 and r["codigo"] == 0 and len(reg(datos, "presupuestos")) == antes + 1
       and f"{r['numero']}.pdf" in nombres and f"contrato-{r['numero']}.pdf" in nombres, r)

    mcp = lambda m, p=None, tok=token_rafa: pedir("/mcp", {"jsonrpc": "2.0", "id": 1, "method": m, "params": p or {}}, {"Authorization": f"Bearer {tok}"})
    c, t = pedir("/mcp", {"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
    ok("MCP sin token: rechazado", c == 401)
    c, t = mcp("initialize", {"protocolVersion": "2025-03-26"})
    ok("MCP initialize", c == 200 and js.loads(t)["result"]["serverInfo"]["name"] == "empresa")
    c, t = mcp("tools/list", tok=token_ari)
    ok("MCP: Ari solo tiene sus herramientas", sorted(x["name"] for x in js.loads(t)["result"]["tools"]) == ["lead", "leads", "panel"])
    c, t = mcp("tools/list")
    pres = next(x for x in js.loads(t)["result"]["tools"] if x["name"] == "presupuesto")
    ok("MCP: el presupuesto se pasa como YAML", "YAML" in pres["inputSchema"]["properties"]["entrada"]["description"])
    c, t = mcp("tools/call", {"name": "leads", "arguments": {}})
    r = js.loads(t)["result"]
    ok("MCP: Rafa lanza un comando", not r["isError"] and r["content"][0]["text"])
    c, t = mcp("tools/call", {"name": "presupuesto", "arguments": {"entrada": (RAIZ / "ejemplos/presupuesto.yaml").read_text()}})
    r = js.loads(t)["result"]
    ok("MCP: presupuesto desde YAML con enlace al PDF", not r["isError"] and ".pdf: http" in r["content"][0]["text"], r["content"][0]["text"][-300:])
    subprocess.run([str(base / "empresa"), "usuario", "baja", "ari"], capture_output=True)
    c, t = pedir("/api/comandos", cabeceras=cab_ari)
    ok("al dar de baja a alguien, su sesión deja de valer", c == 401)
    srv.terminate()

    print("\nDocumentos")
    pdfs = list(datos.rglob("*.pdf"))
    ok(f"{len(pdfs)} PDF generados y válidos", pdfs and all(es_pdf(p) for p in pdfs))

    fin(tmp)


def fin(tmp):
    fallos = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(fallos)} de {len(resultados)} comprobaciones correctas")
    if "--dejar" in sys.argv:
        print(f"Carpeta conservada: {tmp}")
    else:
        shutil.rmtree(tmp)
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
