"""Exercise actual native controls and language switching. No credit for simulated answers."""
from common import *
from playwright.sync_api import sync_playwright
from fieldwork import collection
from urllib.parse import urljoin
data=collection()
out=E/'release7'
errors=[]; tests=[];changes=[];audits=[];static=[];images=[]
v=stamp()
axe=read(R/'tests/vendor/axe.min.js')
pilot='pilot'in sys.argv
engines=['chromium'] if pilot else ['chromium','firefox','webkit']
items=[('PA20',data['PA20']),('PA35',data['PA35'])]if pilot else list(data.items())
with serving()as base,sync_playwright()as pw:
    for engine in engines:
        exe={'webkit':'webkit-2388/Playwright.exe','firefox':'firefox-1572/firefox/firefox.exe'}.get(engine)
        override=(R.parent/'engines'/exe)if exe else None
        b=getattr(pw,engine).launch(executable_path=str(override)if override and override.exists()else None)
        for w,theme in ((320,'dark'),(768,'light'),(1366,'dark'),(390,'light')) if engine=='chromium' else ((390,'dark'),(1366,'light')):
            for lang in ['id','en']:
                page=b.new_page(viewport={'width':w,'height':850},has_touch=w<1050,color_scheme=theme,reduced_motion='reduce')
                page.set_default_timeout(18000)
                page.on('request',lambda r:errors.append(r.url)if not r.url.startswith((base,'blob:','data:'))or '.mp4'in r.url else None)
                page.on('pageerror',lambda e:errors.append(str(e)))
                page.on('console',lambda m:errors.append(m.text[:120]) if m.type=='error'else None)
                for k,cases in items:
                    assert page.goto(base+routes[k][lang]).ok
                    page.evaluate('document.fonts.ready')
                    assert page.locator('.fieldwork-case').count()==len(cases)
                    for case in cases:
                        key=case['key'];title,q,a=case[lang]
                        el=page.locator('#'+key)
                        control=el.locator(':scope > summary')
                        assert control.text_content()==title
                        detail=el.locator('details')
                        assert not detail.is_visible()
                        def hit(btn):
                            if w<1050:btn.tap()
                            else:btn.press('Enter')
                        hit(control)
                        assert el.locator(':scope > p').inner_text()==q
                        reveal=detail.locator('summary')
                        assert not detail.locator('p').is_visible()
                        hit(reveal)
                        detail.locator('p').wait_for(state='visible')
                        assert detail.locator('p').inner_text()==a and case['credit']==detail.locator('bdi').inner_text()
                        assert el.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),(k,w,key,lang)
                        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
                        if engine=='chromium'and (w,k,key,lang)in ((320,'PA20','fieldwork-A02','id'),(1366,'PA35','fieldwork-G12','en'),(390,'PA20','fieldwork-B10','en'),(768,'PA35','fieldwork-G12','id')):
                            el.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
                            name=f'exercise-{w}-{lang}.png'
                            page.screenshot(path=str(out/name));images.append(name)
                        if engine=='chromium'and (w==320 or (w==1366 and k in ('PA20','PA35'))):
                            if not page.evaluate('Boolean(window.axe)'):page.evaluate(axe)
                            violations=page.evaluate("""async sel=>{
                              const r=await axe.run(document.querySelector(sel),{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})
                              return r.violations.map(v=>[v.id,v.impact,v.nodes.map(n=>n.target)])
                            }""",'#'+key)
                            audits.append([w,k,key,lang,violations])
                        hit(reveal)
                        if w>=1050:assert reveal.evaluate('e=>e===document.activeElement')
                        hit(control)
                        assert not detail.is_visible()
                        tests.append([engine,w,theme,lang,k,key])
                if engine=='chromium' and w==390:
                    other='id'if lang=='en'else 'en'
                    for k,cases in items:
                        for case in cases:
                            key=case['key'];hash_='#'+key
                            page.goto(base+routes[k][lang]+'?review=1'+hash_)
                            a=page.locator('a[data-locale="'+other+'"]')
                            expect=base+routes[k][other]+'?review=1'+hash_
                            assert a.evaluate('a=>a.href')==expect
                            a.click()
                            page.wait_for_url(expect)
                            assert page.locator(hash_+' > summary').text_content()==case[other][0]
                            changes.append([k,lang,key,other])
                page.close()
                print(engine,w,lang,len(tests),flush=True)
        spare=b.new_page(java_script_enabled=False)
        for lang in ('id','en'):
            spare.goto(base+routes['PA20'][lang])
            first=spare.locator('.fieldwork-case').first
            first.locator(':scope>summary').press('Enter')
            first.locator('details summary').press('Space')
            assert first.locator('details p').is_visible()
            static.append([engine,lang])
        spare.close();b.close()
dump(out/('fieldwork-pilot.json'if pilot else 'fieldwork.json'),dict(website_sha256=v,utc=now(),tests=tests,changes=changes,checks=audits,screenshots=images,errors=errors,without_js=static))
print('states',len(tests),'switches',len(changes),'axe',len(audits),'failures',[r for r in audits if r[-1]][:2],errors[:1])
assert not errors and not any(r[-1] for r in audits)
if not pilot:assert len(tests)==47*16 and len(changes)==94 and len(static)==6
