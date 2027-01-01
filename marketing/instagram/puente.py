import asyncio, json, websockets
PORT, PATH = open('/home/rafa/.config/google-chrome/DevToolsActivePort').read().split()
ws = None; pend = {}; n = 0
async def lector():
    async for m in ws:
        d = json.loads(m)
        if 'id' in d and d['id'] in pend:
            f = pend.pop(d['id'])
            if not f.done(): f.set_result(d)  # una respuesta tardía (futuro ya cancelado) mataba el lector
async def enviar(b):
    global n; n += 1; i = n
    f = asyncio.get_event_loop().create_future(); pend[i] = f
    msg = {'id': i, 'method': b['method'], 'params': b.get('params') or {}}
    if b.get('sessionId'): msg['sessionId'] = b['sessionId']
    await ws.send(json.dumps(msg))
    return await asyncio.wait_for(f, 90)
async def cli(r, w):
    line = await r.readline()
    try: res = await enviar(json.loads(line))
    except Exception as e: res = {'error': repr(e)}
    w.write((json.dumps(res) + '\n').encode()); await w.drain(); w.close()
async def main():
    global ws
    ws = await websockets.connect(f'ws://127.0.0.1:{PORT}{PATH}', max_size=None, open_timeout=300, ping_interval=None)
    print('conectado', flush=True)
    asyncio.create_task(lector())
    s = await asyncio.start_server(cli, '127.0.0.1', 9333, limit=2**26)
    await s.serve_forever()
asyncio.run(main())
