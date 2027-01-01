#!/usr/bin/env python3
"""Genera el CSV de conversiones offline de Google Ads a partir de los leads reales.

Por que existe: la web no lleva banner de cookies, asi que Google apenas atribuye
conversiones por si solo (la accion 7752181081 esta en "nunca ha recibido datos").
Cada formulario enviado desde un anuncio llega al correo con su gclid; subiendo
esos gclid como conversiones offline, Google Ads recupera la medicion y se puede
pasar algun dia a puja por conversiones.

Uso:
  1. Anota en leads.txt una linea por lead real, con el gclid y la fecha:
        <gclid> <AAAA-MM-DD HH:MM:SS>    (la hora es opcional; si falta, 12:00)
     El gclid sale del correo del formulario, en la linea
        "── Origen: anuncio de Google (gclid: ...)"
  2. python3 importar-conversiones.py
  3. Sube el CSV generado en Google Ads → Herramientas → Gestor de Datos → Subir.

Solo cuenta los leads REALES (alguien con quien merece la pena hablar). Subir
basura enseña a Google a traer mas basura.
"""
import csv, sys, datetime, pathlib

# Accion "Envio de formulario para clientes potenciales" de la cuenta 162-251-8917.
NOMBRE_CONVERSION = "Envío de formulario para clientes potenciales"
VALOR = "1"
MONEDA = "EUR"
# Zona horaria de la cuenta de Google Ads (facturacion en EEUU): Nueva York.
ZONA = "America/New_York"

BASE = pathlib.Path(__file__).parent
ENTRADA = BASE / "leads.txt"
SALIDA = BASE / f"conversiones-{datetime.date.today():%Y-%m-%d}.csv"


def leer_leads(path):
    if not path.exists():
        sys.exit(f"No existe {path}. Crea el fichero con una linea por lead: <gclid> <AAAA-MM-DD HH:MM:SS>")
    filas = []
    for n, linea in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        partes = linea.split()
        gclid = partes[0]
        if len(partes) >= 3:
            fecha = f"{partes[1]} {partes[2]}"
        elif len(partes) == 2:
            fecha = f"{partes[1]} 12:00:00"
        else:
            sys.exit(f"Linea {n}: falta la fecha -> {linea}")
        try:
            datetime.datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            sys.exit(f"Linea {n}: fecha invalida '{fecha}'. Formato: AAAA-MM-DD HH:MM:SS")
        filas.append((gclid, fecha))
    return filas


def main():
    filas = leer_leads(ENTRADA)
    if not filas:
        sys.exit("leads.txt no tiene ningun lead.")
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        # Cabeceras exactas que espera Google Ads para conversiones desde clics.
        w.writerow([f"Parameters:TimeZone={ZONA}"])
        w.writerow(["Google Click ID", "Conversion Name", "Conversion Time", "Conversion Value", "Conversion Currency"])
        for gclid, fecha in filas:
            w.writerow([gclid, NOMBRE_CONVERSION, fecha, VALOR, MONEDA])
    print(f"{len(filas)} conversiones -> {SALIDA}")
    print("Subelo en Google Ads → Herramientas → Gestor de Datos → Subir un archivo.")


if __name__ == "__main__":
    main()
