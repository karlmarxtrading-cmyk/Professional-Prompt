"""Browser checks for the extended builder, protected routes, error cases, video and clipboard."""
import sys,json,threading,hashlib,traceback,os,time
from pathlib import Path as P
from playwright.sync_api import sync_playwright
from serve import server
R=P(__file__).resolve().parents[1];W=R/'website';E=R/'evidence/final';routes=json.loads((W/'data/routes.json').read_text());s=server()
threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port;log=[];console=[]
def nav(p,k,l):p.goto(base+routes[k][l]);p.set_default_timeout(4000)
def check(n,fn):
 try:log.append(dict(name=n,data=fn(),passed=True))
 except Exception:
  error=traceback.format_exc()[-650:];print(n,error);log.append(dict(name=n,data=error,passed=False))
def builder(l):
 p=b.new_page();nav(p,'builder',l)
 modes=p.locator('#composer-mode option').evaluate_all('x=>x.map(a=>a.value)');results={}
 for m in modes:
  p.locator('#composer-mode').select_option(m)
  fields=p.locator('[data-composer="'+m+'"] textarea');submit=p.locator('[data-copy="builder-result"]')
  assert submit.is_disabled()
  for j,x in enumerate(fields.all()):x.fill('same')
  assert submit.is_disabled()
  for j,x in enumerate(fields.all()):x.fill('text '+str(j)+' / <em>Π</em>')
  if m=='video':
   fields.nth(3).fill('abc');assert submit.is_disabled()
   fields.nth(3).fill('6 s')
  assert not submit.is_disabled()
  preview=p.locator('#builder-preview');draft=preview.input_value()+' ✓';preview.fill(draft)
  assert not p.locator('#builder-result em').count()
  for ext in ['md','txt','json']:
   with p.expect_download() as d:p.locator('[data-format='+ext+']').click()
   data=P(d.value.path()).read_text()
   assert (json.loads(data)['prompt']==draft if ext=='json' else draft in data)
  results[m]=fields.count()
 p.close();return results
def kit(l):
 p=b.new_page()
 p.add_init_script('''localStorage.setItem("jp.theme","?");localStorage.setItem("jp.VC03","{");localStorage.setItem("jp.VC04","{}");localStorage.setItem("jp.VC15","[-1]");sessionStorage.setItem("jp.language-transfer","bad")''')
 for k in ('VC03','VC04','VC15','VC17'):
  nav(p,k,l);assert p.locator('[data-version=b] button').count() and p.locator('html').get_attribute('data-theme') in ['light','dark']
 nav(p,'find',l);p.locator('#global-query').fill('GEX0010');p.locator('#global-results a').first.wait_for();p.wait_for_timeout(300)
 assert any('/pa10/' in x for x in p.locator('#global-results a').evaluate_all("a=>a.map(x=>x.href)"))
 nav(p,'collection',l);p.locator('#col-studio').select_option('audio');assert p.locator('[data-item]:visible').count()==4
 nav(p,'PA04',l);p.locator('#guided').fill('<script>document.body.dataset.bad=1</script>');p.locator('#transfer').fill('A & B')
 with p.expect_download() as file:p.locator('[data-save=exercise]').click()
 assert '<script>' in P(file.value.path()).read_text() and p.locator('body').get_attribute('data-bad') is None
 p.locator('.jp-grade').locator('..').locator('summary').click()
 for j,sel in enumerate(p.locator('.jp-grade select').all()):sel.select_option(str(j))
 p.locator('.jp-grade textarea').fill('S1')
 assert '6 / 16' in p.locator('.jp-grade output').inner_text()
 nav(p,'VC10',l);p.locator('[data-version=b] textarea').fill('<b>Hi</b>');assert not p.locator('[data-version=b] b').count()
 p.close();return 'corrupt storage, GEX record, audio filter, export, rubric, inert user text'
def fallback(l):
 p=b.new_page();p.add_init_script('''Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{throw Error()}}});document.execCommand=()=>false;Object.defineProperty(window,"localStorage",{get:()=>{throw Error("blocked")}})''')
 nav(p,'IMG001',l);p.locator('[data-copy=exact]').press('Enter')
 assert p.locator('dialog textarea').input_value()==p.locator('#exact').text_content()
 p.keyboard.press('Escape');assert p.locator('[data-copy=exact]').evaluate('x=>x===document.activeElement')
 nav(p,'VC17',l);p.locator('[data-demo] input').fill('40');assert p.locator('progress').get_attribute('value')=='40'
 p.close();p=b.new_page(java_script_enabled=False)
 for k in ['home','PA01','IMG001','VC01']:
  nav(p,k,l);assert p.locator('main a').count()>0 and (k=='home' or p.locator('#exact').text_content())
 p.close();return 'manual copy, focus return, blocked storage, no-JS navigation + reading'
def video(l):
 p=b.new_page();msgs=[];p.on('request',lambda req:msgs.append(req.url.split('/')[-1]))
 nav(p,'video',l);assert not any('.mp4' in u for u in msgs)
 p.locator('.play').press('Enter');p.wait_for_timeout(1300);p.evaluate('document.querySelector("video").playbackRate=2')
 for _ in range(48):
  if p.evaluate('document.querySelector("video").ended'):break
  p.wait_for_timeout(200)
 out=p.evaluate('''()=>{let v=document.querySelector('video');return {ended:v.ended,width:v.videoWidth,duration:v.duration,cues:v.textTracks[0].cues?.length,frames:v.getVideoPlaybackQuality().totalVideoFrames,source:v.currentSrc.split('/').pop()}}''')
 assert out['ended'] and out['cues']==3 and out['frames']>60,out
 p.close();return out
def tri(l):
 p=b.new_page(viewport={'width':390,'height':860},color_scheme='dark');p.on('pageerror',lambda e:console.append(str(e)))
 nav(p,'home',l);p.locator('.jp-tile').first.click();p.locator('.jp-card h2 a').first.click()
 p.locator('[data-version=b] button').nth(1).press('Enter');assert p.locator('[data-version=b] p[tabindex]').is_visible()
 nav(p,'LABP03',l);p.locator('[data-pro] textarea').fill('{"seats":2}');p.locator('[data-pro] button').first.click()
 assert p.locator('[data-pro] pre').get_attribute('data-state')=='match'
 nav(p,'IMG133',l);assert p.locator('.jp-reader img').first.evaluate('async i=>{await i.decode();return i.naturalWidth>0}')
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 nav(p,'VC09',l);p.locator('[data-version=b] select').first.select_option('1');assert '50' in p.locator('[data-version=b] .d-note').inner_text()
 p.close();return 'mobile dark → VC01 via studio, LABP03, IMG133 decode, VC09 table and total'
with sync_playwright() as pw:
 for engine,path in [('chromium',''),('firefox','firefox-1572/firefox/firefox.exe'),('webkit','webkit-2388/Playwright.exe')]:
  binary=R.parent/'engines'/path
  try:b=getattr(pw,engine).launch(executable_path=str(binary) if path and binary.exists() else None,timeout=18000)
  except Exception as er:log.append(dict(name=engine,passed=False,data=str(er)[:280]));continue
  for l in ('id','en'):
   check(engine+'-'+l,lambda:tri(l))
   if engine=='chromium':
    for f in [builder,kit,fallback,video]:check(f.__name__+'-'+l,lambda:f(l))
  b.close()
s.shutdown()
(E/'browser/extras.json').write_text(json.dumps(dict(checks=log,errors=console),indent=1))
print(len(log),[x['name'] for x in log if not x['passed']],console)
