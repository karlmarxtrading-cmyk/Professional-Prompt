"""Additional keyboard, state transfer, local failure recovery and lab UI tests."""
import json, os, threading, traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
from serve import server
root=Path(__file__).resolve().parents[1]
evidence=root/'evidence/browser'
pages=json.loads((root/'website/data/routes.json').read_text())
store=json.loads((root/'src/data/records.json').read_text());by_id={x['id']:x for x in store}
results=[]; server_instance=server()
threading.Thread(target=server_instance.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server_instance.server_port}/'
def check(g,case,ok,detail=None):results.append(dict(gate=g,case=case,**{'pass':bool(ok),'detail':detail}))
def openpage(p,key,locale):p.goto(base+pages[key][locale]);p.wait_for_load_state()
def snap(p,key):p.screenshot(path=str(evidence/'screenshots'/(key+'.jpg')),quality=72)
def switch(p,locale):p.locator(f'[data-locale="{locale}"]').click()
with sync_playwright() as w:
 browser=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox','--disable-dev-shm-usage'])
 for lang in ['id','en']:
  alt='en' if lang=='id' else 'id'
  for theme in ['light','dark']:
   ctx=browser.new_context(color_scheme=theme,viewport={'width':390,'height':844});p=ctx.new_page();p.set_default_timeout(4500)
   case=lang+'-'+theme+' '
   try:
    for key in ['home','rec:P001','builder','lab:fuzzy','lab:capstone','about','case']:
     openpage(p,key,lang);p.locator('#theme').select_option(theme)
     # Exercise every currently visible enabled tabbable element, from a fresh document.
     desired=p.evaluate("""()=>[...document.querySelectorAll('a[href],button,input,select,textarea,summary,[tabindex="0"]')].filter(e=>!e.disabled && e.tabIndex>=0 && e.checkVisibility() && e.getClientRects().length>0).map((e,i)=>{e.dataset.qaTab=i;return i})""")
     p.evaluate('document.activeElement.blur()');p.locator('.skip-link').focus()
     hits=set();rings=0
     for n in range(len(desired)+10):
      val=p.evaluate("""()=>{let e=document.activeElement,s=getComputedStyle(e);return [e.dataset.qaTab??null,s.outlineStyle,s.outlineWidth]}""")
      if val[0] is not None:
       hits.add(int(val[0]));rings+=val[1] not in ('none','') and float(val[2].replace('px','') or '0')>0
      p.keyboard.press('Tab')
      if len(hits)==len(desired):break
     missing=sorted(set(desired)-hits);check('A11Y02',case+key+' keyboard reaches all visible controls',not missing and rings>=len(desired)-1,{'controls':len(desired),'missing':missing,'visible_rings':rings})
    openpage(p,'rec:P001',lang);p.locator('[data-token]').first.fill('π + ½');switch(p,alt);check('FUN09',case+' custom variable survives language change',p.locator('[data-token]').first.input_value()=='π + ½' and 'π + ½' in p.locator('#filled').inner_text())
    openpage(p,'builder',lang);p.locator('#composer-mode').select_option('video');p.locator('[data-composer=video] textarea').first.fill('Shot ABC');switch(p,alt);check('LOC01',case+' builder mode and draft survive language change',p.locator('#composer-mode').input_value()=='video' and 'Shot ABC' in p.locator('#builder-result').inner_text())
    openpage(p,'lab:capstone',lang);p.locator('#project-title').fill('π project');p.locator('#project-note').fill('E + ½');switch(p,alt);check('FUN13',case+' project journal retained across language switch',p.locator('#project-note').input_value()=='E + ½' and 'π project' in p.locator('#cap-report').inner_text() and p.evaluate("sessionStorage.getItem('jp.language-transfer')===null"))
    for i,l in [('GM038','hi'),('GM039','ko')]:
     openpage(p,'rec:'+i,lang);check('LOC03',case+i+' original and two genuine translations',p.locator('#original').get_attribute('lang')==l and p.locator('#translation').text_content()==by_id[i]['translations'][lang] and p.locator('#translation-other').text_content()==by_id[i]['translations'][alt])
    openpage(p,'rec:GM099',lang);check('FUN10',case+' historical source is distinguished from its class adaptation',p.locator('#original').inner_text()==by_id['GM099']['public_adaptation']['en'] and by_id['GM099']['original']['sha256'] in p.locator('.notice').first.inner_text())
    # Test the genuine failure branch. A retry must recover the local index and leave static routes available.
    pattern='**/data/search/*-practical.json';p.route(pattern,lambda r:r.abort())
    openpage(p,'library',lang);p.locator('#results-count button').wait_for();has_static=p.locator('#results a').count()>0; snap(p,'index-error-'+lang+'-'+theme)
    p.unroute(pattern);p.locator('#results-count button').click();p.locator('#results-count').filter(has_text='444').wait_for();check('FUN11',case+' fetch failure retains static links and retry recovers',has_static)
    p.locator('#query').fill('zzzz_nonexistent_fixture');p.locator('#results .card').first.wait_for(state='detached');snap(p,'empty-'+lang+'-'+theme)
    openpage(p,'rec:GM128',lang);snap(p,'no-media-'+lang+'-'+theme)
    for key in [k for k in pages if k.startswith('lab:')]:
     openpage(p,key,lang)
     if key=='lab:capstone':ok=p.locator('[data-step]').count()==8 and p.locator('a[download="PRD.md"]').count()==1
     else:
      out=p.locator('#lab-output');initial=out.inner_text();p.locator('#run').click();stepped=out.inner_text()
      ok=bool(initial and stepped and out.get_attribute('role')=='status')
      if key=='lab:rl':ok=ok and p.locator('.cell-map [data-state="visited"] b').inner_text() in stepped.split(' · ')[1]
      if key=='lab:search':ok=ok and p.locator('.cell-map li').count()==9
      if key=='lab:fuzzy':ok=ok and p.locator('meter').count()==2
      if key=='lab:attention':ok=ok and p.locator('meter').count()==3
      p.locator('#restart').click();ok=ok and out.inner_text()==initial
     check('FUN12',case+key+' operative control, accessible result and reset',ok)
   except Exception:check('FUN15',case+' supplemental run',False,traceback.format_exc()[-1200:])
   ctx.close()
 browser.close()
server_instance.shutdown()
(evidence/'interaction.json').write_text(json.dumps({'checks':results},indent=1,ensure_ascii=False))
print(len(results),'tests.',[(x['gate'],x['case'],x['detail']) for x in results if not x['pass']][:15])
