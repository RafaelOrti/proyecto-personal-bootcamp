"""Genera el contrato de agencia comercial de Codeintime LLC: un modelo en blanco por idioma y uno por comercial.

Uso: python3 generar_contratos.py
Textos en textos.py. Salida: .docx (editable) y .pdf (con LibreOffice) en esta carpeta.
NO se envía nada: los contratos se revisan y se mandan a mano.
"""
import os, subprocess, runpy
import docx
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

AQUI = os.path.dirname(os.path.abspath(__file__))
X = runpy.run_path(os.path.join(AQUI, 'textos.py'))
AZUL = RGBColor(0x0E, 0x72, 0xB2)


def contrato(ag, salida):
    t = X['T'][ag['lang']]
    d = docx.Document()
    s = d.styles['Normal']; s.font.name = 'Calibri'; s.font.size = Pt(10.5)
    for sec in d.sections:
        sec.left_margin = sec.right_margin = Cm(2.3); sec.top_margin = sec.bottom_margin = Cm(2)

    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(t['titulo'].upper()); r.bold = True; r.font.size = Pt(15); r.font.color.rgb = AZUL

    def cab(txt):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(10)
        r = p.add_run(txt); r.bold = True; r.font.color.rgb = AZUL

    def par(txt):
        p = d.add_paragraph(txt); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(5)

    cab(t['reunidos'])
    par(t['de_una']); par(X['LLC'][ag['lang']])
    par(t['de_otra']); par(X['parrafo_agente'](ag, ag['lang']))
    par(t['capacidad'])
    cab(t['exponen_t'])
    for n, txt in zip(('I', 'II', 'III', 'IV', 'V'), t['exponen']):
        par(f'{n}. {txt}')
    cab(t['clausulas_t'])
    for i, (tit, parrafos) in enumerate(t['clausulas'], 1):
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.keep_with_next = True
        r = p.add_run(f'{i}. {tit}'); r.bold = True
        for j, txt in enumerate(parrafos, 1):
            par(f'{i}.{j}. {txt}')
    par(t['cierre']); d.paragraphs[-1].paragraph_format.keep_with_next = True

    tab = d.add_table(rows=2, cols=2)
    tab.cell(0, 0).text = t['firma_llc'] + '\n' + t['firma_llc_cargo']
    tab.cell(0, 1).text = t['firma_ag'] + '\n' + ag['nombre']
    f_firma, f_nombre, f_fecha = t['firma_lineas']
    # El nombre ya está impreso en la cabecera de cada columna (Andrea Donoso por la LLC, el agente por la suya):
    # solo quedan por rellenar la firma y la fecha.
    for c in (0, 1):
        tab.cell(1, c).text = ('\n\n\n______________________________\n' + f_firma +
                               '\n\n' + f_fecha + ': ______________________')
    for fila in tab.rows:
        for celda in fila.cells:
            for q in celda.paragraphs:
                q.paragraph_format.keep_with_next = True
    d.save(salida)
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', AQUI, salida],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


for ag in X['AGENTES']:
    nombre = {'es': 'Contrato-agencia', 'en': 'Agency-agreement', 'es_ec': 'Contrato-colaboracion'}[ag['lang']]
    contrato(ag, os.path.join(AQUI, f'{nombre}-{ag["slug"]}.docx'))
print('Contratos generados en', AQUI)
