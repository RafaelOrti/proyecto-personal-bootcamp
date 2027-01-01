"""Hace una captura PNG de cada pestaña del .drawio, con el visor de draw.io en Chrome sin ventana.

Uso: .venv/bin/python tools/capturar.py <archivo.drawio> <carpeta de salida>
El diagrama no sale del ordenador: el visor se descarga y dibuja en local.
"""
import html
import json
import pathlib
import re
import subprocess
import sys

archivo, salida = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
salida.mkdir(parents=True, exist_ok=True)
xml = archivo.read_text(encoding="utf-8")
tamanos = re.findall(r'pageWidth="(\d+)" pageHeight="(\d+)"', xml)
for i, (w, h) in enumerate(tamanos):
    datos = json.dumps({"xml": xml, "page": i, "nav": False, "toolbar": "", "lightbox": False, "resize": False, "zoom": 1})
    pagina = salida / f"pagina-{i + 1}.html"
    pagina.write_text('<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff">'
                      f'<div class="mxgraph" data-mxgraph="{html.escape(datos)}"></div>'
                      '<script src="https://viewer.diagrams.net/js/viewer-static.min.js"></script>', encoding="utf-8")
    png = salida / f"{i + 1:02d}.png"
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={png}",
                    f"--window-size={int(w) + 80},{int(h) + 200}", "--virtual-time-budget=20000", pagina.as_uri()],
                   check=True, capture_output=True)
    print(png)
