"""Paired local observations. Run against an unpacked site. No external traffic."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,time,statistics,datetime,threading,json,platform,hashlib
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'tests'))
from serve import server
W=Path(sys.argv[1]).resolve()
routes=json.loads((W/'data/routes.json').read_text(encoding='utf8'))
s=server(W);threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%s/'%s.server_port
stats=[];errors=[]
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch()
  selection=['methods'] if sys.argv[2].startswith('atlas-') else ['home','academy','library','find','image','prolabs','MC','MC10','MC16']
  for key in selection:
   if key not in routes:continue
   for width,lang in [(390,'id'),(1366,'en')]:
    attempts=[]
    for i in range(3):
     p=b.new_page(viewport={'width':width,'height':868},reduced_motion='reduce')
     p.on('request',lambda q:errors.append(q.url) if not q.url.startswith(base)else None)
     p.on('pageerror',lambda exc:errors.append(str(exc)))
     p.add_init_script("""window.reading={lcp:0,cls:0};new PerformanceObserver(l=>{for(let x of l.getEntries())reading.lcp=x.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(let x of l.getEntries())if(!x.hadRecentInput)reading.cls+=x.value}).observe({type:'layout-shift',buffered:true})""")
     assert p.goto(base+routes[key][lang]).status==200
     p.evaluate('document.fonts.ready');p.wait_for_timeout(780)
     a=p.evaluate("""()=>{const all=performance.getEntriesByType('resource'),n=performance.getEntriesByType('navigation')[0];return {...reading,dom:n.domContentLoadedEventEnd,transfer:all.reduce((v,r)=>v+r.transferSize,n.transferSize),requests:all.length+1,video:all.filter(r=>r.name.endsWith('.mp4')).length}}""")
     assert a['video']==0 and a['lcp']>0
     attempts.append(a);p.close()
    stats.append(dict(key=key,lang=lang,width=width,runs=attempts,median={k:statistics.median(t[k]for t in attempts) for k in attempts[0]}))
   print(key,stats[-1]['median'],flush=True)
  version=b.version;b.close()
finally:
 s.shutdown();s.server_close()
 out=R/('evidence/revision' if sys.argv[2].startswith('atlas-') else 'evidence/release')/('performance-'+sys.argv[2]+'.json')
 out.write_text(json.dumps(dict(runs=stats,paths={r['key']+'.'+r['lang']:hashlib.sha256((W/routes[r['key']][r['lang']]).read_bytes()).hexdigest()for r in stats},utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),chromium=locals().get('version'),system=platform.platform(),errors=errors,index=hashlib.sha256((W/'index.html').read_bytes()).hexdigest()),indent=1),encoding='utf8')
assert not errors
