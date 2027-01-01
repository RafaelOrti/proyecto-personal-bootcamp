# captura de MI pestaña (tab-mia.txt), no de la pantalla: cap.py <salida.png>
import sys,base64
from h import *
s=attach(open('tab-mia.txt').read().strip())
r=cdp('Page.captureScreenshot',{'format':'jpeg','quality':60},s)
open(sys.argv[1],'wb').write(base64.b64decode(r['result']['data'])); print(sys.argv[1])
