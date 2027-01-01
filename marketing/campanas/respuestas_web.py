#!/usr/bin/env python3
"""Marca quién ha respondido leyendo el WEBMAIL, para poder mandar seguimientos.

Zoho Mail Free no tiene IMAP, así que `respuestas.py` nunca puede consultar el
buzón y el enviador, por prudencia, no manda ningún seguimiento. Eso deja el
correo en frío a un solo toque, cuando la mitad de las respuestas llegan en el
segundo y el tercero.

Esto lee la bandeja de info@ (destino de Reply-To de todas las campañas) con el
navegador y cruza los remitentes con las listas. Lo que casa se escribe en
`respondidos.txt`, que es lo que ya consulta el enviador.

No abre ningún correo: se queda en el listado para no marcarlos como leídos.

  python3 respuestas_web.py            # actualiza respondidos.txt
  python3 respuestas_web.py --seco     # solo enseña lo que marcaría
"""
import argparse
import csv
import glob
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).parent
PROFILE = pathlib.Path.home()/".cache/zoho-admin/chrome-profile"
ARCHIVO = BASE/"respondidos.txt"
INBOX = "https://mail.zoho.eu/zm/#mail/folder/inbox"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
NUESTROS = re.compile(r"@codeintime\.com$", re.I)


def contactados():
    """Todas las direcciones a las que escriben las campañas."""
    out = set()
    for f in glob.glob(str(BASE/"c/*/lista.csv")):
        with open(f, newline='', encoding='utf-8', errors='replace') as fh:
            for fila in csv.reader(fh):
                for celda in fila:
                    m = EMAIL.search(celda or "")
                    if m:
                        out.add(m.group(0).lower())
                        break
    return out


def remitentes_bandeja():
    """Direcciones que aparecen como remitente en el listado del webmail."""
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
                raise RuntimeError("sesión de Zoho caducada: hay que volver a entrar")
            filas = page.evaluate(
                """() => [...document.querySelectorAll("div.zmList[id^='t']")]
                     .map(el => (el.innerText||'').replace(/\\s+/g,' '))""")
        finally:
            try: ctx.close()
            except Exception: pass

    out = set()
    for txt in filas:
        for direccion in EMAIL.findall(txt):
            d = direccion.lower()
            if not NUESTROS.search(d):      # lo nuestro no cuenta como respuesta
                out.add(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true")
    args = ap.parse_args()

    lista = contactados()
    print(f"contactos en campañas: {len(lista)}")
    try:
        vistos = remitentes_bandeja()
    except Exception as exc:
        print("no se pudo leer el buzón:", exc)
        sys.exit(1)
    print(f"remitentes en la bandeja: {len(vistos)}")

    ya = set()
    if ARCHIVO.exists():
        ya = {l.strip().lower() for l in ARCHIVO.read_text().splitlines()
              if l.strip() and not l.startswith("#")}

    nuevos = sorted((vistos & lista) - ya)
    if not nuevos:
        print("nadie nuevo ha respondido")
        return
    print(f"HAN RESPONDIDO ({len(nuevos)}):")
    for c in nuevos:
        print("  -", c)
    if args.seco:
        print("\n(--seco: no se ha escrito nada)")
        return
    if not ARCHIVO.exists():
        ARCHIVO.write_text("# Direcciones que ya han respondido: no reciben seguimientos.\n")
    with ARCHIVO.open("a") as fh:
        for c in nuevos:
            fh.write(c + "\n")
    print(f"\nanotados en {ARCHIVO.name}: ya no recibirán seguimientos")


if __name__ == "__main__":
    main()
