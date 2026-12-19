from pre import *
import threading,contextlib,time,traceback
from playwright.sync_api import sync_playwright,BrowserType
phase=sys.argv[1];root={'BASELINE':B,'CANDIDATE':C}.get(phase,P(phase)/'PROJECT')
out=E/phase if phase in ('BASELINE','CANDIDATE') else P('.')
sys.path[:0]=[str(root/'qa'),str(root/'tests')]
import common
orig=BrowserType.launch
def launch(self,**kw):
 if self.name=='chromium' and not kw.get('executable_path'):kw['channel']='chrome'
 return orig(self,**kw)
BrowserType.launch=launch
@contextlib.contextmanager
def browser(channel='chrome'):
 with common.serving() as url,sync_playwright() as pw:
  b=orig(pw.chromium,channel=channel)
  try:yield b,url
  finally:b.close()
def audit(page,errors):
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('response',lambda r:errors.append([r.status,r.url]) if r.status>=400 and 'missing-test' not in r.url else None)
 page.on('request',lambda r:errors.append(r.url) if not r.url.startswith(('http://127.0.0.1:','blob:','data:')) else None)
 page.set_default_timeout(6000)
def perf(keys,filename='perf',n=3):
 raw=[];err=[]
 with browser() as (b,u):
  for w,h,lang in [(390,844,'id'),(1440,900,'en')]:
   for k in keys:
    for run in range(n):
     p=b.new_page(viewport=dict(width=w,height=h),has_touch=w<500,reduced_motion='reduce')
     audit(p,err)
     p.add_init_script("""window.lab={lcp:0,cls:0};for(const type of ['largest-contentful-paint','layout-shift'])new PerformanceObserver(l=>{for(const x of l.getEntries())if(type[0]=='l'&&x.entryType.startsWith('largest'))lab.lcp=x.startTime;else if(!x.hadRecentInput)lab.cls+=x.value}).observe({type,buffered:true})""")
     for state in ['cold','warm']:
      path=common.routes[k][lang]
      if state=='warm':p.goto('about:blank')
      assert p.goto(u+path).ok
      if k=='find':p.wait_for_selector('#global-results a')
      p.evaluate('document.fonts.ready');p.wait_for_timeout(300)
      data=p.evaluate("""()=>{const r=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')];return {...lab,requests:r.length,transfer:r.reduce((s,x)=>s+x.transferSize,0),payload:r.reduce((s,x)=>s+x.encodedBodySize,0),resources:r.map(x=>[new URL(x.name).pathname,x.transferSize,x.encodedBodySize]),overflow:document.documentElement.scrollWidth>innerWidth}}""")
      assert data['lcp']>0,data
      if k=='find':
       latency=p.evaluate("""async()=>{const i=document.querySelector('#global-query'),s=performance.now();i.value='G33';i.dispatchEvent(new Event('input'));while(!document.querySelector('#global-results a[href$="#G33"]')){if(performance.now()-s>5000)throw Error('search');await new Promise(requestAnimationFrame)}return performance.now()-s}""")
       action='search G33'
      elif k in ['MC10','image'] or k.startswith('SX') and k!='SX':
       latency=p.evaluate("""async()=>{const t=document.querySelector('main details:not([open])>summary');const a=performance.now();t.click();await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return performance.now()-a}""")
       action='summary to second rAF'
      else:
       before=p.evaluate('Date.now()')
       with p.expect_navigation(wait_until='load'):p.evaluate("""document.querySelector('[data-locale]:not([aria-current])').click()""")
       latency=p.evaluate('Date.now()')-before;action='language to load'
      raw.append(dict(phase=phase,w=w,h=h,lang=lang,browser=b.version,at=now(),route=k,path=path,cache=state,run=run+1,action=action,ms=latency,**data))
     p.close()
    print(w,k,flush=True);write(out/(filename+'.json'),dict(runs=raw,errors=err))
 assert not err,err
if __name__=='__main__':
 for op in sys.argv[2:]:
  try:
   if op=='legacy':
    import journeys
    write(out/'journeys.json',journeys.run(full=False))
   elif op=='validate':
    import validate,imageio_ffmpeg
    os.environ['FFMPEG']=imageio_ffmpeg.get_ffmpeg_exe()
    validate.E=out/'legacy';validate.F=validate.E/'tests'
    validate.validate();validate.media()
   elif op=='perf':perf(['home','MC','MC10','image','find'])
   elif op=='extra':perf(['SX','SX-M01','SX-G'])
   elif op=='repeat':perf(sys.argv[-1].split(','),'repeat',5);break
   print('DONE',op,flush=True)
  except Exception:traceback.print_exc()

