"""Exercise every workshop and verify exports against source responses. Loopback only."""
from validate import *
import traceback,time
from playwright.sync_api import sync_playwright
Z=E/'teaching';Z.mkdir(exist_ok=True)
data=get(W/'data/pro/modules.json');route=get(W/'data/routes.json')
answers=get(D/'recordings.json')['runs']
stamp=treeID(tree(W))
errors=[];checks=[];audits=[];events=[];trace=[];tools=[]
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
axe=(R/'tests/vendor/axe.min.js').read_text()
pilot='pilot' in sys.argv
jobs=[1,5,16,25,27,28,29,30,31,32,33,35,36,37,38,39,40] if pilot else range(1,41)
def save():
 dump(Z/('pilot.json' if pilot else 'results.json'),dict(website_sha256=stamp,started=now,engine=version,checks=checks,tools=tools,axe=audits,playback=trace,errors=errors))
def audit(k):
 p.evaluate(axe)
 out=p.evaluate("""async()=>{const t=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {violations:t.violations.map(x=>[x.id,x.impact,x.nodes[0].target,x.nodes[0].failureSummary]),incomplete:t.incomplete.map(x=>[x.id,x.nodes.map(n=>n.target)]),checks:t.passes.length}}""")
 audits.append(dict(key=k,lang=lang,theme=theme,**out));assert not out['violations'],out['violations']
def test_instrument(i):
 q=p.locator
 if not q('.jc-bench').count():return
 text=lambda:q('.jc-result').text_content()
 before=text();ctl=q('#jc-control');sw=q('#jc-switch')
 if i==25:
  assert q('#jc-type').text_content()=='PAGI'
  ctl.fill('Pagi <b>');assert q('#jc-type').text_content()=='Pagi <b>' and not q('#jc-type b').count()
  ctl.fill('PAGI');assert text()==before
 if i in [27,28]:
  fn="""els=>els.map(n=>[getComputedStyle(n).fill,n.innerHTML])"""
  original=q('.jc-cloth').evaluate_all(fn)
  sw.press('Enter');after=q('.jc-cloth').evaluate_all(fn)
  assert len(after)==(2 if i==27 else 3) and all(o[0]!=a[0] and o[1]==a[1] for o,a in zip(original,after))
  if i==27:
   q('#jc-mask').press('Enter');assert q('.jc-cloth').evaluate_all(fn)[0][0]!=after[0][0]
  if i==28:assert q('.jc-drawing').evaluate_all("els=>els.map(s=>s.querySelectorAll('ellipse[fill=\"#67bf90\"]').length)")==[2,2,1]
 if i==29:
  ctl.press('Home');assert q('#jc-b').inner_text()=='0' and q('meter').last.evaluate('e=>e.value')==0
  ctl.press('End');assert q('#jc-b').inner_text()=='24' and '12' in text()
 if i==30:
  assert q('.jc-cut').all_text_contents()==['0–2 s','2–5 s','5–6 s']
  sw.press('Enter');assert q('.jc-cut').all_text_contents()==['0–1 s','1–4 s','4–5 s']
 if i==31:
  ctl.press('End');assert '0 m' in text()
  sw.press('Enter');assert '4 m' in text() and q('#jc-camera').get_attribute('x')=='29'
 if i==32:
  left=json.loads(q('#jc-spec').inner_text());sw.press('Enter');right=json.loads(q('#jc-spec').inner_text())
  assert left['input']==None and right['input']=='IMG001' and right['duration_s']==left['duration_s']==2
  assert q('#jc-input-image img').evaluate('async e=>{await e.decode();return e.naturalWidth}')>0
 if i==33:
  handle=q('.jc-handle').last
  assert handle.evaluate('x=>getComputedStyle(x).transform')!='none';sw.press('Enter')
  assert handle.evaluate('x=>getComputedStyle(x).transform')=='none'
 if i==35:
  assert '3.25' in before
  for sel in q('.jc-scores select').all():sel.select_option('4')
  sw.press('Enter');assert '4.00' in text() and 'veto' in text().lower()
 if i in (36,37):
  assert not any(url.endswith('.wav')for url in events)
  if i==36:
   assert '3500' in text();ctl.press('End');assert '2500' in text() and '2.90' in q('.jc-script time').inner_text()
  else:
   assert not q('.jc-cues').is_visible();q('#jc-heard').fill('bebas');q('.jc-bench summary').press('Enter');assert q('.jc-cues').is_visible()
  for sound in q('.jc-player audio').all():
   assert sound.get_attribute('preload')=='none'
   sound.evaluate('e=>e.play()')
   for cue in range(2):
    q('.jc-cues p').nth(cue).locator('xpath=self::*[contains(@class,"jc-said")]').wait_for(state='attached',timeout=7000)
    assert q('.jc-said').count()==1
    position=sound.evaluate('e=>e.currentTime')
    assert (0<=position<2.22 if cue==0 else 2.29<=position<=4.0),position
   for _ in range(65):
    if sound.evaluate('e=>e.ended'):break
    p.wait_for_timeout(120)
   result=sound.evaluate("e=>({duration:e.duration,file:e.currentSrc.split('/').pop(),ended:e.ended,failed:e.error?.code||0})")
   assert result['duration']==4 and result['ended'] and not result['failed']
   trace.append(dict(lang=lang,theme=theme,before_click=0,**result))
  assert q('.jc-said').count()==0
  for a in q('.jc-bench a[download]').all():
   with p.expect_download() as dl:a.press('Enter')
   assert digest(dl.value.path())==digest(W/'sound'/dl.value.suggested_filename)
 if i==38:
  assert q('#jc-vtt').is_disabled() and '200 ms' in text()
  ctl.press('ArrowLeft');ctl.press('ArrowLeft')
  with p.expect_download() as dl:q('#jc-vtt').press('Enter')
  vtt=dl.value.path().read_text()
  assert vtt==q('#jc-spec').text_content() and vtt.count('00:00:03.000')==2
 if i==39:
  assert '1 s' in before
  ctl.press('ArrowLeft');assert text().startswith('6 s') and 'HOLD' not in text() and 'TAHAN' not in text()
 tools.append(dict(key=k,lang=lang,theme=theme,before=before,after=text(),passed=True))
 if not pilot and ((lang=='id' and theme=='light') or (lang=='en' and theme=='dark')):
  q('.jc-bench').evaluate("e=>e.scrollIntoView({block:'center'})")
  p.screenshot(path=str(Z/(k+'-'+lang+'.jpg')),type='jpeg',quality=78)
def check(k,i):
 q=p.locator;m=data[k];d=m['workshop'];events.clear()
 assert p.goto(base+route[k][lang]).status==200
 assert p.evaluate("document.documentElement.dataset.theme")==theme
 assert q('.jc-start strong').text_content()==d['audience'][lang]
 assert q('.jc-key:visible').count()==0 and q('[data-item-check]').count()==2
 assert q('.jc-scale dd').first.text_content().endswith(d['veto'][lang])
 assert m['lab'] and m['sources'] and all((W/route[m1][lang]).exists() for m1 in [*m['lab'],d['sample'],d['next']])
 assert p.evaluate("document.documentElement.scrollWidth-innerWidth")<=0
 assert not any(u.endswith(('.wav','.mp4'))for u in events)
 test_instrument(i)
 res=p.evaluate("""()=>{const btn=document.querySelector('#jc-report');btn.click();
 const guarded=document.activeElement.id==='jc-value-1';return {guarded,results:Array.from(document.querySelectorAll('[data-item-check]'),el=>{
 let input=el.querySelector('input'),key=el.querySelector('.jc-key'),check=el.querySelector('[data-try]'),status=el.querySelector('[role=status]');
 check.click();let blank=key.hidden&&status.textContent.length>0;
 input.value='X-☼';check.click();let wrong=el.dataset.outcome==='review'&&key.hidden===false&&input.getAttribute('aria-invalid')==='true';
 el.querySelector('[data-clear]').click();return {blank,wrong,reset:key.hidden&&!input.value&&!status.textContent};
 })}}""")
 assert res['guarded'] and all(all(v.values()) for v in res['results']),res
 for j,(a,b,f) in enumerate([('test','expected','feedback'),('transferTest','transferExpected','transferFeedback')],1):
  n=q(f'[data-item-check="{j}"]');field=n.locator('input')
  assert n.locator('label').text_content()==d[a][lang]
  field.fill(d[b][lang]);field.press('Enter')
  assert n.get_attribute('data-outcome')=='match' and n.locator('.jc-key p').text_content()==d[f][lang] and n.locator('.jc-key').is_visible()
  if j==1:assert not q('.jc-key').last.is_visible()
 q('#guided').fill(m['prompt'][lang]);q('#transfer').fill(d['transferFeedback'][lang]);q('#jc-reflect').fill(d['veto'][lang])
 with p.expect_download() as dl:q('#jc-report').press('Enter')
 doc=get(dl.value.path())
 assert doc['review']=='PENDING_REVIEW' and doc['language']==lang and doc['module']==k
 assert doc['guided']==m['prompt'][lang] and doc['transfer']==d['transferFeedback'][lang] and doc['reflection']==d['veto'][lang]
 assert [r['match'] for r in doc['attempts']]==[False,False,True,True]
 assert [sha(v['output'].encode()) for v in doc['archive']]==[answers[k][n]['text_sha256']for n in ('weak','prompt')]
 assert p.evaluate("document.documentElement.scrollWidth-innerWidth")<=0
 if i in [1,5,16,25,27,28,29,30,31,32,33,35,36,37,38,39,40] and ((lang=='id' and theme=='light') or (lang=='en' and theme=='dark')):
  q('.jc-end summary').press('Enter');p.evaluate('window.scrollTo(0,0)');audit(k)
 checks.append(dict(key=k,lang=lang,theme=theme,width=w,negative=res,answer_status=doc['checks'],export_sha=digest(dl.value.path()),open_work=doc['review'],passed=True))
version=''
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch();version=b.version
  for lang in ('id','en'):
   for theme,w in [('light',1280),('dark',320)]:
    if pilot and ((lang=='id')!=(theme=='light')):continue
    p=b.new_page(viewport=dict(width=w,height=900),color_scheme=theme,reduced_motion='reduce')
    p.set_default_timeout(9000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda v:events.append(v.url) if v.url.startswith(base) else errors.append(v.url))
    for i in jobs:
     k='PA%02d'%i;check(k,i)
    print(lang,theme,len(checks),len(trace),flush=True);save()
    p.close()
  b.close()
except Exception:
 errors.append([k,lang,theme,traceback.format_exc()]);raise
finally:
 s.shutdown();save()
assert not errors
if not pilot:assert len(checks)==160 and len(audits)==34 and len(trace)==12 and len(tools)==52
