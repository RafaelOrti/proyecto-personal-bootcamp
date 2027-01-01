"""Usuarios de la versión en servidor: quién entra, con qué rol y su clave para conectar Claude Code.

Se guardan en usuarios.yaml junto a config.local.yaml (nunca en git ni en Drive). Las contraseñas van
cifradas con PBKDF2; el token del conector se guarda solo como huella, así que si se pierde se genera otro.
"""
import hashlib
import hmac
import os
import secrets
from pathlib import Path

import yaml

from .base import RAIZ, roles_herramienta


def ruta():
    return Path(os.environ.get("EMPRESA_USUARIOS") or RAIZ / "usuarios.yaml")


def leer():
    return (yaml.safe_load(ruta().read_text(encoding="utf-8")) or {}) if ruta().exists() else {}


def guardar(usuarios):
    ruta().write_text(yaml.safe_dump(usuarios, allow_unicode=True, sort_keys=False), encoding="utf-8")
    os.chmod(ruta(), 0o600)


def _hash(clave, sal):
    return hashlib.pbkdf2_hmac("sha256", clave.encode(), bytes.fromhex(sal), 200_000).hex()


def _huella(token):
    return hashlib.sha256(token.encode()).hexdigest()


def alta(usuario, nombre, rol):
    """Crea (o rehace) el usuario y devuelve su contraseña y su token, que solo se ven esta vez."""
    if rol not in roles_herramienta():
        raise SystemExit(f"Roles: {', '.join(roles_herramienta())}")
    usuario = usuario.lower().strip()
    clave, token, sal = secrets.token_urlsafe(9), "emp_" + secrets.token_urlsafe(24), secrets.token_hex(16)
    us = leer()
    us[usuario] = {"nombre": nombre, "rol": rol, "sal": sal, "clave": _hash(clave, sal), "token": _huella(token)}
    guardar(us)
    return clave, token


def baja(usuario):
    us = leer()
    if us.pop(usuario.lower(), None) is None:
        raise SystemExit(f"No existe {usuario}")
    guardar(us)


def entrar(usuario, clave):
    u = leer().get((usuario or "").lower().strip())
    if u and hmac.compare_digest(u["clave"], _hash(clave or "", u["sal"])):
        return {"usuario": usuario.lower().strip(), "nombre": u["nombre"], "rol": u["rol"]}
    return None


def por_token(token):
    h = _huella(token or "")
    for k, u in leer().items():
        if hmac.compare_digest(u["token"], h):
            return {"usuario": k, "nombre": u["nombre"], "rol": u["rol"]}
    return None


def nuevo_token(usuario):
    us = leer()
    token = "emp_" + secrets.token_urlsafe(24)
    us[usuario]["token"] = _huella(token)
    guardar(us)
    return token


def cli(accion, usuario=None, nombre=None, rol=None):
    match accion:
        case "alta":
            clave, token = alta(usuario, nombre or usuario.capitalize(), rol)
            print(f"  {usuario} ({rol}) · contraseña: {clave} · token de Claude Code: {token}")
        case "baja":
            baja(usuario)
            print(f"  {usuario} dado de baja")
        case "lista":
            for k, u in leer().items():
                print(f"  {k:12} {u['nombre']:14} {u['rol']}")
        case _:
            raise SystemExit("Acciones: alta, baja, lista")
