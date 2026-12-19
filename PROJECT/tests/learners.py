"""Validate teaching cards in the deployed DOM, after progressive disclosure."""
from validate import *
from playwright.sync_api import sync_playwright
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
routes=get(W/'data/routes.json')
trials=get(D/'recordings.json')['runs']
drills=(D/'visual-drills.txt').read_text(encoding='utf8').splitlines()
axe=(R/'tests/vendor/axe.min.js').read_text(encoding='utf8')
stats=[];mon=[];a11y=[];logger=[];snap=E/'learners';snap.mkdir(exist_ok=True)
def inspect(k):
 p.evaluate(axe)
 result=p.evaluate("""async()=>{const a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {incomplete:a.incomplete.map(i=>i.id),review:a.incomplete.map(i=>[i.id,i.nodes.map(x=>[x.target,x.failureSummary])]),issues:a.violations.map(i=>[i.id,i.impact,i.nodes[0].target]),passes:a.passes.length}}""")
 a11y.append(dict(key=k,language=lang,theme=theme,**result))
 if result['issues']:print(k,lang,result['issues'][:3],flush=True)
def opened(k):
 links=p.locator('[data-exercises]')
 if links.count():
  links.locator('summary').press('Enter')
  assert links.get_attribute('open')!=None
  group=links.locator('li').evaluate_all("""nodes=>nodes.map(x=>[x.id,x.querySelector('p').textContent,x.querySelector('button').dataset.copy])""")
  for n,line,target in group:
   num,ind,eng=drills[int(n[2:])-1].split('|')
   assert 'PA'+num==k and (ind if lang=='id' else eng)==line and target=='text-'+n
  links.locator('li button').last.press('Enter')
  assert p.evaluate('window.payload')==group[-1][1]
  return [v[0] for v in group]
 return []
def lesson(k):
 p.goto(base+routes[k][lang])
 test=p.locator('[data-pair]');assert test.count()==1
 if k.startswith('LAB'):
  assert not test.is_visible()
  z=p.locator('[data-pro]');z.locator('select').first.select_option('3' if k=='LABP04' else '1')
  if k=='LABP04':z.locator('select').nth(1).select_option('3')
  else:z.locator('input').fill('/')
  z.locator('button').first.press('Enter')
  assert test.is_visible() and z.locator('pre').first.get_attribute('data-state')=='match'
 test.locator('summary').first.press('Enter');assert test.get_attribute('open')!=None
 x=trials['PA02' if k=='LABP10' else k];results=[]
 for variant,n in [('weak','A'),('prompt','B')]:
  sel='response-'+n;o=p.locator('#'+sel);assert o.is_visible()
  assert o.text_content()==x[variant]['text']
  p.locator('[data-copy="'+sel+'"]').press('Enter')
  assert p.evaluate('window.payload')==x[variant]['text']
  assert test.locator('article p').nth(int(n=='B')).text_content()==x[variant]['question']
  results.append(sha(o.text_content().encode()))
 assert p.locator('.jp-diagnosis p').text_content()==x['note'][lang]
 test.locator('summary').last.press('Enter')
 assert x['prompt']['text_sha256'] in test.inner_text()
 exercises=opened(k)
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),k
 if k in ('PA05','PA16','PA23','PA28','LABP04','LABP10'):
  # Wait for the real transient copy status to finish before inspecting the reading state.
  p.locator('#toast:empty').wait_for(state='attached',timeout=8500)
  test.locator('summary').first.evaluate('el=>el.scrollIntoView({block:"start"})')
  p.evaluate('window.scrollBy(0,-98)')
  inspect(k)
  p.screenshot(path=str(snap/f'{k}-{lang}-{theme}.jpg'),quality=78)
 if k.startswith('LAB'):
  z.locator('button').nth(1).click();assert not test.is_visible() and test.get_attribute('open')==None
 return dict(key=k,lang=lang,theme=theme,hashes=results,exercises=exercises,passed=True)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  for lang in ['id','en']:
   for theme,width in [('light',1240),('dark',320)]:
    p=browser.new_page(viewport={'width':width,'height':900},color_scheme=theme,permissions=['clipboard-read','clipboard-write'],reduced_motion='reduce')
    p.on('pageerror',lambda e:logger.append(str(e)))
    p.on('request',lambda req:logger.append(req.url) if not req.url.startswith((base,'data:','blob:')) else None)
    p.add_init_script('const orig=navigator.clipboard.writeText.bind(navigator.clipboard);navigator.clipboard.writeText=x=>{window.payload=x;return orig(x)}')
    p.set_default_timeout(4000)
    p.goto(base+routes['image'][lang])
    assert p.locator('.jp-directions a').count()==9
    p.locator('.jp-directions a').first.press('Enter');p.wait_for_url('**#drills')
    for k in [f'PA{i:02}' for i in range(1,41)]+['LABP04','LABP10']:
     stats.append(lesson(k))
    assert len(set(n for r in stats[-42:] for n in r['exercises']))==162
    print('Responses',lang,theme,len(stats),flush=True);p.close()
  browser.close()
finally:
 dump(snap/'results.json',dict(checked=now,tests=stats,accessibility=a11y,errors=logger))
 s.shutdown();s.server_close()
assert len(stats)==168 and not logger and not any(x['issues'] for x in a11y)
