"""Browser accessibility tree checks for newly mounted study controls, both languages, loopback only."""
from validate import *
from playwright.sync_api import sync_playwright, expect
H=E/'rc4';items=rows(H/'lessons.csv')
stamp=treeID(tree(W))
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
root='http://127.0.0.1:%d/'%s.server_port
checks=[];errors=[]
def ax(session,role,name=None):
 nodes=session.send('Accessibility.queryAXTree',{'nodeId':session.send('DOM.getDocument')['root']['nodeId'],'role':role,**({'accessibleName':name} if name else {})})['nodes']
 return [n for n in nodes if not n['ignored']]
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch()
  for lang in ('id','en'):
   p=b.new_page(viewport={'width':390 if lang=='id' else 1280,'height':850},color_scheme='dark' if lang=='en' else 'light',reduced_motion='reduce')
   p.set_default_timeout(8000)
   p.on('request',lambda req:errors.append(req.url) if not req.url.startswith(root) else None)
   p.on('pageerror',lambda x:errors.append(str(x)))
   session=p.context.new_cdp_session(p)
   for r in items:
    assert r['website_sha256']==stamp
    p.goto('about:blank')  # independent navigation, no retained HTMLVideoElement
    p.goto(root+r['route_'+lang])
    el=p.locator('#proof-'+r['entry'])
    editor=el.locator('textarea');editor.wait_for()
    label=editor.evaluate("x=>x.labels[0].innerText.trim()")
    assert label and ax(session,'textbox',label),r['entry']
    names=[];desc=None
    if r['id'].startswith('VID'):
     assert not p.locator('.pf-screen video').count()
     el.locator('.pf-play').press('Enter')
     group='Pause to observe' if lang=='en' else 'Jeda untuk mengamati'
     cue=el.get_by_role('group',name=group,exact=True)
     assert len(ax(session,'group',group))==1
     names=['Start','Middle','End'] if lang=='en'else['Awal','Tengah','Akhir']
     for name in names:
      pos=cue.get_by_role('button',name=name,exact=True)
      expect(pos).to_be_enabled(timeout=8000)
      pos.press('Enter')
      assert pos.is_enabled() and ax(session,'button',name) and pos.evaluate('x=>x===document.activeElement'),(r['entry'],lang,name,pos.is_enabled(),len(ax(session,'button',name)),p.evaluate('document.activeElement.outerHTML.slice(0,100)'))
     desc=el.locator('video').evaluate("v=>document.getElementById(v.getAttribute('aria-describedby')).innerText.trim()")
     raw=session.send('Accessibility.getFullAXTree')['nodes']
     assert desc and any(' '.join(n.get('description',{}).get('value','').split())==' '.join(desc.split())for n in raw if not n['ignored']),(r['entry'],desc)
    checks.append(dict(entry=r['entry'],language=lang,editor=label,focus_names=names,description=desc))
   print(lang,len(checks),flush=True)
   p.close()
  b.close()
finally:
 s.shutdown();s.server_close()
 dump(H/'accessibility.json',dict(website_sha256=stamp,utc=now,checks=checks,errors=errors,scope='Chromium accessibility tree. No manual screen reader or speech output test.'))
assert len(checks)==58 and not errors and sum(len(x['focus_names']) for x in checks)==48
