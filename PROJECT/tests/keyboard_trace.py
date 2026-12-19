"""Traverse expanded reading surfaces using actual Tab events. Observations, no automatic certification."""
from validate import *
from playwright.sync_api import sync_playwright
z=E/'parity';inputs=get(z/'controls.json');routes=get(W/'data/routes.json')
api=server();threading.Thread(target=api.serve_forever,daemon=True).start();states=[];errors=[]
base='http://127.0.0.1:%d/'%api.server_port
init=r"""()=>{
for (const e of document.querySelectorAll('details:not(.pf-piece)'))e.open=true
const targets=Array.from(document.querySelectorAll('a[href],button,input,select,textarea,summary,audio[controls],video[controls],[tabindex="0"]')).filter(e=>{
 const s=getComputedStyle(e),r=e.getBoundingClientRect()
 return !e.disabled && !e.closest('[hidden],[inert]') && e.tabIndex>=0 && r.width*r.height>0 && s.visibility!=='hidden' && (!e.matches('input[type=radio]')||e.checked||e===document.querySelector('input[type=radio][name="'+e.name+'"]')&&!document.querySelector('input[type=radio][name="'+e.name+'"]:checked'))
})
const named=e=>e.localName+' '+(e.id||e.className||e.getAttribute('aria-label')||e.textContent.trim().slice(0,35))
const reached=new Set(),focus=new Set()
const outlined=e=>{if(!e)return false;const s=getComputedStyle(e);return s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0&&s.outlineColor!=='transparent'||s.boxShadow!=='none'}
document.addEventListener('focusin',event=>{
 const el=event.target
 if(!targets.includes(el))return
 reached.add(el)
 if(outlined(el)||el.matches('input')&&outlined(el.nextElementSibling))focus.add(el)
},true)
window.__inspectTrace=()=>({count:targets.length,reached:reached.size,unseen:targets.filter(e=>!reached.has(e)).map(named),unconfirmed:[...reached].filter(e=>!focus.has(e)).map(named)})
return targets.length
}"""
try:
 with sync_playwright()as w:
  b=w.chromium.launch()
  for lang in ['id','en']:
   p=b.new_page(viewport={'width':390 if lang=='id' else 1280,'height':880},reduced_motion='reduce')
   p.on('pageerror',lambda e:errors.append(str(e)))
   for i,row in enumerate([t for t in inputs['checks']if t['lang']==lang]):
    k=row['key'];p.goto(base+routes[k][lang]);p.evaluate('document.fonts.ready')
    def await_ready(expression):
     from time import monotonic
     until=monotonic()+20
     while not p.evaluate('Boolean('+expression+')'):
      if monotonic()>until:raise AssertionError((k,lang,'index not ready'))
      p.wait_for_timeout(80)
    if k=='library':await_ready("document.getElementById('results-count').textContent.includes('444') && document.querySelector('#results button[data-cardcopy]') && document.querySelector('#results-count').textContent.includes('/')")
    if k=='find':await_ready("document.getElementById('global-count').textContent.includes('/') && document.querySelectorAll('#global-results a').length>=24")
    if k in ('image','video'):
     # The enhanced gallery is exclusive. Exercise every detail separately in portfolio_test.py.
     p.locator('.pf-piece').first.evaluate('e=>e.open=true')
     p.locator('.pf-piece textarea').first.wait_for(state='attached')
     p.wait_for_timeout(150)
    n=p.evaluate(init)
    for j in range(n+13):
     p.keyboard.press('Tab')
     if j>=n-1 and (j==n-1 or (j-n)%4==0) and p.evaluate('window.__inspectTrace().reached')==n:break
    states.append(dict(key=k,lang=lang,**p.evaluate('window.__inspectTrace()')))
    if len(states)%40==0:print(len(states),flush=True)
   p.close()
  b.close()
finally:api.shutdown();api.server_close()
dump(z/'keyboard.json',dict(website_sha256=treeID(tree(W)),time=now,states=states,errors=errors))
print(len(states),[sum(r[c]for r in states)for c in ['count','reached']],collections.Counter(x for r in states for x in r['unseen']).most_common(4),collections.Counter(x for r in states for x in r['unconfirmed']).most_common(4))
assert len(states)==len(inputs['checks']) and not errors
