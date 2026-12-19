"""Exercise input while the dynamically fetched index is still outstanding."""
from common import *
from serve import Handler
from playwright.sync_api import sync_playwright
original=Handler.send_head
def slow(self):
    if '/data/search/'in self.path:time.sleep(1.1)
    return original(self)
Handler.send_head=slow
observed=[]
with serving() as base,sync_playwright()as pw:
    b=pw.chromium.launch()
    for k,selector,word,target in [('library','#query','P098','#results'),('find','#global-query','G33','#global-results')]:
        for lang in ('id','en'):
            p=b.new_page(reduced_motion='reduce')
            p.goto(base+routes[k][lang],wait_until='domcontentloaded')
            assert p.locator(target).get_attribute('aria-busy')=='true'
            p.locator(selector).fill(word)
            p.wait_for_function("s=>!document.querySelector(s).hasAttribute('aria-busy')",arg=target,timeout=8000)
            p.wait_for_timeout(200)
            actual=p.locator(selector).input_value()
            found=word in p.locator(target).inner_text()
            observed.append(dict(k=k,lang=lang,input=word,actual=actual,found=found))
            p.close()
    b.close()
dump(Y/'early-search.json',dict(website_sha256=stamp(),utc=now(),delay_ms=1100,checks=observed))
assert all(x['input']==x['actual'] and x['found'] for x in observed),observed
print('OK',len(observed))
