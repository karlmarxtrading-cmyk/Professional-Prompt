"""Critical journeys include the complete RC4 extraction test and the new course."""
from common import *
from playwright.sync_api import sync_playwright
def run(base=R,full=False):
  variants=[(w,l,t) for w in [390,768,1366]for l in ['id','en']for t in ['dark','light']] if full else [(390,'id','dark'),(1366,'en','light')]
  api=server(base/'website')
  threading.Thread(target=api.serve_forever,daemon=True).start()
  origin='http://127.0.0.1:%d/'%api.server_port
  routes=get(base/'website/data/routes.json')
  tx=get(base/'src/data/recordings.json')['runs']['PA05']
  errors=[];visited=[]
  try:
   with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for width,lang,theme in variants:
     p=browser.new_page(viewport={'width':width,'height':900},has_touch=width<1000,color_scheme=theme,reduced_motion='reduce')
     p.set_default_timeout(14000)
     p.on('pageerror',lambda e:errors.append(str(e)))
     p.on('request',lambda e:errors.append(e.url) if not e.url.startswith((origin,'data:','blob:')) else None)
     p.on('response',lambda r:print('Unexpected HTTP',r.status,r.url,flush=True)if r.status>=400 else None)
     def visit(k):
      if not full:print('Smoke',lang,k,flush=True)
      r=p.goto(origin+routes[k][lang])
      assert r.status==200 and p.locator('html').get_attribute('lang')==lang
      assert p.locator('main h1').first.is_visible()
      assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),k
      assert p.locator('html').get_attribute('data-theme')==theme
      visited.append(f'{width} {theme} {lang} {k}')
     visit('home')
     print(width,theme,lang,flush=True)
     assert not p.evaluate(r"performance.getEntriesByType('resource').some(r=>/\.(mp4|mp3|webm)$/.test(r.name))")
     visit('academy')
     visit('studio')
     visit('learn')
     visit('practice')
     visit('library')
     p.locator('#results [data-cardcopy]').first.wait_for()
     p.locator('#query').fill('P098')
     p.locator('#results [data-cardcopy]').first.wait_for()
     p.wait_for_function("()=>document.querySelector('#results').textContent.includes('P098')")
     visit('find')
     p.locator('#global-results a').first.wait_for()
     p.locator('#global-query').fill('G33')
     hit=p.locator('#global-results a[href$="#G33"]').first
     hit.tap() if width<1000 else hit.press('Enter')
     p.locator('#G33[open]').wait_for()
     assert p.locator('[data-gate=G33]').is_visible()
     p.locator('[data-gate=G33]').select_option('BLOCKED')
     visit('MC')
     assert p.locator('.mc-part a').count()==20
     p.locator('#mc-pass').press('End')
     assert p.locator('[data-decision]').text_content()=='GO'
     visit('MC10')
     assert p.locator('[data-gate=G33]').input_value()=='BLOCKED'
     visit('MC16')
     p.eval_on_selector_all('.mc-section','a=>a.forEach(x=>x.open=true)')
     assert p.locator('.mc-code').count()==6
     with p.expect_download() as dc:p.locator('.mc-code [data-file]').first.click()
     assert dc.value.path().read_bytes()==p.locator('.mc-code pre code').first.text_content().encode()
     visit('MC18')
     assert '220' in p.locator('#mc-tally').text_content()
     p.locator('#mc-math').fill('no-such-bank-123')
     p.locator('#mc-all').click()
     assert p.locator('[data-bank]:visible').count()==3
     visit('MC19')
     assert p.locator('.mc-qa').count()==20
     visit('MC20')
     p.locator('#mc-filter').fill('SOLID')
     assert p.locator('[data-filterable]').count()==31
     visit('methods')
     assert p.locator('.jp-choice:visible').count()==6
     p.locator('#jp-topic').select_option('all');p.locator('#jp-find').fill('GraphPrompt')
     assert p.locator('.jp-choice:visible').count()==1
     p.locator('.jp-choice:visible summary').press('Enter')
     assert p.locator('.jp-choice:visible details a').is_visible()
     visit('PA05');p.locator('[data-pair] summary').first.press('Enter')
     assert p.locator('#response-B').is_visible() and p.locator('#response-B').text_content()==tx['prompt']['text']
     for k in ['IMG002','IMG003']:
      visit(k)
      assert p.locator('img').evaluate_all('''async(imgs,k)=>{const found=imgs.filter(el=>el.src.includes(k));await Promise.all(found.map(el=>el.decode()));return found.length>0&&found.every(el=>el.naturalWidth>0)}''',k)
     visit('gallery')
     assert p.locator('.jf-card:visible').count()==12
     visit('D01')
     assert p.locator('.jf-view img').evaluate_all("async a=>{await Promise.all(a.map(i=>i.decode()));return a.length===2&&a.every(i=>i.naturalWidth>0)}")
     visit('V01')
     p.locator('#jf-play').press('Enter')
     for _ in range(120):
      if p.evaluate("Array.from(document.querySelectorAll('video')).every(v=>v.ended)"):break
      p.wait_for_timeout(150)
     assert p.locator('video').evaluate_all('a=>a.length===2&&a.every(v=>v.ended&&!v.error)')
     visit('rec:P098')
     assert 'HTML output in [FILE]' in p.locator('#translation').text_content()
     visit('lesson:exercises')
     assert len(p.locator('#b-14f4ea60 li').all())==10
     if lang=='en':assert '0.833' in p.locator('#b-0693a726').inner_text()
     visit('PA27')
     fabric=p.locator('.jc-cloth').first
     old=fabric.evaluate('e=>getComputedStyle(e).fill')
     p.locator('#jc-switch').press('Enter')
     assert fabric.evaluate('e=>getComputedStyle(e).fill')!=old
     visit('PA37')
     assert p.locator('audio').count()==2
     assert p.locator('audio').evaluate_all("a=>a.every(v=>v.preload==='none'&&v.readyState===0)")
     p.locator('audio').first.evaluate('e=>e.play()')
     for _ in range(120):
      if p.locator('audio').first.evaluate('e=>e.ended'):break
      p.wait_for_timeout(100)
     assert p.locator('audio').first.evaluate('e=>e.ended')
     assert p.locator('audio').first.evaluate('e=>!e.error && e.duration===4')
     visit('image')
     p.locator('#pf-search').fill('IMG018')
     assert set(p.locator('.pf-piece:visible').evaluate_all('a=>a.map(x=>x.id)'))=={'proof-IMG018','proof-IMG018C'}
     p.locator('#proof-IMG018>summary').press('Enter')
     assert p.locator('#revision-IMG018').input_value()==p.locator('#pf-text-IMG018').text_content()
     p.locator('#proof-IMG018 img').first.evaluate('e=>e.decode()')
     p.locator('#proof-IMG018C>summary').press('Enter')
     assert p.locator('#revision-IMG018C').input_value()==p.locator('#pf-text-IMG018C').text_content()
     assert p.locator('#revision-IMG018C').input_value()!=p.locator('#revision-IMG018').input_value()
     p.locator('#proof-IMG018C img').first.evaluate('e=>e.decode()')
     visit('video')
     p.locator('[data-select-set=latest]').press('Enter')
     assert p.locator('.pf-piece:visible').count()==8 and not p.locator('.pf-screen video').count()
     study=p.locator('#proof-VID004C')
     study.locator('summary').first.press('Enter');study.locator('.pf-play').press('Enter')
     m=study.locator('video')
     p.wait_for_function("()=>document.querySelector('#proof-VID004C video')?.readyState>=2")
     study.locator('.pf-checkpoints button').nth(1).press('Enter')
     assert m.evaluate('v=>v.paused && Math.abs(v.currentTime-v.duration/2)<.08 && !v.error')
     visit('VC08')
     r=p.locator('[data-demo][data-version="b"]').first
     for i,v in enumerate(('100','12,25','0.55')):r.locator('input').nth(i).fill(v)
     assert '87.20' in r.locator('.d-note').inner_text()
     visit('LABP04')
     assert p.locator('[data-pro] select').count()>=2
     if lang=='en':
      visit('lesson:journal');assert p.locator('th').first.text_content()=='Week'
      visit('lesson:formulas');assert p.locator('th').nth(1).text_content()=='Formula'
     p.close()
    browser.close()
   assert not errors,errors
  finally:
   api.shutdown();api.server_close()

  return dict(website_sha256=root_hash(tree(base/'website')),completed_utc=now(),visited=visited,variants=variants,errors=errors)
if __name__=='__main__':
  full='full'in sys.argv
  record=run(full=full)
  print(len(record['visited']),len(record['errors']))
  dump(Y/('journeys.json'if full else 'smoke.json'),record)
