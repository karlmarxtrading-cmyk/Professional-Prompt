from browser import *
def perf(keys,filename='paired',n=4):
 raw=[];err=[]
 with browser() as (b,candidate),common.serving(B/'website') as baseline:
  for w,h,lang in [(1440,900,'en')]:
   for k in keys:
    for run in range(n):
     variants=[('BASELINE',baseline),('CANDIDATE',candidate)]
     if k.startswith('SX'):variants=variants[1:]
     elif run%2:variants.reverse()
     for phase,u in variants:
      p=b.new_page(viewport=dict(width=w,height=h),has_touch=w<500,reduced_motion='reduce')
      audit(p,err);p.set_default_timeout(15000)
      p.add_init_script("""window.lab={lcp:0,cls:0};for(const type of ['largest-contentful-paint','layout-shift'])new PerformanceObserver(l=>{for(const x of l.getEntries())if(type[0]=='l'&&x.entryType.startsWith('largest'))lab.lcp=x.startTime;else if(!x.hadRecentInput)lab.cls+=x.value}).observe({type,buffered:true})""")
      for state in ['cold','warm']:
       path=common.routes[k][lang]
       if state=='warm':p.goto('about:blank')
       assert p.goto(u+path).ok
       if k=='find':p.wait_for_selector('#global-results a')
       p.evaluate('document.fonts.ready');p.wait_for_timeout(300)
       waited=0
       while not p.evaluate('lab.lcp') and waited<5000:
        p.wait_for_timeout(100);waited+=100
       p.evaluate('(n)=>lab.extraWait=n',waited)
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
      write(E/(filename+'.json'),dict(runs=raw,errors=err))
    print(w,k,flush=True);write(E/(filename+'.json'),dict(runs=raw,errors=err))
 assert not err,err

if __name__=='__main__':
 keys=['home','MC','MC10','image','find','SX','SX-M01','SX-G','SX-systems']
 if len(sys.argv)>2:perf(sys.argv[2].split(','),'desktop',5)
 else:perf(keys)

