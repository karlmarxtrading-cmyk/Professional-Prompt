"""Regression cases from the candidate. Browser observations never certify speech."""
from common import *
from playwright.sync_api import sync_playwright
out=E/'release8'
start=now()
site=stamp()
proof=[];violations=[];traffic=[];errors=[];audit=[]
def run(name,**values):
    proof.append(dict(engine=engine,version=b.version,width=w,lang=lang,theme=theme,case=name,**values))
def check_axe(case):
    if not p.evaluate('!!window.axe'):p.evaluate(axe)
    result=p.evaluate("""async()=>{const a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})
      return {passes:a.passes.length,incomplete:a.incomplete.map(r=>r.id),violations:a.violations.map(r=>[r.id,r.impact,r.nodes.map(n=>n.target)])}}""")
    audit.append(dict(engine=engine,width=w,lang=lang,case=case,**result))
    violations.extend(result['violations'])
def report():
    data=dict(start=start,end=now(),website_sha256=site,proof=proof,axe=audit,violations=violations,external=traffic,errors=errors,manual_screen_reader=False)
    dump(out/'access8.json',data)
def goto(k,ext=''):
    assert p.goto(base+routes[k][lang]+ext).ok
    p.evaluate('document.fonts.ready')
def test():
    alt='id'if lang=='en'else'en'
    goto('rec:P098')
    menu=p.locator('.menu-toggle')
    menu.press('Enter')
    assert p.evaluate("!!document.activeElement.closest('.main-nav')")
    p.keyboard.press('Escape')
    assert menu.evaluate('e=>e===document.activeElement&&e.ariaExpanded==="false"')
    menu.press('Enter')
    for _ in range(18):
        p.keyboard.press('Tab')
        if p.evaluate('!!document.activeElement.closest("main")'):break
    assert p.evaluate('!!document.activeElement.closest("main")') and not p.locator('.main-nav').is_visible()
    run('Escape and Tab past mobile navigation',target=p.evaluate('document.activeElement.outerHTML.slice(0,145)'),expanded=menu.get_attribute('aria-expanded'))
    choose=p.locator('#variant')
    choose.select_option(label='English' if lang=='id' else 'Bahasa Indonesia')
    state=p.evaluate("""()=>{let $=s=>document.querySelector(s);return [document.getElementById($('#variant').value).lang,$('#edit-base').lang,$('#filled').lang]}""")
    assert state==[alt]*3
    field=p.locator('[data-token]').first
    assert field.get_attribute('aria-describedby')=='missing' and field.get_attribute('aria-invalid')=='true'
    first=p.locator('#missing').inner_text()
    assert first.startswith('Fill in: 'if lang=='en'else'Isi bidang: ') and '[FILE]'in first
    assert p.locator('#missing').get_attribute('role')=='status'
    field.fill('lecture-08.md')
    assert field.get_attribute('aria-invalid')=='false' and not field.get_attribute('aria-describedby')
    assert p.locator('#missing').text_content()==''and 'lecture-08.md'in p.locator('#filled').text_content()
    run('Variant, error relationship and completion',languages=state,required=first)
    check_axe('P098')
    p.locator('[data-locale="'+alt+'"]').press('Enter')
    p.wait_for_url(base+routes['rec:P098'][alt])
    assert field.input_value()=='lecture-08.md' and p.locator('#edit-base').get_attribute('lang')==alt
    goto('find','?q=P098')
    p.locator('#global-results a').first.wait_for()
    count=p.locator('#global-count')
    one=count.text_content()
    assert one==('1 result · Page 1 / 1'if lang=='en' else'1 hasil · Halaman 1 / 1') and count.get_attribute('role')=='status',one
    inp=p.locator('#global-query')
    inp.fill('zzaucune008383822')
    p.locator('#global-results a').first.wait_for(state='detached')
    zero=count.text_content()
    assert zero.startswith('Tidak ada hasil.' if lang=='id'else'No results.')
    p.locator('#pagination button').press('Enter')
    assert inp.evaluate('e=>e===document.activeElement')
    many=count.text_content()
    assert (' results 'if lang=='en'else' hasil ')in many
    run('Live result status and focus return',zero=zero,single=one,many=many)
    check_axe('search')
    for k in ['PA08','MC10','lesson:01','lesson:02','lesson:field-guide']:
        goto(k,'#G33' if k=='MC10'else'')
        if k=='PA08':
            assert p.locator('#draft').get_attribute('lang')=='en'
            p.locator('#fieldwork-B13>summary').press('Space')
            p.locator('#fieldwork-B13 details>summary').press('Enter')
            assert p.locator('#fieldwork-B13 details p').is_visible()
        if k=='MC10':
            assert p.locator('details.mc-gate>summary>span[lang=en]').count()==50
            assert p.locator('#G33 select').is_visible()
            p.locator('#G33>summary').press('Space')
            assert not p.locator('#G33 select').is_visible()
            p.locator('#G33>summary').press('Enter')
            assert p.locator('#G33 select').is_visible()
        outline=p.evaluate("[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(e=>Number(e.tagName[1]))")
        assert outline[0]==1 and all(t<=s+1 for s,t in zip(outline,outline[1:]))
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        run('Headings and reflow',route=k,levels=outline)
        if engine=='chromium':check_axe(k)
try:
    axe=read(R/'tests/vendor/axe.min.js')
    with serving()as base,sync_playwright()as pw:
        for engine in (['chromium']if 'pilot'in sys.argv else ['chromium','firefox','webkit']):
            exe={'webkit':'webkit-2388/Playwright.exe','firefox':'firefox-1572/firefox/firefox.exe'}.get(engine)
            override=(R.parent/'engines'/exe)if exe else None
            b=getattr(pw,engine).launch(executable_path=str(override)if override and override.exists()else None)
            for w,lang,theme in [(320,'id','dark'),(390,'en','light')]:
                p=b.new_page(viewport=dict(width=w,height=740),reduced_motion='reduce',color_scheme=theme)
                p.on('pageerror',lambda e:errors.append(str(e)))
                p.on('request',lambda r:traffic.append(r.url)if not r.url.startswith(base)else None)
                test()
                p.close()
                print(engine,w,lang,len(proof),violations,flush=True)
            b.close()
finally:
    report()
assert not errors and not violations and not traffic
