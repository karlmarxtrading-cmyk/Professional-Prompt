"""Browser acceptance probes. No servers outside loopback, no writes to external services."""
from pathlib import Path
import functools,json,threading,http.server
PROJECT = "VC09"
def probe(p,n,old=False):
 r=p.locator('[data-demo][data-version="'+('a' if old else 'b')+'"]').first
 r.wait_for();p.set_default_timeout(3500)
 def b(i):return r.locator('button').nth(i)
 def fill(i,v):r.locator('input,textarea').nth(i).fill(v)
 def click(i):b(i).focus();b(i).press('Enter')
 def txt():return r.inner_text()
 def note():return r.locator('.d-note').inner_text()
 def choose(i,v):r.locator('select').nth(i).select_option(str(v))
 def edge():return any(x in note() for x in ['Periksa','Check','HOLD','Isi','Use two'])
 def dump(i):
  with p.expect_download() as d:click(i)
  return Path(d.value.path()).read_text(encoding='utf8')
 i=int(n[2:]);literal='<img src=x onerror=alert(1)>'
 if i==1:
  click(0);assert b(0).get_attribute('aria-expanded')=='true';p.keyboard.press('Escape');assert b(0).get_attribute('aria-expanded')=='false';click(1);return '03' in txt() and r.locator('[tabindex="-1"]').evaluate('x=>x===document.activeElement')
 if i==2:
  for _ in range(4):
   question=r.locator('h3').inner_text()
   click(int('3 ×' not in question and '?' in question and 'bukti' not in question and 'Evidence' not in question))
  assert '4 / 4' in note(),note()
  if not r.locator('button').count():return False
  click(0);return '0 / 4' in note()
 if i==3:
  p.evaluate("localStorage.removeItem('jp.VC03')");p.reload();click(0);assert 'RAG' not in txt();click(1);click(1);click(1);assert 'RAG' in txt();click(1);p.reload();return 'PRD' in txt()
 if i==4:
  click(0);assert edge();fill(0,literal);fill(1,'2027-01-01');click(0);assert not r.locator('img').count()
  if r.locator('button').count()<3:return False
  click(1);fill(0,'Plan B');click(0);p.reload();assert 'Plan B' in txt();click(2);return 'Plan B' not in txt()
 if i==5:
  choose(0,2);assert r.locator('a').count()==1;r.locator('a').first.press('Enter');p.wait_for_timeout(100)
  ok=p.url.endswith('#work-Arus') and ('sungai' in txt() or 'river' in txt().lower())
  if ok:r.locator('a').first.press('Enter');p.wait_for_timeout(50);assert r.locator('a').count()==1
  return ok
 if i==6:
  fill(0,'xyxyx');assert not r.locator('.d-row').count();fill(0,'');choose(0,2);choose(1,0);return '35.000' in r.locator('.d-row').first.inner_text()
 if i==7:
  click(0);ok='550000' in note();click(5);click(5);return ok and 'Rp 0' in note()
 if i==8:
  fill(0,'-1');assert edge();fill(0,'100');fill(1,'12,25');fill(2,'0.55');return '12.80' in note() and '87.20' in note()
 if i==9:
  choose(0,1);assert r.locator('meter').count()==2;assert r.locator('meter').evaluate_all('m=>m.reduce((s,x)=>s+x.value,0)')==50;return '50' in note()
 if i==10:
  fill(0,'');assert edge();fill(0,literal+'\n**test**');assert not r.locator('img').count();assert literal in dump(0);return r.locator('strong').count()==1
 if i==11:
  fill(0,'A');fill(1,'A');assert edge();fill(1,'Lock');choose(0,2);return '9:16' in dump(1)
 if i==12:
  fill(0,'Zoom');fill(1,'0');click(0);assert edge();fill(1,'2');click(0);click(4);assert '8 s' in note();return json.loads(dump(-1))[1][0]=='Zoom'
 if i==13:
  click(0);assert edge();fill(0,'Name');click(0);click(1);assert 'Name' in note() and r.locator('[aria-invalid=true]').count();fill(2,'A');click(1);return note()=='OK'
 if i==14:
  click(0);s=note();click(1);a=note();click(1);return '09:00' in s and a!=note() and '10:00' in note()
 if i==15:
  assert b(0).is_disabled();click(1);click(-1);assert b(0).is_disabled();click(1);p.reload();ok=b(0).is_enabled();click(0);return ok
 if i==16:
  fill(0,'!');assert not r.locator('.d-row').count();fill(0,'AI');ok=r.locator('span').first.inner_text()=='AI';choose(0,2);return ok and not r.locator('.d-row').count()
 if i==17:
  fill(0,'81');assert edge();fill(0,'40');p.reload();ok='50%' in note();click(0);return ok and '0%' in note()
 if i==18:
  fill(0,literal);assert edge();fill(1,'A');fill(2,'B');return not r.locator('img').count() and literal in dump(0)
 if i==19:
  click(1);assert r.locator('dialog').is_visible();p.keyboard.press('Escape');assert b(1).evaluate('x=>document.activeElement===x');click(2);return r.locator('.invert').count()==1
 if i==20:
  for a,goal in [('[]','HOLD'),('{','HOLD'),('[{"id":"a","status":"FAIL"}]','HOLD'),('[{"id":"a","status":"PASS"}]','GO')]:
   fill(0,a);click(0);assert goal in note()
  return True
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
def run(browser,folder,n):
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(folder)));threading.Thread(target=server.serve_forever,daemon=True).start()
 res={}
 try:
  for old in ([True,False] if int(n[2:])<11 else [False]):
   p=browser.new_page(viewport={'width':390,'height':820});p.set_default_timeout(3500)
   try:
    p.goto('http://127.0.0.1:%d/'%server.server_port+('before-' if old else '')+'index.html')
    res['draft' if old else 'revision']=probe(p,n,old)
   finally:p.close()
 finally:server.shutdown();server.server_close()
 return res
if __name__=='__main__':
 from playwright.sync_api import sync_playwright
 with sync_playwright() as pw:
  b=pw.chromium.launch();r=run(b,Path(__file__).parent,PROJECT);print(r);assert r['revision'] and not r.get('draft');b.close()
