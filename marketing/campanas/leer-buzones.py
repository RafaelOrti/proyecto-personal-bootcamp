#!/usr/bin/env python3
"""
Lee por webmail (Zoho Free no tiene IMAP) las bandejas de entrada y spam de los
buzones de campañas y lista lo recibido, para apuntar respuestas con ./revisado.

    python3 leer-buzones.py              # últimos 5 días, ambos buzones
    python3 leer-buzones.py --dias 10
    python3 leer-buzones.py --cuenta info@codeintime.com --leer 3   # abre los 3 primeros

Usa Playwright (Chromium headless) con las contraseñas de ~/.secrets. No envía
nada ni marca nada como leído (solo abre en vista previa lo que se pide).
"""
import argparse, pathlib, re, sys, time
from datetime import date, timedelta
from playwright.sync_api import sync_playwright

SEC = pathlib.Path.home() / '.secrets'
CUENTAS = {
    'rafael.oriol@codeintime.com': SEC / 'zoho_smtp',
    'info@codeintime.com': SEC / 'zoho_web_info',
}
SISTEMA = ('zoho', 'noreply@', 'no-reply@', 'mailer-daemon', 'postmaster@', 'forwarding-noreply')
MESES = {m: i for i, m in enumerate(['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'], 1)}

def fecha_de(texto, hoy):
    """'Received time TUE SEP 22 10:29 AM' → date; solo hora → hoy; 'SEP 5, 2025' → esa fecha."""
    m = re.search(r'(?:Received|Delivered) time ([A-Z]{3}) ([A-Z]{3}) (\d{1,2})', texto)
    if m and m.group(2) in MESES:
        d = date(hoy.year, MESES[m.group(2)], int(m.group(3)))
        return d if d <= hoy else d.replace(year=hoy.year - 1)
    m = re.search(r'time ([A-Z]{3}) (\d{1,2}), (\d{4})', texto)
    if m and m.group(1) in MESES:
        return date(int(m.group(3)), MESES[m.group(1)], int(m.group(2)))
    if re.search(r'time \d{1,2}:\d{2} [AP]M', texto):
        return hoy
    return None

def entrar(page, usuario, clave):
    page.goto('https://accounts.zoho.eu/signin?servicename=VirtualOffice&serviceurl=https%3A%2F%2Fmail.zoho.eu%2Fzm%2F', timeout=60000)
    page.fill('#login_id', usuario)
    page.click('#nextbtn')
    page.wait_for_selector('#password', timeout=30000)
    page.fill('#password', clave)
    page.click('#nextbtn')
    # MFA banner opcional
    try:
        page.wait_for_selector('text=Remind in 2 weeks', timeout=8000)
        page.click('text=Remind in 2 weeks')
    except Exception:
        pass
    page.wait_for_url(re.compile(r'mail\.zoho\.eu'), timeout=60000)

def listar(page, carpeta):
    page.goto(f'https://mail.zoho.eu/zm/#mail/folder/{carpeta}', timeout=60000)
    page.wait_for_selector('[role=listbox][aria-label="Email listing"]', timeout=60000)
    time.sleep(4)
    return page.eval_on_selector_all('[role=listbox][aria-label="Email listing"] [role=option]',
                                     'els => els.map(e => e.getAttribute("aria-label") || e.textContent.trim())')

def leer(page, n):
    ops = page.query_selector_all('[role=listbox][aria-label="Email listing"] [role=option]')
    out = []
    for o in ops[:n]:
        o.click(); time.sleep(3)
        p = page.query_selector('[aria-label="Email preview pane"]')
        out.append(p.inner_text()[:1500] if p else '(sin panel)')
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dias', type=int, default=5)
    ap.add_argument('--cuenta', choices=list(CUENTAS))
    ap.add_argument('--leer', type=int, default=0, help='abrir los N primeros de la bandeja de entrada')
    ap.add_argument('--todo', action='store_true', help='incluir avisos del sistema')
    a = ap.parse_args()
    hoy = date.today(); desde = hoy - timedelta(days=a.dias)
    cuentas = [a.cuenta] if a.cuenta else list(CUENTAS)
    with sync_playwright() as pw:
        for usuario in cuentas:
            clave = CUENTAS[usuario].read_text().strip()
            br = pw.chromium.launch(headless=True)
            ctx = br.new_context(locale='es-ES', user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0 Safari/537.36')
            page = ctx.new_page()
            print(f'\n===== {usuario} =====')
            try:
                entrar(page, usuario, clave)
            except Exception as e:
                print(f'  no se pudo entrar: {e}'); br.close(); continue
            for carpeta in ('inbox', 'spam'):
                try:
                    items = listar(page, carpeta)
                except Exception as e:
                    print(f'  [{carpeta}] error: {e}'); continue
                print(f'  --- {carpeta}: {len(items)} conversaciones ---')
                for it in items:
                    f = fecha_de(it, hoy)
                    if f and f < desde: continue
                    if not a.todo and any(s in it.lower() for s in SISTEMA): continue
                    print('   ', re.sub(r'^(Unread email , )?From ', '', it)[:170])
            if a.leer:
                page.goto('https://mail.zoho.eu/zm/#mail/folder/inbox'); time.sleep(5)
                for t in leer(page, a.leer):
                    print('\n  ----- mensaje -----\n  ' + t.replace('\n', '\n  '))
            br.close()

if __name__ == '__main__':
    main()
