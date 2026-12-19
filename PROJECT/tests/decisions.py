"""Exercise the deployed finder with keyboard, AX snapshots, live statuses and script-free HTML."""
from validate import *
from playwright.sync_api import sync_playwright
routes=get(W/'data/routes.json');z=E/'recovery'
views=z/'views';views.mkdir(exist_ok=True)
cases=[q.split('|')for q in (D/'atlas-practice.txt').read_text(encoding='utf8').splitlines()]
references={q['path']:q['sha256']for q in rows(A/'DAIR_ENGLISH_MAP.csv')}
assert len(cases)==len({q[0]for q in cases})==36
for path,*_ in cases:assert 'Prompt-Engineering-Guide-main/pages/'+path+'.en.mdx' in references
log=[];alerts=[];issues=[];external=[];ax=[];snaps=[];changes=[]
def snap(p,name):
 p.evaluate('document.fonts.ready')
 out=views/(name+'.jpg')
 p.screenshot(path=str(out),type='jpeg',quality=87);snaps.append(dict(view=name,hash=digest(out)))
def check(p):
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
def openpage(p,k,lang):
 assert p.goto(base+routes[k][lang],wait_until='load').status==200
def watch(p):
 p.on('pageerror',lambda e:issues.append(str(e)))
 p.on('request',lambda r:external.append(r.url) if not r.url.startswith((base,'data:','blob:')) else None)
def takeax(p,k,lang,theme):
 report=p.locator('main').aria_snapshot()
 (views/(k+'-'+lang+'-'+theme+'.txt')).write_text(report,encoding='utf8')
 ax.append(dict(k=k,lang=lang,theme=theme,sha=sha(report.encode())))
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch();engine=b.version
  for lang,width,theme in [('id',320,'light'),('en',1280,'dark'),('en',390,'light'),('id',1024,'dark')]:
   p=b.new_page(viewport=dict(width=width,height=920),color_scheme=theme,reduced_motion='reduce')
   p.set_default_timeout(7500);watch(p)
   openpage(p,'methods',lang)
   check(p)
   sel=p.locator('#jp-topic');q=p.locator('#jp-find');stat=p.locator('#jp-count')
   visible=p.locator('.jp-choice:visible')
   assert visible.count()==6
   sel.focus();p.keyboard.press('Tab');assert q.evaluate('x=>x===document.activeElement')
   q.fill('"><script>1</script>');assert visible.count()==0 and p.locator('script:not([src])').count()==0
   alerts.append(dict(lang=lang,theme=theme,text=stat.inner_text()))
   assert ('Tidak ada' if lang=='id' else 'No matches') in stat.inner_text()
   q.fill('');assert visible.count()==6
   for group in dict.fromkeys(row[2]for row in cases):
    sel.select_option(group)
    assert visible.count()==6
    if group=='brief':
     q.focus();p.keyboard.press('Tab')
     assert visible.first.locator('summary').evaluate('x=>document.activeElement===x')
     p.keyboard.press('Enter')
     assert visible.first.locator('details').evaluate('e=>e.open')
     p.evaluate("document.getElementById('practice').scrollIntoView({behavior:'instant'})")
     check(p);snap(p,'methods-'+lang+'-'+theme);takeax(p,'methods',lang,theme)
     p.keyboard.press('Space')
     assert not visible.first.locator('details').evaluate('e=>e.open')
    if (lang,theme)in [('id','light'),('en','dark')]:
     for j,c in enumerate(x for x in cases if x[2]==group):
      item=visible.nth(j)
      item.locator('summary').click()
      text=item.inner_text()
      assert all(v in text for v in [c[3+(lang=='en')],c[5+2*(lang=='en')],c[6+2*(lang=='en')],c[0]]),(c[0],text)
      check(p)
      href=item.locator('details a').evaluate('el=>el.href')
      assert href==base+routes[c[1]][lang],href
      log.append(dict(locale=lang,method=c[0],route=c[1],text_sha=sha(text.encode())))
      item.locator('summary').click()
   sel.select_option('all');assert visible.count()==36
   q.fill('GraphPrompt');assert visible.count()==1
   sel.select_option('audit')
   assert 'GraphPrompt' not in p.url and 'topic=audit' in p.url
   other='en' if lang=='id' else 'id'
   dest=p.locator('[data-locale="'+other+'"]').first.evaluate('e=>e.href')
   assert 'topic=audit' in dest
   p.goto(dest);assert visible.count()==6 and sel.input_value()=='audit' and q.input_value()==''
   p.goto(base+routes['methods'][lang]+'?topic=invalid');assert visible.count()==6 and sel.input_value()=='brief'
   sel.select_option('all')
   p.evaluate((R/'tests/vendor/axe.min.js').read_text(encoding='utf8'))
   violations=p.evaluate("""async()=>(await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(q=>[q.id,q.impact,q.nodes[0].failureSummary])""")
   assert not violations,violations
   openpage(p,'rec:P001',lang)
   i=p.locator('input[data-token]').first
   if not i.is_visible():i.evaluate('e=>{let n=e.parentElement;while(n){if(n.tagName==="DETAILS")n.open=true;n=n.parentElement}}')
   assert i.is_visible()
   i.evaluate("e=>e.closest('label').scrollIntoView({behavior:'instant',block:'center'})")
   snap(p,'fields-'+lang+'-'+theme)
   name=i.evaluate("e=>e.labels[0].innerText")
   assert i.get_attribute('data-token') in name
   i.fill('A $& <literal> ✓')
   p.locator('[data-locale="'+other+'"]').first.evaluate('e=>e.click()')
   p.wait_for_url(base+routes['rec:P001'][other]);p.wait_for_load_state('load')
   assert p.locator('input[data-token]').first.input_value()=='A $& <literal> ✓'
   changes.append(dict(name=name,width=width,lang=lang,theme=theme,topic_switch=True,literal_value_switch=True,violations=violations))
   missing=('en/' if lang=='en' else '')+'route-does-not-exist'
   assert p.goto(base+missing).status==404 and p.locator('html').get_attribute('lang')==lang
   check(p);takeax(p,'404',lang,theme);snap(p,'404-'+lang+'-'+theme)
   p.emulate_media(media='print');openpage(p,'methods',lang)
   assert not q.is_visible() and p.locator('h1').is_visible()
   p.close()
  for lang in ['id','en']:
   p=b.new_page(java_script_enabled=False);openpage(p,'methods',lang)
   assert p.locator('.jp-choice:visible').count()==36
   assert not p.locator('#jp-topic').is_visible()
   p.locator('.jp-choice summary').last.click()
   assert p.locator('.jp-choice details a').last.is_visible()
   p.close()
  b.close()
finally:s.shutdown();s.server_close()
assert not issues and not external and len(log)==72
dump(z/'decisions.json',dict(website_sha256=treeID(tree(W)),time=now,engine=engine,opened=log,states=changes,empty_result=alerts,errors=issues,external=external,no_js_locales=2,snapshots=snaps,ax=ax))
print('decisions',len(log),'states',len(changes),'snapshots',len(snaps),'AX',len(ax))
