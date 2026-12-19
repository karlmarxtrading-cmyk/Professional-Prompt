from browser import *
from statistics import median
import random
runs=[];errors=[];rng=random.Random(20261217)
with browser()as (b,cand),common.serving(B/'website')as base:
 for k in ['MC10','home']:
  pages={}
  for ph,u in [('CANDIDATE',cand),('BASELINE',base)]:
   p=b.new_page(viewport=dict(width=390,height=844),has_touch=True,reduced_motion='reduce')
   audit(p,errors);p.set_default_timeout(15000)
   p.add_init_script("""window.lcps=[];new PerformanceObserver(xs=>{for(const e of xs.getEntries())lcps.push([e.startTime,e.element?.tagName,e.size,e.element?.textContent.slice(0,24)])}).observe({type:'largest-contentful-paint',buffered:true})""")
   pages[ph]=(p,u+common.routes[k]['id'])
  for i in range(17):
   order=list(pages);rng.shuffle(order)
   for ph in order:
    p,u=pages[ph];p.goto('about:blank');assert p.goto(u).ok
    p.evaluate('document.fonts.ready');p.wait_for_timeout(540)
    for j in range(15):
     if p.evaluate('window.lcps.length'):break
     p.wait_for_timeout(100)
    r=p.evaluate("""()=>({lcps,paint:performance.getEntriesByType('paint').map(r=>r.startTime),dom:performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd,transfer:performance.getEntriesByType('resource').reduce((s,e)=>s+e.transferSize,0)})""")
    assert r['lcps'],r
    if k=='home':
     t=p.evaluate("Date.now()")
     with p.expect_navigation(wait_until='load'):p.evaluate("document.querySelector('[data-locale]:not([aria-current])').click()")
     r['switch']=p.evaluate("Date.now()")-t
    runs.append(dict(phase=ph,page=k,run=i,at=now(),viewport='390x844 id touch',lcp=r['lcps'][-1][0],**r))
    write(E/'stability.json',dict(version=b.version,runs=runs,errors=errors))
  for ph in pages:
   pages[ph][0].close()
   vals=[r for r in runs if r['phase']==ph and r['page']==k and r['run']]
   print(ph,k,median(v['lcp'] for v in vals),median(v.get('switch',0) for v in vals),median(v['dom'] for v in vals),[v['lcp']for v in vals],flush=True)
assert not errors

