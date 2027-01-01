import boto3, json, base64, sys, io
from PIL import Image
NEG='text, letters, numbers, logo, brand name, watermark, signage, people, human face, cartoon, illustration, 3d render, cgi, plastic look, studio backdrop'
def b64(path, w=1536):
    im=Image.open(path).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=92); return base64.b64encode(b.getvalue()).decode()
def run(model, body, out, region='us-west-2'):
    c=boto3.client('bedrock-runtime',region_name=region)
    r=c.invoke_model(modelId=model,body=json.dumps(body)); d=json.loads(r['body'].read())
    fr=d.get('finish_reasons',[None])[0]
    if fr: print(out,'finish',fr)
    open(out,'wb').write(base64.b64decode(d['images'][0])); print('ok',out)
def structure(src,out,prompt,strength=0.7,seed=0,region='us-west-2'):
    run('us.stability.stable-image-control-structure-v1:0',{'image':b64(src),'prompt':prompt,'negative_prompt':NEG,'control_strength':strength,'seed':seed,'output_format':'jpeg'},out,region)
if __name__=='__main__':
    structure(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else 0.7)

def style(src,out,prompt,fidelity=0.5,seed=0,ar='16:9',region='us-west-2'):
    run('us.stability.stable-image-style-guide-v1:0',{'image':b64(src),'prompt':prompt,'negative_prompt':NEG,'fidelity':fidelity,'aspect_ratio':ar,'seed':seed,'output_format':'jpeg'},out,region)
