"""Interact with the final local website. One row per screen, locale, scheme and scenario."""
import os,hashlib,threading,traceback,json,sys,time,datetime,subprocess
from pathlib import Path as P
from playwright.sync_api import sync_playwright
from serve import server
R=P(__file__).resolve().parents[1];W=R/'website';E=R/'evidence/final/browser';E.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'src'))
from project_test import probe
routes=json.loads((W/'data/routes.json').read_text())
def digest(q):return hashlib.sha256(P(q).read_bytes()).hexdigest()
def js(name):return json.loads((W/('data/pro/'+name+'.json')).read_text())
shots=json.loads((R/'src/data/pilot.json').read_text())
cases=[['Train','Teachers','2','Cases'],['2','Late </data>'],['{"seats":2}'],['3','3'],['1','2'],['2','{"state":"full"}'],['1','2'],['Mei kursi'],['CSV','CSV','2','1'],['1','/'],['R1','1','1'],['1'],['2','2'],['3','2','Left'],['3','1','Right'],['3','2','Handle'],['2','3','1','1'],['2','Macro','3','4','4'],['1','2','3','5'],['1','1','2','3','2']]
bad=['0','1','bad','1','2','1','3','xxx','1','3','R2','1','1','1','2','1','9','90','4','1'];idx=[2,0,0,0,0,0,0,0,2,0,0,0,1,1,1,1,0,0,0,4]
s=server();threading.Thread(target=s.serve_forever,daemon=True).start();base='http://127.0.0.1:%s/'%s.server_port
res=[];errors=[];traffic=[];engine={};mode=sys.argv[1]
def run(label,fn):
 try:
  value=fn()
  res.append(dict(key=label,lang=l,theme=theme,passed=True,observed=value))
 except Exception:
  msg=traceback.format_exc()[-880:];print('FAIL',label,l,theme,msg[-300:],flush=True)
  res.append(dict(key=label,lang=l,theme=theme,passed=False,observed=msg))
def dump():
 (E/(mode+'.json')).write_text(json.dumps(dict(tested=str(datetime.datetime.now(datetime.timezone.utc)),engine=engine,checks=res,errors=errors),indent=1,ensure_ascii=False))
def goto(k):
 traffic.clear()
 response=p.goto(base+routes[k][l],wait_until='load');assert response.status==200
 assert p.locator('html').get_attribute('data-theme')==theme
 assert p.locator('html').get_attribute('lang')==l
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
def snap(k):
 p.evaluate('document.fonts.ready');p.screenshot(path=str(E/f'{k}-{l}-{theme}.jpg'),quality=70,animations='disabled')
def await_js(code):
 for _ in range(45):
  if p.evaluate(code):return
  p.wait_for_timeout(100)
 raise AssertionError(code+' timed out '+str(p.evaluate('document.querySelector("video")?.error?.message')))
def startclip():
 assert not any('.mp4' in x for x in traffic),traffic
 p.locator('.play').click()
 await_js('document.querySelector("video").currentTime>0.15')
 p.evaluate('''()=>{let v=document.querySelector("video");v.pause();v.currentTime=2}''')
 await_js('!document.querySelector("video").seeking')
 return p.evaluate('''()=>{const v=document.querySelector("video");return [v.duration,v.videoWidth,v.videoHeight,v.textTracks[0].cues?.length]}''')
def lab(i):
 k='LABP%02d'%i;goto(k);r=p.locator('[data-pro]');f=r.locator('.jp-fields input,.jp-fields textarea,.jp-fields select')
 check=r.locator('button').first;out=r.locator('pre')
 check.press('Enter');assert out.get_attribute('data-state') in ['empty','review']
 def assign(j,v):
  el=f.nth(j)
  if el.evaluate('e=>e.tagName')=='SELECT':el.select_option(v)
  else:el.fill(v)
 data=cases[i-1].copy()
 if i==8 and l=='en':data[0]='May seats'
 assert f.count()==len(data)
 for j,v in enumerate(data):assign(j,v)
 assign(idx[i-1],bad[i-1]);check.click();assert out.get_attribute('data-state')=='review',out.inner_text()
 if i==12:
  inp=p.locator('#view-demo input');inp.press_sequentially('zzz');inp.press('Control+a');inp.press('Backspace')
 if i==18:startclip()
 assign(idx[i-1],data[idx[i-1]]);check.click()
 assert out.get_attribute('data-state')=='match',out.inner_text()
 ans=out.inner_text()
 if i in (9,11,19):
  with p.expect_download() as f2:r.locator('button').nth(-2).click()
  payload=P(f2.value.path()).read_text()
  assert payload.startswith({9:'{',11:'# PRD',19:'WEBVTT'}[i]),payload
 with p.expect_download() as d:r.locator('button').last.click()
 assert ans.strip() in P(d.value.path()).read_text(encoding='utf-8').strip()
 snap(k)
 r.locator('button').nth(1).click();assert out.inner_text()=='' and r.locator('button').last.is_disabled()
 return dict(negative='review',result=ans,reset=True,export=True)
def demo(k):
 p.evaluate('localStorage.clear()');goto(k)
 snap(k);assert probe(p,k)
 return 'revised UI and boundary probe passed'
def cp(k,expected):
 goto(k);assert p.locator('#exact').text_content()==expected
 p.locator('[data-copy=exact]').click();await_js('window.sent!==undefined')
 assert p.evaluate('window.sent')==expected
 for _ in range(8):
  if p.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==expected:break
  p.wait_for_timeout(40)
 else:raise AssertionError('clipboard mismatch')
 if k.startswith('VC'):
  with p.expect_download() as d:p.locator('a[download]').first.click()
  assert digest(d.value.path())==js('projects')[k]['sha256']
 if k.startswith('IMG'):
  p.locator('.jp-prompt details').last.locator('summary').click();p.locator('#draft').fill('<b>α & β</b>')
  with p.expect_download() as d:p.locator('[data-save=draft]').click()
  assert P(d.value.path()).read_text()=='<b>α & β</b>'
  p.locator('#undo-draft').click();assert p.locator('#draft').input_value()==expected
  p.go_back()
 return hashlib.sha256(expected.encode()).hexdigest()
def journeys():
 for j,k in enumerate(['web','image','video','write','ads','edu']):
  goto('home');p.locator('.jp-tile').nth(j).press('Enter');p.wait_for_url(base+routes[k][l]);snap(k)
  if k=='video':
   data=startclip();assert data[0]>6 and data[-1]==3,data
  else:
   first=p.locator('.jp-card h2 a').first;dest=first.evaluate('a=>a.href');first.click();p.wait_for_url(dest,wait_until='load');assert p.locator('[data-demo],#exact').count()>0
 return 6
def filters():
 goto('collection');p.locator('#col-mode').select_option('photo')
 items=p.locator('[data-item]:visible');assert items.count()==5
 items.first.locator('button').click();p.locator('#col-saved').check();p.reload();assert items.count()==1
 p.locator('#col-query').fill('<img src=x onerror=alert(1)>');assert items.count()==0
 p.locator('#col-reset').click();assert items.count()==65
 goto('PA01');p.locator('[data-complete]').click();goto('academy');assert '1 / 40' in p.locator('#resume').inner_text()
 goto('PA01');p.locator('[class-notes] summary').click();assert p.locator('[class-notes]').get_attribute('open') is None
 p.locator('#guided').fill('One invitation');p.locator('[class-notes] summary').click();assert p.locator('[class-notes]').get_attribute('open') is not None
 goto('LABP19');p.locator('[data-locale="'+('en' if l=='id' else 'id')+'"]').click();assert 'labp19/' in p.url
 return 'bookmark, empty, reset, progress, feedback, locale'
def journeys_saved():return filters()
with sync_playwright() as pw:
 b=pw.chromium.launch();engine['chromium']=b.version
 for l in ['id','en']:
  for theme in (['light','dark'] if mode!='copy' else ['light']):
   c=b.new_context(permissions=['clipboard-read','clipboard-write'],color_scheme=theme,viewport={'width':390 if theme=='dark' else 1280,'height':880},reduced_motion='reduce')
   p=c.new_page();p.set_default_timeout(4300)
   p.on('pageerror',lambda e:errors.append(str(e)));p.on('request',lambda x:traffic.append(x.url) if x.url.startswith(base) else None if x.url.startswith(('blob:','data:')) else errors.append(x.url))
   p.on('console',lambda m:errors.append(m.text[:300]) if m.type=='error' else None)
   p.add_init_script("const write=navigator.clipboard.writeText.bind(navigator.clipboard);navigator.clipboard.writeText=s=>{window.sent=s;return write(s)}")
   p.goto(base)
   if mode=='labs':
    for i in range(1,21):run('LABP%02d'%i,lambda:lab(i))
   if mode=='demos':
    for k in js('projects'):run(k,lambda:demo(k))
   if mode=='copy':
    for k,row in {**js('modules'),**js('projects')}.items():run(k,lambda:cp(k,row['prompt']['en']))
    for row in shots:
     if 'before' not in row['key']:run(row['key'],lambda:cp(row['key'],row['args']['prompt']))
   if mode=='journeys':
    run('studio',journeys);run('filters',filters)
   dump();c.close()
 b.close()
s.shutdown();dump();print(mode,len(res),'checks',sum(not x['passed'] for x in res),'failed',len(errors),'errors')
