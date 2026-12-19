"""Compare identifiers with the frozen supply and record first requests and focus order."""
from validate import *
import html
from playwright.sync_api import sync_playwright
def historic_anchors(frozen):
 def anchors(p):return set(html.unescape(k) for k in re.findall(r'\sid="([^"]+)"',p.read_text(encoding='utf-8')))
 result=[]
 for row in rows(A/'BASELINE_ROUTE_LOCK.csv'):
  before=frozen/row['path'];after=R/row['path']
  assert digest(before)==row['sha256']
  a,b=anchors(before),anchors(after)
  result.append(dict(path=row['path'],old=len(a),retained=len(a&b),lost=sorted(a-b)))
 dump(F/'anchors.json',result)
 print('Lost IDs',sum(len(x['lost']) for x in result),[x for x in result if x['lost']][:3],flush=True)
def sampling():
 s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
 routes=get(W/'data/routes.json');base='http://127.0.0.1:%d/'%s.server_port;logs=[];network=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch()
  for lang in ('id','en'):
   for width in (390,1280):
    p=b.new_page(viewport={'width':width,'height':820},color_scheme='dark' if width==390 else 'light');p.set_default_timeout(4000)
    events=[]
    p.on('request',lambda u:events.append(u.url.removeprefix(base)))
    for k in ['web','image','collection','video']:
     events.clear();p.goto(base+routes[k][lang]);p.evaluate('document.fonts.ready');p.wait_for_timeout(260)
     first=list(events);events.clear()
     if k=='video':
      p.locator('.play').press('Enter')
      for _ in range(50):
       if p.evaluate('document.querySelector("video").currentTime>0.2'):break
       p.wait_for_timeout(100)
      print(lang,width,events,p.evaluate('document.querySelector("video").currentTime'),flush=True)
     network.append(dict(key=k,width=width,lang=lang,initial=first,after_play=list(events),images=p.locator('img').evaluate_all("a=>a.map(i=>[i.getAttribute('src'),i.loading,i.complete])"),passed=not any('.mp4' in t for t in first) and (k!='video' or any('.mp4' in t for t in events))))
    p.close()
   for k in get(W/'data/pro/projects.json'):
    p=b.new_page(viewport={'width':320,'height':720},reduced_motion='reduce')
    p.goto(base+routes[k][lang]);p.evaluate('document.fonts.ready')
    count=p.evaluate("""()=>{const el=[...document.querySelectorAll('[data-version=b] :is(a[href],select,button,textarea,input)')].filter(e=>e.getClientRects().length&&!e.disabled&&e.tabIndex>=0);el.forEach((e,i)=>e.dataset.testkey=String(i));return el.length}""")
    focused=set();visible=set();over=p.evaluate('document.documentElement.scrollWidth-innerWidth')
    for j in range(count+80):
     p.keyboard.press('Tab')
     x=p.evaluate("""()=>{let a=document.activeElement,s=getComputedStyle(a);return [a.dataset.testkey,parseFloat(s.outlineWidth)>0&&s.outlineStyle!=='none'||s.boxShadow!=='none']}""")
     if x[0] is not None:
      focused.add(x[0])
      if x[1]:visible.add(x[0])
     if len(focused)==count:break
    logs.append(dict(key=k,lang=lang,width=320,enabled=count,tabbed=len(focused),focus_css=len(visible),overflow=over,passed=count>0 and len(focused)==count==len(visible) and over<=0))
    p.close()
  b.close()
 s.shutdown();s.server_close()
 dump(F/'focus-projects.json',logs);dump(E/'performance/requests.json',network)
 print('Focus exceptions', [q for q in logs if not q['passed']][:5],'Network exceptions',sum(not q['passed'] for q in network))
if __name__=='__main__':
 if len(sys.argv)>1:historic_anchors(P(sys.argv[1]))
 sampling()


