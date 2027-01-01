#!/usr/bin/env python3
"""Vigila el buzón de Codeintime por WEBMAIL y avisa de las respuestas.

Zoho Mail Free no tiene IMAP ni POP (lo dice su propio panel: "This feature is
not available for your account"), así que checker.py no sirve. Esto lee la
bandeja con el navegador, usando la sesión ya iniciada de info@codeintime.com,
que recibe también lo reenviado desde rafael.oriol@.

NO abre ningún correo: se queda en el listado, para no marcarlos como leídos y
no tocar el buzón de Rafa. Con el remitente y el asunto basta para avisar.

Uso:
  python3 checker_web.py --una-vez        # una pasada, para probar
  python3 checker_web.py                  # bucle, cada POLL_SECONDS
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reglas_respuestas  # noqa: E402

PROFILE = Path(os.environ.get("ZOHO_PROFILE", Path.home()/".cache/zoho-admin/chrome-profile"))
ESTADO = Path(os.environ.get("WEB_STATE_FILE", HERE/"data/webmail_state.json"))
SENT_FILE = Path(os.environ.get("SENT_FILE", HERE/"data/candidaturas_enviadas.jsonl"))
RESPUESTAS = Path(os.environ.get("RESPUESTAS_FILE", HERE/"data/respuestas.jsonl"))
POLL = int(os.environ.get("WEB_POLL_SECONDS", "900"))
INBOX = "https://mail.zoho.eu/zm/#mail/folder/inbox"


def env():
    d = dict(os.environ)
    f = HERE/".env"
    if f.exists():
        for line in f.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                d[k.strip()] = v.strip()
    return d


def telegram(texto):
    e = env()
    if not e.get("TELEGRAM_TOKEN"):
        print("sin token de telegram"); return
    try:
        data = urllib.parse.urlencode({"chat_id": e["TELEGRAM_CHAT_ID"], "text": texto,
                                       "disable_web_page_preview": "true"}).encode()
        urllib.request.urlopen(urllib.request.Request(
            f"https://api.telegram.org/bot{e['TELEGRAM_TOKEN']}/sendMessage", data=data), timeout=30).read()
    except Exception as exc:
        print("telegram:", exc)


def escritos():
    """A quién hemos mandado candidatura: si contesta, es respuesta segura."""
    out = set()
    if SENT_FILE.exists():
        for line in SENT_FILE.read_text().splitlines():
            try:
                out.add(json.loads(line)["email"].lower())
            except Exception:
                pass
    return out


def cargar():
    try:
        return json.loads(ESTADO.read_text())
    except Exception:
        return {"vistos": [], "arranque": True}


def guardar(st):
    st["vistos"] = st["vistos"][-500:]
    ESTADO.parent.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(st))


def leer_bandeja():
    """[(id, remitente, asunto, fecha)] del listado, sin abrir ningún correo."""
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            str(PROFILE), headless=True,
            args=["--disable-blink-features=AutomationControlled"],
            viewport={"width": 1600, "height": 1100})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        try:
            page.goto(INBOX, timeout=90000, wait_until="domcontentloaded")
            page.wait_for_timeout(15000)
            if re.search(r"sign ?in|iniciar sesi", page.inner_text("body")[:600], re.I):
                raise RuntimeError("sesión de Zoho caducada")
            filas = page.evaluate(
                """() => [...document.querySelectorAll("div.zmList[id^='t']")]
                     .map(el => ({id: el.id,
                                  txt: (el.innerText||'').trim().replace(/\\s*\\n\\s*/g,' | ')}))""")
        finally:
            try: ctx.close()
            except Exception: pass

    out = []
    for f in filas:
        partes = [p.strip() for p in f["txt"].split("|")]
        # formato: [nº] | remitente... destinatario | asunto | fecha
        partes = [p for p in partes if p and not re.fullmatch(r"\d+", p)]
        if len(partes) < 2:
            continue
        remitente, asunto = partes[0], partes[1]
        fecha = partes[2] if len(partes) > 2 else ""
        out.append((f["id"], remitente, asunto, fecha))
    return out


def pasada(st):
    conocidos = set(st["vistos"])
    yo = escritos()
    nuevos = [m for m in leer_bandeja() if m[0] not in conocidos]
    arranque = st.pop("arranque", False)

    avisados = 0
    for mid, remitente, asunto, fecha in nuevos:
        avisar, etiqueta = reglas_respuestas.clasificar(remitente, asunto, yo)
        if etiqueta == "rechazo":
            st["rechazos"] = st.get("rechazos", 0) + 1
        elif avisar and not arranque:
            telegram(f"📬 TE HAN RESPONDIDO · {etiqueta}\n{asunto}\nde: {remitente}\n{fecha}")
            RESPUESTAS.parent.mkdir(parents=True, exist_ok=True)
            with RESPUESTAS.open("a") as fh:
                fh.write(json.dumps({"ts": time.time(), "de": remitente, "asunto": asunto,
                                     "fecha": fecha, "etiqueta": etiqueta}, ensure_ascii=False) + "\n")
            avisados += 1
        elif avisar:
            print(f"[arranque, no aviso] {remitente} — {asunto}")
    st["vistos"].extend(m[0] for m in nuevos)
    guardar(st)
    print(f"pasada: {len(nuevos)} nuevos, {avisados} avisos, "
          f"{st.get('rechazos', 0)} rechazos acumulados", flush=True)
    return avisados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--una-vez", action="store_true")
    args = ap.parse_args()
    st = cargar()
    if args.una_vez:
        pasada(st); return
    while True:
        try:
            pasada(st)
        except Exception as exc:
            print("error:", exc, flush=True)
            if "caducada" in str(exc):
                telegram("⚠️ La sesión de Zoho ha caducado: el bot no puede vigilar las "
                         "respuestas hasta que se vuelva a entrar.")
                time.sleep(3600)
        time.sleep(POLL)


if __name__ == "__main__":
    main()
