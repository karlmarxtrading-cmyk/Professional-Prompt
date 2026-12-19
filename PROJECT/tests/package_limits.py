"""Local hosting-envelope comparison. No deployment, remote request or host selection."""
from validate import *
from urllib.request import urlopen,Request
from playwright.sync_api import sync_playwright
z=E/'recovery';z.mkdir(exist_ok=True)
basehash=tree(W)
m=[dict(path=f,bytes=(W/f).stat().st_size,sha256=x) for f,x in sorted(basehash.items())]
table(z/'deployment-files.csv',m)
highest=max(m,key=lambda x:x['bytes'])
total=sum(r['bytes'] for r in m)
profiles=[
 dict(profile='Cloudflare Pages Free, build output',url='https://developers.cloudflare.com/pages/platform/limits/',test='file count <= 20000, individual file <= 25 MiB',passed=len(m)<=20000 and highest['bytes']<=25*1024**2),
 dict(profile='GitHub Pages published site',url='https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits',test='published files total <= 1000000000 bytes (conservative for 1 GB)',passed=total<=10**9)]
assert all(p['passed']for p in profiles)
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
root='http://127.0.0.1:%d/'%s.server_port
files=[];traces=[];routes=get(W/'data/routes.json')
try:
 for n in m:
  f=n['path']
  if not f.endswith('.mp4'):continue
  with urlopen(root+f) as r:
   assert r.status==200 and r.headers.get_content_type()=='video/mp4' and sha(r.read())==n['sha256']
  checks=[]
  for start in [0,n['bytes']-127]:
   req=Request(root+f,headers={'Range':'bytes=%d-%d'%(start,start+126)})
   with urlopen(req) as r:
    data=r.read()
    assert r.status==206 and data==(W/f).read_bytes()[start:start+127]
    assert r.headers['Content-Range']=='bytes %d-%d/%d'%(start,start+126,n['bytes'])
    checks.append([r.status,r.headers['Content-Range'],sha(data)])
  files.append(dict(path=f,complete=200,ranges=checks))
 assert len(files)==76+6+8 and len([f for f in files if f['path'].startswith('edition4/')])==8 and len([f for f in files if f['path'].startswith('field/')])==6
 with sync_playwright() as pw:
  b=pw.chromium.launch()
  for lang,width,theme in [('id',390,'light'),('en',1280,'dark')]:
   for k in ['gallery','experiments','cinema','studio','video','V01','V37','D01','S002']:
    p=b.new_page(viewport={'width':width,'height':800},color_scheme=theme)
    requests=[];errors=[]
    p.on('request',lambda r: requests.append(r.url))
    p.on('pageerror',lambda e:errors.append(str(e)))
    assert p.goto(root+routes[k][lang],wait_until='networkidle').status==200
    p.evaluate('scrollTo(0,document.body.scrollHeight)')
    p.wait_for_timeout(220)
    meta=p.evaluate("""async()=>{const m=Array.from(document.querySelectorAll('video'));const out=[];
     for(const v of m){const i=new Image();i.src=v.poster;await i.decode();out.push([new URL(i.src).pathname,i.naturalWidth,v.preload,v.readyState]);}
     return {videos:out,lazy:document.querySelectorAll('img[loading=lazy]').length,images:document.images.length}}""")
    assert all(r.startswith(root)or r.startswith('data:') for r in requests) and not errors,(k,errors)
    assert not any('.mp4' in r for r in requests),k
    assert all(w>0 and preload=='none' and ready==0 for path,w,preload,ready in meta['videos'])
    if k.startswith('V'):assert len(meta['videos'])==2
    traces.append(dict(locale=lang,route=k,theme=theme,width=width,resources=[r.removeprefix(root) for r in requests if r.startswith(root)],preplay_mp4=0,**meta))
    p.close()
  b.close()
finally:s.shutdown();s.server_close()
dump(z/'limits.json',dict(website_sha256=treeID(basehash),timestamp=now,scope='website/ only, local output size comparison and loopback, no selected host. No TLS, live MIME, rewrite, bandwidth, billing or domain claim.',profiles=profiles,files=len(m),total_bytes=total,largest=highest,mp4=files,pages=traces))
print(len(m),total,highest['path'],highest['bytes'],len(files),len(traces))
