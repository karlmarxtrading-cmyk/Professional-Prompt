"""Chromium's exposed accessibility tree and user-visible fallback. No speech output claimed."""
from validate import *
from playwright.sync_api import sync_playwright
api=server();threading.Thread(target=api.serve_forever,daemon=True).start()
base='http://127.0.0.1:%s/'%api.server_port
z=E/'recovery';routes=get(W/'data/routes.json')
traces=[];printlog=[];network=[];issues=[]
def enter(k):
 global route
 route=k
 r=p.goto(base+routes[k][lang],wait_until='load')
 assert r.status==200
 p.evaluate('document.fonts.ready')
def text(k):return k.get('value','') if k else ''
def capture(phase,focus=False):
 tree0=cdp.send('Accessibility.getFullAXTree')['nodes']
 visible=[x for x in tree0 if not x.get('ignored')]
 selected=[];focus_names=[]
 for x in visible:
  props={a['name']:text(a.get('value'))for a in x.get('properties',[])}
  role=text(x.get('role'));name=text(x.get('name'))
  if props.get('focused') and role not in ['RootWebArea','WebArea']:
   focus_names.append([role,name])
  if role in ['heading','status','alert','searchbox','textbox','combobox','main','DisclosureTriangle','Video']or props.get('focused'):
   selected.append([role,name[:160],{k:v for k,v in props.items() if k in ['live','atomic','level','focused','required','expanded']}])
 assert any(node[0]=='heading' and node[1] and node[2].get('level')==1 for node in selected)
 if focus:assert any(x[1]for x in focus_names),(phase,focus_names)
 traces.append(dict(lang=lang,key=route,phase=phase,nodes=len(visible),focus=focus_names,landmarks=selected))
 return visible
try:
 with sync_playwright()as w:
  b=w.chromium.launch()
  for lang in ['id','en']:
   p=b.new_page(viewport={'width':1280,'height':820},reduced_motion='reduce')
   p.set_default_timeout(12000)
   p.on('pageerror',lambda e:issues.append(str(e)))
   p.on('request',lambda r:network.append(r.url)if not r.url.startswith((base,'blob:','data:'))else None)
   cdp=p.context.new_cdp_session(p);cdp.send('Accessibility.enable')
   enter('methods');p.locator('#jp-topic').focus();capture('combobox',True)
   p.keyboard.press('Tab');p.locator('#jp-find').fill('no match xyz 891')
   zero=capture('empty results',True)
   expect='Tidak ada hasil' if lang=='id' else 'No matches'
   assert any(expect in text(v.get('name'))for v in zero)
   assert any(rr[0]=='status'and rr[2].get('live')=='polite' for rr in traces[-1]['landmarks'])
   p.locator('#jp-find').fill('');p.keyboard.press('Tab');p.keyboard.press('Enter')
   capture('disclosure open',True)
   assert any(rr[2].get('expanded') for rr in traces[-1]['landmarks'])
   enter('rec:P001');control=p.locator('input[data-token]').first;control.focus()
   missing=capture('missing input',True);name=traces[-1]['focus'][0][1]
   assert '[TOPIK]'in name and ('Topik'if lang=='id'else'Topic')in name
   assert ('Isi bidang' if lang=='id' else 'Fill in') in p.locator('#missing').inner_text()
   control.fill('kursi');assert not p.locator('#missing').text_content()
   capture('filled input',True)
   enter('V01');capture('silent comparison')
   enter('PA34');capture('screen demo')
   enter('404');capture('404 actions')
   enter('library')
   p.route('**/*',lambda rt:rt.abort() if rt.request.resource_type in ['fetch','xhr']else rt.continue_())
   p.reload(wait_until='load')
   msg='Indeks belum tersedia' if lang=='id' else 'The index could not be loaded'
   p.get_by_text(msg,exact=False).first.wait_for(state='visible')
   failed=capture('offline index error')
   assert any(msg in text(v.get('name'))for v in failed)
   assert p.locator('#pagination a').last.is_visible() and p.locator('#results .card').count()==24
   p.unroute('**/*');p.close()
   p=b.new_page(viewport={'width':1280,'height':820},reduced_motion='reduce')
   p.on('pageerror',lambda e:issues.append(str(e)))
   p.on('request',lambda r:network.append(r.url)if not r.url.startswith((base,'blob:','data:'))else None)
   p.emulate_media(media='print')
   for k in ['home','methods','rec:P001','lesson:19','PA34','V01','404']:
    enter(k);p.emulate_media(media='print');assert p.evaluate('matchMedia("print").matches');title=p.locator('main h1').first
    assert title.is_visible()
    body=p.locator('main').inner_text()
    assert len(body)>50 and title.inner_text() in body
    if k=='methods':
     p.locator('#jp-topic').wait_for(state='hidden')
     assert p.evaluate('matchMedia("print").matches') and not p.locator('#jp-topic').is_visible()
    printlog.append(dict(route=k,lang=lang,h1=title.inner_text(),print_sha=sha(body.encode()),start=body[:280]))
   p.close()
  b.close()
finally:api.shutdown();api.server_close()
assert not network and not issues and len(traces)==18 and len(printlog)==14
dump(z/'accessible.json',dict(website_sha256=treeID(tree(W)),time=now,mode='Native Chromium AX tree, print emulation and local controlled failed index. No speech engine or human AT test.',checks=traces,print=printlog,external=network,errors=issues))
print('AX states',len(traces),'print',len(printlog),network,issues)
