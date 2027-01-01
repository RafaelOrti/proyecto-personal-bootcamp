import sys
from h import *
CFG={'velmek':('146982366',['Diseño'],['Diseño industrial','Diseño de ingeniería','Desarrollo de software personalizado','Desarrollo de aplicaciones','Analítica empresarial','Consultoría de TI','Gestión de proyectos','Soporte técnico'],['Diseño','Desarrollo de software','Tecnología de la información','Consultoría','Operaciones'],
 'Velmek es una empresa de desarrollo tecnológico. Reunimos en un mismo equipo ingeniería mecánica y mecatrónica, electrónica e instrumentación, automatización y control de procesos, y software industrial. Diseñamos y construimos equipos a medida, modernizamos máquinas (retrofit), programamos PLC, HMI y SCADA, conectamos la planta (IIoT) y aplicamos IA sobre tus datos. Del problema a la solución funcionando en tu planta. La primera conversación técnica es gratuita. velmek.com'),
 'tecnicode':('147077895',[],['Desarrollo de software personalizado','Desarrollo de aplicaciones','Desarrollo web','Desarrollo de aplicaciones móviles','Desarrollo de aplicaciones en la nube','Desarrollo de SaaS','Desarrollo de base de datos','Analítica empresarial','Consultoría de TI','Soporte técnico'],['Desarrollo de software','Tecnología de la información','Operaciones'],
 'Tecnicode desarrolla software a medida e inteligencia artificial aplicada para pymes. Aplicaciones web y móviles, automatización de procesos con IA, integraciones entre tus programas (ERP, CRM, facturación, tienda online, WhatsApp), equipo dedicado y mantenimiento. Precio cerrado y plazo cerrado antes de empezar. Cuéntanos qué necesitas y te lo decimos por escrito: qué cubre y cuánto cuesta. info@tecnicode.com · tecnicode.com')}
cid,_,SV,CATS,DESC=CFG[sys.argv[1]]; assert len(DESC)<=500,len(DESC)
s=attach(open('tab.txt').read()); cdp('Emulation.setFocusEmulationEnabled',{'enabled':True},s)
paso=sys.argv[2]
if paso=='abrir':
    nav(s,f'https://www.linkedin.com/company/{cid}/admin/dashboard/services/onboarding/',12)
    print(js(s,'location.href')); print(dbtn(s,'Añadir servicios')); time.sleep(4)
if paso in('abrir','elegir'):
    for c in CATS:
        if not js(s,'[...document.querySelectorAll("[role=dialog] button")].some(b=>/servicio de /.test(b.getAttribute("aria-label")||"")&&0)'): pass
    lab=lambda: json.loads(js(s,'JSON.stringify([...document.querySelectorAll("[role=dialog] button")].map(b=>(b.getAttribute("aria-label")||b.textContent).replace(/\\s+/g," ").trim()))'))
    for c in CATS:
        if not any('servicio de' in x for x in lab()) or True:
            pass
    L=lab()
    for c in CATS:
        # abre la categoría si sus servicios no están a la vista
        pass
    for x in SV:
        L=lab()
        if 'Se ha seleccionado el servicio de '+x in L or any(l.startswith('Se ha seleccionado') and l.endswith(' '+x) for l in L): print('ya',x); continue
        if 'Se ha dejado de seleccionar el servicio de '+x not in L:
            for c in CATS:
                dbtn(s,c); time.sleep(2)
                if 'Se ha dejado de seleccionar el servicio de '+x in lab(): break
        print(x, dbtn(s,'Se ha dejado de seleccionar el servicio de '+x)); time.sleep(1.2)
    print([l for l in lab() if 'servicio de' in l and 'dejado' not in l])
