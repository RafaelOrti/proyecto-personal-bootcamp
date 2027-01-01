import boto3, json, base64, sys
def gen(name, prompt, region='us-west-2', model='stability.stable-image-ultra-v1:1', seed=0):
    c=boto3.client('bedrock-runtime',region_name=region)
    body={'prompt':prompt,'aspect_ratio':'16:9','output_format':'jpeg','seed':seed,
          'negative_prompt':'text, letters, logo, brand name, watermark, signage, human face, people looking at camera, cartoon, illustration, 3d render, cgi, distorted hands, extra fingers'}
    r=c.invoke_model(modelId=model,body=json.dumps(body))
    d=json.loads(r['body'].read())
    if d.get('finish_reasons',[None])[0]: print(name,'finish',d['finish_reasons'])
    open(f'gen/{name}.jpg','wb').write(base64.b64decode(d['images'][0])); print('ok',name)
if __name__=='__main__':
    gen(sys.argv[1], sys.argv[2], seed=int(sys.argv[3]) if len(sys.argv)>3 else 0)
