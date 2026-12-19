"""Follow the exact selectors axe could not measure when scrolled under the header."""
from validate import *
from playwright.sync_api import sync_playwright
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
routes=get(W/'data/routes.json');axe=(R/'tests/vendor/axe.min.js').read_text(encoding='utf8')
log=[]
def rgb(v):
 c=[float(x) for x in re.findall(r'(?:\d+\.?\d*|\.\d+)',v)]
 assert len(c)==3 or c[3]==1,v
 return c[:3]
def lum(values):
 vals=[x/255 for x in values];ln=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals];return sum(i*j for i,j in zip(ln,[.2126,.7152,.0722]))
def ratio(a,b):
 x,y=sorted([lum(rgb(a)),lum(rgb(b))]);return (y+.05)/(x+.05)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  for a in get(E/'learners/results.json')['accessibility']:
   key=a['key'];lang=a['language'];theme=a['theme']
   p=browser.new_page(viewport={'width':1240 if theme=='light' else 320,'height':900},color_scheme=theme,reduced_motion='reduce')
   p.set_default_timeout(3500);p.goto(base+routes[key][lang]);p.evaluate('document.fonts.ready')
   if key.startswith('LAB'):
    z=p.locator('[data-pro]');z.locator('select').first.select_option('3' if key=='LABP04' else '1')
    if key=='LABP04':z.locator('select').nth(1).select_option('3')
    else:z.locator('input').fill('/')
    z.locator('button').first.press('Enter')
   test=p.locator('[data-pair]')
   test.locator('summary').first.press('Enter');test.locator('summary').last.press('Enter')
   if p.locator('[data-exercises]').count():p.locator('[data-exercises] summary').first.press('Enter')
   p.evaluate(axe)
   for rule,items in a['review']:
    assert rule=='color-contrast'
    for target,reason in items:
     assert len(target)==1
     item=p.locator(target[0])
     for j in range(item.count()):
      one=item.nth(j)
      if not one.is_visible():continue
      one.evaluate('el=>el.scrollIntoView({block:"center",behavior:"instant"})')
      observation=one.evaluate("""async el=>{
        await new Promise(r=>requestAnimationFrame(r));
        const cs=getComputedStyle(el),r=el.getBoundingClientRect(),head=document.querySelector('.site-header').getBoundingClientRect();
        let bg=el;while(bg.parentElement&&getComputedStyle(bg).backgroundColor==='rgba(0, 0, 0, 0)')bg=bg.parentElement;
        const result=await axe.run(el,{runOnly:{type:'rule',values:['color-contrast']}});
        return {text:el.innerText.slice(0,120),fg:cs.color,bg:getComputedStyle(bg).backgroundColor,top:r.top,bottom:r.bottom,headerBottom:head.bottom,axePasses:result.passes.map(x=>x.id),axeIncomplete:result.incomplete.map(x=>x.id),axeViolations:result.violations.map(x=>x.id)}
      }""")
      contrast=ratio(observation['fg'],observation['bg'])
      passed=contrast>=4.5 and observation['top']>observation['headerBottom'] and observation['bottom']<=900 and not observation['axeViolations'] and 'color-contrast' in observation['axePasses'] and not observation['axeIncomplete']
      log.append(dict(key=key,lang=lang,theme=theme,selector=target[0],reason=reason,reading_position=observation,contrast=round(contrast,3),passed=passed))
   p.close()
  browser.close()
finally:
 dump(E/'learners/contrast-followup.json',dict(when=now,log=log))
 s.shutdown();s.server_close()
print(len(log),min(x['contrast'] for x in log),[r for r in log if not r['passed']][:2])
assert len(log)>=30 and all(x['passed'] for x in log)
