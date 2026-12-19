"""Read-only loopback review desk. No upload endpoints or server-side notes."""
from common import *
from serve import Handler,ThreadingHTTPServer
from html.parser import HTMLParser
from urllib.parse import urlsplit
from functools import partial

class Reading(HTMLParser):
    """Extract reading order and accessible names. Never return raw HTML."""
    boundary=set('h1 h2 h3 h4 h5 h6 p details summary pre button a select option input textarea label tr li dd dt blockquote figcaption br article section div nav header footer'.split())
    def __init__(self):
        super().__init__()
        self.buffer=[]
        self.lines=[]
        self.muted=0
    def flush(self):
        value=' '.join(''.join(self.buffer).split())
        self.buffer=[]
        if value:self.lines.append(value)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ('script','style'):self.muted+=1
        if self.muted:return
        if tag in self.boundary:self.flush()
        if tag=='meta'and a.get('name')=='description':
            self.lines.append('meta · '+a['content'])
        for attr in ('alt','aria-label','placeholder','title'):
            if a.get(attr):self.lines.append(attr+' · '+a[attr])
    def handle_data(self,data):
        if not self.muted:self.buffer.append(data)
    def handle_endtag(self,tag):
        if tag in ('script','style'):self.muted-=1
        if tag in self.boundary or tag=='title':self.flush()

def transcript(path):
    doc=Reading()
    doc.feed(read(W/path));doc.close();doc.flush()
    return '\n\n'.join(doc.lines)

def catalog():
    site=stamp()
    if site!=get(E/'systems/build_identity.json')['website_sha256']:
        raise ValueError('Revalidate the site after any change.')
    info={(row['content'],row['lang']):row for row in rows(E/'systems/translation-review.csv')}
    cases=[]
    for i,(key,pair) in enumerate(routes.items()):
        for lang,p in pair.items():
            t=info[key,lang]
            assert t['website_sha256']==site and t['path']==p and digest(W/p)==t['sha256']
        cases.append(dict(key=key,paths=pair,titles={l:info[key,l]['h1']for l in pair}))
    return dict(version=1,site=site,records=cases)

class Desk(Handler):
    def send_head(self):
        bits=urlsplit(self.path)
        files={'/_review/':('index.html','text/html; charset=utf-8'),'/_review/app.js':('app.js','text/javascript; charset=utf-8'),'/_review/style.css':('style.css','text/css; charset=utf-8')}
        if self.headers.get('Host')!='127.0.0.1:'+str(self.server.server_port)or bits.netloc or bits.scheme:
            self.send_error(400);return
        if not bits.path.startswith('/_review/'):return super().send_head()
        import io
        fmt='application/json; charset=utf-8'
        if bits.path in files:
            n,fmt=files[bits.path]
            data=(R/'review'/n).read_bytes()
        else:
            if bits.path=='/_review/routes.json':doc=self.server.info
            elif bits.path=='/_review/pair' and bits.query.isascii()and bits.query.isdigit()and len(bits.query)<=4 and int(bits.query)<len(routes):
                rec=self.server.info['records'][int(bits.query)]
                doc={l:transcript(path)for l,path in rec['paths'].items()}
            else:
                self.send_error(404);return
            data=json.dumps(doc,ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Content-Type',fmt)
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.end_headers()
        return io.BytesIO(data)

def desk(port=0):
    items=catalog()
    host=ThreadingHTTPServer(('127.0.0.1',port),partial(Desk,directory=str(W)))
    host.info=items
    return host

if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('--port',type=int,default=8787)
    with desk(cli.parse_args().port)as host:
        print('http://127.0.0.1:'+str(host.server_port)+'/_review/',flush=True)
        host.serve_forever()
