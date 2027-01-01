#!/usr/bin/env python3
"""Puja solo en los encargos de Freelancer.com que encajan con Rafa.

Rafa no quiere ofertas para mirar (15 sep 2026): quiere que se aplique solo y
enterarse únicamente cuando alguien responda. En Freelancer no se puede aplicar
por email —hay que pujar dentro de la plataforma—, así que esto lo hace con el
navegador, con la sesión ya iniciada en un perfil de Chrome propio.

Perfil propio a propósito: el bot de LinkedIn mata su Chrome al arrancar, y con
un perfil compartido se pisarían.

Uso:
  python3 bid.py --login              # abre ventana para iniciar sesión (una vez)
  python3 bid.py --dry-run            # qué pujaría y con qué texto, sin pujar
  python3 bid.py --max 4              # puja de verdad, como mucho 4

Cuota: el plan gratis da pocas pujas al mes. Cuando se agotan, para y avisa una
sola vez por Telegram, porque eso sí necesita que Rafa decida algo.
"""
import argparse
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import criterios  # noqa: E402

PROFILE = Path.home() / ".cache/freelancer-bot/chrome-profile"
LOG = HERE / "log.jsonl"
ENV_FILE = HERE.parent / "ofertas-bot/.env"

BUSQUEDAS = [
    "python automation", "react node", "n8n automation", "api integration",
    "web scraping", "openai llm", "chatbot", "fastapi", "next.js", "dashboard",
]

# Lo que Rafa sabe hacer, para que la propuesta hable de lo suyo y no sea plantilla.
STACKS = {
    "python": "Python", "fastapi": "FastAPI", "django": "Django", "flask": "Flask",
    "react": "React", "next": "Next.js", "node": "Node.js", "typescript": "TypeScript",
    "javascript": "JavaScript", "mongo": "MongoDB", "postgres": "PostgreSQL",
    "sql": "SQL", "aws": "AWS", "docker": "Docker", "scraping": "scraping",
    "n8n": "n8n", "zapier": "Zapier", "make.com": "Make", "openai": "OpenAI",
    "llm": "LLMs", "langchain": "LangChain", "rag": "RAG", "opencv": "visión artificial",
    "tensorflow": "TensorFlow", "pytorch": "PyTorch", "api": "integraciones de API",
}


def load_env():
    env = dict(os.environ)
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip()
    return env


def telegram(env, text):
    if not env.get("TELEGRAM_TOKEN"):
        return
    try:
        data = urllib.parse.urlencode({"chat_id": env["TELEGRAM_CHAT_ID"], "text": text,
                                       "disable_web_page_preview": "true"}).encode()
        urllib.request.urlopen(urllib.request.Request(
            f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}/sendMessage",
            data=data), timeout=30).read()
    except Exception as exc:
        print("telegram:", exc)


def anotar(entry):
    entry["ts"] = datetime.now(timezone.utc).isoformat()
    with LOG.open("a") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def ya_pujados():
    out = set()
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            try:
                d = json.loads(line)
                if d.get("estado") == "pujado":
                    out.add(d["url"])
            except Exception:
                pass
    return out


def redactar(titulo, descripcion):
    """Propuesta específica. Una plantilla genérica no gana nada en Freelancer:
    quien contrata recibe 30 iguales, así que se nombra su encargo y su stack."""
    blob = f"{titulo} {descripcion}".lower()
    detectados = []
    for clave, nombre in STACKS.items():
        if clave in blob and nombre not in detectados:
            detectados.append(nombre)
    detectados = detectados[:4]
    stack = ", ".join(detectados) if detectados else "Python, React y Node"

    return (
        f"Hola,\n\n"
        f"He leído lo de \"{titulo[:90]}\" y es justo el tipo de encargo que hago.\n\n"
        f"Soy desarrollador full stack con 8 años de experiencia, y para esto en "
        f"concreto trabajaría con {stack}, que es mi día a día. He montado "
        f"integraciones, automatizaciones y aplicaciones de IA de principio a fin, "
        f"así que puedo encargarme del proyecto entero sin que tengas que ir "
        f"detrás.\n\n"
        f"Trabajo por entregables: acordamos alcance y plazos, y te voy enseñando "
        f"avances para que no haya sorpresas al final.\n\n"
        f"Una pregunta para afinar el presupuesto: ¿partes de algo ya hecho o "
        f"empezamos de cero?\n\n"
        f"Un saludo,\nRafael"
    )


def recoger_proyectos(page, limite):
    """Saca candidatos de las búsquedas, ya filtrados por el criterio compartido."""
    vistos, out = set(), []
    for q in BUSQUEDAS:
        url = ("https://www.freelancer.com/search/projects?" +
               urllib.parse.urlencode({"q": q, "projectType": "fixed"}))
        try:
            page.goto(url, timeout=45000, wait_until="domcontentloaded")
            page.wait_for_timeout(3000)
        except Exception as exc:
            print(f"busqueda {q}: {exc}")
            continue
        for a in page.query_selector_all("a[href*='/projects/']"):
            href = (a.get_attribute("href") or "").split("?")[0]
            if not href or "/projects/" not in href:
                continue
            if href.startswith("/"):
                href = "https://www.freelancer.com" + href
            titulo = (a.inner_text() or "").strip()
            if href in vistos or len(titulo) < 15:
                continue
            vistos.add(href)
            # Los tags NO pueden ser la búsqueda: "python automation" lleva stack
            # dentro y colaría cualquier cosa, hasta una reforma de obra. Aquí
            # solo se juzga el título; la descripción se revisa al abrirlo.
            if criterios.carril(titulo, "", "", marketplace=True) != "freelance":
                continue
            out.append({"url": href, "titulo": titulo})
            if len(out) >= limite:
                return out
    return out


def pujar(page, proy, env, dry_run):
    """Abre el encargo, comprueba que se puede pujar y manda la propuesta."""
    page.goto(proy["url"], timeout=45000, wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    cuerpo = page.inner_text("body")[:6000]

    if re.search(r"upgrade (your )?membership|out of bids|no bids? (left|remaining)"
                 r"|has[ts]? agotado|sin pujas", cuerpo, re.IGNORECASE):
        return "sin_cuota"
    if re.search(r"you have already bid|ya has pujado|your bid", cuerpo, re.IGNORECASE):
        return "ya_pujado"
    if not criterios.presupuesto_ok(cuerpo):
        return "presupuesto_bajo"
    # ahora sí está la descripción entera: segundo filtro, el de verdad
    if criterios.carril(proy["titulo"], cuerpo, "", marketplace=True) != "freelance":
        return "no_encaja"

    texto = redactar(proy["titulo"], cuerpo)
    proy["propuesta"] = texto
    if dry_run:
        return "dry_run"

    caja = None
    for sel in ("textarea[name='descr']", "textarea#descriptionTextArea",
                "textarea[formcontrolname='description']", "textarea"):
        caja = page.query_selector(sel)
        if caja:
            break
    if not caja:
        return "sin_formulario"
    caja.fill(texto)
    page.wait_for_timeout(random.uniform(1500, 3000))

    for sel in ("button:has-text('Place Bid')", "button:has-text('Pujar')",
                "button[type='submit']"):
        boton = page.query_selector(sel)
        if boton:
            boton.click()
            page.wait_for_timeout(5000)
            return "pujado"
    return "sin_boton"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--login", action="store_true", help="abrir ventana para iniciar sesión")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max", type=int, default=4, help="pujas como mucho en esta pasada")
    ap.add_argument("--headed", action="store_true")
    args = ap.parse_args()
    env = load_env()
    PROFILE.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            str(PROFILE), headless=not (args.headed or args.login),
            args=["--disable-blink-features=AutomationControlled"],
            viewport={"width": 1400, "height": 950})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        if args.login:
            page.goto("https://www.freelancer.com/login", timeout=60000)
            print("Inicia sesión en la ventana. Cuando termines, pulsa Enter aquí.")
            input()
            ctx.close()
            print("Sesión guardada en", PROFILE)
            return

        page.goto("https://www.freelancer.com/dashboard", timeout=45000,
                  wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        if re.search(r"log ?in|sign ?up|iniciar sesi[óo]n",
                     page.inner_text("body")[:2000], re.IGNORECASE):
            telegram(env, "⚠️ El bot de Freelancer no tiene sesión iniciada. "
                          "Hay que entrar una vez: python3 bid.py --login")
            print("sin sesión: ejecuta --login")
            ctx.close()
            sys.exit(1)

        hechos = ya_pujados()
        proyectos = [p for p in recoger_proyectos(page, args.max * 5)
                     if p["url"] not in hechos]
        print(f"{len(proyectos)} encargos candidatos")

        pujadas, sin_cuota = 0, False
        for proy in proyectos:
            if pujadas >= args.max:
                break
            try:
                estado = pujar(page, proy, env, args.dry_run)
            except Exception as exc:
                estado = f"error: {type(exc).__name__}"
            print(f"  [{estado}] {proy['titulo'][:65]}")
            anotar({"estado": estado, "url": proy["url"], "titulo": proy["titulo"],
                    "propuesta": proy.get("propuesta", "")[:600]})
            if estado == "sin_cuota":
                sin_cuota = True
                break
            if estado == "pujado":
                pujadas += 1
                time.sleep(random.uniform(20, 45))   # ritmo humano, para no quemar la cuenta
            else:
                time.sleep(random.uniform(4, 9))
        ctx.close()

    print(f"pujas enviadas: {pujadas}")
    if sin_cuota:
        telegram(env, "💸 Se han agotado las pujas de Freelancer.com de este mes. "
                      "Para seguir pujando habría que pasar a plan de pago.")


if __name__ == "__main__":
    main()
