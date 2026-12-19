"""Measure local keyboard activation to changed DOM and two animation frames. Not field INP."""
from validate import *
from playwright.sync_api import sync_playwright
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
routes=get(W/'data/routes.json');runs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for lang in ['id','en']:
  for width in [390,1280]:
   page=b.new_page(viewport={'width':width,'height':860});page.set_default_timeout(6000)
   channel=page.context.new_cdp_session(page);channel.send('Emulation.setCPUThrottlingRate',{'rate':4})
   for key,selector,target in [('VC01','[data-version=b] button','[data-version=b]'),('LABP03','[data-pro] button','[data-pro] pre')]:
    page.goto(base+routes[key][lang]);page.evaluate('document.fonts.ready')
    if key=='LABP03':page.locator('[data-pro] textarea').fill('{"seats":2}')
    button=page.locator(selector).first;button.focus()
    button.evaluate("""(el,selector)=>{const target=document.querySelector(selector);window.sample=null;el.addEventListener('keydown',e=>{let start=performance.now();const observer=new MutationObserver(()=>{observer.disconnect();let updated=performance.now()-start;requestAnimationFrame(()=>requestAnimationFrame(()=>window.sample={dom_ms:updated,two_frames_ms:performance.now()-start}))});observer.observe(target,{attributes:true,childList:true,subtree:true,characterData:true})},{capture:true,once:true})}""",target)
    button.press('Enter')
    for j in range(50):
     row=page.evaluate('window.sample')
     if row:break
     page.wait_for_timeout(80)
    assert row
    if key=='LABP03':assert page.locator(target).get_attribute('data-state')=='match'
    else:assert button.get_attribute('aria-expanded')=='true'
    runs.append(dict(route=key,lang=lang,width=width,**row))
   page.close()
 b.close()
s.shutdown();s.server_close()
dump(E/'performance/interaction.json',dict(timestamp=now,engine='Chromium',throttle='4x CPU',measurement='Local Enter keydown to first target DOM mutation and second frame callback. Single samples. Not field INP.',runs=runs))
print(runs)
