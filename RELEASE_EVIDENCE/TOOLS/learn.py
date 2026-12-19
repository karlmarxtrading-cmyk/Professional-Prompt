from browser import *
data=read(root/'src/curriculum/systems.json')
errs=[];logs=[];channel='msedge' if 'edge'in sys.argv else 'chrome'
dest=out/('learn-'+channel+'.json') if phase=='CANDIDATE' else P(phase+'-learn.json')
def run(b,u,l,w):
 h=844 if w<500 else 900
 p=b.new_page(viewport=dict(width=w,height=h),has_touch=w<500,reduced_motion='reduce')
 p.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>window.captured=s}})")
 audit(p,errs);p.set_default_timeout(12000)
 def ck(k,lang=l):
  p.wait_for_selector(f'html[data-page="{k}"][lang="{lang}"]');p.wait_for_selector('main h1')
  assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"),k
 def go(k,frag=''):
  assert p.goto(u+common.routes[k][l]+frag).ok;ck(k)
 def note(t):
  logs.append(dict(at=now(),lang=l,step=t,path=p.url.split(u)[-1],width=w))
  print(l,t,flush=True);write(dest,dict(browser=b.version,events=logs,errors=errs))
 def change(k,lang):
  p.click(f'[data-locale="{lang}"]');ck(k,lang)
 other='en' if l=='id'else'id'
 go('home');p.click('main a[href$="systems/index.html"]');ck('SX')
 p.click('button[data-score="wrong"]')
 assert p.inner_text('#sx-score')=='75%'
 change('SX',other);assert p.inner_text('#sx-score')=='75%'
 p.click('button[data-score="right"]')
 p.reload();assert p.inner_text('#sx-score')=='50%'
 change('SX',l);note('home → map → 75/50 → switch/reload')
 p.click('a[href="start/index.html"]');ck('SX-start')
 assert p.locator('.sx-pre').is_visible() and '60' in p.inner_text('#s9')
 p.click('header.mc-heading a[href="#practice"]');p.focus('#feedback summary');p.keyboard.press('Enter')
 p.wait_for_url("**/#feedback" if False else "**#feedback")
 assert p.locator('#feedback[open] .sx-note').is_visible()
 change('SX-start',other);p.wait_for_selector('#feedback[open]')
 assert '2/4' in p.inner_text('#feedback')
 change('SX-start',l);p.reload();p.wait_for_selector('#feedback[open]')
 p.click('[data-complete]');assert p.evaluate("localStorage.getItem('jp.done.SX-start')")=='1'
 p.click('#finish .btn-primary');ck('SX-systems')
 p.go_back();ck('SX-start');p.go_forward();ck('SX-systems')
 note('orientation → prerequisite → example → answer → feedback persists → progress → next/back/forward')
 go('SX')
 assert p.locator('#sx-resume a').get_attribute('href').endswith('/systems/systems/index.html')
 p.fill('#sx-q','xxxyyyzzz');p.wait_for_selector('[data-lesson]',state='hidden')
 change('SX',other);p.wait_for_selector('[data-lesson]',state='hidden')
 p.reload();assert p.input_value('#sx-q')=='xxxyyyzzz'
 p.click('#sx-clear');assert p.locator('[data-lesson]:visible').count()==49
 change('SX',l)
 p.fill('#sx-q','V01');p.wait_for_selector('[data-lesson=start]',state='hidden');assert p.locator('[data-lesson]:visible').count()==1
 assert p.is_visible('[data-lesson=M01]')
 p.fill('#sx-q','A25');p.wait_for_selector('[data-lesson=M23]')
 p.click('[data-lesson=M23] a');ck('SX-M23')
 note('resume, empty result recovery, V01, A25')
 go('find','?q=A25');p.wait_for_selector('#global-results a[href$="#a25"]')
 assert p.locator('#global-results a').first.get_attribute('href').endswith('#a25')
 assert p.locator('#global-results a').count()>=2
 p.click('#global-results a[href$="#a25"]');ck('SX-M23')
 assert p.url.endswith('#a25')
 change('SX-M23',other);assert p.url.endswith('#a25')
 p.reload();p.wait_for_selector('#a25 + h2')
 assert 'Entrepreneurship' in p.inner_text('#a25 + h2')
 change('SX-M23',l)
 p.click('header.mc-heading a[href$="terms/index.html"]');ck('SX-terms')
 assert p.locator('#reading tbody a').count()>=59
 go('SX-M23');p.click('main .crumb a[href$="systems/index.html"],main .crumb a:last-child')
 ck('SX');p.click('a[href="sources/index.html"]');ck('SX-sources')
 assert p.locator('#reading a[href^="https://"]').count()>=29
 note('A25 ranks first alongside PA25 → deep link → switch/reload → terms & references')
 go('SX-G','#G33');p.click('#G33 a');ck('MC10');assert p.url.endswith('#G33')
 go('SX-examples','#s2179');p.click('[data-copy=sample]');assert p.evaluate("window.captured===document.querySelector('#sample').textContent")
 assert 'ValueError'in p.evaluate('window.captured')
 note('G33 → legacy gate, exact Python copy to fake sink')
 if phase=='CANDIDATE' and channel=='chrome':
  p.route('**/*-systems.json',lambda r:r.abort())
  go('SX');p.fill('#sx-q','A25');p.wait_for_selector('[data-lesson="start"]',state='hidden');assert p.is_visible('[data-lesson=M23]')
  assert ('Retry' if l=='en' else 'Coba lagi')in p.inner_text('#sx-status')
  p.unroute('**/*-systems.json');p.fill('#sx-q','OEE');p.wait_for_selector('[data-lesson="domains"]')
  p.wait_for_timeout(200);assert 'Retry' not in p.inner_text('#sx-status') and 'Coba lagi'not in p.inner_text('#sx-status')
  note('blocked index → title fallback → full-text retry')
  p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
  go('SX-M01','#s639');p.wait_for_selector('#feedback[open]');p.click('[data-complete]')
  assert p.get_attribute('[data-complete]','aria-pressed')=='true'
  go('SX');assert not p.locator('#sx-resume a').count()
  note('storage denied, disclosure deep-link and memory progress')
  no=b.new_page(java_script_enabled=False,viewport=dict(width=w,height=h))
  assert no.goto(u+common.routes['SX'][l]).ok
  assert '75%' in no.inner_text('main') and no.locator('li[data-lesson] a').count()==49
  no.click('a[href="start/index.html"]');no.click('#feedback summary');assert '2/4'in no.inner_text('#feedback')
  no.close();note('JS disabled static quiz, map, feedback')
 p.close()
with browser(channel) as (b,u):
 for l,w in [('id',390),('en',1440)]:run(b,u,l,w)
assert not errs,errs
print('SUCCESS',len(logs))



