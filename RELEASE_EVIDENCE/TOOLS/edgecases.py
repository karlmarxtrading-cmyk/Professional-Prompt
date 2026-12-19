from browser import *
events=[];err=[]
with browser()as (b,u):
 for l in ('id','en'):
  p=b.new_page(viewport=dict(width=320,height=820),reduced_motion='reduce')
  audit(p,err);p.set_default_timeout(15000)
  r=p.goto(u+('en/'if l=='en'else'')+'missing-test.html')
  assert r.status==404 and p.get_attribute('html','lang')==l and p.locator('main h1').is_visible()
  events.append([l,r.status,p.inner_text('main h1')])
  p.goto(u+common.routes['SX'][l]);p.select_option('#theme','dark')
  p.click('main a[href="start/index.html"]');assert p.get_attribute('html','data-theme')=='dark'
  p.click('[data-locale]:not([aria-current])');p.reload()
  assert p.get_attribute('html','lang')!=l and p.get_attribute('html','data-theme')=='dark'
  events.append([l,'theme + alternate locale persisted on reload'])
  p.goto(u+common.routes['find'][l]+'?q=zzzq438812');p.wait_for_selector('#pagination button')
  assert not p.locator('#global-results a').count()
  p.click('[data-locale]:not([aria-current])');p.wait_for_selector('#pagination button')
  assert p.input_value('#global-query')=='zzzq438812'
  p.click('#pagination button');p.wait_for_selector('#global-results a')
  events.append([l,'global zero results, alternate locale and reset'])
  p.close()
assert not err,err
write(out/'edgecases.json',dict(at=now(),checks=events,errors=err));print(events)

