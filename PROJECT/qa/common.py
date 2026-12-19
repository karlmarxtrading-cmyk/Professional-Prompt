from pathlib import Path
import hashlib, json, sys, os, time, collections, datetime, csv, threading, contextlib
R=Path(__file__).resolve().parents[1]
W=R/'website'
E=R/'evidence'
H=E/'rc4/evidence/final'
Y=E/'release'
D=R/'src'
sys.path.insert(0,str(R/'tests'))
sys.path.insert(0,str(D))
from serve import server

def read(path):
    return path.read_text(encoding='utf-8-sig')

def get(path):
    return json.loads(read(path))

def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(value,encoding='utf8',newline='\n')

def dump(path,value):
    save(path,json.dumps(value,indent=1,ensure_ascii=False))

def rows(path):
    with path.open(encoding='utf-8-sig',newline='')as stream:
        return list(csv.DictReader(stream))

def table(path,items):
    with path.open('w',encoding='utf-8-sig',newline='')as stream:
        w=csv.DictWriter(stream,fieldnames=items[0].keys())
        w.writeheader()
        w.writerows(items)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def digest(path):
    return sha(path.read_bytes())

def tree(path):
    return {p.relative_to(path).as_posix():digest(p) for p in path.rglob('*') if p.is_file()}

def root_hash(items):
    return sha(''.join(items[p]+'  '+p+'\n' for p in sorted(items)).encode())

def stamp():
    return root_hash(tree(W))

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

@contextlib.contextmanager
def serving(site=W):
    host=server(site)
    threading.Thread(target=host.serve_forever,daemon=True).start()
    try:
        yield f'http://127.0.0.1:{host.server_port}/'
    finally:
        host.shutdown()
        host.server_close()

routes=get(W/'data/routes.json') if (W/'data/routes.json').exists() else {}
