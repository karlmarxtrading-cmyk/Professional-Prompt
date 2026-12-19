"""Feature QA for the enhanced exclusive study gallery. Loopback, no external inference."""
from validate import *
from playwright.sync_api import sync_playwright
site=R/(sys.argv[1] if len(sys.argv)>1 else 'website')
C=E/'closure';routes=get(site/'data/routes.json');stamp=treeID(tree(site))
items={x['key']:x for o in get(D/'curated.json').values() for x in o['assets']};items.update(get(D/'commission.json'))
rows0={}
for line in (D/'portfolio.txt').read_text(encoding='utf8').splitlines():
 k,key,*text=line.split('|');rows0['VID'+k[1:]if k.startswith('V')else 'IMG'+k]=(items[key],text)
prior=set(rows0)
new=get(D/'fieldwork.json');pairs=get(D/'field-pairs.json')
for line in (D/'fieldwork.txt').read_text(encoding='utf8').splitlines():
 k,key,*text=line.split('|');code='VID'+k[1:] if k.startswith('V')else 'IMG'+k
 rows0[code+('B'if code in prior else '')]=(new[code],text)
assert len(prior)==88 and len(rows0)==126
rc4=get(D/'edition4.json');previous=set(rows0);known=set(pairs)
pairs.update(get(D/'edition4-pairs.json'));new.update(rc4)
for line in (D/'edition4.txt').read_text(encoding='utf8').splitlines():
 k,key,*text=line.split('|');code='VID'+k[1:] if k.startswith('V')else 'IMG'+k
 rows0[code+('C' if code in previous else '')]=(rc4[code],text)
assert len(rows0)==155 and len(pairs)==8
s=server(site);threading.Thread(target=s.serve_forever,daemon=True).start();root='http://127.0.0.1:%d/'%s.server_port
axe=(R/'tests/vendor/axe.min.js').read_text(encoding='utf8');seen=[];audits=[];errors=[];checks=[];clips=[];hits=[]
def audit(key):
 p.evaluate(axe)
 violations=p.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return r.violations.map(v=>[v.id,v.nodes.map(n=>n.target.join(' '))])}""")
 audits.append(dict(study=key,locale=lang,violations=violations))
 if violations:print('axe',key,lang,violations,flush=True)
def page(width,js=True):
 global p
 p=b.new_page(java_script_enabled=js,viewport={'width':width,'height':800},color_scheme='dark' if lang=='en' else 'light',reduced_motion='reduce',accept_downloads=True)
 p.set_default_timeout(15000)
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda e:hits.append(e.url) if e.url.startswith(root) else errors.append(e.url))
 p.on('response',lambda r:errors.append([r.url,r.status]) if r.status>=400 else None)
 # Capture the exact string passed to Clipboard API without touching the user's system clipboard.
 p.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.payload=t}}})")
def goto(mode,suffix=''):
 assert p.goto(root+routes[mode][lang]+suffix).status==200
 p.evaluate('document.fonts.ready')
def take(name):p.screenshot(path=str(C/'observations'/(name+'-'+lang+'.jpg')),quality=87)
def widthok():assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
def run(mode):
 keys=[k for k in rows0 if k.startswith('I' if mode=='image'else 'V')]
 page(320 if lang=='id'else 1280);start=len(hits);goto(mode,'#workbench')
 assert p.locator('.pf-piece:visible').count()==min(9,len(keys))
 assert not any('.mp4' in u for u in hits[start:]);widthok()
 if mode=='image':
  take('grid');p.locator('#pf-more').click();assert p.locator('.pf-piece:visible').count()==18
  p.locator('#pf-filter').select_option('PA22');assert p.locator('.pf-piece:visible:not([data-module="PA22"])').count()==0
 p.locator('#pf-search').fill('XYZ-NO-MATCH');assert not p.locator('.pf-piece:visible').count()
 p.locator('#pf-clear').click();assert p.locator('#pf-search').evaluate('e=>e===document.activeElement')
 p.locator('[data-select-set=new]').click()
 assert p.locator('[data-select-set=new]').get_attribute('aria-pressed')=='true' and not p.locator('.pf-piece[data-edition="0"]:visible').count()
 p.locator('[data-select-set=latest]').click()
 assert p.locator('.pf-piece:visible').count()==(9 if mode=='image' else 8)
 assert p.locator('.pf-piece:visible:not([data-latest="1"])').count()==0
 p.locator('#pf-search').fill('GenAI-Bench' if mode=='image' else 'VideoFeedback2')
 assert p.locator('.pf-piece:visible').count()==(7 if mode=='image' else 3)
 if mode=='image':
  p.locator('[data-select-set=pairs]').click()
  assert p.locator('.pf-piece:visible').count()==9
  for c in pairs:
   p.locator('#pf-search').fill(c);assert p.locator('.pf-piece:visible').count()==1 and p.locator('.pf-piece:visible').get_attribute('data-case')==c
 p.locator('#pf-clear').click()
 for i,k in enumerate(keys):
  a,t=rows0[k];off=int(lang=='en');raw=a['prompt']
  p.locator('#pf-search').fill(k)
  assert set(p.locator('.pf-piece:visible').evaluate_all('els=>els.map(e=>e.dataset.exampleId)'))=={n for n in keys if n.startswith(k)},(k,p.locator('.pf-piece:visible').count())
  el=p.locator('#proof-'+k);summary=el.locator('> summary')
  summary.press('Enter');inp=el.locator('textarea');inp.wait_for(state='visible')
  assert el.get_attribute('open')!=None and inp.input_value()==raw and p.url.endswith(k)
  assert el.locator('summary strong').inner_text()==t[off] and el.locator('.pf-note').inner_text()==t[off+2] and el.locator('.pf-task').inner_text()==t[off+4]
  el.locator('img').first.evaluate('e=>e.decode()')
  assert el.locator('.pf-credit > code').text_content()==a['original']
  cp=el.locator('[data-copy]').first
  cp.evaluate("e=>{window.payload=null;e.click()}")
  p.wait_for_function('()=>window.payload!==null')
  assert p.evaluate('window.payload')==raw
  data=el.locator('.pf-editor button');draft=raw+' · uji <b> & "x"'
  inp.fill(draft);data.first.evaluate('e=>e.click()');assert p.evaluate('window.payload')==draft
  data.nth(1).evaluate('e=>e.click()');assert inp.input_value()==raw
  widthok();assert el.locator('.pf-editor b').count()==0
  if k not in previous and (el.get_attribute('data-case') or k in ['VID004C','IMG144']) or k in ['IMG018','IMG190','VID012','IMG021','IMG024B','IMG025B','VID017','VID006','VID003','IMG081']:
   if 'input' in a:
    el.locator('.pf-reference>summary').press('Enter')
    el.locator('.pf-reference img').evaluate('e=>e.decode()')
    assert el.locator('.pf-input-text').text_content()==a['input_prompt']
   if el.get_attribute('data-case'):
    cid=el.get_attribute('data-case')
    el.locator('.pf-pair>summary').press('Enter')
    el.locator('.pf-pair img').evaluate('e=>e.decode()')
    el.locator('.pf-pair [data-copy]').evaluate('e=>{window.payload=null;e.click()}')
    p.wait_for_function('()=>window.payload!==null')
    assert p.evaluate('window.payload')==new[cid+'A']['prompt']
    assert el.locator('.pf-scores li').count()==4 and pairs[cid]['lesson'][off]in el.locator('.pf-pair').text_content()
   el.locator('.pf-credit>summary').press('Enter')
   if k=='IMG018':el.locator('.pf-pair>summary').press('Enter')
   widthok();audit(k)
   inp.fill(' ');data.first.click();assert el.locator('p[role=status]').text_content() and inp.evaluate('e=>e===document.activeElement')
   inp.fill(draft)
   with p.expect_download()as dl:data.nth(2).click()
   result=get(dl.value.path());assert result['original']==raw and result['sha256']==a['original'] and result['revision']==draft and not result['generated']
   assert result['source']==a['ref']
   inp.focus();p.keyboard.press('Tab');assert data.first.evaluate('e=>document.activeElement===e && getComputedStyle(e).outlineStyle!=="none"')
   el.evaluate('e=>e.scrollIntoView()');take(k);checks.append([lang,k,'export+empty+keyboard'])
  if k.startswith('V'):
   play=el.locator('.pf-play');play.press('Enter')
   p.wait_for_function('()=>document.querySelector(".pf-piece[open] video")?.currentTime>0')
   video=el.locator('video');video.evaluate('e=>e.playbackRate=2')
   p.wait_for_function('()=>document.querySelector(".pf-piece[open] video").ended')
   if k not in previous:
    btn=el.locator('.pf-checkpoints button');assert btn.count()==3
    for z,j in [(1,.5),(0,0),(2,1)]:
     btn.nth(z).press('Enter')
     p.wait_for_function('v=>v.paused && !v.seeking',arg=video.element_handle())
     t0=video.evaluate('v=>[v.currentTime,v.duration]')
     assert abs(t0[0]-t0[1]*j)<.09
     checks.append([lang,k,'cue',z,*t0])
    widthok()
   clips.append(dict(k=k,locale=lang,duration=video.evaluate('e=>e.duration')))
  seen.append(dict(k=k,locale=lang,source_hash=sha(raw.encode()),edited_hash=sha(draft.encode()),module=el.get_attribute('data-module')))
  summary.press('Enter');p.wait_for_function('()=>!document.querySelector(".pf-piece[open]")')
  if i%25==0:print(lang,k,flush=True)
 p.goto('about:blank');goto(mode,'#proof-'+keys[-1]);p.locator('#revision-'+keys[-1]).wait_for(state='visible')
 assert p.locator('a[data-locale]').first.get_attribute('href').endswith('#proof-'+keys[-1])
 p.close();page(390,False);goto(mode)
 assert p.locator('.pf-piece:visible').count()==len(keys)
 el=p.locator('.pf-piece').last;el.locator('> summary').press('Enter')
 el.locator('pre').first.wait_for(state='visible')
 assert el.locator('pre').first.is_visible() and el.locator('.pf-note').is_visible() and not p.locator('#pf-search').is_visible()
 widthok();p.close();checks.append([lang,mode,'no-JS results+fallback'])
try:
 with sync_playwright()as w:
  b=w.chromium.launch()
  for lang in ['id','en']:
   for mode in ['image','video']:run(mode)
  b.close()
finally:
 s.shutdown();s.server_close()
 dump(C/('portfolio-qa.json' if site==W else 'portfolio-probe.json'),dict(website_sha256=stamp,utc=now,seen=seen,enhanced=checks,axe=audits,playback=clips,clipboard='Exact payload captured at Clipboard API boundary in isolated test context',errors=errors))
assert len(seen)==310 and sum(r['k']in previous for r in seen)==252 and sum(r['k']in prior for r in seen)==176 and len(clips)==38 and sum(r['k']in previous for r in clips)==22 and sum(r['k']in prior for r in clips)==10 and not errors and len(audits)==34 and not any(r['violations']for r in audits),(errors,audits)
print(stamp,len(seen),len(checks),len(clips),'editor checks passed')
