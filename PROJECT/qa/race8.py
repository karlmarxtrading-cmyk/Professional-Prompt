"""Observe the ready boundary for the click immediately following a native disclosure."""
from common import *
from playwright.sync_api import sync_playwright
start=now();v=stamp();results=[];errors=[]
with serving()as base,sync_playwright()as pw:
    b=pw.chromium.launch()
    for lang,width,theme in [('id',390,'dark'),('en',1366,'light')]:
        p=b.new_page(viewport=dict(width=width,height=900),has_touch=width<1000,reduced_motion='reduce',color_scheme=theme)
        p.on('pageerror',lambda exc:errors.append(str(exc)))
        p.add_init_script("""window.order8=[];for(const event of ['click','toggle','loadeddata','playing','error'])document.addEventListener(event,ev=>{
         const root=ev.target.closest?.('#proof-VID004C');if(!root)return;
         order8.push([performance.now(),ev.type,ev.target.tagName,!!root.querySelector('textarea'),!!root.querySelector('video')]);
        },true)""")
        for j in range(24):
            assert p.goto(base+routes['video'][lang]).ok
            p.locator('[data-select-set=latest]').press('Enter')
            study=p.locator('#proof-VID004C')
            assert not p.locator('.pf-screen video').count()
            study.locator('summary').first.press('Enter')
            study.locator('.pf-play').press('Enter')
            p.wait_for_timeout(260)
            state=study.evaluate("""el=>{const v=el.querySelector('video');return {open:el.open,setup:!!el.querySelector('textarea'),mounted:!!v,media_error:v?.error?.code,ready:v?.readyState,log:order8}}""")
            results.append(dict(lang=lang,width=width,case=j,**state))
            if not state['mounted']or not state.get('ready'):print(j,state,flush=True)
        p.close()
    b.close()
out=E/'release8'/('race-after.json'if 'after'in sys.argv else 'race-diagnostic.json')
dump(out,dict(website_sha256=v,start=start,completed=now(),errors=errors,results=results))
print(len(results),sum(not r['mounted'] for r in results))
assert not errors and all(r['mounted'] and not r.get('media_error')for r in results)
