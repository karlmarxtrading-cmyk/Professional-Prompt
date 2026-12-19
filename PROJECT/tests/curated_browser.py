"""All new local study pages, actual video playback and accessibility samples."""
from validate import *
from playwright.sync_api import sync_playwright
from time import monotonic
import traceback
Q=E/'curated-browser';Q.mkdir(parents=True,exist_ok=True)
routes=get(W/'data/routes.json');cards=get(D/'curated.json')
mode=sys.argv[1];test=mode=='pilot';video=mode in ('video','replay')
assert mode in ('pilot','video','pages','replay')
s=server();threading.Thread(target=s.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%s.server_port
traces=[];checks=[];errors=[];audits=[];journeys=[];requests=[];external=[];ranges=[]
axe=(R/'tests/vendor/axe.min.js').read_text(encoding='utf8')
stamp=treeID(tree(W))
samples=['gallery','cinema','experiments','credits','shotguide','S002','D01','G30','V01']
def audit(k):
 p.evaluate(axe)
 res=p.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {issues:r.violations.map(x=>[x.id,x.impact,x.nodes.slice(0,2).map(n=>[n.target,n.failureSummary])]),incomplete:r.incomplete.map(x=>x.id),passes:r.passes.length}}""")
 audits.append(dict(key=k,lang=lang,theme=theme,**res))
 if res['issues']:print(k,res['issues'][:1],flush=True)
def visit(k):
 requests.clear()
 assert p.goto(base+routes[k][lang],wait_until='load').status==200
 assert not any(x.endswith('.mp4') for x in requests)
def playback(k):
 c=cards[k]
 for a in c['assets']:
  f=W/a['path'];req=urllib.request.Request(base+a['path'],headers={'Range':'bytes=103-399'})
  with urllib.request.urlopen(req) as z:
   assert z.status==206 and z.read()==f.read_bytes()[103:400] and z.headers['Content-Type']=='video/mp4'
   ranges.append(dict(key=a['key'],status=z.status,content=z.headers['Content-Range']))
 if mode!="replay":p.evaluate("document.querySelectorAll('video').forEach(v=>v.playbackRate=2)")
 p.locator('#jf-play').press('Enter')
 t=monotonic()
 while monotonic()-t<18:
  if p.evaluate("Array.from(document.querySelectorAll('video')).every(v=>v.ended||v.error)"):break
  p.wait_for_timeout(160)
 res=p.evaluate("""Array.from(document.querySelectorAll('video'),v=>({src:v.currentSrc.split('/').pop(),duration:v.duration,width:v.videoWidth,height:v.videoHeight,ended:v.ended,frames:v.getVideoPlaybackQuality().totalVideoFrames,dropped:v.getVideoPlaybackQuality().droppedVideoFrames,error:v.error?.message??null}))""")
 for item,a in zip(res,c['assets'],strict=True):
  traces.append(dict(key=a['key'],lang=lang,initial_requests_mp4=0,**item))
  assert item['ended'] and not item['error'] and item['src']==a['key']+'.mp4' and item['width']==720 and item['height']==480 and item['duration']==5.125 and item['frames']>=39,item
 if k=='V01':
  p.locator('#jf-scrub').press('Home');p.locator('#jf-scrub').press('ArrowRight');p.wait_for_timeout(500)
  assert p.evaluate("Array.from(document.querySelectorAll('video')).every(v=>v.paused&&v.currentTime>0.12&&v.currentTime<0.16)")
  p.locator('#jf-play').click();p.wait_for_timeout(350);p.locator('#jf-pause').click()
  assert p.evaluate("Array.from(document.querySelectorAll('video')).every(v=>v.paused&&v.currentTime>0.15)")
  journeys.append(dict(key=k,lang=lang,paired_seek_pause=True))
 if len(traces)%10==0:print('ended',len(traces),flush=True)
def detail(k):
 c=cards[k];note=c['note'][lang]
 assert p.locator('h1').text_content()==c['title'][lang]
 assert p.locator('#jf-description p').first.text_content()==note
 res=p.evaluate("""async()=>{let pics=Array.from(document.querySelectorAll('.jf-view img,.jf-view video'),v=>{if(v.tagName=='IMG')return v;let n=new Image();n.src=v.poster;return n});await Promise.all(pics.map(i=>i.decode()));return {images:pics.map(i=>[i.src.split('/').pop(),i.naturalWidth,i.naturalHeight]),prompts:Array.from(document.querySelectorAll('.jf-in pre'),v=>v.textContent),isDark:document.documentElement.dataset.theme,raws:Array.from(document.querySelectorAll('.jf-in button[data-copy]'),b=>{window.payload=null;b.click();return window.payload}),values:Array.from(document.querySelectorAll('#jf-review td'),t=>+t.textContent),videos:Array.from(document.querySelectorAll('video'),v=>[v.getAttribute('src').split('/').pop(),v.preload,v.paused,v.controls])}}""")
 src=[v['prompt'] if 'prompt' in v else v['summary'][lang] for v in c['assets']]
 assert res['prompts']==res['raws']==src and res['isDark']==theme,(k,res)
 if c['kind']=='V':assert res['videos']==[[v['key']+'.mp4','none',True,True] for v in c['assets']]
 assert [v[0] for v in res['images']]==[a['key']+'.webp' for a in c['assets']]
 if 'scores' in c:assert res['values']==[i for t in zip(*c['scores']) for i in t]
 p.locator('#jf-review summary').first.evaluate('e=>e.click()')
 assert p.locator('#jf-description').is_visible()
 if k in samples:
  p.locator('#jf-export').press('Enter')
  assert p.locator('#jf-feedback').text_content()
  p.locator('#jf-evidence').fill(note);p.locator('#jf-test').fill('Uji posisi kamera' if lang=='id' else 'Test the camera angle')
  with p.expect_download() as dl:p.locator('#jf-export').press('Enter')
  doc=get(dl.value.path());assert doc['observation']==note and doc['study']==k and doc['language']==lang
  p.locator('[data-fav="'+k+'"]').press('Enter');assert p.evaluate("(k)=>window.Jago.get('fav.'+k)",k)=='1'
  journeys.append(dict(key=k,lang=lang,export_sha=digest(dl.value.path()),bookmark=True,invalid_feedback=True))
  p.evaluate('scrollTo(0,0)')
 checks.append(dict(key=k,language=lang,theme=theme,width=width,note_sha=sha(note.encode()),decoded=res['images'],copy_hashes=[sha(x.encode()) for x in src],preload_mp4_count=sum(x.endswith('.mp4') for x in requests),rubric=res['values']))
 assert checks[-1]['preload_mp4_count']==0
def filtering(k):
 code={'gallery':'S002','cinema':'V01','experiments':'D01','credits':'G30'}[k]
 shown=p.locator('.jf-card:visible')
 assert shown.count()==(10 if k=='credits' else 12)
 if k!='credits':
  p.locator('#jf-more').press('Enter');assert shown.count()==24
 p.locator('#jf-cat').select_option(index=1);assert shown.count()>0
 p.locator('#jf-find').fill('not-found-0XYZ');assert shown.count()==0
 p.locator('#jf-reset').press('Enter');p.locator('#jf-save').check()
 assert shown.count()==1 and shown.first.get_attribute('data-study')==code
 p.locator('#jf-reset').press('Enter');p.locator('#jf-find').fill(code)
 assert shown.count()==1 and shown.first.get_attribute('data-study')==code
 p.locator('#jf-reset').press('Enter')
 p.evaluate('scrollTo(0,0)');journeys.append(dict(key=k,lang=lang,filter=True,saved=code))
def save():
 dump(Q/(mode+'.json'),dict(website_sha256=stamp,time=now,browser=version,checks=checks,journeys=journeys,playback=traces,range_tests=ranges,axe=audits,external=external,errors=errors))
version=''
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch();version=b.version
  for lang,theme,width in [('id','light',1280),('en','dark',360)]:
   p=b.new_page(viewport={'width':width,'height':850},color_scheme=theme,reduced_motion='reduce')
   p.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.payload=t}}})")
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('request',lambda r:requests.append(r.url) if r.url.startswith(base) else external.append(r.url))
   p.on('console',lambda m:errors.append(m.text[:300]) if m.type=='error' else None)
   if video:keys=[k for k in cards if k[0]=='V' and (int(k[1:])%2==1)==(lang=='id')]
   else:keys=([x for x in samples if x in cards] if test else list(cards))+samples[:5]
   if mode=='replay':
    flagged={i['key'][:3] for i in get(Q/'video.json')['playback'] if i['dropped'] or i['frames']!=41}
    if 'all' in sys.argv[2:]:
     flagged.update(k for k in cards if k[0]=='V')
    keys=[k for k in keys if k in flagged]
   for k in keys:
    visit(k)
    if video:playback(k);continue
    if k in cards:detail(k)
    elif k!='shotguide':filtering(k)
    else:
     assert p.locator('main details').count()==19
     p.locator('main details summary').first.press('Enter')
    delta=p.evaluate("document.documentElement.scrollWidth-innerWidth");assert delta<=1,(k,width,delta)
    if k in samples:
     p.screenshot(path=str(Q/(k+'-'+lang+'.jpg')),quality=80,type='jpeg',full_page=k in cards)
     audit(k)
     if test and k=='V01':playback(k)
    if len(checks)%80==0:print('checked',len(checks),flush=True)
   p.close()
  b.close()
except Exception as err:
 errors.append([k,lang,traceback.format_exc()]);raise
finally:
 save();s.shutdown()
print(mode,len(checks),len(audits),len(traces),len(journeys),errors[:2],external[:2],flush=True)
assert not errors and not external and not any(x['issues'] for x in audits)
if mode=='replay':assert len(traces)==2*len(flagged) and all(t['ended'] for t in traces)
elif not test:assert (len(traces)==74 and len(ranges)==74) if video else len(checks)==484 and len(audits)==18
