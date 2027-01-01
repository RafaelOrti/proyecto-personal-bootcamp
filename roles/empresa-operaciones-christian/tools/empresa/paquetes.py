"""Paquetes por rol: un .zip con la herramienta, los comandos de Claude Code de ese rol y su configuración."""
import unicodedata
import zipfile
from pathlib import Path

import yaml

from .base import RAIZ, config, roles_herramienta

INCLUIR = ["empresa", "empresa.bat", "empresa.yaml", "install.sh", "install.ps1", "config.ejemplo.yaml", "README.md", "ejemplos", "tools/empresa",
           "docs/guias"]
# comando de Claude Code → comando de ./empresa que necesita
COMANDOS_CLAUDE = {"presupuesto": "presupuesto", "facturar": "firmado", "cobros": "cobros", "informe": "informe",
                   "material": "material", "oportunidad": "lead", "horas": "horas", "panel": "panel"}


def construir(rol, persona="", datos=None):
    roles = roles_herramienta()
    if rol not in roles:
        raise SystemExit(f"Roles disponibles: {', '.join(roles)}")
    r = roles[rol]
    cfg = yaml.safe_load((RAIZ / "config.ejemplo.yaml").read_text(encoding="utf-8"))
    actual = config()
    cfg.update({"empresa": actual.get("empresa", "empresa-1"), "rol": rol, "persona": persona,
                "fase": actual.get("fase", 1), "datos": datos or actual.get("datos", "")})
    for clave in ("emisor", "facturacion", "nube", "llc", "cliq"):   # lo común de la empresa
        if clave in actual:
            cfg[clave] = actual[clave]

    dist = RAIZ / "dist"
    dist.mkdir(exist_ok=True)
    slug = unicodedata.normalize("NFKD", persona).encode("ascii", "ignore").decode().lower().replace(" ", "-")
    nombre = f"empresa-{rol}{('-' + slug) if slug else ''}"
    destino = dist / f"{nombre}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for ruta in INCLUIR:
            p = RAIZ / ruta
            archivos = [p] if p.is_file() else [x for x in p.rglob("*") if x.is_file() and "__pycache__" not in x.parts]
            for a in archivos:
                info = zipfile.ZipInfo.from_file(a, f"{nombre}/{a.relative_to(RAIZ)}")
                z.writestr(info, a.read_bytes(), zipfile.ZIP_DEFLATED)
        for md in sorted((RAIZ / ".claude" / "commands").glob("*.md")):
            necesita = COMANDOS_CLAUDE.get(md.stem)
            if r["comandos"] == "todos" or necesita in r["comandos"]:
                z.write(md, f"{nombre}/.claude/commands/{md.name}")
        z.writestr(f"{nombre}/config.local.yaml", yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False))
        z.writestr(f"{nombre}/LEEME-{rol.upper()}.md", leeme(r, persona))
    print(f"  {destino.relative_to(RAIZ)} ({destino.stat().st_size // 1024} KB)")
    return destino


def leeme(r, persona):
    comandos = "todos" if r["comandos"] == "todos" else ", ".join(f"`{c}`" for c in r["comandos"])
    return f"""# {r['nombre']}{' · ' + persona if persona else ''}

1. Descomprime esta carpeta donde quieras e instala:
   - Linux o Mac: `./install.sh`
   - Windows: clic derecho en `install.ps1` → «Ejecutar con PowerShell» (deja un acceso directo «Empresa» en el escritorio)
2. `./empresa web` (Windows: `empresa.bat web` o el acceso directo) abre la herramienta en el navegador.
3. Para trabajar con Claude Code, abre la carpeta en VS Code.

Puedes usar: {comandos}.
Guía: `docs/guias/{'ceo' if r['comandos'] == 'todos' else 'roles'}.md`.
"""
