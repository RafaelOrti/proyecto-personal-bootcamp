#!/usr/bin/env python3
"""Mete en material-comercial/ las apps que ya tenían vídeos y PDF antes del 31-oct-2026,
con la misma estructura que las nuevas (Documentación / Vídeos sin voz / Vídeos con voz).
Usa enlaces duros a los originales; se puede relanzar sin problema."""
import os
import sys

sys.path.insert(0, os.path.expanduser('~/empresa/Departamento comercial/scripts'))
from herramientas import TOOLS, DOLOR  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
C = os.path.expanduser('~/projects/codeintime/sectores')

# Carpeta de herramientas.py -> (sector, nombre comercial)
SECTOR = {
    'Inspecheck': ('construccion-inmobiliaria', 'Inspecheck'),
    'Inspecheck-Auto': ('automocion', 'Inspecheck Auto'),
    'Synchronex': ('rrhh', 'Synchronex'),
    'Contalia': ('asesorias-contabilidad', 'Contalia'),
    'Sensobox': ('industria-manufactura', 'Sensobox'),
    'Formacion': ('educacion-formacion', 'Formación'),
    'Cesto': ('retail-comercio', 'Cesto'),
    'Portal-Doc': ('salud-clinicas', 'Portal Doc'),
    'Sentia': ('salud-clinicas', 'Sentia'),
    'Llamadas': ('salud-clinicas', 'Llamadas'),
    'Archivo': ('transversal', 'Archivo'),
    'Advisa': ('banca-seguros', 'Advisa'),
    'Test-MiFID': ('banca-seguros', 'Test MiFID'),
    'Informe-de-costes': ('banca-seguros', 'Informe de costes'),
    'Compilo': ('banca-seguros', 'Compilo'),
    'Fondia': ('banca-seguros', 'Fondia'),
}


def enlazar(origen, carpeta, nombre):
    if not origen or not os.path.exists(origen):
        return False
    os.makedirs(carpeta, exist_ok=True)
    destino = os.path.join(carpeta, nombre)
    if os.path.exists(destino):
        if os.path.samefile(origen, destino):
            return True
        os.remove(destino)
    os.link(origen, destino)
    return True


def voz(video):
    return video[:-4] + '-voz.mp4' if video else None


hechas, faltan = [], []
for herr, (sector, nombre) in SECTOR.items():
    _, pc, movil, dossier = TOOLS[herr]
    d = os.path.join(BASE, sector, nombre)
    ok = [
        enlazar(dossier, f'{d}/Documentación', f'{nombre} - Dossier comercial.pdf'),
        enlazar(DOLOR[herr], f'{d}/Documentación', f'{nombre} - Puntos de dolor.pdf'),
        enlazar(pc, f'{d}/Vídeos sin voz', f'{nombre} - PC.mp4'),
        enlazar(movil, f'{d}/Vídeos sin voz', f'{nombre} - Movil.mp4'),
        enlazar(voz(pc), f'{d}/Vídeos con voz', f'{nombre} - PC con voz.mp4'),
        enlazar(voz(movil), f'{d}/Vídeos con voz', f'{nombre} - Movil con voz.mp4'),
    ]
    (hechas if all(ok[:3]) else faltan).append(f'{nombre}: {sum(ok)}/6')

# Andex Systems: sus vídeos ya llevan la voz dentro y no tiene dossier.
a = f'{C}/transversal/andex-systems/marketing'
d = os.path.join(BASE, 'transversal', 'Andex Systems')
n = sum([enlazar(f'{a}/andex-systems-demo.mp4', f'{d}/Vídeos con voz', 'Andex Systems - PC con voz.mp4'),
         enlazar(f'{a}/andex-systems-demo-movil.mp4', f'{d}/Vídeos con voz', 'Andex Systems - Movil con voz.mp4')])
hechas.append(f'Andex Systems: {n}/2 (solo vídeos con voz)')

# Rescate de software: oferta sin app, solo PDF.
r = f'{C}/transversal/rescate-software/comercial'
d = os.path.join(BASE, 'transversal', 'Rescate de software')
n = sum([enlazar(f'{r}/Rescate-de-software-dossier-comercial.pdf', f'{d}/Documentación', 'Rescate de software - Dossier comercial.pdf'),
         enlazar(f'{r}/Rescate-de-software-puntos-de-dolor.pdf', f'{d}/Documentación', 'Rescate de software - Puntos de dolor.pdf'),
         enlazar(f'{r}/Rescate-de-software-guion-diagnostico.pdf', f'{d}/Documentación', 'Rescate de software - Guion del diagnóstico.pdf')])
hechas.append(f'Rescate de software: {n}/3 (solo PDF)')


# Vídeos por rol de Inspecheck Auto (cliente, técnico) además de PC y móvil.
v = os.path.expanduser('~/projects/aktrion/videos/inspecheck-auto')
d = os.path.join(BASE, 'automocion', 'Inspecheck Auto')
for f, n in (('cliente-pc', 'Cliente PC'), ('tecnico-pc', 'Técnico PC'), ('tecnico-movil', 'Técnico Movil')):
    enlazar(f'{v}/inspecheck-auto-{f}.mp4', f'{d}/Vídeos sin voz', f'Inspecheck Auto - {n}.mp4')
    enlazar(f'{v}/inspecheck-auto-{f}-voz.mp4', f'{d}/Vídeos con voz', f'Inspecheck Auto - {n} con voz.mp4')

# Versiones «mod» (diseño alternativo) de Inspecheck, Inspecheck Auto y Synchronex.
A = os.path.expanduser('~/projects/aktrion')
MOD = {
    ('construccion-inmobiliaria', 'Inspecheck'): (
        f'{C}/construccion-inmobiliaria/inspecheck/comercial/Inspecheck-dossier-comercial-mod.pdf',
        f'{C}/construccion-inmobiliaria/inspecheck/comercial/Inspecheck-puntos-de-dolor-mod.pdf',
        [f'{C}/construccion-inmobiliaria/inspecheck/videos/mod/inspecheck-{x}-mod.mp4' for x in ('pc', 'movil')]),
    ('automocion', 'Inspecheck Auto'): (
        f'{A}/comercial/inspecheck-auto-mod/Inspecheck-Auto-mod-dossier-comercial.pdf',
        f'{A}/comercial/inspecheck-auto-mod/Inspecheck-Auto-mod-puntos-de-dolor.pdf',
        [f'{A}/videos/inspecheck-auto/mod/inspecheck-auto-{x}-mod.mp4' for x in ('pc', 'movil', 'cliente-pc', 'tecnico-pc', 'tecnico-movil')]),
    ('rrhh', 'Synchronex'): (
        f'{A}/comercial/synchronex/Synchronex-mod-dossier-comercial.pdf',
        f'{A}/comercial/synchronex/Synchronex-mod-puntos-de-dolor.pdf',
        [f'{A}/videos/synchronex/mod/synchronex-{x}-mod.mp4' for x in ('pc', 'movil')]),
}
for (sector, nombre), (dos, dol, vids) in MOD.items():
    d = os.path.join(BASE, sector, nombre, 'Otras versiones (mod)')
    enlazar(dos, d, f'{nombre} mod - Dossier comercial.pdf')
    enlazar(dol, d, f'{nombre} mod - Puntos de dolor.pdf')
    for x in vids:
        enlazar(x, d, os.path.basename(x))

# Catálogo de banca y dossieres de paquete y del programa piloto.
E = os.path.expanduser('~/empresa/aplicaciones')
enlazar(f'{C}/banca-seguros/banca/comercial/dist/banca-labs-productos-es.pdf',
        os.path.join(BASE, 'banca-seguros', 'Catálogo de banca'), 'Banca Labs - Catálogo de productos.pdf')
PAQ = {
    'Fabricante 24-7': (f'{E}/industria-manufactura/fabricante-24-7', 'Fabricante-24-7'),
    'Promotora que vende de noche': (f'{E}/construccion-inmobiliaria/promotora', 'Promotora'),
    'Clínica llena': (f'{C}/salud-clinicas/retoma/comercial', 'Clinica-llena'),
}
for nombre, (carpeta, pref) in PAQ.items():
    d = os.path.join(BASE, 'paquetes', nombre)
    enlazar(f'{carpeta}/{pref}-dossier-comercial.pdf', d, f'{nombre} - Dossier comercial.pdf')
    enlazar(f'{carpeta}/{pref}-puntos-de-dolor.pdf', d, f'{nombre} - Puntos de dolor.pdf')
enlazar(f'{E}/programa-piloto/Programa-piloto-dossier-comercial.pdf',
        os.path.join(BASE, 'paquetes', 'Programa piloto'), 'Programa piloto - Dossier comercial.pdf')

print('Enlazadas:\n  ' + '\n  '.join(hechas))
if faltan:
    print('Incompletas (falta dossier o vídeo de PC):\n  ' + '\n  '.join(faltan))
