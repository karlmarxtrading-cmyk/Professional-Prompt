"""Individual adversarial or boundary-state checks complementing the 20 normal project probes."""
from validate import *
from playwright.sync_api import sync_playwright
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
routes=get(W/'data/routes.json');base='http://127.0.0.1:%d/'%s.server_port
folder=E/'project-review';folder.mkdir(exist_ok=True)
errors=[];checks=[]
conditions=['Repeated Escape on collapsed menu','Incorrect answer on first attempt','Corrupt saved record','Whitespace-only task with a date','Unrecognised portfolio fragment','Whitespace query with empty matches','Increment beyond 99 items','Three decimal places','Reset week filter after changing selection','Literal untrusted markup','Same subject and constraint after trimming','Shot exceeds 60 seconds','Duplicate field title after trimming','Repeated attempt on a reserved slot','Move before the first column','Conflicting term and filter','Fractional page','Missing owner','Reopen and dismiss modal twice','Two records with one ID']
def exercise(i):
 key='VC%02d'%i
 p=b.new_page(viewport=dict(width=390,height=844),reduced_motion='reduce',color_scheme='dark' if lang=='en' else 'light')
 p.set_default_timeout(4500)
 p.on('pageerror',lambda e:errors.append([key,str(e)]))
 p.on('request',lambda r:errors.append([key,r.url]) if not r.url.startswith((base,'data:','blob:')) else None)
 p.goto(base+routes[key][lang]+('#work-NoMatch' if i==5 else ''))
 root=p.locator('[data-demo][data-version=b]').first
 def txt():return root.inner_text()
 def note():return root.locator('.d-note').inner_text()
 def press(n):root.locator('button').nth(n).press('Enter')
 def fill(n,t):
  el=root.locator('input,textarea').nth(n)
  if el.get_attribute('type')=='date':el.fill(t);return
  el.focus();p.keyboard.press('Control+a');p.keyboard.insert_text(t)
 def invalid():return 'Periksa' in note() or 'Check' in note()
 if i==1:
  press(0);p.keyboard.press('Escape');p.keyboard.press('Escape')
  assert root.locator('button').first.get_attribute('aria-expanded')=='false' and root.locator('button').first.evaluate('e=>e===document.activeElement')
 elif i==2:
  q=root.locator('h3').inner_text()
  press(1 if '3 ×' in q or 'bukti' in q or 'Evidence' in q else 0)
  assert '0 / 4' in note() and q!=root.locator('h3').inner_text()
 elif i==3:
  p.evaluate("localStorage.setItem('jp.VC03','{')");p.reload()
  assert '1 / 3' in note() and 'RAG' in txt();press(1);assert '2 / 3' in note()
 elif i==4:
  fill(0,'  ');fill(1,'2027-02-28');press(0);assert invalid() and root.locator('button').count()==1
 elif i==5:assert root.locator('a').count()==3 and 'NoMatch' not in txt()
 elif i==6:
  fill(0,'   xxxxx ');assert not root.locator('.d-row').count()
  fill(0,'   ');assert root.locator('.d-row').count()==4
 elif i==7:
  root.locator('button').first.focus()
  for t in range(100):p.keyboard.press('Enter')
  assert '× 99' in txt() and '× 100' not in txt()
 elif i==8:fill(2,'0.005');assert invalid()
 elif i==9:
  el=root.locator('select');el.press('End');assert '40' in note()
  el.press('Home');assert '90' in note() and root.locator('meter').count()==4
 elif i==10:
  fill(0,'<svg onload=alert(1)></svg>')
  assert root.locator('svg').count()==0 and '<svg onload' in txt()
 elif i==11:fill(0,'Biru  ');fill(1,' Biru');assert note() in ('Isi dua bidang berbeda.','Use two distinct fields.') and root.locator('pre').text_content()==''
 elif i==12:fill(0,'Laut');fill(1,'61');press(0);assert invalid() and '61 s' not in txt()
 elif i==13:
  fill(0,'Nama');press(0);fill(0,' Nama  ');press(0)
  assert invalid() and root.locator('input').count()==3
 elif i==14:
  press(2);first=note();press(2);assert note()!=first and '11:00' in note()
 elif i==15:
  assert root.locator('button').first.is_disabled();press(1);press(-1);assert root.locator('button').last.is_disabled() and root.locator('button').first.is_disabled()
 elif i==16:
  fill(0,'RAG');root.locator('select').press('End')
  assert not root.locator('.d-row').count()
 elif i==17:fill(0,'78.5');assert invalid()
 elif i==18:fill(0,'Rini');fill(1,'Baca catatan');fill(2,' ');assert invalid() and not root.locator('pre').text_content()
 elif i==19:
  for _ in range(2):
   press(1);p.keyboard.press('Escape');p.wait_for_timeout(100)
   assert root.locator('dialog').is_hidden() and root.locator('button').nth(1).evaluate('e=>e===document.activeElement')
 elif i==20:
  fill(0,'[{"id":"item","status":"PASS"},{"id":"item","status":"PASS"}]');press(0);assert 'HOLD' in note()
 screen=folder/(key+'-'+lang+'.jpg')
 root.screenshot(path=str(screen),type='jpeg',quality=86)
 checks.append(dict(key=key,lang=lang,condition=conditions[i-1],state=txt(),status=note(),image=screen.name,sha=digest(screen),passed=True))
 p.close()
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch()
  for lang in ['id','en']:
   for i in range(1,21):
    try:exercise(i)
    except Exception as x:
     print('Failed',lang,i,str(x)[:150],flush=True);errors.append([lang,i,repr(x)])
  b.close()
finally:
 s.shutdown()
 dump(folder/'results.json',dict(website_sha256=treeID(tree(W)),checks=checks,errors=errors,utc=now))
print(len(checks),errors[:2]);assert len(checks)==40 and not errors
