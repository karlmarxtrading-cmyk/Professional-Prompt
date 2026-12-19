"""Accessible-name inventory and geometry observations, with unresolved candidates retained."""
from validate import *
from playwright.sync_api import sync_playwright
z=E/'parity';z.mkdir(exist_ok=True)
routes=get(W/'data/routes.json')
keys=[k for k in routes if not re.search(r'\d|^rec:',k) or k.startswith(('VC','PA','LABP','MC'))]
keys+=['rec:P098','rec:B01','rec:GM099','lesson:01','lesson:23','S002','V01','D01','G84','IMG002','404']
keys=[k for k in dict.fromkeys(keys)if k in routes]
sniff=r"""()=>{
const all=(q)=>Array.from(document.querySelectorAll(q)),rect=e=>e.getBoundingClientRect(),on=e=>rect(e).width&&rect(e).height&&getComputedStyle(e).visibility!=='hidden'&&e.getClientRects().length
const locate=e=>e.id?'#'+e.id:e.localName+'.'+e.className.toString().replaceAll(' ','.').slice(0,60)
let controls=all('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex="0"]').filter(e=>on(e)&&!e.disabled)
const targets=controls.map(e=>{
 let a=e.closest('label')||(e.labels&&e.labels[0]),q=rect(e),r=a&&on(a)&&rect(a).width*rect(a).height>q.width*q.height?rect(a):q;
 let name=e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.getAttribute('title')||a?.textContent||e.textContent||e.querySelector('img')?.alt||''
 let inline=e.matches('a')&&['P','DD','LI','TD','SMALL','FIGCAPTION'].includes(e.parentElement.tagName)&&getComputedStyle(e).display=='inline'
 return {id:locate(e),name:name.trim().replace(/\s+/g,' ').slice(0,70),w:r.width,h:r.height,cx:r.x+r.width/2,cy:r.y+r.height/2,inline,tag:e.localName}
});
const small=t=>t.w<23.99||t.h<23.99, actionable=t=>['a','button','summary','input','textarea','select'].includes(t.tag)
let risks=targets.filter(t=>small(t)&&!t.inline&&actionable(t)&&targets.some(u=>u!==t&&actionable(u)&&
 (small(u)?Math.hypot(u.cx-t.cx,u.cy-t.cy)<23.99:Math.hypot(Math.max(Math.abs(u.cx-t.cx)-u.w/2,0),Math.max(Math.abs(u.cy-t.cy)-u.h/2,0))<11.99)))
let names=targets.filter(t=>!t.name&&actionable(t))
let buttons=Object.fromEntries([...new Set(controls.filter(e=>e.matches('button')).map(e=>[locate(e),e.getAttributeNames().filter(k=>k.startsWith('data-')).join('+')].join('|')))].map(t=>[t,true]))
let absent=all('img').filter(i=>!i.hasAttribute('alt')).map(locate),unlabeled=all('svg').filter(e=>e.getAttribute('aria-hidden')!=='true'&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.querySelector('title')).map(locate);
let tables=all('table'),noHeader=tables.filter(e=>!e.querySelector('th')).length,live=all('[role=status],[aria-live]').length;
return {targets:targets.length,risks,names,buttons,absent,unlabeled,tables:tables.length,noHeader,live,positiveTabs:all('[tabindex]').filter(e=>e.tabIndex>0).map(locate),motion:document.getAnimations().filter(a=>a.playState=='running'&&a.effect?.getTiming()?.duration>100).length,scroll:document.documentElement.scrollWidth-innerWidth};
}"""
api=server();threading.Thread(target=api.serve_forever,daemon=True).start()
origin='http://127.0.0.1:%s/'%api.server_port;found=[];errors=[];buttons=collections.Counter()
try:
 with sync_playwright()as w:
  b=w.chromium.launch()
  for lang,width in [('id',320),('en',1280)]:
   p=b.new_page(viewport=dict(width=width,height=920),reduced_motion='reduce',color_scheme='dark' if lang=='id' else 'light')
   p.on('pageerror',lambda x:errors.append([k,str(x)]))
   p.on('request',lambda x:errors.append([k,x.url]) if not x.url.startswith((origin,'data:','blob:')) else None)
   for k in keys:
    p.goto(origin+routes[k][lang],wait_until='domcontentloaded');p.evaluate('document.fonts.ready')
    data=p.evaluate(sniff);buttons.update(data.pop('buttons').keys())
    found.append(dict(key=k,lang=lang,width=width,**data))
   p.close()
  b.close()
finally:api.shutdown();api.server_close()
sums={f:sum(len(r[f]) if isinstance(r[f],list)else r[f] for r in found)for f in ['targets','risks','names','absent','unlabeled','tables','noHeader','live','positiveTabs','motion']}
sums['overflow']=sum(r['scroll']>1 for r in found);sums['pages']=len(found)
dump(z/'controls.json',dict(website_sha256=treeID(tree(W)),time=now,checks=found,errors=errors,control_signatures=buttons,totals=sums))
print(sums,errors[:2]);print(collections.Counter(e['id'] for row in found for e in row['risks']).most_common(10))
assert not errors and len(found)==len(keys)*2
