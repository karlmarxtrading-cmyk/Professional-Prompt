"""Re-measure every initial spacing candidate in its real scrolling context."""
from validate import *
from playwright.sync_api import sync_playwright
z=E/'parity';inputs=get(z/'controls.json');routes=get(W/'data/routes.json')
api=server();threading.Thread(target=api.serve_forever,daemon=True).start();states=[]
base='http://127.0.0.1:%s/'%api.server_port
try:
 with sync_playwright() as w:
  b=w.chromium.launch();p=b.new_page(reduced_motion='reduce',has_touch=True)
  for row in inputs['checks']:
   if not row['risks']:continue
   p.set_viewport_size(dict(width=row['width'],height=880))
   p.goto(base+routes[row['key']][row['lang']]);p.evaluate('document.fonts.ready')
   for a in row['risks']:
    if a['id']=='input.' and row['key']=='MC19':
     # Expand the answer, measure checkbox with the real clickable label and also tap it.
     l=p.get_by_role('checkbox',name=a['name'],exact=True,include_hidden=True).first
     p.eval_on_selector_all('.mc-section,.mc-qa','xs=>xs.forEach(e=>e.open=true)')
     l=p.get_by_role('checkbox',name=a['name'],exact=True).first
     l.tap()
     assert l.is_checked()
     l=l.locator('..')
    else:
     l=p.get_by_role('link',name=a['name'],exact=True).first
    l.tap(trial=True,timeout=4000)  # ensure deferred content is laid out before reading its box
    l.evaluate('e=>e.scrollIntoView({block:"center",behavior:"instant"})')
    p.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
    data=l.evaluate("""el=>{
     const rect=t=>t.getBoundingClientRect(),c=t=>[t.x+t.width/2,t.y+t.height/2],r=rect(el),[x,y]=c(r);
     const inside=el.contains(document.elementFromPoint(x,y))
     let neighbors=[]
     for(let f of document.querySelectorAll('a[href],button,summary,select,textarea,input:not([type=hidden])')){
      if(el==f||el.contains(f)||f.contains(el)||f.disabled||getComputedStyle(f).pointerEvents=='none')continue;
      let q=rect(f),[u,v]=c(q)
      if(!q.width||!q.height||q.bottom<0||q.top>=innerHeight||getComputedStyle(f).visibility==='hidden')continue
      if(!f.contains(document.elementFromPoint(u,v)))continue
      let d=Math.hypot(Math.max(0,Math.abs(u-x)-q.width/2),Math.max(0,Math.abs(v-y)-q.height/2));
      if(d<40)neighbors.push({label:(f.textContent||f.ariaLabel||f.id).trim().slice(0,48),distance:d,center_distance:Math.hypot(u-x,v-y),overlap:d<12||((q.width<24||q.height<24)&&Math.hypot(u-x,v-y)<24)})
     }
     return {inside,neighbors,tag:el.parentElement.tagName,width:r.width,height:r.height,href:el.getAttribute('href'),ok:inside&&neighbors.every(n=>!n.overlap)}
    }""")
    l.tap(trial=True,timeout=4000)
    states.append(dict(key=row['key'],lang=row['lang'],name=a['name'],**data))
  b.close()
finally:api.shutdown();api.server_close()
assert len(states)==inputs['totals']['risks']
dump(z/'touch.json',dict(website_sha256=treeID(tree(W)),time=now,states=states))
print(len(states),sum(v['ok']for v in states),states[0],states[-1])

assert all(r['ok'] and min(r['width'],r['height'])>0 for r in states),[x for x in states if not x['ok']]
