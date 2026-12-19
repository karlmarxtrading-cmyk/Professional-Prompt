"""Local Pages preflight and reversible root-switch rehearsal with no network outside loopback."""
from validate import *
from serve import Handler
from urllib.parse import urlsplit,urljoin,unquote
from urllib.request import urlopen,Request
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
import functools
C=E/'closure';web=tree(W);stamp=treeID(web)
assert stamp==get(E/'build_identity.json')['website_sha256']
headers=(W/'_headers').read_text().splitlines()
assert headers[0]=='/*'and all(len(h)<2000 for h in headers)
h={x.strip().split(': ',1)[0]:x.strip().split(': ',1)[1] for x in headers[1:]if x.strip()}
assert 'noindex' in h['X-Robots-Tag'] and h['X-Content-Type-Options']=='nosniff' and "object-src 'none'" in h['Content-Security-Policy'] and 'microphone=()' in h['Permissions-Policy']
assert 'Disallow: /' in (W/'robots.txt').read_text()
assert len(web)<=20000 and max((W/q).stat().st_size for q in web)<=25*1024**2
assert not any(x.startswith(('src/','tests/','evidence/','.git/','functions/')) or x.endswith(('.py','.ipynb','.env','.pem','.map'))for x in web)
routes=get(W/'data/routes.json');allhtml={q for route in routes.values()for q in route.values()}
assert len(allhtml)==1730 and allhtml=={f for f in web if f.endswith('.html')}
for f in allhtml:
 doc=(W/f).read_text(encoding='utf8')
 assert 'noindex' in doc and 'name="robots"' in doc
def clean(f):
 return '/'+(f[:-10] if f.endswith('index.html')else f[:-5]if f.endswith('.html')else f)
alias={clean(f):f for f in allhtml};assert len(alias)==len(allhtml)
from html.parser import HTMLParser
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('src','href','poster')and v:self.urls.append(v)
cases=[];bad=[]
for f in sorted(allhtml):
 doc=(W/f).read_text(encoding='utf8')
 parser=Links();parser.urls=[];parser.feed(doc);parser.close()
 for target in parser.urls:
  u=urlsplit(urljoin('http://127.0.0.1'+clean(f),target))
  if u.hostname!='127.0.0.1':continue
  t=unquote(u.path.lstrip('/'));canonical=t+'index.html' if not t or t.endswith('/') else t
  if u.path in alias:canonical=alias[u.path]
  if canonical not in web:bad.append([f,target,canonical])
  cases.append(canonical)
assert not bad,bad[:4]
class LocalPages(Handler):
 def end_headers(self):
  for k,v in h.items():self.send_header(k,v)
  from http.server import SimpleHTTPRequestHandler
  SimpleHTTPRequestHandler.end_headers(self)
 def send_head(self):
  q=urlsplit(self.path);k=q.path.lstrip('/')
  if k.endswith('.html') and k in allhtml:
   self.send_response(308);self.send_header('Location',clean(k)+('?' + q.query if q.query else ''));self.end_headers();return None
  if q.path in alias:self.path='/'+alias[q.path]
  if q.path in ('/_headers','/evidence/','/tests/','/src/','/.git/'):self.send_error(404);return None
  return super().send_head()
def preview(root):return ThreadingHTTPServer(('127.0.0.1',0),functools.partial(LocalPages,directory=str(root)))
api=preview(W);base='http://127.0.0.1:%s'%api.server_port
threading.Thread(target=api.serve_forever,daemon=True).start();visited=[];media=collections.Counter()
try:
 for f in sorted(allhtml):
  with urlopen(base+'/'+f+'?probe=study',timeout=20)as r:
   assert r.geturl()==base+clean(f)+'?probe=study' and r.status==200 and sha(r.read())==web[f]
   assert all(r.headers[k]==v for k,v in h.items())
   visited.append(dict(source=f,canonical=clean(f),sha256=web[f],status=r.status))
 for url in ['/src/build.py','/evidence/','/tests/','/_headers','/.git/','/unknown-url/','/en/not-found/']:
  try:urlopen(base+url);raise AssertionError(url)
  except HTTPError as e:assert e.code==404 and 'noindex'in e.headers['X-Robots-Tag']
 for item in rows(E/'media-rights.csv'):
  f=item['path'];kind=item['mime']
  with urlopen(Request(base+'/'+f,method='HEAD'),timeout=20)as r:
   got=r.headers.get_content_type()
   if f.endswith('.webp'):assert got=='image/webp'
   if f.endswith('.mp4'):assert got=='video/mp4'
   if f.endswith('.vtt'):assert got=='text/vtt'
   assert int(r.headers['Content-Length'])==int(item['bytes'])
   media[got]+=1
finally:api.shutdown();api.server_close()
table(C/'clean-urls.csv',visited)
# Rollback uses the already verified baseline archive, extracts only its public tree.
previous=R.parent/'Final/HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC3.zip'
assert digest(previous)=='fca7d05c9dd97e998587a805e69524ae598345a550683c27091d0197cd100179'
with tempfile.TemporaryDirectory(dir=R.parent)as tmp:
 with zipfile.ZipFile(previous)as z:
  prev=json.loads(z.read('evidence/final/website-hashes.json'))
  for f in prev:
   assert not any(x in ('','..','.')for x in f.split('/'))and '\\' not in f and ':' not in f
   z.extract('website/'+f,tmp)
 old=P(tmp)/'website';assert tree(old)==prev
 tests=[]
 for loc,index in [(W,web),(old,prev),(W,web)]:
  api=preview(loc);threading.Thread(target=api.serve_forever,daemon=True).start()
  try:
   for f in ['index.html','en/index.html','studio/image/index.html','css/academy.css']:
    with urlopen('http://127.0.0.1:%s/'%api.server_port+f)as response:assert sha(response.read())==index[f]
   tests.append(treeID(index))
  finally:api.shutdown();api.server_close()
assert tests[0]==tests[2]==stamp!=tests[1]
d=dict(website_sha256=stamp,utc=now,root='website/',canonical_pages=len(visited),relative_placements=len(cases),broken=bad,mime=media,files=len(web),max_bytes=max((W/f).stat().st_size for f in web),header_rules=h,blocked_private_probes=7,root_switch=tests,scope='Local compatibility harness, all HTML read over loopback through a redirect. No Cloudflare, DNS, TLS, cache, CDN, public endpoint or account verification.')
dump(C/'pages.json',d);print(len(visited),len(cases),media,tests)
