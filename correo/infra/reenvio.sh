# Reenvía info@DOMINIO a un Gmail guardando el original en el buzón.
# Uso: (echo "DOMINIO=velmek.com DESTINO=velmekcompany@gmail.com"; cat reenvio.sh) | EMPRESA=velmek ./remoto.sh
set -e
cd /opt/correo; . ./claves.env
cat > /opt/correo/reenvio.py <<'PY'
import json,sys,base64,urllib.request
dom,dest,pw=sys.argv[1],sys.argv[2],sys.argv[3]
U="http://127.0.0.1:8080"
auth="Basic "+base64.b64encode(f"info@{dom}:{pw}".encode()).decode()
def req(url,data=None,ct="application/json"):
    r=urllib.request.Request(url,data=data,headers={"Authorization":auth,"Content-Type":ct})
    return json.loads(urllib.request.urlopen(r).read())
s=req(U+"/jmap/session")
acc=s["primaryAccounts"]["urn:ietf:params:jmap:sieve"]
script=f'''require ["fileinto","editheader","variables"];
# Guarda el original en el buzon y reenvia una copia a Gmail.
# El remitente se cambia a info@{dom} (SES solo deja salir correo de nuestro dominio)
# y la respuesta va a quien escribio de verdad.
if address :matches "From" "*" {{ set "quien" "${{1}}"; }}
if not address :is "From" "info@{dom}" {{
  fileinto "INBOX";
  if not exists "Reply-To" {{ addheader "Reply-To" "${{quien}}"; }}
  deleteheader "DKIM-Signature";
  deleteheader "Return-Path";
  deleteheader "Sender";
  deleteheader "From";
  addheader "From" "\\"${{quien}} (via info@{dom})\\" <info@{dom}>";
  redirect "{dest}";
}}
'''
up=req(U+f"/jmap/upload/{acc}/",script.encode(),"application/sieve")
old=req(U+"/jmap/",json.dumps({"using":["urn:ietf:params:jmap:core","urn:ietf:params:jmap:sieve"],"methodCalls":[["SieveScript/get",{"accountId":acc},"0"]]}).encode())
ids=[x["id"] for x in old["methodResponses"][0][1]["list"] if x["name"]=="reenvio"]
calls=[]
if ids: calls.append(["SieveScript/set",{"accountId":acc,"onSuccessDeactivateScript":True,"update":{}}, "d"]); calls.append(["SieveScript/set",{"accountId":acc,"destroy":ids},"x"])
calls.append(["SieveScript/set",{"accountId":acc,"create":{"a":{"name":"reenvio","blobId":up["blobId"]}},"onSuccessActivateScript":"#a"},"1"])
r=req(U+"/jmap/",json.dumps({"using":["urn:ietf:params:jmap:core","urn:ietf:params:jmap:sieve"],"methodCalls":calls}).encode())
print(json.dumps(r["methodResponses"])[:900])
PY
python3 /opt/correo/reenvio.py "$DOMINIO" "$DESTINO" "$P_INFO"
