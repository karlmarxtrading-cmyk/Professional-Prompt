from common import *
from checkpoints import checkpoints
from playwright.sync_api import sync_playwright
import re
B=E/'revision'
v=stamp(); items=checkpoints()
members=rows(Y/'source-members.csv')
log=[];screens=[];errors=[];bad=[];cases=[]
for k,(repo,path,title,prompt,answer)in items.items():
    match=[x for x in members if x['corpus']==repo and x['path'].split('/',1)[-1]==path]
    assert len(match)==1
    cases.append(dict(id=k,archive=repo,source=match[0]['path'],sha256=match[0]['sha256'],id_title=title[0],en_title=title[1],ID=routes['methods']['id']+'#check-'+k,EN=routes['methods']['en']+'#check-'+k,site=v))
assert len(cases)==21
table(B/'checkpoints.csv',cases)
with serving() as base,sync_playwright()as pw:
    for engine,rel in [('chromium',''),('webkit','webkit-2388/Playwright.exe'),('firefox','firefox-1572/firefox/firefox.exe')]:
        if engine!='chromium' and 'cross' not in sys.argv:continue
        exe=R.parent/'engines'/rel
        try:
            browser=getattr(pw,engine).launch(executable_path=str(exe) if exe.is_file() else None,timeout=15000)
            for l in ['id','en']:
                for width,theme in ([(320,'dark'),(390,'light'),(768,'dark'),(1366,'light')] if engine=='chromium'else [(390,'light'),(1366,'dark')]):
                    page=browser.new_page(viewport=dict(width=width,height=880),has_touch=width in (390,768),color_scheme=theme,reduced_motion='reduce')
                    page.set_default_timeout(8000)
                    page.on('pageerror',lambda x:errors.append(str(x)))
                    page.on('request',lambda r:errors.append(r.url)if not r.url.startswith((base,'blob:','data:'))else None)
                    assert page.goto(base+routes['methods'][l]+'#PA02').ok
                    page.evaluate('document.fonts.ready')
                    for k,(_,_,title,prompt,answer)in items.items():
                        panel=page.locator('#check-'+k)
                        assert panel.count()==1 and title[l=='en']in panel.locator('h3').text_content()
                        assert panel.locator(':scope > p').text_content()==prompt[l=='en']
                        summary=panel.locator('summary')
                        if width in (390,768):summary.tap()
                        else:summary.press('Enter')
                        actual=panel.locator('details p')
                        assert actual.is_visible() and actual.text_content()==answer[l=='en']
                        log.append([engine,l,width,theme,k])
                        if engine=='chromium' and ((l=='id'and k=='PA35'and width==320)or (l=='en' and k=='PA08'and width==1366)):
                            panel.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
                            page.screenshot(path=str(B/f'case-{l}.png'))
                    overflow=page.evaluate("""()=>Array.from(document.querySelectorAll('section[id^="check-"]')).filter(el=>el.scrollWidth>el.clientWidth+1).map(el=>el.id)""")
                    if overflow or page.evaluate('document.documentElement.scrollWidth>innerWidth+1'):errors.append([l,width,overflow])
                    if engine=='chromium':
                        page.evaluate(read(R/'tests/vendor/axe.min.js'))
                        issues=page.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return r.violations.map(v=>[v.id,v.impact,v.nodes.map(x=>x.target)])}""")
                        if issues:bad.append([l,width,issues])
                    screens.append([engine,l,width,theme])
                    page.close()
            p=browser.new_page(java_script_enabled=False)
            p.goto(base+routes['methods']['en']+'#check-PA35')
            p.locator('#check-PA35 summary').press('Enter')
            assert p.locator('#check-PA35 details p').is_visible()
            p.close();browser.close()
        except Exception as e:
            errors.append([engine,str(e)[:520]])
dump(B/('checks.json' if 'cross'in sys.argv else 'pilot.json'),dict(website_sha256=v,time=now(),count=len(log),views=screens,states=log,errors=errors,axe=bad))
print(len(log),len(screens),str(errors)[:460],str(bad)[:320])
assert not errors and not bad and len(log)==(336 if 'cross'in sys.argv else 168)
