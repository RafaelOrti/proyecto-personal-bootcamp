from pos import *
def educa(s,B,e):
    nav(s,B+'/edit/forms/education/new/',9); time.sleep(2)
    js(s,'(()=>{const c=document.querySelectorAll("input[type=checkbox]")[0];if(c&&c.checked)c.click()})()'); time.sleep(.5)
    tipear(s,'Institución educativa',e['inst'],espera=3); print(' inst enlazada:',sugerencia(s,e['inst'])); time.sleep(1); cerrar_lista(s)
    tipear(s,'Título',e['titulo'],espera=2); cerrar_lista(s)
    tipear(s,'Disciplina académica',e['disc'],espera=2); cerrar_lista(s)
    if e['ini'][0]: print(' ',elegir(s,'Mes',M[e['ini'][0]],0))
    print(' ',elegir(s,'Año',str(e['ini'][1]),0))
    if e['fin'][0]: print(' ',elegir(s,'Mes',M[e['fin'][0]],1))
    print(' ',elegir(s,'Año',str(e['fin'][1]),1))
    if e.get('desc'): print(' desc',fijar(s,'Descripción',e['desc']))
    time.sleep(1); print(' campos',[c[3] for c in campos(s)])
    print(' guardar',boton(s,'Guardar')); time.sleep(7); print(' ->',js(s,'location.href')[-60:],'|',errores(s)[:200])
