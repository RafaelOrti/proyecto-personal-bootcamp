"""./empresa web — la herramienta en el navegador. Igual en Linux, Windows y Mac: solo necesita Python.

- Simulador: monta una empresa de usar y tirar y recorre un proyecto entero con el escenario elegido
  (cliente de España, de la UE o de fuera; con o sin comercial; rebaja que aprueba el CEO; desvío de horas;
  horas extra de mantenimiento; cobro puntual, tarde o impago; fase de la empresa) hasta el reparto del dinero.
  No toca los datos reales, no avisa por Cliq ni sube nada a Drive.
- Panel, Comandos y Archivos: los datos reales de este equipo, con los comandos que permite su rol.

Escucha solo en 127.0.0.1: desde fuera del equipo no se puede entrar.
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
import tempfile
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

import yaml

from .base import ARCHIVO, RAIZ, abrir, config, empresa_activa, persona, reglas, rol, roles_herramienta

NO_WEB = {"grabar", "vigilar-reuniones", "web"}   # se quedan en la terminal: duran lo que dura la reunión
ENTRADA_YAML = {"presupuesto": "entrada"}            # en la web se pega el YAML y aquí se guarda como archivo
VISIBLES = {".pdf", ".csv", ".txt", ".md", ".html"}
SIMULACIONES = {}                                     # id → carpeta temporal; se borran al cerrar la web
atexit.register(lambda: [shutil.rmtree(d, ignore_errors=True) for d in SIMULACIONES.values()])


def ejecutar(argv, cwd=RAIZ):
    """Lanza ./empresa en otro proceso: cada comando lee su config.local.yaml como en la terminal."""
    r = subprocess.run([sys.executable, "-m", "tools.empresa", *map(str, argv)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", timeout=300, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return r.returncode, (r.stdout + r.stderr).strip()


def foto(carpeta):
    return {p: p.stat().st_mtime for p in carpeta.rglob("*") if p.is_file()} if carpeta.exists() else {}


def cambiados(antes, carpeta, clave):
    """Documentos nuevos o cambiados desde la foto anterior, con su enlace para abrirlos en el navegador."""
    return [{"nombre": p.name, "url": f"/f/{clave}/{quote(p.relative_to(carpeta).as_posix())}"}
            for p, t in sorted(foto(carpeta).items()) if antes.get(p) != t and p.suffix in VISIBLES]


# --- comandos reales -----------------------------------------------------------------------

def comandos():
    """Los comandos que puede usar el rol de este equipo, con sus campos, sacados del argparse."""
    from .__main__ import parser
    ap = parser()
    sub = next(a for a in ap._actions if isinstance(a, argparse._SubParsersAction))
    ayudas = {c.dest: c.help for c in sub._choices_actions}
    r = roles_herramienta()[rol()]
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


def lanzar(cmd, valores):
    defs = {c["nombre"]: c for g in comandos() for c in g["comandos"]}
    if cmd not in defs:
        return {"codigo": 1, "salida": f"El rol de este equipo no puede usar «{cmd}» desde la web.", "archivos": []}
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
    antes = foto(ARCHIVO)
    codigo, salida = ejecutar(argv)
    return {"codigo": codigo, "salida": salida, "archivos": cambiados(antes, ARCHIVO, "real"),
            "linea": "./empresa " + " ".join(f'"{a}"' if " " in str(a) else str(a) for a in argv)}


def archivos():
    filas = [p for p in foto(ARCHIVO) if p.suffix in VISIBLES and "registro" not in p.parts]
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
                       + (" El comercial propone un 30 % menos: queda por debajo del mínimo y lo tiene que aprobar el CEO." if op.get("rebaja") else ""),
                       "presupuesto", ruta)
        p = self.reg("presupuestos")[-1]
        ev["datos"] = {"Horas": f"{senior + middle} h", "Coste": euros(p["coste"]), "Precio": euros(p["precio"]),
                       "Margen": f"{p['margen_pct']} %", "Mantenimiento": p["plan"], "Estado": p["estado"]}
        yield ev
        num = p["numero"]
        if p["estado"] == "pendiente-ceo":
            yield self.paso("Comercial", "Jefe comercial", "Intenta enviarlo sin aprobación",
                            "La herramienta no deja facturar ni hacer el contrato hasta que el CEO lo apruebe.",
                            "firmado", num, espera_fallo=True)
            yield self.paso("Dirección", "CEO", "El CEO aprueba la rebaja",
                            "Decisión humana: el CEO ve el margen y decide si compensa (cliente estratégico, sector nuevo…).",
                            "aprobar", num)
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
        ev = self.paso("Dirección", "Automático (fin de mes)", "La LLC factura a la SL las horas reales",
                       "Horas reales × coste de mercado de cada perfil. Así el trabajo de la LLC se cobra en limpio.", "factura-llc")
        llc = self.reg("facturas_llc")[-1]
        ev["datos"] = {"Total LLC": euros(llc["total"])}
        yield ev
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
        num_liq = comparar[fase]["numero"]
        yield self.paso("Dirección", "Rafa (preparó la liquidación)", "Rafa intenta aprobar sus propios pagos",
                        "Dos llaves: quien prepara la liquidación no puede aprobarla.", "aprobar-pagos", num_liq, espera_fallo=True)
        yield self.paso("Dirección", "Paula (segunda llave)", "Paula aprueba los pagos",
                        "Sale el CSV de transferencias para subirlo al banco.", "aprobar-pagos", num_liq, persona_="Paula")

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


# --- servidor ------------------------------------------------------------------------------

class Manejador(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def enviar(self, cuerpo, tipo="application/json; charset=utf-8", codigo=200):
        if not isinstance(cuerpo, bytes):
            cuerpo = (json.dumps(cuerpo, ensure_ascii=False, default=str) if tipo.startswith("application/json") else cuerpo).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def leer_json(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            return self.enviar((Path(__file__).with_name("web.html")).read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if u.path == "/api/inicio":
            r = roles_herramienta()[rol()]
            return self.enviar({"empresa": empresa_activa()["nombre"], "rol": r["nombre"], "clave_rol": rol(),
                                "persona": persona(), "fase": config().get("fase", 1), "datos": str(ARCHIVO),
                                "puede_simular": r["comandos"] == "todos"})
        if u.path == "/api/comandos":
            return self.enviar(comandos())
        if u.path == "/api/archivos":
            return self.enviar(archivos())
        if u.path == "/panel":
            codigo, salida = ejecutar(["panel", "--no-abrir"])
            ruta = next((l.split("Panel:", 1)[1].strip() for l in salida.splitlines() if "Panel:" in l), None)
            if codigo or not ruta:
                return self.enviar(f"<pre>{salida}</pre>", "text/html; charset=utf-8", 500)
            return self.enviar(Path(ruta).read_text(encoding="utf-8"), "text/html; charset=utf-8")
        if u.path.startswith("/f/"):
            _, _, clave, *resto = u.path.split("/")
            raiz = ARCHIVO if clave == "real" else SIMULACIONES.get(clave, Path("/nonexistent")) / "datos"
            ruta = (raiz / unquote("/".join(resto))).resolve()
            if not ruta.is_file() or not ruta.is_relative_to(raiz.resolve()):
                return self.enviar("No existe", "text/plain; charset=utf-8", 404)
            tipo = mimetypes.guess_type(ruta.name)[0] or "text/plain"
            if tipo.startswith("text/") or ruta.suffix in (".csv", ".md", ".yaml"):
                tipo = ("text/html" if ruta.suffix == ".html" else "text/plain") + "; charset=utf-8"
            return self.enviar(ruta.read_bytes(), tipo)
        self.enviar("No existe", "text/plain; charset=utf-8", 404)

    def do_POST(self):
        u = urlparse(self.path)
        if u.path == "/api/comando":
            d = self.leer_json()
            return self.enviar(lanzar(d.get("cmd", ""), d.get("valores") or {}))
        if u.path == "/api/simular":
            if roles_herramienta()[rol()]["comandos"] != "todos":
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


def servir(puerto=8765, abrir_navegador=True):
    srv = ThreadingHTTPServer(("127.0.0.1", puerto), Manejador)
    url = f"http://127.0.0.1:{puerto}/"
    print(f"  Herramienta en {url}  (Ctrl+C para cerrar)")
    if abrir_navegador:
        abrir(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Cerrada.")
