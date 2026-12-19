from browser import *
from PIL import Image
errs=[];items=[];ax={};screens=[]
axe=(root/'tests/vendor/axe.min.js').read_text('utf8')
with browser() as (b,u):
 for l,w in [('id',320),('en',390),('id',768),('en',1024),('id',1440)]:
  p=b.new_page(viewport=dict(width=w,height=820),color_scheme='dark'if w in (320,1024)else'light',reduced_motion='reduce')
  audit(p,errs)
  for k in ['SX','SX-start','SX-examples','SX-G']:
   assert p.goto(u+common.routes[k][l]).ok
   path=p.url.split(u)[1]
   if k=='SX' and w<500:
    p.focus('button.menu-toggle');p.keyboard.press('Enter');assert p.get_attribute('.menu-toggle','aria-expanded')=='true'
    p.keyboard.press('Escape');assert p.get_attribute('.menu-toggle','aria-expanded')=='false'
   if k=='SX-start':
    p.keyboard.press('Tab');p.keyboard.press('Enter')
    p.focus('.mc-nav summary');p.keyboard.press('Enter');p.keyboard.press('Tab')
    assert p.evaluate("document.activeElement.matches('.mc-nav a')")
    p.keyboard.press('Enter')
    p.focus('header.mc-heading [href="#practice"]');p.keyboard.press('Enter');p.keyboard.press('Tab')
    p.wait_for_timeout(120)
    info=p.evaluate("""()=>{const a=document.activeElement,r=a.getBoundingClientRect(),s=getComputedStyle(a);return [a.tagName,r.y,r.width,r.height,s.outlineStyle,s.outlineWidth,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)?.closest('summary')===a]}""")
    if info[0]=='SUMMARY':p.keyboard.press('Enter')
    p.wait_for_timeout(100)
   else:info=[]
   if k=='SX-G':p.goto(p.url+'#G33');p.wait_for_timeout(140)
   if k=='SX-examples':p.locator('#s2179').scroll_into_view_if_needed()
   if k=='SX':p.fill('#sx-q','A25');p.wait_for_timeout(200);p.focus('#sx-clear')
   if w in (320,1024):
    name='kb-'+str(w)+'-'+k+'.png'
    p.screenshot(path=out/name);screens.append(name)
    p.evaluate(axe)
    ax[name]=p.evaluate("""async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.impact,v.nodes.map(x=>[x.target,x.failureSummary]).slice(0,2)])""")
   result=p.evaluate("""()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,reduced:matchMedia('(prefers-reduced-motion:reduce)').matches,controls:[...document.querySelectorAll('main button,main summary,main .btn,main input')].filter(n=>n.offsetWidth).map(n=>[n.tagName,n.offsetWidth,n.offsetHeight]),scrolls:[...document.querySelectorAll('.mc-scroll,pre')].map(n=>[n.tabIndex,n.clientWidth,n.scrollWidth])})""")
   p.evaluate("document.documentElement.style.fontSize='200%'");p.wait_for_timeout(70)
   result['double_font_width']=p.evaluate("document.documentElement.scrollWidth")
   items.append([path,w,info,result]);print(k,w,info,result['scroll'],result['double_font_width'],flush=True)
   write(out/'keyboard.json',dict(at=now(),runs=items,axe=ax,errors=errs))
  p.close()
sheet=Image.new('RGB',(700,360*4),'#eee')
for i,s in enumerate(screens):
 im=Image.open(out/s);im.thumbnail((520,355));sheet.paste(im,((i//4)*164,i%4*360))
sheet.save(out/'keyboard.jpg',quality=90)
print(ax,errs)

