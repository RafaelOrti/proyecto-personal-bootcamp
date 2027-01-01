import socket, json, sys
def cdp(method, params=None, sessionId=None):
    s = socket.create_connection(('127.0.0.1', 9333)); 
    s.sendall((json.dumps({'method': method, 'params': params, 'sessionId': sessionId}) + '\n').encode())
    f = s.makefile(); r = json.loads(f.readline()); s.close(); return r
def js(sid, expr, await_=True):
    r = cdp('Runtime.evaluate', {'expression': expr, 'awaitPromise': await_, 'returnByValue': True}, sid)
    return r.get('result', {}).get('result', {}).get('value', r)
if __name__ == '__main__':
    print(json.dumps(cdp(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else None, sys.argv[3] if len(sys.argv) > 3 else None), ensure_ascii=False)[:6000])
