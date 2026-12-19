"""Test controls against both source files. Use only a fake clipboard sink, never touch the OS clipboard."""
from common import *
from mc_content import verify, content, table_items
from playwright.sync_api import sync_playwright
import io, re
verify()
log=[];errors=[];streams=[];progress=[]
clip="Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>window.captured=s}})"
def test(b,lang,width,theme):
    other='en' if lang=='id' else 'id'
    p=b.new_page(viewport=dict(width=width,height=900),has_touch=width<1000,reduced_motion='reduce',color_scheme=theme)
    p.set_default_timeout(30000)
    p.add_init_script(clip)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:errors.append(r.url) if not r.url.startswith((base,'blob:','data:')) else None)
    el=p.locator
    def visit(n,suffix='',l=lang):
        k='MC'+(f'{n:02}'if n else '')
        result=p.goto(base+routes[k][l]+suffix)
        assert result.ok and el('html').get_attribute('data-theme')==theme and el('html').get_attribute('lang')==l
        return k
    def reveal():
        p.eval_on_selector_all('.mc-section','nodes=>nodes.forEach(x=>x.open=true)')
    visit(0)
    assert el('.mc-part a').count()==20
    for key,verdict in [('End','GO'),('Home','HOLD')]:
        el('#mc-pass').press(key)
        assert el('[data-decision]').inner_text()==verdict
    el('[data-restart]').click()
    assert el('#mc-pass').input_value()=='40'
    el('[data-resume]').click()
    assert p.url.endswith(routes['MC01'][lang])
    for n in range(1,21):
        k=visit(n)
        print(lang,width,theme,k,flush=True)
        nb=el('.mc-nav>summary')
        nb.press('Enter')
        assert el('.mc-nav[open] a').count()==20
        nb.press('Space')
        reveal()
        blocks=[v for typ,_,v in content(n,lang) if typ=='code']
        codes=el('.mc-code')
        assert codes.count()==len(blocks)
        for i,block in enumerate(blocks):
            box=codes.nth(i)
            assert box.locator('pre code').text_content()==block
            p.evaluate('window.captured=null')
            box.locator('[data-mc-copy]').click()
            assert p.evaluate('window.captured')==block
            btn=box.locator('[data-file]')
            with p.expect_download() as down:btn.click()
            stream=down.value
            assert stream.suggested_filename==btn.get_attribute('data-file')
            raw=stream.path().read_bytes()
            assert raw==block.encode()
            streams.append([lang,width,k,stream.suggested_filename,sha(raw)])
        correct=int(el('[data-correct]').get_attribute('data-correct'))
        response=[]
        for choice in [1-correct,correct]:
            btn=el(f'[data-answer="{choice}"]')
            btn.press('Enter')
            response.append(el('[data-feedback]').inner_text())
            assert btn.get_attribute('aria-pressed')=='true' and el('.mc-tip[open]').count()==1
        assert response[0]!=response[1] and all(response)
        el(f'[data-complete="{k}"]').click()
        assert el('.mc-progress progress').evaluate('e=>e.value')==n
        if n==7:
            for x,ok in [('100',True),('-1',False),('0.5',False),('',False),('1000001',False),('0',True)]:
                el('#mc-users').fill(x)
                s=el('#mc-price').inner_text()
                assert s.startswith('Rp')==ok
                if ok:assert int(re.sub(r'\D','',s))==300000+3000*int(x)
        if n==10:
            for gate in ('G01','G50','G33'):
                el('#mc-filter').fill(gate)
                assert el('#'+gate).is_visible()
                assert el('[data-count]').inner_text().startswith('1 / 50')
            el('#G33>summary').press('Enter')
            el('[data-gate=G33]').select_option('PASS')
            el('[data-export-gates]').click()
            assert el('[data-proof=G33]:focus').count()
            el('[data-proof=G33]').fill('=2+2')
            visit(n,'?unit=qa#G33')
            assert el('[data-proof=G33]').input_value()=='=2+2'
            assert el('[data-gate=G33]').input_value()=='PASS'
            el(f'a[data-locale={other}]').first.click()
            p.wait_for_url('**/'+routes[k][other]+'?unit=qa#G33')
            assert el('[data-proof=G33]').is_visible() and el('[data-gate=G33]').input_value()=='PASS'
            visit(n,'#G01')
            el('[data-gate=G01]').select_option('N/A')
            el('[data-export-gates]').click()
            assert el('[data-proof=G01]:focus').count()
            el('[data-proof=G01]').fill('Local, "uji" ✓')
            with p.expect_download() as dl:el('[data-export-gates]').click()
            lines=list(csv.DictReader(io.StringIO(read(dl.value.path()))))
            assert len(lines)==50 and all(x['scope']=='PRACTICE'for x in lines)
            assert lines[32]['evidence_or_limit']=="'=2+2" and lines[0]['evidence_or_limit']=='Local, "uji" ✓'
            assert [x['gate_id']for x in lines]==[r[0]for r in table_items(10,lang)[:50]]
        if n==13:
            policy=set()
            for role in ['premium','guest','free']:
                el('#mc-role').select_option(role)
                for on in [True,False]:
                    el('#mc-list').set_checked(on)
                    s=el('[data-policy]').inner_text()
                    assert (('allowed'if lang=='en'else'diizinkan')in s)==(role=='premium')
                    policy.add(s)
            assert len(policy)==4
        if n==18:
            assert el('[data-bank]:visible').count()==3 and '220' in el('#mc-tally').inner_text()
            names=set()
            for i in range(4):
                if i:el('[data-step="1"]').click()
                names.update(el('[data-bank]:visible span').all_text_contents())
            assert len(names)==12 and el('[data-step="1"]').is_disabled()
            el('[data-step="-1"]').click()
            assert '3 / 4'in el('#mc-tally').inner_text()
            for i in range(3):
                el('#mc-group').select_option(index=i+1)
                assert str([80,75,65][i])in el('#mc-tally').inner_text()
            el('#mc-math').fill('no-matching-xyz')
            assert el('[data-bank]:visible').count()==0
            el('#mc-all').click()
            assert '220'in el('#mc-tally').inner_text()
            fields=el('[data-score]')
            assert fields.count()==6
            fields.first.fill('-1')
            assert '/ 100' not in el('[data-score-total]').inner_text()
            for f in fields.all():f.fill(f.get_attribute('max'))
            assert el('[data-score-total]').inner_text()=='100 / 100'
            visit(n,l=other)
            assert el('[data-score-total]').text_content()=='100 / 100'
        if n==19:
            for q in el('.mc-qa').all():
                q.locator('summary').press('Enter')
                q.locator('[data-check]').check()
            visit(n,l=other)
            assert el('[data-recall]').text_content().startswith('20 / 20') and el('[data-check]:checked').count()==20
        if n in (10,20):
            visit(n)
            el('#mc-filter').fill('nonexistentwordzz')
            assert el('[data-filterable]:visible').count()==0
            el('[data-clear-mc]').click()
            assert el('#mc-filter:focus').count()
            if n==20:
                el('#mc-filter').fill(table_items(20,lang)[22][0])
                assert el('#vc-term-23').is_visible()
                el('#mc-filter').fill('zz123')
                p.evaluate("location.hash='#vc-term-23'")
                el('#vc-term-23').wait_for()
        log.append([lang,width,theme,k,len(blocks),len(response)])
    visit(0,l=other)
    assert el('progress').first.evaluate('e=>e.value')==20
    assert el('[data-mark=MC01]').text_content()
    visit(1,l=other)
    el('[data-complete=MC01]').click()
    visit(0)
    assert el('[data-resume]').get_attribute('href').endswith(routes['MC01'][lang])
    progress.append([lang,width,theme,20,19])
    p.close()

def recovery(b,l):
    p=b.new_page(reduced_motion='reduce')
    p.set_default_timeout(30000)
    p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('storage denied')}})")
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(base+routes['MC10'][l]+'#G33')
    assert p.locator('[data-storage]').inner_text()
    p.locator('[data-gate=G33]').select_option('FAIL')
    assert p.locator('[data-gate-count]').inner_text().startswith('1 / 50')
    p.route('**/data/search/*',lambda r:r.abort())
    p.goto(base+routes['find'][l])
    p.locator('#global-count button').wait_for()
    p.unroute('**/data/search/*')
    p.locator('#global-count button').click()
    for term in ['G33','G30','G35','G47']:
        p.locator('#global-query').fill(term)
        p.locator('#global-results a[href$="#'+term+'"]').first.wait_for()
    p.locator('#global-results a[href$="#G47"]').first.click()
    p.locator('#G47[open]').wait_for()
    p.close()
    p=b.new_page(java_script_enabled=False)
    p.goto(base+routes['MC16'][l])
    p.eval_on_selector_all('.mc-section','nodes=>nodes.forEach(x=>x.open=true)')
    assert p.locator('.mc-code pre:visible').count()==6 and not p.locator('.mc-code button:visible').count()
    p.close()

with serving() as base, sync_playwright() as pw:
    browser=pw.chromium.launch()
    quick='quick'in sys.argv
    for width,lang,theme in [(390,'id','dark'),(1366,'en','light'),(768,'id','light'),(390,'en','dark')]:
        test(browser,lang,width,theme)
        if quick:break
    for lang in ['id','en']:recovery(browser,lang)
    browser.close()
dump(Y/('interactions-pilot.json'if quick else 'interactions.json'),dict(website_sha256=stamp(),utc=now(),log=log,clipboard_downloads=streams,complete_and_resume=progress,errors=errors,extra=['CSV escaping','no storage','no JS','search retry','deep links','locale']))
assert not errors,errors
print('OK',len(log),len(streams),len(progress))
