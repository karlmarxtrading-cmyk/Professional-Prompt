"""Expand every section and check reflow, labels, rails and accessibility with the local axe bundle."""
from common import *
from playwright.sync_api import sync_playwright

quick='quick' in sys.argv
report='first-readability' if quick else 'readability'
checks=[];issues=[];counts=collections.Counter()
axe=read(R/'tests/vendor/axe.min.js')
version=stamp()
try:
 with serving()as root,sync_playwright()as pw:
  browser=pw.chromium.launch()
  for width,langs,theme,scan in ([(320,['id'],'dark',True)] if quick else [(320,['id','en'],'light',False),(390,['id','en'],'dark',True),(768,['en','id'],'light',False),(1366,['id','en'],'light',True),(1280,['id','en'],'dark',False)]):
   for lang in langs:
    p=browser.new_page(viewport={'width':width,'height':840},color_scheme=theme,reduced_motion='reduce')
    p.on('pageerror',lambda exc:issues.append(str(exc)))
    p.on('request',lambda req:issues.append(req.url) if not req.url.startswith(root) or '.mp4' in req.url else None)
    for i in range(21):
     k='MC' if not i else f'MC{i:02}'
     res=p.goto(root+routes[k][lang]);assert res.status==200
     p.evaluate('document.fonts.ready')
     p.evaluate("document.querySelectorAll('main details').forEach(d=>d.open=true)")
     p.evaluate('()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)))')
     q=p.evaluate("""()=>{
       const a=s=>Array.from(document.querySelectorAll(s));
       return {width:document.documentElement.scrollWidth,lang:document.documentElement.lang,
       split:a('.mc-qa summary>b,.mc-gate summary>b').filter(el=>el.offsetHeight>parseFloat(getComputedStyle(el).lineHeight)+5).length,
       controls:a('main button,main select,main input').length,
       small:a('main button, main input:not([type=checkbox]), main select, main summary').filter(x=>x.clientHeight<24).map(el=>el.outerHTML.slice(0,85)),
       tables:a('main table').length,blocks:a('main pre').length,
       overflow:a('main article,main .mc-section,main .mc-code pre').filter(e=>e.scrollWidth>e.clientWidth+2).map(x=>x.id||x.className)}
     }""")
     bad=[]
     if scan:
      p.evaluate(axe)
      bad=p.evaluate("""async()=>{let out=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return out.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,items:v.nodes.slice(0,3).map(n=>[n.target,n.failureSummary])}))}""")
      counts['axe']+=1
     issue=bool(bad or q['lang']!=lang or q['width']>width or q['small'] or q['overflow'] or q['split'])
     record=dict(page=k,lang=lang,width=width,theme=theme,scan=scan,result=q,violations=bad)
     if issue:
      issues.append(record)
      print(k,width,q['width'],q['split'],q['small'][:1],q['overflow'][:1],[s['id'] for s in bad],flush=True)
     checks.append(record)
    print(width,lang,len(checks),len(issues),flush=True);p.close()
  browser.close()
finally:
 dump(Y/(report+'.json'),dict(website_sha256=version,utc=now(),checks=checks,errors=issues,counts=counts))
assert not issues and len(checks)==(21 if quick else 210)
