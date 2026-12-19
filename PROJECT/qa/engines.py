"""Core course behaviour across actual browser engines."""
from common import *
from playwright.sync_api import sync_playwright
import traceback
results=[];errors=[];engines={}
def exercise(p,k):
    if k=='MC':
        p.locator('#mc-pass').press('End')
        assert p.locator('[data-decision]').text_content()=='GO'
    if k=='MC10':
        p.locator('#mc-filter').fill('G33')
        p.locator('#G33>summary').click()
        p.locator('[data-gate=G33]').select_option('BLOCKED')
        p.reload()
        assert p.locator('[data-gate=G33]').input_value()=='BLOCKED'
    if k=='MC16':
        p.eval_on_selector_all('.mc-section','xs=>xs.forEach(x=>x.open=true)')
        with p.expect_download() as dl:p.locator('[data-file]').first.click()
        assert dl.value.path().read_bytes()==p.locator('.mc-code pre code').first.text_content().encode()
    if k=='MC18':
        p.locator('[data-step="1"]').click()
        assert '2 / 4'in p.locator('#mc-tally').inner_text()
    if k=='MC19':
        p.eval_on_selector_all('.mc-section','xs=>xs.forEach(x=>x.open=true)')
        p.locator('.mc-qa summary').first.press('Enter')
        p.locator('[data-check]').first.check()
        assert p.locator('[data-recall]').text_content().startswith('1 / 20')
    if k=='MC20':
        p.locator('#mc-filter').fill('xyzzy123')
        assert p.locator('[data-filterable]:visible').count()==0
        p.locator('[data-clear-mc]').click()
        assert p.locator('#mc-filter').input_value()==''
with serving()as base,sync_playwright()as pw:
    for engine,exe in [('chromium',''),('webkit','webkit-2388/Playwright.exe'),('firefox','firefox-1572/firefox/firefox.exe')]:
        prog=R.parent/'engines'/exe
        try:
            b=getattr(pw,engine).launch(executable_path=str(prog)if prog.is_file()else None,timeout=15000)
            engines[engine]=b.version
            for l,w,t in [('en',390,'dark'),('id',1366,'light')]:
                p=b.new_page(viewport={'width':w,'height':860},color_scheme=t,reduced_motion='reduce')
                p.set_default_timeout(8500)
                p.on('pageerror',lambda e:errors.append([engine,l,str(e)]))
                for k in ('MC','MC10','MC16','MC18','MC19','MC20'):
                    assert p.goto(base+routes[k][l]).ok
                    exercise(p,k)
                    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
                    results.append([engine,l,w,t,k])
                p.close()
            b.close()
        except Exception as e:
            traceback.print_exc()
            errors.append([engine,str(e)[:280]])
dump(Y/'engines.json',dict(time=now(),website_sha256=stamp(),engines=engines,checks=results,errors=errors))
print(engines,len(results),errors)
assert len(results)==36 and not errors
