"""Monta Todos/<idioma>/<herramienta>/ con el vídeo de PC, el de móvil, el dossier y el documento de puntos de dolor
de cada herramienta. Ya no se monta nada por sector (ni Todos-Sectores/ ni subcarpetas en Agentes/), desde el 7-oct-2026,
salvo los comerciales de VIDEOS_SECTOR: Agentes/<Comercial>/<Sector>/<Herramienta>/ con los vídeos, el dossier y los
puntos de dolor en su idioma.

Uso: python3 montar_carpetas.py
Son enlaces duros a los originales de cada proyecto (no ocupan espacio de más). Si se regraba un
vídeo o se cambia un dossier, basta con volver a ejecutarlo. Al final avisa de lo que falta.
"""
import os, shutil, unicodedata

from herramientas import TOOLS, DOLOR, dossier_para, carpetas
from datos_sectores import MAPA

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)  # Comerciales/ (los scripts viven en Comerciales/scripts/)
faltan = set()


def enlazar(src, dst):
    if not os.path.exists(src):
        faltan.add(src)
        return
    if os.path.exists(dst):
        os.remove(dst)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


# Todos/<idioma>/<herramienta>/: todas las herramientas, una carpeta por idioma
todos = os.path.join(BASE, 'Todos')
shutil.rmtree(todos, ignore_errors=True)
# Una carpeta por idioma con todas las herramientas y sus vídeos en ese idioma. Los vídeos en
# otro idioma están junto al español como <nombre>-<idioma>.mp4 (p. ej. archivo-pc-en.mp4).
# Se enlaza solo lo que ya está grabado; lo que falta sale en el resumen final.
ROLES_AUTO = os.path.dirname(TOOLS['Inspecheck-Auto'][1])
IDIOMAS = {'es': 'Español', 'en': 'English', 'de': 'Deutsch', 'fr': 'Français', 'it': 'Italiano'}
# Título del dossier y de los puntos de dolor en el nombre del archivo, con los mismos términos que usan los PDF
DOCS = {'es': ('Dossier comercial', 'Puntos de dolor'), 'en': ('Sales brochure', 'Pain points'),
        'de': ('Vertriebsbroschüre', 'Pain Points'), 'fr': ('Dossier commercial', 'Points de douleur'),
        'it': ('Dossier commerciale', 'Punti critici')}
# Nombre de cada vídeo en el archivo, por idioma
VIDS = {'es': dict(PC='PC', Movil='Movil', voz='con voz', cliente='Cliente PC', tecnico='Tecnico PC', tecnico_movil='Tecnico Movil'),
        'en': dict(PC='PC', Movil='Mobile', voz='with voice-over', cliente='Client PC', tecnico='Technician PC', tecnico_movil='Technician Mobile'),
        'de': dict(PC='PC', Movil='Mobil', voz='mit Sprecher', cliente='Kunde PC', tecnico='Techniker PC', tecnico_movil='Techniker Mobil'),
        'fr': dict(PC='PC', Movil='Mobile', voz='avec voix off', cliente='Client PC', tecnico='Technicien PC', tecnico_movil='Technicien Mobile'),
        'it': dict(PC='PC', Movil='Mobile', voz='con voce', cliente='Cliente PC', tecnico='Tecnico PC', tecnico_movil='Tecnico Mobile')}
pendientes_idioma = {}
for cod, carpeta in IDIOMAS.items():
    raiz = os.path.join(todos, carpeta)
    v = VIDS[cod]
    for herr in TOOLS:
        _, pc, movil, _ = TOOLS[herr]
        for src, nombre in ((pc, 'PC'), (movil, 'Movil')):
            if not src:  # herramienta sin vídeo de ese tipo (Enlace Fiscal no tiene móvil)
                continue
            if cod != 'es':
                src = src[:-4] + f'-{cod}.mp4'
            if os.path.exists(src):
                destino = os.path.join(raiz, herr)
                os.makedirs(destino, exist_ok=True)
                enlazar(src, os.path.join(destino, f'{herr} - {v[nombre]}.mp4'))
            else:
                pendientes_idioma.setdefault(carpeta, []).append(f'{herr} ({nombre})')
            # versión con locución, junto al mudo como <nombre>-voz.mp4 (el mudo no se toca)
            voz = src[:-4] + '-voz.mp4'
            if os.path.exists(voz):
                destino = os.path.join(raiz, herr)
                os.makedirs(destino, exist_ok=True)
                enlazar(voz, os.path.join(destino, f'{herr} - {v[nombre]} {v["voz"]}.mp4'))
    # vídeos por rol de Inspecheck Auto (el de cliente enseña el gemelo digital 3D): solo los ya grabados
    for rol, nombre in (('cliente-pc', v['cliente']), ('tecnico-pc', v['tecnico']), ('tecnico-movil', v['tecnico_movil'])):
        src = f'{ROLES_AUTO}/inspecheck-auto-{rol}' + ('' if cod == 'es' else f'-{cod}') + '.mp4'
        if os.path.exists(src):
            destino = os.path.join(raiz, 'Inspecheck-Auto')
            os.makedirs(destino, exist_ok=True)
            enlazar(src, os.path.join(destino, f'Inspecheck-Auto - {nombre}.mp4'))
            if os.path.exists(src[:-4] + '-voz.mp4'):
                enlazar(src[:-4] + '-voz.mp4', os.path.join(destino, f'Inspecheck-Auto - {nombre} {v["voz"]}.mp4'))
    # dossier y puntos de dolor en el idioma de la carpeta (<original>-<cod>.pdf junto al original)
    suf = '' if cod == 'es' else f'-{cod}'
    for herr in TOOLS:
        destino = os.path.join(raiz, herr)
        os.makedirs(destino, exist_ok=True)
        t_dossier, t_dolor = DOCS[cod]
        enlazar(dossier_para(None, herr)[:-4] + suf + '.pdf', os.path.join(destino, f'{herr} - {t_dossier}.pdf'))
        if herr in DOLOR:
            enlazar(DOLOR[herr][:-4] + suf + '.pdf', os.path.join(destino, f'{herr} - {t_dolor}.pdf'))

# Versiones -mod (14-oct-2026): mismas apps con otro diseño, otros datos de demo y sin precios, solo en español y sin
# voz, para comerciales a prueba (Aleix). Cada una con su LEEME «Versión -mod» junto a los vídeos.
P = '/home/rafa/projects'
MOD = {
    'Inspecheck-mod': {
        'PC.mp4': f'{P}/codeintime/sectores/construccion-inmobiliaria/inspecheck/videos/mod/inspecheck-pc-mod.mp4',
        'Movil.mp4': f'{P}/codeintime/sectores/construccion-inmobiliaria/inspecheck/videos/mod/inspecheck-movil-mod.mp4',
        'Dossier comercial.pdf': f'{P}/codeintime/sectores/construccion-inmobiliaria/inspecheck/comercial/Inspecheck-dossier-comercial-mod.pdf',
        'Puntos de dolor.pdf': f'{P}/codeintime/sectores/construccion-inmobiliaria/inspecheck/comercial/Inspecheck-puntos-de-dolor-mod.pdf'},
    'Inspecheck-Auto-mod': {
        'PC.mp4': f'{P}/aktrion/videos/inspecheck-auto/mod/inspecheck-auto-pc-mod.mp4',
        'Cliente PC.mp4': f'{P}/aktrion/videos/inspecheck-auto/mod/inspecheck-auto-cliente-pc-mod.mp4',
        'Tecnico PC.mp4': f'{P}/aktrion/videos/inspecheck-auto/mod/inspecheck-auto-tecnico-pc-mod.mp4',
        'Movil.mp4': f'{P}/aktrion/videos/inspecheck-auto/mod/inspecheck-auto-movil-mod.mp4',
        'Tecnico Movil.mp4': f'{P}/aktrion/videos/inspecheck-auto/mod/inspecheck-auto-tecnico-movil-mod.mp4',
        'Dossier comercial.pdf': f'{P}/aktrion/comercial/inspecheck-auto-mod/Inspecheck-Auto-mod-dossier-comercial.pdf',
        'Puntos de dolor.pdf': f'{P}/aktrion/comercial/inspecheck-auto-mod/Inspecheck-Auto-mod-puntos-de-dolor.pdf'},
    'Synchronex-mod': {
        'PC.mp4': f'{P}/aktrion/videos/synchronex/mod/synchronex-pc-mod.mp4',
        'Movil.mp4': f'{P}/aktrion/videos/synchronex/mod/synchronex-movil-mod.mp4',
        'Dossier comercial.pdf': f'{P}/aktrion/comercial/synchronex/Synchronex-mod-dossier-comercial.pdf',
        'Puntos de dolor.pdf': f'{P}/aktrion/comercial/synchronex/Synchronex-mod-puntos-de-dolor.pdf'},
}
# Comerciales que reciben solo las versiones -mod, en Agentes/<Comercial>/Herramientas/<Herramienta>-mod/
SOLO_MOD = ['Aleix-Aracil']
for herr, ficheros in MOD.items():
    destino = os.path.join(todos, 'Español', herr)
    os.makedirs(destino, exist_ok=True)
    for nombre, src in ficheros.items():
        enlazar(src, os.path.join(destino, f'{herr} - {nombre}'))
for comercial in SOLO_MOD:
    shutil.rmtree(os.path.join(BASE, 'Agentes', comercial, 'Herramientas'), ignore_errors=True)
    for herr, ficheros in MOD.items():
        destino = os.path.join(BASE, 'Agentes', comercial, 'Herramientas', herr)
        os.makedirs(destino, exist_ok=True)
        for nombre, src in ficheros.items():
            enlazar(src, os.path.join(destino, f'{herr} - {nombre}'))

# Agentes/<Comercial>/<Sector>/<Herramienta>/: solo los vídeos, en el idioma del comercial, para enseñarlos
# (petición de Rafa del 7-oct-2026). Sale de la carpeta del idioma que se acaba de montar en Todos/.
# Daniel Granell (petición del 9-oct-2026): separado en dos, Formación (la plataforma de la que es socio) en
# Herramientas/Formación/ y el resto de sectores, donde es agente comercial, en Herramientas/Agente comercial/<Sector>/<Herramienta>/.
VIDEOS_SECTOR = {'Daniel-van-der-Vlag': 'English', 'Daniel-Granell': 'Español'}
# Subcarpeta de cada sector dentro de la carpeta del comercial ('' = directamente en ella; None = la de por defecto)
SUBCARPETA = {'Daniel-Granell': {'Formación': 'Herramientas', None: os.path.join('Herramientas', 'Agente comercial')}}


def dir_sector(comercial, sector):
    sub = SUBCARPETA.get(comercial, {})
    return os.path.join(BASE, 'Agentes', comercial, sub.get(sector, sub.get(None, '')), sector)

# Documentación propia que sustituye a los PDF genéricos de la herramienta en ese sector. A Daniel Granell la
# plataforma de formación se le presenta como suya, para vender cursos, sin precios (generar_formacion_daniel.py).
DOCS_PROPIOS = {('Daniel-Granell', 'Formación'): os.path.join(AQUI, 'salida-formacion-daniel')}


def sin_tildes(t):
    return unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()


for comercial, carpeta in VIDEOS_SECTOR.items():
    cod = next(c for c, n in IDIOMAS.items() if n == carpeta)
    for sub in set(SUBCARPETA.get(comercial, {}).values()):
        shutil.rmtree(os.path.join(BASE, 'Agentes', comercial, sub), ignore_errors=True)
    # Cada herramienta sale en un solo sector (petición de Rafa del 9-oct-2026): se reparten empezando por el
    # sector con menos herramientas, para que ninguno se quede vacío (Formación se queda la plataforma de formación).
    por_sector = {sector: list(dict.fromkeys(c for etiqueta, _ in items for c in carpetas(sector, etiqueta)))
                  for sector, items in MAPA[comercial]}
    colocadas = set()
    for sector in sorted(por_sector, key=lambda s: len(por_sector[s])):
        por_sector[sector] = [h for h in por_sector[sector] if h not in colocadas]
        colocadas.update(por_sector[sector])
    for sector, herrs in por_sector.items():
        raiz = dir_sector(comercial, sector)
        shutil.rmtree(raiz, ignore_errors=True)
        for herr in herrs:
            # Si el sector solo tiene una herramienta que se llama como él (Formación → Formacion), el material va
            # directamente en la carpeta del sector, sin otra carpeta igual dentro (petición de Rafa del 9-oct-2026)
            mismo = len(herrs) == 1 and sin_tildes(herr) == sin_tildes(sector)
            destino = raiz if mismo else os.path.join(raiz, herr)
            os.makedirs(destino, exist_ok=True)
            propios = DOCS_PROPIOS.get((comercial, sector), '')
            for nombre in sorted(os.listdir(os.path.join(todos, carpeta, herr))):
                if propios and nombre.endswith('.pdf'):
                    continue
                enlazar(os.path.join(todos, carpeta, herr, nombre), os.path.join(destino, nombre))
            if propios:
                for nombre in sorted(os.listdir(propios)):
                    enlazar(os.path.join(propios, nombre), os.path.join(destino, nombre))

# Dentro de cada herramienta, tres subcarpetas con el nombre en el idioma de la carpeta: vídeos sin voz, vídeos con
# voz y documentación (petición de Rafa del 9-oct-2026). Se hace al final porque los comerciales copian de Todos/.
SUBCARPETAS = {'es': ('Vídeos sin voz', 'Vídeos con voz', 'Documentación'),
               'en': ('Videos without voice-over', 'Videos with voice-over', 'Documents'),
               'de': ('Videos ohne Sprecher', 'Videos mit Sprecher', 'Dokumente'),
               'fr': ('Vidéos sans voix off', 'Vidéos avec voix off', 'Documents'),
               'it': ('Video senza voce', 'Video con voce', 'Documenti')}


def ordenar(dir_herr, cod):
    sin_voz, con_voz, docs = SUBCARPETAS[cod]
    for f in os.listdir(dir_herr):
        ruta = os.path.join(dir_herr, f)
        if not os.path.isfile(ruta):
            continue
        sub = docs if f.endswith('.pdf') else con_voz if f.endswith(f' {VIDS[cod]["voz"]}.mp4') else sin_voz
        os.makedirs(os.path.join(dir_herr, sub), exist_ok=True)
        os.replace(ruta, os.path.join(dir_herr, sub, f))


for cod, carpeta in IDIOMAS.items():
    for herr in os.listdir(os.path.join(todos, carpeta)):
        ordenar(os.path.join(todos, carpeta, herr), cod)
for comercial, carpeta in VIDEOS_SECTOR.items():
    cod = next(c for c, n in IDIOMAS.items() if n == carpeta)
    for sector, _ in MAPA[comercial]:
        raiz = dir_sector(comercial, sector)
        if not os.path.isdir(raiz):
            continue
        for herr in os.listdir(raiz):
            if os.path.isdir(os.path.join(raiz, herr)):
                ordenar(os.path.join(raiz, herr), cod)
        ordenar(raiz, cod)  # material puesto directamente en el sector (Formación)
for comercial in SOLO_MOD:
    for herr in MOD:
        ordenar(os.path.join(BASE, 'Agentes', comercial, 'Herramientas', herr), 'es')

print('Carpetas montadas.')
if faltan:
    print('FALTAN:')
    for f in sorted(faltan):
        print('  ', f)
if pendientes_idioma:
    print('Vídeos aún sin grabar por idioma:')
    for idioma, hs in pendientes_idioma.items():
        print(f'   {idioma}: {len(hs)} ({", ".join(hs)})')
