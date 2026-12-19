"""Verify personal copies and exports with browser events on every page offering them."""
from validate import *
from playwright.sync_api import sync_playwright
z=E/'parity';routes=get(W/'data/routes.json');jobs=[]
for k,paths in routes.items():
 for lang,path in paths.items():
  if 'data-save=' in (W/path).read_text(encoding='utf8'):jobs.append((k,lang,path))
assert len(jobs)==170
api=server();threading.Thread(target=api.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%api.server_port;errors=[];log=[];dialogs=[]
def open_parent(q):
 q.evaluate('e=>{for(let n=e.parentNode;n&&n!==document;n=n.parentNode)if(n.tagName==="DETAILS")n.open=true}')
def save(sel,expected):
 control=q('[data-save='+sel+']');open_parent(control)
 with p.expect_download()as ev:control.press('Enter')
 f=ev.value;doc=f.path().read_text(encoding='utf8')
 assert doc==expected,(k,sel,doc[:100],expected[:100])
 return digest(f.path())
try:
 with sync_playwright()as pw:
  browser=pw.chromium.launch()
  ctx=browser.new_context(permissions=['clipboard-write','clipboard-read'],reduced_motion='reduce',viewport={'width':390,'height':880})
  p=ctx.new_page();q=p.locator;p.set_default_timeout(8000)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('request',lambda a:errors.append(a.url) if not a.url.startswith((base,'data:','blob:')) else None)
  for lang in ('id','en'):
   p.goto(base+routes['case'][lang]);a=q('[data-lightbox]').first;a.press('Enter');close=q('#close-lightbox')
   assert close.is_visible() and q('#lightbox-img').get_attribute('alt')==a.locator('img').get_attribute('alt') and q('#lightbox-img').get_attribute('alt')
   close.press('Enter');p.locator('[data-lightbox]:focus').wait_for(state='attached')
   assert not q('dialog').is_visible()
   dialogs.append(dict(lang=lang,restored=True))
  for k,lang,path in jobs:
   p.goto(base+path)
   doc=dict(key=k,language=lang);a='Draft / '+k+' · '+lang+' <A>\n✓';b='Transfer '+k
   if q('#draft').count():
    open_parent(q('#draft'));q('#draft').fill(a);q('[data-dup]').press('Enter')
    from playwright.sync_api import expect
    expect(p.locator('#toast')).to_have_text('Teks disalin.' if lang=='id' else 'Text copied.')
    assert q('#toast').get_attribute('role')=='status' and q('#toast').get_attribute('aria-live')=='polite'
    assert p.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==a,(k,lang)
    doc.update(copy=True,notice=True)
   if q('[data-save=exercise]').count():
    open_parent(q('#guided'));open_parent(q('#transfer'));q('#guided').fill(a);q('#transfer').fill(b);doc['exercise']=save('exercise',a+'\n\n'+b)
   if not q('[data-save=grade]').count():
    assert 'copy' in doc
    log.append(doc);continue
   grade=q('.jp-grade');open_parent(grade)
   for control in grade.locator('select').all():control.select_option('3')
   assert '12 / 16' not in grade.locator('output').inner_text()
   grade.locator('textarea').fill(a)
   assert '12 / 16' in grade.locator('output').inner_text()
   expected=grade.locator('label').evaluate_all("a=>a.map(t=>t.firstChild.textContent+' · '+t.lastElementChild.value)")
   assert a in expected[-1]
   doc['grade']=save('grade','\n'.join(expected+[grade.locator('output').inner_text()]))
   log.append(doc)
   if len(log)%30==0:print(len(log),flush=True)
  browser.close()
finally:
 api.shutdown();api.server_close()
 dump(z/'actions.json',dict(website_sha256=treeID(tree(W)),when=now,checks=log,dialogs=dialogs,errors=errors))
assert not errors and len(log)==170 and sum('grade'in x for x in log)==150 and sum('copy'in x for x in log)==130 and sum('exercise'in x for x in log)==80
