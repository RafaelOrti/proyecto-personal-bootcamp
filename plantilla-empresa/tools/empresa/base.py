"""Lo común: rutas, empresa.yaml, configuración local, registro, PDF y avisos a Zoho Cliq."""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[2]
CONFIG = RAIZ / "config.local.yaml"   # datos de la empresa y claves; nunca a git


def _datos():
    """Carpeta de datos compartida por todos los roles (en producción, la carpeta sincronizada con Drive)."""
    if CONFIG.exists():
        ruta = (yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}).get("datos")
        if ruta:
            return Path(ruta).expanduser()
    return RAIZ / "archivo"


ARCHIVO = _datos()                    # se sube a Drive, nunca a git
REGISTRO = ARCHIVO / "registro"


def empresa_yaml():
    return yaml.safe_load((RAIZ / "empresa.yaml").read_text(encoding="utf-8"))


def empresa_activa():
    cfg = config()
    eid = cfg.get("empresa", "empresa-1")
    for e in empresa_yaml()["empresas"]:
        if e["id"] == eid:
            return e
    sys.exit(f"No hay ninguna empresa con id «{eid}» en empresa.yaml")


def reglas():
    """Los números de las automatizaciones de la empresa activa (empresa.yaml → automatizacion)."""
    r = empresa_activa().get("automatizacion")
    if not r:
        sys.exit("Falta el bloque «automatizacion» de la empresa activa en empresa.yaml")
    return r


def config():
    if not CONFIG.exists():
        sys.exit("Falta config.local.yaml. Ejecuta ./install.sh o copia config.ejemplo.yaml.")
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}
    # En el servidor, cada comando se lanza con el rol y el nombre de quien ha iniciado sesión
    for clave, var in (("rol", "EMPRESA_ROL"), ("persona", "EMPRESA_PERSONA")):
        if os.environ.get(var):
            cfg[clave] = os.environ[var]
    return cfg


def rol():
    return config().get("rol", "ceo")


def entorno():
    """produccion o pruebas. En pruebas nada sale fuera: ni avisos a Cliq ni copias a Drive."""
    return config().get("entorno", "produccion")


def version():
    """La versión desplegada (deploy/desplegar.sh deja el archivo VERSION); en un PC, «local»."""
    v = RAIZ / "VERSION"
    return v.read_text(encoding="utf-8").strip() if v.exists() else "local"


def persona():
    return config().get("persona", "")


def roles_herramienta():
    return empresa_yaml()["sistema"]["roles_herramienta"]


def permitir(comando):
    """Corta si el rol de este equipo no puede lanzar el comando (empresa.yaml → sistema.roles_herramienta)."""
    r = roles_herramienta().get(rol())
    if r is None:
        sys.exit(f"El rol «{rol()}» no existe en empresa.yaml → sistema.roles_herramienta")
    if r["comandos"] != "todos" and comando not in r["comandos"]:
        sys.exit(f"El rol {r['nombre']} no puede usar «{comando}». Pídeselo a quien lleve esa área.")


def emisor():
    e = config().get("emisor") or {}
    obligatorios = ("nombre", "nif", "direccion") if (config().get("facturacion") or {}).get("modo") == "emision" else ("nombre",)
    faltan = [k for k in obligatorios if not e.get(k)]
    if faltan:
        sys.exit(f"Rellena en config.local.yaml → emisor: {', '.join(faltan)}")
    return e


# --- registro: un YAML por tipo dentro de archivo/registro/ -------------------------------

def leer(nombre):
    p = REGISTRO / f"{nombre}.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or []) if p.exists() else []


def guardar(nombre, filas):
    REGISTRO.mkdir(parents=True, exist_ok=True)
    (REGISTRO / f"{nombre}.yaml").write_text(
        yaml.safe_dump(filas, allow_unicode=True, sort_keys=False), encoding="utf-8")


def siguiente_numero(filas, prefijo, cifras):
    """F-2026-0001, PRES-2026-001… continúa la serie del año en curso."""
    año = dt.date.today().year
    patron = re.compile(rf"^{prefijo}-{año}-(\d+)$")
    usados = [int(m.group(1)) for f in filas if (m := patron.match(f["numero"]))]
    return f"{prefijo}-{año}-{(max(usados) + 1 if usados else 1):0{cifras}d}"


# --- formato ----------------------------------------------------------------------------

def euros(x):
    s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{s} €"


def punto_medio(texto):
    """«35 – 45 €/h» → 40.0"""
    nums = [float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d[\d.,]*", texto)]
    return sum(nums[:2]) / len(nums[:2])


def fecha(d):
    return d.strftime("%d/%m/%Y")


# --- PDF con Chrome sin ventana ---------------------------------------------------------

def buscar_chrome():
    """Chrome, Chromium o Edge (Edge viene con Windows, así que allí siempre hay uno)."""
    for b in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(b):
            return shutil.which(b)
    if os.name == "nt":
        for base in (os.environ.get("PROGRAMFILES", ""), os.environ.get("PROGRAMFILES(X86)", ""), os.environ.get("LOCALAPPDATA", "")):
            for rel in (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe"):
                if base and Path(base, rel).exists():
                    return str(Path(base, rel))
    return None


def abrir(ruta):
    """Abre un archivo o una URL con el programa del sistema, en Linux, Windows o Mac."""
    import webbrowser
    webbrowser.open(ruta if str(ruta).startswith("http") else Path(ruta).resolve().as_uri())


def html_a_pdf(html, destino):
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    origen = destino.with_suffix(".html")
    origen.write_text(html, encoding="utf-8")
    chrome = buscar_chrome()
    if not chrome:
        print(f"  (sin Chrome ni Edge: queda el HTML en {origen})")
        return origen
    # TMPDIR corto: Chrome crea un socket ahí y Linux no admite rutas de más de 108 caracteres
    entorno = os.environ if os.name == "nt" else {**os.environ, "TMPDIR": "/tmp"}
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={destino}", origen.as_uri()], check=True, capture_output=True, env=entorno)
    origen.unlink()
    return destino


# --- avisos a Zoho Cliq -----------------------------------------------------------------

def avisar(texto):
    """Publica en el canal de Cliq si hay webhook; si no, solo lo muestra."""
    url = (config().get("cliq") or {}).get("webhook_url")
    if not url or entorno() == "pruebas":
        print(f"  [aviso] {texto}")
        return
    req = urllib.request.Request(url, data=json.dumps({"text": texto}).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=10)
    except Exception as e:  # el aviso nunca debe tumbar la automatización
        print(f"  [aviso sin enviar a Cliq: {e}] {texto}")
