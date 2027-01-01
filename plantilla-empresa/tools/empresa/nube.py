"""Copia archivo/ a Google Drive con rclone. Copia, no sincroniza: en Drive nunca se borra nada."""
import shutil
import subprocess

from .base import ARCHIVO, config, entorno


def subir(silencioso=False):
    if entorno() == "pruebas":   # los datos de prueba nunca van a la carpeta de la empresa en Drive
        return False
    nube = config().get("nube") or {}
    remoto = nube.get("rclone_remoto")
    if not remoto or not shutil.which("rclone"):
        if not silencioso:
            print("  Drive sin configurar: instala rclone y pon nube.rclone_remoto en config.local.yaml "
                  "(guía en docs/guias/nube.md). Los archivos siguen en archivo/.")
        return False
    if nube.get("grabaciones"):   # carpeta «Meet Recordings» compartida con la cuenta de la empresa
        subprocess.run(["rclone", "copy", f"{remoto}:{nube['grabaciones']}", str(ARCHIVO / "reuniones"),
                        "--drive-shared-with-me"], capture_output=True)
    destino = f"{remoto}:{nube.get('carpeta', 'Empresa')}"
    r = subprocess.run(["rclone", "copy", str(ARCHIVO), destino, "--exclude", "*.html"],
                       capture_output=True, text=True)
    if r.returncode:
        print(f"  Error subiendo a Drive: {r.stderr.strip()[:300]}")
        return False
    if not silencioso:
        print(f"  Subido a Drive ({destino})")
    return True
