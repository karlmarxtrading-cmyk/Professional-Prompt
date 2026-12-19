"""Real-browser QA for the current build. All servers and requests stay on loopback."""
import argparse,collections,hashlib,json,os,re,threading,time,traceback,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
from serve import server
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence/browser';E.mkdir(exist_ok=True);shots=E/'screenshots';shots.mkdir(exist_ok=True)
p=argparse.ArgumentParser();p.add_argument('suite',choices=['journeys','layout','axe','performance','engines']);args=p.parse_args();suite=args.suite
s=server();threading.Thread(target=s.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{s.server_port}/';routes=json.loads((ROOT/'website/data/routes.json').read_text());records=json.loads((ROOT/'src/data/records.json').read_text());rid={r['id']:r for r in records}
checks=[];messages=[];external=set();versions={};extra={}
def rec(g,name,success,detail=None):
 checks.append({'gate':g,'case':name,'pass':bool(success),'detail':detail})
 if not success:print('FAIL',g,name,str(detail)[:300],flush=True)
def dump():
 (E/(suite+'.json')).write_text(json.dumps({'checks':checks,'browser_versions':versions,'normal_console_errors':messages,'external_requests':sorted(external),'measurements':extra},ensure_ascii=False,indent=1))
def nav(pg,key,loc='id'):return pg.goto(base+routes[key][loc],wait_until='load',timeout=15000)
def note(pg):
 pg.on('pageerror',lambda err:messages.append(str(err)))
 pg.on('console',lambda m:messages.append(m.text) if m.type=='error' and '404' not in m.text and 'favicon' not in m.text else None)
 pg.on('request',lambda r:external.add(r.url) if not r.url.startswith((base,'blob:','data:')) else None)
def take(pg,n):
 pg.evaluate('document.fonts.ready')
 pg.evaluate("""async()=>{await Promise.all([...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.width>0&&r.height>0&&r.top<innerHeight&&r.bottom>0&&!i.closest("[hidden]")}).map(i=>i.decode().catch(()=>null)))}""")
 pg.screenshot(path=str(shots/(n+'.jpg')),quality=70,animations='disabled')
for key,path in [('FIREFOX_BIN','firefox-1572/firefox/firefox.exe'),('WEBKIT_BIN','webkit-2388/Playwright.exe')]:
 path=ROOT.parent/'engines'/path
 if path.exists():os.environ.setdefault(key,str(path))
def launch(p,engine):return getattr(p,engine).launch(timeout=15000,**({'executable_path':os.environ.get('CHROMIUM_BIN'),'args':['--no-sandbox','--disable-dev-shm-usage']} if engine=='chromium' else {'executable_path':os.environ.get(engine.upper()+'_BIN')}))
def wait_loaded(pg):pg.locator('#results-count').filter(has_text=re.compile('hasil|results')).wait_for(timeout=12000)
def measure(pg):return pg.evaluate('({page:document.documentElement.scrollWidth,viewport:document.documentElement.clientWidth})')
def journeys(b):
 for l in ['id','en']:
  for theme in ['light','dark']:
   label=l+'-'+theme;ct=b.new_context(viewport={'width':1280,'height':900},permissions=['clipboard-read','clipboard-write']);pg=ct.new_page();note(pg);pg.set_default_timeout(6500)
   try:
    nav(pg,'library',l);pg.locator('#theme').select_option(theme);wait_loaded(pg)
    pg.locator('#query').fill('P001');pg.wait_for_timeout(230);rows=pg.locator('#results .card');rec('FUN02',label+' exact ID ranked first',rows.first.locator('a').get_attribute('href').endswith('p001/index.html'))
    filt=pg.locator('.filter-panel summary');filt.click();pg.locator('#filter-collection').select_option('practical');pg.locator('#filter-level').select_option('guided');rec('FUN03',label+' intersecting filters',rows.count()==1,rows.count())
    pg.locator('#results [data-cardcopy]').first.click();pg.locator('#toast').filter(has_text=re.compile('disalin|copied')).wait_for();rec('LOC05',label+' exact original copied from result',pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==rid['P001']['original']['text'])
    pg.locator('#results a').first.click();pg.locator('[data-copy=translation]').click();rec('FUN04',label+' translated multiline clipboard',pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==rid['P001']['translations']['en'])
    pg.locator('[data-copy=original]').click();rec('LOC05',label+' original on detail in either locale',pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==rid['P001']['original']['text'])
    cp=pg.locator('[data-copy=filled]');initial=cp.is_disabled();literal='Aljabar & <b>π</b> $&';pg.locator('[data-token="[TOPIK]"]').fill(literal);cp.click();rec('FUN05',label+' exact literal substitution and missing-field validation',initial and literal in pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n') and pg.locator('#filled b').count()==0)
    pg.locator('[data-fav]').click();pg.reload();rec('FUN06',label+' bookmark survives reload',pg.locator('[data-fav]').get_attribute('aria-pressed')=='true')
    pg.goto(pg.url+'?q=fuzzy#custom');other='en' if l=='id' else 'id';pg.locator('[data-locale="'+other+'"]').click();rec('FUN09',label+' route/query/fragment preserved',pg.url.endswith(routes['rec:P001'][other]+'?q=fuzzy#custom'),pg.url.replace(base,'/'));rec('LOC01',label+' same record across languages',pg.locator('#original').inner_text()==rid['P001']['original']['text'])
    rec('FUN08',label+' explicit theme persisted',pg.locator('html').get_attribute('data-theme')==theme)
    nav(pg,'library',l);wait_loaded(pg);pg.locator('.filter-panel summary').click();pg.locator('[data-filter=saved]').check();rec('FUN06',label+' saved filter',pg.locator('#results .card').count()==1);pg.locator('#results [data-fav]').first.click();rec('FUN11',label+' empty saved state',pg.locator('#results .card').count()==0 and bool(pg.locator('#results-count').inner_text()))
    pg.locator('#reset-filter').click();pg.locator('#pagination button').last.click();rec('FUN03',label+' second page has next 24 items',pg.locator('#results .card').count()==24 and 'P025' in pg.locator('#results .card').first.inner_text());pg.locator('#reset-filter').click()
    pg.locator('#query').fill('camera');pg.wait_for_timeout(230);rec('FUN02',label+' bilingual camera synonym',pg.locator('#results .card').count()>0)
    pg.locator('#query').fill('zzzzzzzzzzzz');pg.wait_for_timeout(230);rec('FUN11',label+' empty search',pg.locator('#results .card').count()==0);take(pg,'empty-'+label);pg.locator('#reset-filter').click()
    nav(pg,'lesson:06',l);pg.locator('.lesson-tools details summary').click();rec('FUN07',label+' exercise explanation opens',pg.locator('.lesson-tools details').get_attribute('open') is not None)
    pg.locator('[data-complete]').click();pg.reload();ok=pg.locator('[data-complete]').get_attribute('aria-pressed')=='true';pg.locator('.pager a').last.click();rec('FUN07',label+' next lesson and persisted progress',ok and routes['lesson:07'][l] in pg.url)
    nav(pg,'lab:fuzzy',l);pg.locator('[data-input=temp]').fill('25');rec('FUN12',label+' fuzzy known overlap', '50%' in pg.locator('#lab-output').inner_text())
    nav(pg,'lab:capstone',l);pg.locator('[data-step="1"]').check();pg.locator('#project-title').fill('Project π');pg.locator('#project-note').fill('Fixture ✓');pg.locator('[data-copy=cap-report]').click();txt=pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')
    with pg.expect_download() as event:pg.locator('#export-md').click()
    downloaded=Path(event.value.path()).read_text();rec('FUN13',label+' 8-step journal Markdown clipboard and export',txt.strip()==downloaded.strip() and '- [x] 01' in txt and 'Fixture ✓' in txt and len(pg.locator('.steps li').all())==8)
    rec('FUN13',label+' brainstorming and PRD templates available',all(pg.request.get(a.get_attribute('href') if a.get_attribute('href').startswith('http') else __import__('urllib.parse',fromlist=['urljoin']).urljoin(pg.url,a.get_attribute('href'))).ok for a in pg.locator('a[download]').all()))
    nav(pg,'builder',l);modes=pg.locator('#composer-mode option').evaluate_all('(ns)=>ns.map(n=>n.value)')
    for mode in modes:
     pg.locator('#composer-mode').select_option(mode);inputs=pg.locator('[data-composer="'+mode+'"] textarea');disabled=pg.locator('[data-copy=builder-result]').is_disabled()
     for j,field in enumerate(inputs.all()):field.fill('π field '+str(j))
     pg.locator('[data-copy=builder-result]').click();rec('FUN05',label+' '+mode+' builder',disabled and 'π field 0' in pg.evaluate('navigator.clipboard.readText()').replace('\r\n','\n'))
    nav(pg,'rec:GM124',l);rec('FUN10',label+' input status and source location',('Input reference only' if l=='en' else 'Referensi masukan saja') in pg.locator('aside').inner_text() and 'concept-sidebar.ts' in pg.locator('aside details').text_content())
    nav(pg,'rec:GM127',l);rec('FUN10',label+' documented output with rights hold','Cymber_Coffee' in pg.locator('aside details').text_content() and pg.locator('aside').inner_text().find('output' if l=='en' else 'terdokumentasi')>=0)
    nav(pg,'find',l);pg.locator('#global-query').fill('fuzzy');pg.wait_for_timeout(270);rec('FUN02',label+' global search includes course content',pg.locator('#global-results a[href*="lab/"],#global-results a[href*="learn/"],#global-results a[href*="belajar/"],#global-results a[href*="glosarium/"],#global-results a[href*="glossary/"]').count()>0)
    nav(pg,'about',l);pg.once('dialog',lambda d:d.dismiss());pg.locator('#clear-store').click();still=pg.evaluate("localStorage.getItem('jp.done.06')")== '1';pg.once('dialog',lambda d:d.accept());pg.locator('#clear-store').click();pg.wait_for_load_state();rec('FUN06',label+' cancel and confirm clear',still and pg.evaluate("localStorage.getItem('jp.done.06')") is None)
   except Exception as e:rec('FUN15',label+' full journey',False,repr(e)[:500]);take(pg,'failure-'+label)
   ct.close();dump()
 # Denied clipboard and browser storage separately exercise fallbacks.
 ctx=b.new_context();ctx.add_init_script("""Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{throw Error('denied')}}});document.execCommand=()=>false;Object.defineProperty(window,'localStorage',{get(){throw Error('denied')}})""");p=ctx.new_page();nav(p,'rec:B01');p.locator('[data-copy=original]').click();rec('FUN04','Denied both clipboard mechanisms selects exact multiline text in manual dialog',p.locator('dialog textarea').input_value()==rid['B01']['original']['text'] and not p.locator('#toast').inner_text());p.keyboard.press('Escape');p.locator('[data-fav]').click();rec('FUN06','Denied storage allows in-memory bookmark with notice',p.locator('[data-fav]').get_attribute('aria-pressed')=='true' and bool(p.locator('#toast').inner_text()));ctx.close()
 ctx=b.new_context(java_script_enabled=False,viewport={'width':390,'height':844});p=ctx.new_page()
 for l in ['id','en']:
  nav(p,'rec:P001',l);o=p.locator('#original').inner_text();p.locator('#original').select_text() if hasattr(p.locator('#original'),'select_text') else p.evaluate("()=>{let r=document.createRange();r.selectNodeContents(document.querySelector('#original'));getSelection().removeAllRanges();getSelection().addRange(r)}");selected=p.evaluate('getSelection().toString()');original_url=__import__('urllib.parse',fromlist=['urljoin']).urljoin(p.url,p.locator('a[download="P001.txt"]').get_attribute('href'));ok=selected==o.rstrip('\n') and p.request.get(original_url).body()==rid['P001']['original']['text'].encode()
  nav(p,'lesson:06',l);rec('FUN14',l+' no-JS lesson, code and manual prompt selection',ok and p.locator('.reading pre').count()>0 and p.locator('.main-nav').is_visible());nav(p,'library',l);p.locator('#pagination a').last.click();p.wait_for_url(base+routes['page:2'][l],wait_until='load',timeout=15000);rec('FUN14',l+' no-JS static pagination',p.locator('#results .card').count()==24 and 'P025' in p.locator('#results .card').first.inner_text())
 ctx.close()
def engines(p):
 for engine in ['chromium','firefox','webkit']:
  gate={'chromium':'ENG06','firefox':'ENG07','webkit':'ENG08'}[engine]
  try:b=launch(p,engine);versions[engine]=b.version
  except Exception as err:rec(gate,engine+' launch',False,str(err)[:650]);continue
  for l in ['id','en']:
   for w in [390,1280]:
    try:
     ct=b.new_context(viewport={'width':w,'height':844},color_scheme='dark',reduced_motion='reduce');pg=ct.new_page();note(pg);pg.set_default_timeout(6500);nav(pg,'home',l)
     system=pg.locator('html').get_attribute('data-theme')=='dark';pg.emulate_media(color_scheme='light');pg.evaluate("()=>new Promise(r=>{if(document.documentElement.dataset.theme==='light')return r();let n=0,t=setInterval(()=>{if(document.documentElement.dataset.theme==='light'||++n>30){clearInterval(t);r();}},50)})");rec('FUN08',f'{engine}/{l}/{w} follows live system theme',system and pg.locator('html').get_attribute('data-theme')=='light')
     if w==390:
      btn=pg.locator('.menu-toggle');btn.focus();pg.keyboard.press('Enter');active=pg.evaluate("document.activeElement.matches('.main-nav a')");pg.keyboard.press('Escape');rec('FUN01',engine+l+' keyboard mobile menu',active and pg.evaluate("document.activeElement.matches('.menu-toggle')") and btn.get_attribute('aria-expanded')=='false')
     nav(pg,'library',l);wait_loaded(pg);pg.locator('#query').fill('GM127');pg.wait_for_timeout(200);pg.locator('#results a').first.click();exact=pg.locator('#original').inner_text()==rid['GM127']['original']['text']
     nav(pg,'lab:search',l);pg.locator('#run').click();step='1' in pg.locator('#lab-output').inner_text()
     nav(pg,'case',l);a=pg.locator('[data-lightbox]').first;a.focus();pg.keyboard.press('Enter');opened=pg.locator('dialog').is_visible();pg.keyboard.press('Escape');rec('A11Y05',engine+l+str(w)+' dialog dismissal and focus restoration',opened and not pg.locator('dialog').is_visible() and pg.evaluate("document.activeElement.matches('[data-lightbox]')"))
     red=pg.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches && getComputedStyle(document.documentElement).scrollBehavior==='auto'")
     rec(gate,f'{engine} {l} {w}px navigation/filter/lab/lightbox/reflow',exact and step and red and measure(pg)['page']==w)
     response=pg.goto(base+('en/' if l=='en' else '')+'not/a/real/page');rec('ENG09',f'{engine} {l} styled deep HTTP 404',response.status==404 and pg.locator('html').get_attribute('lang')==l and pg.locator('.brand img').first.evaluate('i=>i.complete&&i.naturalWidth>0'));ct.close()
    except Exception as e:rec(gate,f'{engine} {l} {w}',False,repr(e)[:500])
  b.close();dump()
ARCH=['home','learn','lesson:06','lesson:exercises','library','rec:P001','rec:GM124','practice','builder','lab:fuzzy','lab:capstone','case','glossary','find','about','404','academy','web','image','collection','methods','PA01','PA23','PA34','compare','IMG001','VC01','VC08','VC19','LABP03','LABP12','LABP14','LABP19','prolabs']
def layout(b):
 widths=[320,360,390,430,768,1024,1440,1920];geometry={};overflow=[];targets=[]
 for l in ['id','en']:
  for theme in ['light','dark']:
   ct=b.new_context(viewport={'width':1440,'height':900},color_scheme=theme);pg=ct.new_page();note(pg)
   for key in ARCH:
    nav(pg,key,l);pg.evaluate('document.fonts.ready');pg.locator('#theme').select_option(theme)
    for w in widths:
     pg.set_viewport_size({'width':w,'height':844 if w<=430 else 900})
     m=measure(pg)
     if m['page']>m['viewport']:overflow.append([l,theme,key,w,m])
     if w in (390,1440) or (theme=='light' and key=='home' and w in (320,768,1024)):
      take(pg,f'{key.replace(":","-")}-{l}-{theme}-{w}')
     if key=='home' and theme=='light' and w in (320,390,768,1024,1440):
      geometry[f'{l}-{w}']=pg.evaluate("""()=>Object.fromEntries(['.brand img','.header-inner','.hero-title','.site-footer'].map(k=>{let n=document.querySelector(k),r=n.getBoundingClientRect(),s=getComputedStyle(n);return [k,[r.width,r.height,s.fontFamily,s.color,s.fontSize]]}))""")
     if w==320 and theme=='light' and key in ('home','library','builder'):
      targets.append([l,key,pg.evaluate("""()=>[...document.querySelectorAll('.header-actions button,.header-actions a,.header-actions select')].map(n=>({width:n.getBoundingClientRect().width,height:n.getBoundingClientRect().height})).filter(x=>x.width)""")])
   for factor in [2,4]:
    # Use a fixed 1280-pixel physical canvas: viewport and DPR change together as browser zoom does.
    zoomctx=b.new_context(viewport={'width':1280//factor,'height':900//factor},device_scale_factor=factor,color_scheme=theme)
    zoom=zoomctx.new_page();nav(zoom,'lesson:06',l);m=zoom.evaluate('({doc:document.documentElement.scrollWidth,viewport:innerWidth,dpr:devicePixelRatio})')
    take(zoom,f'zoom-{factor}-{l}-{theme}');rec('A11Y04',f'{l}-{theme} {factor*100}% equivalent reflow, fixed physical canvas',m['doc']==m['viewport'] and m['viewport']*m['dpr']==1280,m);zoomctx.close()
   for key in ['lesson:06','rec:P001','PA01']:
    nav(pg,key,l);pg.emulate_media(media='print');ok=pg.evaluate("getComputedStyle(document.querySelector('.site-header')).display==='none'&&getComputedStyle(document.body).backgroundColor==='rgb(255, 255, 255)'");rec('A11Y06',l+theme+key+' print',ok);pg.pdf(path=str(E/(key.replace(':','-')+'-'+l+'-print.pdf')),format='A4',print_background=True);pg.emulate_media(media='screen')
   ct.close();dump()
 extra.update({'viewport_widths':widths,'archetypes':ARCH,'overflow':overflow,'geometry':geometry,'touch_target_samples':targets});rec('VIS05','Viewport sweep: 34 archetypes × 8 widths × 2 locales × 2 themes',not overflow,overflow[:12]);rec('VIS03','Dark-theme screenshots recorded on all 34 archetypes in both locales',all((shots/f'{k.replace(":","-")}-{l}-dark-390.jpg').exists() for k in ARCH for l in ['id','en']))
def axe(b):
 code=(ROOT/'tests/vendor/axe.min.js').read_text();allviol=[];reports=[]
 for l in ['id','en']:
  for theme in ['light','dark']:
   ct=b.new_context(viewport={'width':1024,'height':820},color_scheme=theme);pg=ct.new_page()
   for key in ARCH:
    nav(pg,key,l);pg.evaluate('document.fonts.ready');pg.locator('#theme').select_option(theme);pg.evaluate(code)
    report=pg.evaluate("""async()=>{let r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {passes:r.passes.length,incomplete:r.incomplete.map(x=>x.id),violations:r.violations.map(x=>({id:x.id,impact:x.impact,help:x.help,nodes:x.nodes.slice(0,7).map(n=>({target:n.target,summary:n.failureSummary}))}))}}""")
    reports.append([l,theme,key,report]);allviol.extend([[l,theme,key,x] for x in report['violations']]);extra['axe']=reports;dump()
   ct.close()
 rec('A11Y01','Axe across all representative pages, locales and themes',not any(r[3]['impact'] in ('serious','critical') for r in allviol),len(allviol));rec('A11Y03','Axe text contrast checks across all representative pages',not any(r[3]['id']=='color-contrast' for r in allviol),len([r for r in allviol if r[3]['id']=='color-contrast']))
def performance(b):
 metrics=[]
 for i in range(3):
  ct=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3,is_mobile=True,has_touch=True);pg=ct.new_page();cdp=ct.new_cdp_session(pg)
  cdp.send('Network.enable');cdp.send('Network.setCacheDisabled',{'cacheDisabled':True});cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':200000,'uploadThroughput':93750,'connectionType':'cellular3g'});cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
  pg.add_init_script("""window.jpMetric={lcp:0,cls:0};new PerformanceObserver(o=>{for(const e of o.getEntries())window.jpMetric.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(o=>{for(const e of o.getEntries())if(!e.hadRecentInput)window.jpMetric.cls+=e.value}).observe({type:'layout-shift',buffered:true})""")
  nav(pg,'home');pg.wait_for_timeout(2000);r=pg.evaluate("""()=>({...window.jpMetric,transfer:[...performance.getEntriesByType('resource'),...performance.getEntriesByType('navigation')].reduce((s,e)=>s+(e.transferSize||0),0),resources:performance.getEntriesByType('resource').map(e=>[e.name.split('/').pop(),e.transferSize])})""");metrics.append(r);ct.close()
 import statistics
 extra['runs']=metrics;extra['median_lcp_ms']=statistics.median(x['lcp'] for x in metrics);extra['median_cls']=statistics.median(x['cls'] for x in metrics)
 rec('ENG05','Cold mobile lab median LCP ≤2500 ms, CLS ≤0.1 and home transfer ≤600 KB',0<extra['median_lcp_ms']<=2500 and extra['median_cls']<=.1 and max(r['transfer'] for r in metrics)<=600000,{k:v for k,v in extra.items() if k!='runs'})
with sync_playwright() as p:
 try:
  if suite=='engines':engines(p)
  else:
   b=launch(p,'chromium');versions['chromium']=b.version
   {'journeys':journeys,'layout':layout,'axe':axe,'performance':performance}[suite](b);b.close()
 except Exception as e:rec('ENG06',suite+' runner',False,traceback.format_exc()[-1800:])
finally_write=True
if suite in ('engines','journeys','layout'):
 rec('ENG03','Browser console / page exception log',not messages,messages[:8]);rec('ENG04','No external runtime request on normal flows',not external,sorted(external))
dump();s.shutdown();print(suite,len(checks),'checks;',sum(not x['pass'] for x in checks),'failed',flush=True)
