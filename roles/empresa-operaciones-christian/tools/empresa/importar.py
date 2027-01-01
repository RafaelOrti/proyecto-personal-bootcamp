"""Importa un presupuesto del sistema anterior de Codeintime (JSON con módulos y horas por perfil)."""
import json
import re
from pathlib import Path

import yaml

from .base import ARCHIVO
from .presupuesto import crear


def desde_codeintime(ruta, comercial=None, con_precio=True):
    d = json.loads(Path(ruta).read_text(encoding="utf-8"))
    meta = d["meta"]
    info = " · ".join(meta.get("cliente_info", []))
    nif = re.search(r"CIF:\s*([A-Z]-?\d{7,8}[A-Z0-9]?)", info)
    tareas, vendido = [], 0.0
    for m in d["modulos"]:
        modulo = re.sub(r"^Módulo \d+ - ", "", m["titulo"])
        for f in (m.get("presupuesto") or {}).get("filas", []):
            perfil = "senior" if f["tarifa"] >= 45 else "middle"
            tareas.append({"tarea": f"{modulo}: {f['rol']}", "perfil": perfil, "horas": f["horas"]})
            vendido += f["horas"] * f["tarifa"]
    entrada = {
        "cliente": {"nombre": meta["cliente"], "nif": nif.group(1).replace("-", "") if nif else "",
                    "pais": "ES", "direccion": info},
        "proyecto": meta.get("subtitulo", meta["ref"]),
        "descripcion": d["modulos"][0].get("descripcion", "")[:300],
        "comercial": comercial,
        "origen": f"Importado de {meta['ref']} ({meta.get('fecha', '')})",
        "tareas": tareas,
        "extras": {"ia": 400 if len(d["modulos"]) > 1 else 200},
    }
    if con_precio:
        entrada["precio"] = round(vendido)   # el precio que se ofertó de verdad, para comparar con las reglas
    destino = ARCHIVO / "entradas" / f"{meta['ref']}.yaml"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(yaml.safe_dump(entrada, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print(f"  {meta['ref']}: {len(tareas)} tareas · {sum(t['horas'] for t in tareas)} h · ofertado {vendido:,.0f} €")
    return crear(destino)
