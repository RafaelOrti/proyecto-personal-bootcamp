"""./empresa web — la herramienta en el navegador. Igual en Linux, Windows y Mac: solo necesita Python.

- Simulador: monta una empresa de usar y tirar y recorre un proyecto entero con el escenario elegido
  (cliente de España, de la UE o de fuera; con o sin comercial; rebaja del comercial; desvío de horas;
  horas extra de mantenimiento; cobro puntual, tarde o impago; fase de la empresa) hasta el reparto del dinero.
  No toca los datos reales, no avisa por Cliq ni sube nada a Drive.
- Panel, Comandos y Archivos: los datos reales, con los comandos y carpetas que permite el rol.
- /mcp: conector para Claude Code (cada persona con su token), con los mismos comandos que ve en la web.

En un PC (`./empresa web`) entra quien use el equipo, con el rol de config.local.yaml. En el servidor
(`./empresa web --servidor`, detrás de Caddy con HTTPS) cada persona entra con su usuario (./empresa usuario alta).
Escucha solo en 127.0.0.1: desde fuera solo se llega a través de Caddy.
"""
import argparse
import atexit
import datetime as dt
import json
import mimetypes
import os
import shutil
import subprocess
import sys
import secrets
import tempfile
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse

import yaml

from . import usuarios
from .base import ARCHIVO, RAIZ, abrir, config, empresa_activa, entorno, persona, reglas, rol, roles_herramienta, version

NO_WEB = {"grabar", "vigilar-reuniones", "web", "usuario"}   # se quedan en la terminal
ENTRADA_YAML = {"presupuesto": "entrada"}            # en la web se pega el YAML y aquí se guarda como archivo
VISIBLES = {".pdf", ".csv", ".txt", ".md", ".html"}
SIMULACIONES = {}                                     # id → carpeta temporal; se borran al cerrar la web
atexit.register(lambda: [shutil.rmtree(d, ignore_errors=True) for d in SIMULACIONES.values()])
ESCRITURA = threading.Lock()                          # un comando real cada vez: nadie pisa el registro de otro
SESIONES_ARCHIVO = RAIZ / "sesiones.json"
SERVIDOR = False


def ejecutar(argv, cwd=RAIZ, quien=None):
    """Lanza ./empresa en otro proceso, con el rol y el nombre de quien lo pide (en el PC, los de config.local.yaml)."""
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    if quien:
        env.update(EMPRESA_ROL=quien["rol"], EMPRESA_PERSONA=quien["nombre"])
    r = subprocess.run([sys.executable, "-m", "tools.empresa", *map(str, argv)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", timeout=300, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()


def local():
    """En el PC no hay inicio de sesión: es quien diga config.local.yaml."""
    return {"usuario": persona().lower() or "local", "nombre": persona(), "rol": rol()}


def ve_carpeta(quien, carpeta):
    permitidas = roles_herramienta()[quien["rol"]].get("archivos", "todos")
    return permitidas == "todos" or carpeta in (permitidas or [])


def foto(carpeta):
    return {p: p.stat().st_mtime for p in carpeta.rglob("*") if p.is_file()} if carpeta.exists() else {}


def cambiados(antes, carpeta, clave):
    """Documentos nuevos o cambiados desde la foto anterior, con su enlace para abrirlos en el navegador."""
    return [{"nombre": p.name, "url": f"/f/{clave}/{quote(p.relative_to(carpeta).as_posix())}"}
            for p, t in sorted(foto(carpeta).items()) if antes.get(p) != t and p.suffix in VISIBLES]


# --- comandos reales -----------------------------------------------------------------------

def comandos(quien):
    """Los comandos que puede usar ese rol, con sus campos, sacados del argparse."""
    from .__main__ import parser
    ap = parser()
    sub = next(a for a in ap._actions if isinstance(a, argparse._SubParsersAction))
    ayudas = {c.dest: c.help for c in sub._choices_actions}
    r = roles_herramienta()[quien["rol"]]
    grupos = []
    for grupo, nombres in ap.grupos.items():
        lista = []
        for n in nombres:
            if n in NO_WEB or (r["comandos"] != "todos" and n not in r["comandos"]):
                continue
            campos = []
            for x in sub.choices[n]._actions:
                if x.dest == "help":
                    continue
                tipo = ("yaml" if ENTRADA_YAML.get(n) == x.dest else "si-no" if isinstance(x, argparse._StoreTrueAction)
                        else "numero" if x.type in (int, float) else "texto")
                defecto = x.default if x.default not in (None, False) else ""
                if tipo == "yaml":
                    defecto = (RAIZ / "ejemplos" / "presupuesto.yaml").read_text(encoding="utf-8")
                campos.append({"dest": x.dest, "flag": x.option_strings[0] if x.option_strings else None, "tipo": tipo,
                               "obligatorio": not x.option_strings or bool(x.required), "ayuda": x.help or "",
                               "defecto": defecto})
            lista.append({"nombre": n, "ayuda": ayudas.get(n, ""), "campos": campos})
        if lista:
            grupos.append({"grupo": grupo, "comandos": lista})
    return grupos


def lanzar(cmd, valores, quien):
    defs = {c["nombre"]: c for g in comandos(quien) for c in g["comandos"]}
    if cmd not in defs:
        return {"codigo": 1, "salida": f"Tu rol no puede usar «{cmd}».", "archivos": []}
    argv = [cmd]
    for c in defs[cmd]["campos"]:
        v = valores.get(c["dest"])
        if c["tipo"] == "yaml":
            ruta = ARCHIVO / "entradas" / f"web-{dt.datetime.now():%Y%m%d-%H%M%S}.yaml"
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_text(v or "", encoding="utf-8")
            v = str(ruta)
        if c["tipo"] == "si-no":
            if v:
                argv.append(c["flag"])
        elif v not in (None, ""):
            argv += [c["flag"], v] if c["flag"] else [v]
    with ESCRITURA:
        antes = foto(ARCHIVO)
        codigo, salida = ejecutar(argv, quien=quien)
        nuevos = [a for a in cambiados(antes, ARCHIVO, "real") if ve_carpeta(quien, unquote(a["url"]).split("/")[3])]
    return {"codigo": codigo, "salida": salida, "archivos": nuevos,
            "linea": "./empresa " + " ".join(f'"{a}"' if " " in str(a) else str(a) for a in argv)}


def puede(quien, cmd):
    permitidos = roles_herramienta()[quien["rol"]]["comandos"]
    return permitidos == "todos" or cmd in permitidos


def es_rafa(quien):
    return quien["rol"] == "admin" and str(quien.get("nombre", "")).strip().lower() == "rafa"


def calcular_proyecto(entrada):
    """La calculadora de «Proyecto nuevo»: el mismo cálculo que el presupuesto, sin guardar nada."""
    from .facturas import iva_para
    from .presupuesto import calcular, costes_hora, plan_mantenimiento
    if not entrada.get("tareas"):
        return {"perfiles": list(costes_hora())}
    c = calcular(entrada)
    tipo, nota = iva_para(entrada.get("cliente") or {})
    pagos = [{"texto": t, "base": b, "iva": round(b * tipo, 2), "total": round(b * (1 + tipo), 2)} for t, b in c["pagos"]]
    return {**c, "pagos": pagos, "iva_tipo": tipo, "iva_nota": nota, "perfiles": list(c["tarifas"]),
            "plan_detalle": plan_mantenimiento(c["plan"])}


def crear_proyecto(entrada, quien):
    """Presupuesto y contrato de una vez, con los permisos de quien lo pide."""
    from .base import leer
    r = lanzar("presupuesto", {"entrada": yaml.safe_dump(entrada, allow_unicode=True, sort_keys=False)}, quien)
    if r["codigo"]:
        return r
    num = leer("presupuestos")[-1]["numero"]
    c = lanzar("contrato", {"numero": num}, quien)
    return {"codigo": c["codigo"], "numero": num, "archivos": r["archivos"] + c["archivos"],
            "salida": r["salida"] + "\n\n" + c["salida"]}


def archivos(quien):
    filas = [p for p in foto(ARCHIVO) if p.suffix in VISIBLES and "registro" not in p.parts
             and ve_carpeta(quien, p.relative_to(ARCHIVO).parts[0])]
    filas.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return [{"carpeta": p.relative_to(ARCHIVO).parts[0], "nombre": p.name,
             "url": f"/f/real/{quote(p.relative_to(ARCHIVO).as_posix())}",
             "fecha": dt.datetime.fromtimestamp(p.stat().st_mtime).strftime("%d/%m/%Y %H:%M")} for p in filas[:300]]


# --- simulador -----------------------------------------------------------------------------

CLIENTES = {
    "ES": {"nombre": "Clínica Dental Mar Azul SL", "nif": "B12345678", "pais": "ES", "email": "gerencia@marazul.es"},
    "DE": {"nombre": "Zahnarztpraxis Berlin GmbH", "nif": "DE123456789", "pais": "DE", "email": "info@zahn-berlin.de"},
    "US": {"nombre": "Brightside Dental Inc.", "nif": "EIN 12-3456789", "pais": "US", "email": "ops@brightside.com"},
}


class Simulacion:
    def __init__(self, op):
        self.op = op
        self.id = uuid.uuid4().hex[:10]
        self.dir = Path(tempfile.mkdtemp(prefix="sim-empresa-"))
        SIMULACIONES[self.id] = self.dir
        self.base, self.datos = self.dir / "plantilla", self.dir / "datos"
        self.base.mkdir()
        shutil.copy2(RAIZ / "empresa.yaml", self.base)
        shutil.copytree(RAIZ / "tools", self.base / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        self.cfg = yaml.safe_load((RAIZ / "config.ejemplo.yaml").read_text(encoding="utf-8"))
        real = config()
        self.cfg.update({"empresa": real.get("empresa", "empresa-1"), "rol": "admin", "persona": "Rafa",
                         "fase": int(op.get("fase", 1)), "datos": str(self.datos),
                         "nube": {"rclone_remoto": ""}, "cliq": {"webhook_url": ""}})   # nada sale del equipo
        self.cfg["emisor"] = {**self.cfg.get("emisor", {}), "nombre": (real.get("emisor") or {}).get("nombre") or "Empresa"}
        self.guardar_cfg()

    def guardar_cfg(self, **cambios):
        self.cfg.update(cambios)
        (self.base / "config.local.yaml").write_text(yaml.safe_dump(self.cfg, allow_unicode=True), encoding="utf-8")

    def reg(self, nombre):
        p = self.datos / "registro" / f"{nombre}.yaml"
        return (yaml.safe_load(p.read_text(encoding="utf-8")) or []) if p.exists() else []

    def editar(self, nombre, fn):
        filas = self.reg(nombre)
        fn(filas)
        (self.datos / "registro" / f"{nombre}.yaml").write_text(
            yaml.safe_dump(filas, allow_unicode=True, sort_keys=False), encoding="utf-8")

    def paso(self, area, quien, titulo, explica, *argv, persona_="Rafa", espera_fallo=False, datos=None):
        if persona_ != self.cfg["persona"]:
            self.guardar_cfg(persona=persona_)
        antes = foto(self.datos)
        codigo, salida = ejecutar(argv, cwd=self.base)
        return {"tipo": "paso", "area": area, "quien": quien, "titulo": titulo, "explica": explica,
                "comando": "./empresa " + " ".join(f'"{a}"' if " " in str(a) else str(a) for a in argv),
                "salida": salida, "ok": (codigo != 0) == espera_fallo, "bloqueo": espera_fallo,
                "archivos": cambiados(antes, self.datos, self.id), "datos": datos or {}}

    @staticmethod
    def tiempo(texto):
        return {"tipo": "tiempo", "texto": texto}

    def factura(self, num):
        return next(f for f in self.reg("facturas") if f["numero"] == num)

    def pasos(self):
        from .base import euros
        from .mantenimiento import horas_plan
        from .presupuesto import calcular
        op, hoy = self.op, dt.date.today()
        cli = CLIENTES[op.get("pais", "ES")]
        comercial = op.get("comercial") or ""
        senior, middle = max(1, int(op.get("senior", 50))), max(0, int(op.get("middle", 32)))
        r = reglas()
        hitos = r["pagos"]

        # 1. Comercial
        yield self.paso("Comercial", comercial or "Venta directa", "Entra la oportunidad",
                        "Se apunta en el CRM quién la trae. Si es un socio comercial, desde aquí ya cuenta su comisión.",
                        "lead", cli["nombre"], "--contacto", "Dra. Marta Ruiz", "--sector", "Salud",
                        "--origen", f"{comercial}, socio comercial" if comercial else "Web / contacto directo",
                        "--comercial", comercial or "Rafa")
        lead = self.reg("leads")[-1]["numero"]
        yield self.paso("Comercial", "Jefe comercial", "Primera reunión",
                        "Meet la graba y la transcribe sola; con /presupuesto, Claude convierte la transcripción en la lista de tareas y horas.",
                        "lead-estado", lead, "reunion", "--nota", "Reunión grabada en Meet")

        tareas = [{"tarea": "Análisis y diseño de pantallas", "perfil": "senior", "horas": round(senior * .2)},
                  {"tarea": "Reserva de citas y calendario por médico", "perfil": "senior", "horas": round(senior * .6)},
                  {"tarea": "Pruebas, puesta en marcha y formación", "perfil": "senior", "horas": senior - round(senior * .2) - round(senior * .6)}]
        if middle:
            tareas += [{"tarea": "Recordatorios por SMS y correo", "perfil": "middle", "horas": round(middle * .4)},
                       {"tarea": "Panel de recepción", "perfil": "middle", "horas": middle - round(middle * .4)}]
        entrada = {"cliente": cli, "proyecto": "Portal de citas para pacientes",
                   "descripcion": "Reserva de citas online, recordatorios y panel para recepción.",
                   "comercial": comercial or None, "plazo_semanas": 8, "tareas": [t for t in tareas if t["horas"] > 0],
                   "extras": {"ia": 200, "servidores": 0, "licencias": 0}}
        calc = calcular(entrada)
        if op.get("rebaja"):
            entrada["precio"] = round(calc["precio"] * 0.7 / r.get("redondeo", 100)) * r.get("redondeo", 100)
        ruta = self.dir / "entrada.yaml"
        ruta.write_text(yaml.safe_dump(entrada, allow_unicode=True, sort_keys=False), encoding="utf-8")
        ev = self.paso("Comercial", "Jefe comercial", "Presupuesto",
                       f"Precio por reglas: coste ÷ (1 − {r['comision']:.0%} comisión − {r['margen']:.0%} margen), "
                       f"mínimo {euros(r['precio_minimo'])}, redondeado a {r.get('redondeo', 100)} €."
                       + (" El comercial rebaja un 30 %: queda por debajo del mínimo; se avisa, pero puede enviarlo y firmarlo igual." if op.get("rebaja") else ""),
                       "presupuesto", ruta)
        p = self.reg("presupuestos")[-1]
        ev["datos"] = {"Horas": f"{senior + middle} h", "Coste": euros(p["coste"]), "Precio": euros(p["precio"]),
                       "Margen": f"{p['margen_pct']} %", "Mantenimiento": p["plan"], "Estado": p["estado"]}
        yield ev
        num = p["numero"]
        yield self.paso("Comercial", "Jefe comercial", "Contrato",
                        "Contrato de desarrollo y mantenimiento con las cláusulas de empresa.yaml, listo para firmar con DocuSeal o AutoFirma.",
                        "contrato", num)
        ev = self.paso("Comercial", "Jefe comercial", f"El cliente firma → factura del {hitos[0]['parte']:.0%}",
                       "La firma factura sola el primer pago, pasa la oportunidad a «firmado» y crea la carpeta del cliente.",
                       "firmado", num)
        f = self.reg("facturas")[-1]
        ev["datos"] = self.datos_factura(f)
        yield ev

        # 2. Operaciones
        previstas = (senior + middle) * (1 + r["colchon"])
        factor = 1.45 if op.get("desvio") else 0.95
        hs, hm = round(senior * (1 + r["colchon"]) * factor, 1), round(middle * (1 + r["colchon"]) * factor, 1)
        yield self.paso("Operaciones", "Christian (senior)", "Horas del equipo · semana 1-4",
                        "Cada uno apunta sus horas (o /horas en Claude Code). Son las que luego factura la LLC a la SL.",
                        "horas", num, round(hs / 2, 1), "--quien", "Christian", "--perfil", "senior", "--nota", "Diseño y reservas")
        if hm:
            yield self.paso("Operaciones", "Programador (middle)", "Horas del equipo · middle",
                            "Perfil middle: cuesta menos por hora, y así lo factura la LLC.",
                            "horas", num, hm, "--quien", "Programador", "--perfil", "middle", "--nota", "Recordatorios y panel")
        ev = self.paso("Operaciones", "Christian (senior)", "Horas del equipo · semana 5-8",
                       f"Previsto con colchón: {previstas:g} h." + (" Esta vez se pasa: la herramienta avisa al pasar del 20 % de desvío." if op.get("desvio") else " Va dentro de lo previsto."),
                       "horas", num, round(hs - round(hs / 2, 1), 1), "--quien", "Christian", "--perfil", "senior", "--nota", "Pruebas y formación")
        ev["datos"] = {"Previstas": f"{previstas:g} h", "Reales": f"{hs + hm:g} h", "Desvío": f"{(hs + hm) / previstas * 100 - 100:+.0f} %"}
        yield ev
        yield self.paso("Operaciones", "Jefe de operaciones", "Informe de avance al cliente",
                        "PDF del mes con horas, hitos y lo que viene, sin márgenes ni costes.", "avance", num)
        for h in hitos[1:]:
            ev = self.paso("Operaciones", "Jefe de operaciones", f"Hito «{h['hito']}» → factura del {h['parte']:.0%}",
                           "El último hito marca el proyecto como entregado y arranca el mantenimiento." if h is hitos[-1]
                           else "Cada hito validado factura su parte; nadie tiene que acordarse.", "hito", num, h["hito"])
            ev["datos"] = self.datos_factura(self.reg("facturas")[-1])
            yield ev

        # 3. Mantenimiento
        yield self.tiempo("Empieza el mantenimiento")
        ev = self.paso("Dirección", "Automático (día 1)", "Cuota de mantenimiento",
                       "El día 1 de cada mes sale sola la cuota de cada cliente con mantenimiento. No lleva comisión.", "cuotas")
        ev["datos"] = self.datos_factura(self.reg("facturas")[-1])
        yield ev
        yield self.paso("Operaciones", "Jefe de operaciones", "El cliente abre una incidencia grave",
                        "El plazo de respuesta sale de la gravedad y del plan contratado.",
                        "ticket", num, "No llegan los recordatorios por SMS", "--gravedad", "grave")
        t = self.reg("tickets")[-1]["numero"]
        lim = horas_plan(next(x for x in self.reg("presupuestos") if x["numero"] == num))
        if op.get("extra"):
            mucho = lim["dia"] + 2
            yield self.paso("Operaciones", "Christian (senior)", f"{mucho:g} h en un día: más de lo que cubre el plan",
                            f"El plan {p['plan']} cubre {lim['dia']:g} h al día, {lim['semana']:g} a la semana y {lim['mes']:g} al mes. "
                            "Sin el visto bueno del cliente no deja apuntar el exceso.",
                            "ticket-horas", t, mucho, espera_fallo=True)
            yield self.paso("Operaciones", "Christian (senior)", "El cliente aprueba las horas extra",
                            f"Lo que pasa del plan queda como hora extra a {euros(lim['extra'])}/h.",
                            "ticket-horas", t, mucho, "--aprobadas", "--nota", "Cambio de proveedor de SMS")
        else:
            yield self.paso("Operaciones", "Christian (senior)", "Se arregla dentro del plan",
                            f"El plan {p['plan']} incluye {lim['mes']:g} h al mes; avisa al llegar al 80 %.",
                            "ticket-horas", t, min(1.0, lim["dia"]), "--nota", "Credenciales del proveedor de SMS caducadas")
        yield self.paso("Operaciones", "Jefe de operaciones", "Ticket cerrado", "Queda el histórico de horas para el informe.",
                        "ticket-cerrar", t)
        if op.get("extra"):
            ev = self.paso("Dirección", "Automático (fin de mes)", "Factura de las horas extra",
                           "El último día del mes se facturan las horas extra aprobadas, una sola vez.", "horas-extra")
            ev["datos"] = self.datos_factura(self.reg("facturas")[-1])
            yield ev

        # 4. Cobros
        ultima = next(f["numero"] for f in reversed(self.reg("facturas")) if f["concepto"].endswith(hitos[-1]["texto"]))
        if op.get("cobro") in ("tarde", "impago"):
            pasos = sorted(r["cobros"], key=lambda x: x["dias"])
            if op["cobro"] == "tarde":
                pasos = [x for x in pasos if x["paso"] != "corte"]
            for x in pasos:
                dias = x["dias"] + 1
                yield self.tiempo(f"La factura {ultima} lleva {dias} días sin cobrarse")
                self.editar("facturas", lambda fs: [f.update(fecha=(hoy - dt.timedelta(days=dias)).isoformat(),
                                                             vence=(hoy - dt.timedelta(days=dias - r["vence_dias"])).isoformat())
                                                    for f in fs if f["numero"] == ultima])
                texto = {"recordatorio-1": "Deja preparado el primer recordatorio (borrador: ningún correo sale sin que alguien lo lea).",
                         "recordatorio-2": "Segundo recordatorio, también en borrador.",
                         "llamada": "Avisa al CEO para que llame: aquí ya es trato humano.",
                         "corte": "Avisa de que toca cortar el servicio. Lo decide el CEO."}.get(x["paso"], x["paso"])
                yield self.paso("Dirección", "Automático (cada día)", f"Revisión de cobros · día {dias}", texto, "cobros")
        yield self.tiempo("Se cobra")
        for f in self.reg("facturas"):
            if op.get("cobro") == "impago" and f["numero"] == ultima:
                continue
            yield self.paso("Dirección", "Administración", f"Cobrada {f['numero']}",
                            f"{f['concepto']} · {euros(f['total'])}" + (f" · comisión de {f['comercial']}: {euros(f['comision'])}" if f.get("comision") else ""),
                            "cobrada", f["numero"])
        if op.get("cobro") == "impago":
            yield self.tiempo(f"{ultima} sigue sin cobrar: no entra en el reparto del mes")

        # 5. Reparto del dinero
        yield self.tiempo("Cierre de mes")
        fase = int(op.get("fase", 1))
        maximo = r["liquidacion"]["sueldo_maximo"]
        sueldos_fase = lambda fz: " · ".join(f"{k} {euros(min(v, maximo))}" for k, v in r["liquidacion"]["sueldos_por_fase"][fz].items())
        comparar = {}
        for fz in [x for x in (1, 2, 3) if x != fase] + [fase]:
            self.guardar_cfg(fase=fz, persona="Rafa")
            ev = self.paso("Dirección", "Automático (día 5)", f"Liquidación del mes en fase {fz}" + ("" if fz == fase else " (comparativa)"),
                           f"Sueldos de la fase ({sueldos_fase(fz)}), nunca más de {euros(maximo)}. "
                           "Sin dividendos: lo que queda se acumula para reinvertir.",
                           "liquidacion", "--mes", hoy.strftime("%Y-%m"))
            liq = self.reg("liquidaciones")[-1]
            comparar[fz] = liq
            ev["datos"] = {"Cobrado": euros(liq["cobrado"]), "Sueldos": euros(sum(liq["sueldos"].values())),
                           "Impuesto": euros(liq["impuesto"]), "Al fondo": euros(liq["reservas"])}
            if fz != fase:
                ev["plegado"] = True
            yield ev

        # 6. Renovación, impuestos e informes
        yield self.tiempo("Un año después")
        desde = (hoy.replace(year=hoy.year - 1) + dt.timedelta(days=10)).isoformat()
        self.editar("presupuestos", lambda ps: [x.update(mantenimiento_desde=desde) for x in ps if x["numero"] == num])
        yield self.paso("Dirección", "Automático (cada día)", "Aviso de renovación",
                        "30 días antes del aniversario avisa de la nueva cuota con el IPC para contárselo al cliente.",
                        "renovaciones", persona_="Rafa")
        desde = (hoy.replace(year=hoy.year - 1) - dt.timedelta(days=1)).isoformat()
        self.editar("presupuestos", lambda ps: [x.update(mantenimiento_desde=desde) for x in ps if x["numero"] == num])
        ev = self.paso("Dirección", "Automático (cada día)", "Renovación con IPC aplicada",
                       f"El día del aniversario la cuota sube un {r.get('ipc_renovacion', 0) * 100:.1f} %.", "renovaciones")
        ev["datos"] = {"Nueva cuota": euros(next(x for x in self.reg("presupuestos") if x["numero"] == num).get("cuota") or 0)}
        yield ev
        yield self.paso("Gestoría", "Gestoría", "Resumen de IVA del trimestre",
                        "Modelos 303 y 349 preparados para la gestoría.", "impuestos", "--trimestre", f"{hoy.year}-{(hoy.month - 1) // 3 + 1}T")
        yield self.paso("Dirección", "Automático (día 10)", "Informe mensual", "KPI del mes contra el objetivo de la fase y qué mejorar.",
                        "informe", "--mes", hoy.strftime("%Y-%m"))
        yield self.paso("Dirección", "Automático (lunes)", "KPI de la semana", "Un ✅ o ❌ por indicador y por rol.", "kpi")
        yield self.paso("Todos", "Admin", "Panel de administrador", "Lo que vería cada mañana el administrador.", "panel", "--no-abrir")

        facturas = self.reg("facturas")
        yield {"tipo": "fin", "fase": fase, "liquidaciones": comparar,
               "facturas": [{"numero": f["numero"], "concepto": f["concepto"], "base": f["base"], "iva": f["iva"],
                             "total": f["total"], "comision": f["comision"], "cobrada": bool(f["cobrada"])} for f in facturas],
               "panel": next((x["url"] for x in cambiados({}, self.datos, self.id) if x["nombre"].startswith("panel-")), None)}

    @staticmethod
    def datos_factura(f):
        from .base import euros
        d = {"Factura": f["numero"], "Base": euros(f["base"]), "IVA": euros(f["iva"]), "Total": euros(f["total"])}
        if f.get("comision"):
            d["Comisión"] = euros(f["comision"])
        return d


# --- sesiones (solo en el servidor) ---------------------------------------------------------

def _sesiones():
    try:
        return json.loads(SESIONES_ARCHIVO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def abrir_sesion(quien):
    ses = {k: v for k, v in _sesiones().items() if v["caduca"] > time.time()}
    token = secrets.token_urlsafe(32)
    ses[token] = {**quien, "caduca": time.time() + 30 * 86400}
    SESIONES_ARCHIVO.write_text(json.dumps(ses), encoding="utf-8")
    os.chmod(SESIONES_ARCHIVO, 0o600)
    return token


def cerrar_sesion(token):
    ses = _sesiones()
    if ses.pop(token, None):
        SESIONES_ARCHIVO.write_text(json.dumps(ses), encoding="utf-8")


LOGIN = """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Entrar</title><style>
:root{--fondo:#f4f6fa;--tarjeta:#fff;--texto:#1b2230;--suave:#5d6678;--borde:#e2e6ee;--acento:#1f4fd1;--mal:#c62828}
@media (prefers-color-scheme:dark){:root{--fondo:#10141b;--tarjeta:#181d27;--texto:#e6e9ef;--suave:#98a1b3;--borde:#283042;--acento:#7097ff;--mal:#ff6b6b}}
body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--fondo);color:var(--texto);font:14px system-ui,-apple-system,"Segoe UI",sans-serif;padding:16px;box-sizing:border-box}
form{background:var(--tarjeta);border:1px solid var(--borde);border-radius:12px;padding:28px;width:100%;max-width:340px}
h1{font-size:18px;margin:0 0 4px}p{color:var(--suave);margin:0 0 18px}label{display:block;font-size:12.5px;color:var(--suave);margin:12px 0 4px}
input{width:100%;box-sizing:border-box;padding:9px 10px;border:1px solid var(--borde);border-radius:7px;background:var(--fondo);color:var(--texto);font:inherit}
button{margin-top:18px;width:100%;padding:10px;border:0;border-radius:8px;background:var(--acento);color:#fff;font:600 14px system-ui,sans-serif;cursor:pointer}
.mal{color:var(--mal);margin:12px 0 0}.banda{background:#b26a00;color:#fff;border-radius:7px;padding:6px 10px;font-weight:600;font-size:12.5px;margin:0 0 14px;text-align:center}</style></head><body>
<form method="post" action="/login">{banda}<h1>{empresa}</h1><p>Entra con tu usuario</p>
<label>Usuario</label><input name="usuario" autocomplete="username" autofocus required>
<label>Contraseña</label><input name="clave" type="password" autocomplete="current-password" required>
<button>Entrar</button>{error}</form></body></html>"""


def pagina_login():
    banda = '<div class="banda">ENTORNO DE PRUEBAS · datos de ejemplo</div>' if entorno() == "pruebas" else ""
    return LOGIN.replace("{empresa}", empresa_activa()["nombre"]).replace("{banda}", banda)


# --- conector MCP para Claude Code ----------------------------------------------------------

def herramientas_mcp(quien):
    tools = []
    for g in comandos(quien):
        for c in g["comandos"]:
            props, req = {}, []
            for x in c["campos"]:
                tipo = {"si-no": "boolean", "numero": "number"}.get(x["tipo"], "string")
                ayuda = x["ayuda"] or x["dest"]
                if x["tipo"] == "yaml":
                    ayuda = "Contenido YAML del presupuesto: cliente, proyecto, comercial, tareas con perfil y horas, extras (como ejemplos/presupuesto.yaml)"
                props[x["dest"]] = {"type": tipo, "description": ayuda}
                if x["obligatorio"]:
                    req.append(x["dest"])
            tools.append({"name": c["nombre"], "description": f"{g['grupo']}: {c['ayuda']}",
                          "inputSchema": {"type": "object", "properties": props, "required": req}})
    return tools


def responder_mcp(msg, quien, base_url):
    """JSON-RPC de MCP sin estado: initialize, tools/list y tools/call."""
    metodo, ident = msg.get("method"), msg.get("id")
    if ident is None:          # notificación (notifications/initialized…): no lleva respuesta
        return None
    ok = lambda r: {"jsonrpc": "2.0", "id": ident, "result": r}
    if metodo == "initialize":
        return ok({"protocolVersion": (msg.get("params") or {}).get("protocolVersion", "2025-03-26"),
                   "capabilities": {"tools": {}}, "serverInfo": {"name": "empresa", "version": version()},
                   "instructions": ("ENTORNO DE PRUEBAS: datos de ejemplo. " if entorno() == "pruebas" else "")
                                   + f"Herramienta de {empresa_activa()['nombre']}. Actúas como {quien['nombre']} ({quien['rol']}): "
                                   "solo tienes los comandos de ese rol. Ningún correo sale sin que una persona lo revise."})
    if metodo == "ping":
        return ok({})
    if metodo == "tools/list":
        return ok({"tools": herramientas_mcp(quien)})
    if metodo == "tools/call":
        prm = msg.get("params") or {}
        r = lanzar(prm.get("name", ""), prm.get("arguments") or {}, quien)
        texto = r["salida"] or "(sin salida)"
        if r["archivos"]:
            texto += "\n\nDocumentos:\n" + "\n".join(f"- {a['nombre']}: {base_url}{a['url']}" for a in r["archivos"])
        return ok({"content": [{"type": "text", "text": texto}], "isError": r["codigo"] != 0})
    return {"jsonrpc": "2.0", "id": ident, "error": {"code": -32601, "message": f"Método no soportado: {metodo}"}}


# --- servidor ------------------------------------------------------------------------------

class Manejador(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def enviar(self, cuerpo, tipo="application/json; charset=utf-8", codigo=200, cabeceras=()):
        if not isinstance(cuerpo, bytes):
            cuerpo = (json.dumps(cuerpo, ensure_ascii=False, default=str) if tipo.startswith("application/json") else cuerpo).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in cabeceras:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(cuerpo)

    def redirigir(self, a, cabeceras=()):
        self.enviar(b"", "text/plain", 303, [("Location", a), *cabeceras])

    def leer_cuerpo(self):
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))

    def leer_json(self):
        return json.loads(self.leer_cuerpo() or b"{}")

    def cookie(self):
        for parte in (self.headers.get("Cookie") or "").split(";"):
            k, _, v = parte.strip().partition("=")
            if k == "sesion":
                return v
        return None

    def quien(self):
        """Quién hace la petición; None si en el servidor no ha iniciado sesión."""
        if not SERVIDOR:
            return local()
        s = _sesiones().get(self.cookie() or "")
        if s and s["caduca"] > time.time() and s["usuario"] in usuarios.leer():   # una baja corta la sesión al momento
            return {k: s[k] for k in ("usuario", "nombre", "rol")}
        return None

    def base_url(self):
        return f"https://{self.headers.get('Host')}" if SERVIDOR else f"http://{self.headers.get('Host')}"

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/salud":   # para la monitorización: sin datos de la empresa
            return self.enviar({"ok": True, "entorno": entorno(), "version": version()})
        if u.path == "/login":
            return self.enviar(pagina_login().replace("{error}", ""), "text/html; charset=utf-8")
        if u.path == "/salir":
            cerrar_sesion(self.cookie())
            return self.redirigir("/login", [("Set-Cookie", "sesion=; Max-Age=0; Path=/; HttpOnly; Secure; SameSite=Strict")])
        quien = self.quien()
        if not quien:
            if u.path.startswith("/api/"):
                return self.enviar({"error": "Inicia sesión"}, codigo=401)
            return self.redirigir("/login")
        rr = roles_herramienta()[quien["rol"]]
        if u.path == "/":
            return self.enviar((Path(__file__).with_name("web.html")).read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if u.path == "/api/inicio":
            return self.enviar({"empresa": empresa_activa()["nombre"], "rol": rr["nombre"], "clave_rol": quien["rol"],
                                "persona": quien["nombre"], "fase": config().get("fase", 1),
                                "datos": "servidor" if SERVIDOR else str(ARCHIVO), "servidor": SERVIDOR,
                                "entorno": entorno(), "version": version(),
                                "puede_simular": rr["comandos"] == "todos", "ve_archivos": bool(rr.get("archivos", "todos")),
                                "puede_presupuestar": puede(quien, "presupuesto"),
                                "ve_caminos": es_rafa(quien)})
        if u.path == "/caminos":
            # comparativa personal de Rafa (impuestos, LLC): nadie más la ve
            if not es_rafa(quien):
                return self.enviar({"error": "Solo para Rafa"}, codigo=403)
            return self.enviar((Path(__file__).with_name("caminos.html")).read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if u.path == "/api/comandos":
            return self.enviar(comandos(quien))
        if u.path == "/api/archivos":
            return self.enviar(archivos(quien))
        if u.path == "/api/conector":
            url = self.base_url() + "/mcp"
            return self.enviar({"url": url, "servidor": SERVIDOR,
                                "comando": f'claude mcp add --transport http --scope user empresa {url} --header "Authorization: Bearer TU_TOKEN"'})
        if u.path == "/panel":
            codigo, salida = ejecutar(["panel", "--no-abrir"], quien=quien)
            ruta = next((l.split("Panel:", 1)[1].strip() for l in salida.splitlines() if "Panel:" in l), None)
            if codigo or not ruta:
                return self.enviar(f"<pre>{salida}</pre>", "text/html; charset=utf-8", 500)
            return self.enviar(Path(ruta).read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if u.path.startswith("/f/"):
            _, _, clave, *resto = u.path.split("/")
            rel = unquote("/".join(resto))
            if clave == "real":
                raiz, permitido = ARCHIVO, ve_carpeta(quien, rel.split("/")[0])
            else:
                raiz, permitido = SIMULACIONES.get(clave, Path("/nonexistent")) / "datos", rr["comandos"] == "todos"
            ruta = (raiz / rel).resolve()
            if not permitido or not ruta.is_file() or not ruta.is_relative_to(raiz.resolve()):
                return self.enviar("No existe", "text/plain; charset=utf-8", 404)
            tipo = mimetypes.guess_type(ruta.name)[0] or "text/plain"
            if tipo.startswith("text/") or ruta.suffix in (".csv", ".md", ".yaml"):
                tipo = ("text/html" if ruta.suffix == ".html" else "text/plain") + "; charset=utf-8"
            return self.enviar(ruta.read_bytes(), tipo)
        self.enviar("No existe", "text/plain; charset=utf-8", 404)

    def do_POST(self):
        u = urlparse(self.path)
        if u.path == "/login":
            d = {k: v[0] for k, v in parse_qs(self.leer_cuerpo().decode("utf-8")).items()}
            quien = usuarios.entrar(d.get("usuario"), d.get("clave"))
            if not quien:
                time.sleep(1.5)   # frena a quien pruebe contraseñas
                return self.enviar(pagina_login()
                                   .replace("{error}", '<p class="mal">Usuario o contraseña incorrectos.</p>'), "text/html; charset=utf-8", 401)
            return self.redirigir("/", [("Set-Cookie", f"sesion={abrir_sesion(quien)}; Max-Age={30 * 86400}; Path=/; HttpOnly; Secure; SameSite=Strict")])
        if self.headers.get("Origin") and urlparse(self.headers["Origin"]).netloc != self.headers.get("Host"):
            return self.enviar({"error": "Origen no permitido"}, codigo=403)   # ninguna web ajena puede lanzar comandos
        if u.path == "/mcp":
            auth = self.headers.get("Authorization") or ""
            quien = usuarios.por_token(auth[7:].strip()) if auth.startswith("Bearer ") else (None if SERVIDOR else local())
            if not quien:
                return self.enviar({"error": "Token no válido"}, codigo=401, cabeceras=[("WWW-Authenticate", "Bearer")])
            msg = self.leer_json()
            if isinstance(msg, list):
                res = [r for r in (responder_mcp(m, quien, self.base_url()) for m in msg) if r]
            else:
                res = responder_mcp(msg, quien, self.base_url())
            return self.enviar(res, codigo=200) if res else self.enviar(b"", "text/plain", 202)
        quien = self.quien()
        if not quien:
            return self.enviar({"error": "Inicia sesión"}, codigo=401)
        if u.path == "/api/comando":
            d = self.leer_json()
            return self.enviar(lanzar(d.get("cmd", ""), d.get("valores") or {}, quien))
        if u.path in ("/api/calcular", "/api/proyecto"):
            if not puede(quien, "presupuesto"):
                return self.enviar({"error": "Tu rol no hace presupuestos."}, codigo=403)
            entrada = self.leer_json().get("entrada") or {}
            try:
                if u.path == "/api/calcular":
                    return self.enviar(calcular_proyecto(entrada))
                return self.enviar(crear_proyecto(entrada, quien))
            except (KeyError, ValueError, TypeError, ZeroDivisionError) as e:
                return self.enviar({"error": f"Faltan datos: {e}"}, codigo=400)
        if u.path == "/api/conector":
            if not SERVIDOR:
                return self.enviar({"error": "El conector con token es para la versión en servidor."}, codigo=400)
            token = usuarios.nuevo_token(quien["usuario"])
            url = self.base_url() + "/mcp"
            return self.enviar({"token": token, "comando": f'claude mcp add --transport http --scope user empresa {url} --header "Authorization: Bearer {token}"'})
        if u.path == "/api/simular":
            if roles_herramienta()[quien["rol"]]["comandos"] != "todos":
                return self.enviar({"error": "El simulador es para administración y CEO."}, codigo=403)
            sim = Simulacion(self.leer_json())
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                for ev in sim.pasos():
                    self.wfile.write((json.dumps(ev, ensure_ascii=False, default=str) + "\n").encode("utf-8"))
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                pass
            except Exception as e:   # que el navegador vea en qué paso se rompió
                self.wfile.write((json.dumps({"tipo": "error", "texto": f"{type(e).__name__}: {e}"}, ensure_ascii=False) + "\n").encode("utf-8"))
            return
        self.enviar("No existe", "text/plain; charset=utf-8", 404)


def crear_servidor(puerto, servidor=False):
    global SERVIDOR
    SERVIDOR = servidor
    return ThreadingHTTPServer(("127.0.0.1", puerto), Manejador)


def servir(puerto=8765, abrir_navegador=True, servidor=False):
    srv = crear_servidor(puerto, servidor)
    url = f"http://127.0.0.1:{puerto}/"
    print(f"  Herramienta en {url}{' (modo servidor: con usuarios)' if servidor else ''}  (Ctrl+C para cerrar)")
    if abrir_navegador and not servidor:
        abrir(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Cerrada.")
