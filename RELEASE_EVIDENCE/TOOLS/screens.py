from browser import *
from PIL import Image
errs=[];stats=[];ax={}
axe=P('audit-libs/node_modules/axe-core/axe.min.js').read_text('utf8')
keys=['home','MC','MC10','find']+(['SX','SX-M01','SX-G'] if phase!='BASELINE' else [])
with browser() as (b,url):
 for w,h,l in [(390,844,'id'),(1440,900,'en')]:
  p=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce')
  audit(p,errs)
  for k in keys:
   path=common.routes[k][l]
   assert p.goto(url+path).ok
   if k=='find':
    p.wait_for_selector('#global-results a')
    p.fill('#global-query','A25');p.wait_for_timeout(400)
   if k=='home':p.locator('#vc-invite').scroll_into_view_if_needed()
   p.evaluate('document.fonts.ready')
   name=k+'-'+l
   p.screenshot(path=out/(name+'.png'))
   stats.append([path,w,p.locator('h1').first.inner_text(),p.evaluate('document.documentElement.scrollWidth'),p.locator('#global-count').all_text_contents()])
   if k in ['MC','SX','SX-M01','SX-G','home']:
    p.evaluate(axe)
    ax[name]=p.evaluate("""async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.impact,v.nodes.map(x=>[x.target,x.failureSummary]).slice(0,6)])""")
   write(out/'screens.json',dict(time=now(),browser=b.version,stats=stats,axe=ax,errors=errs))
  p.close()
sheet=Image.new('RGB',(880,400*len(keys)),'#ddd')
for i,k in enumerate(keys):
 for l,x in [('id',0),('en',200)]:
  im=Image.open(out/(k+'-'+l+'.png'));im.thumbnail((680,398));sheet.paste(im,(x,i*400))
sheet.save(out/'contact.jpg',quality=86)
print(stats,errs)
