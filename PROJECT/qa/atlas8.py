"""Alternating cold/warm Atlas observations on loopback. No benchmarks use the instrumented probe."""
from common import *
from playwright.sync_api import sync_playwright
import statistics,platform
from urllib.parse import urlsplit
X=E/'release8'
base=Path(sys.argv[1]).resolve()
baseline=get(X/'nonreg.json')
old_hash=root_hash(tree(base))
new_hash=stamp()
assert old_hash==baseline['before'] and new_hash==baseline['website_sha256'],(old_hash,new_hash)
metrics=['LayoutCount','LayoutDuration','RecalcStyleCount','RecalcStyleDuration','ScriptDuration','TaskDuration','JSHeapUsedSize','Nodes']
observer="""window.logPerf={cls:0,lcp:0,blocks:0,blockingMs:0};
new PerformanceObserver(list=>{for(const e of list.getEntries())logPerf.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});
new PerformanceObserver(list=>{for(const e of list.getEntries())if(!e.hadRecentInput)logPerf.cls+=e.value}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(list=>{for(const e of list.getEntries()){logPerf.blocks++;logPerf.blockingMs+=Math.max(0,e.duration-50)}}).observe({type:'longtask',buffered:true});"""
sample="""() => {
 const nav = performance.getEntriesByType('navigation')[0];
 const r=performance.getEntriesByType('resource');
 return {...logPerf,domReady:nav.domContentLoadedEventEnd,htmlBytes:nav.transferSize,
   transfer:r.reduce((n,v)=>n+v.transferSize,nav.transferSize),requests:r.length+1,
   cacheCandidates:r.filter(v=>!v.transferSize).length,elements:document.querySelectorAll('*').length,
   choices:document.querySelectorAll('.jp-choice').length,exercises:document.querySelectorAll('[id^="check-PA"]').length,
   resource:r.map(v=>({path:new URL(v.name).pathname,bytes:v.transferSize,duration:v.duration}))}
}"""
started=now()
errors=[];data=[];instrument=[]
def open_tab(b,host,lang,width):
    p=b.new_page(viewport=dict(width=width,height=868),reduced_motion='reduce')
    p.on('request',lambda r: errors.append(r.url) if not r.url.startswith(host)else None)
    p.on('pageerror',lambda e:errors.append(str(e)))
    return p
def probe(b,host,group,lang,width):
    p=open_tab(b,host,lang,width)
    p.add_init_script("""window.accesses=0;const desc=Object.getOwnPropertyDescriptor(HTMLElement.prototype,'innerText');
      Object.defineProperty(HTMLElement.prototype,'innerText',{...desc,get(){if(this.classList.contains('jp-choice'))accesses++;return desc.get.call(this)}})""")
    p.goto(host+routes['methods'][lang])
    p.evaluate('document.fonts.ready')
    a=p.evaluate("""()=>{const control=document.querySelector('#jp-find'),all=Array.from(document.querySelectorAll('.jp-choice'));
        const result=[],startup=accesses;
        const menu=document.querySelector('#jp-topic');
        menu.value='all';
        menu.dispatchEvent(new Event('change',{bubbles:true}));
        for(const text of ['prompt','bukti','evidence','xyzabcnohit','']){
            const time=performance.now(); control.value=text;control.dispatchEvent(new Event('input',{bubbles:true}));
            result.push({text,indices:all.flatMap((v,i)=>v.hidden?[]:[i]),cost:performance.now()-time});
        }
        return {startup,result,after:accesses,active:all.length}}""")
    print(group,lang,[len(n['indices'])for n in a['result']],flush=True)
    assert a['active']==36 and not a['result'][-2]['indices'] and len(a['result'][-1]['indices'])==36
    instrument.append(dict(language=lang,group=group,**a))
    p.close()
with serving(base)as older,serving()as newer,sync_playwright()as pw:
    b=pw.chromium.launch()
    version=b.version
    for lang,width in [('id',390),('en',1366)]:
        pair=[('before',older),('after',newer)]
        for phase,url in pair:probe(b,url,phase,lang,width)
        assert [x['indices']for x in instrument[-1]['result']]==[x['indices']for x in instrument[-2]['result']]
        # The immediate baseline is RELEASE_CANDIDATE. Both builds implement lazy indexing.
        assert all(t['startup']==0 and t['after']==0 for t in instrument[-2:])
        for i in range(6):
            for group,host in pair[::1 if i%2==0 else -1]:
                p=open_tab(b,host,lang,width)
                p.add_init_script(observer)
                conn=p.context.new_cdp_session(p)
                conn.send('Performance.enable')
                for state in ('cold','revisit'):
                    assert p.goto(host+routes['methods'][lang]).status==200
                    p.evaluate('document.fonts.ready')
                    p.wait_for_timeout(800)
                    rec=p.evaluate(sample)
                    cdp={v['name']:v['value'] for v in conn.send('Performance.getMetrics')['metrics']}
                    rows0=rec.pop('resource')
                    assert rec['choices']==36 and rec['exercises']==21 and rec['lcp']>0,rec
                    assert not any(v['path'].endswith('.mp4')for v in rows0)
                    rec.update({k:cdp[k]for k in metrics})
                    data.append(dict(group=group,cache=state,width=width,language=lang,iteration=i+1,metrics=rec,resources=rows0))
                p.close()
            print(lang,i+1,flush=True)
    b.close()
medians=[]
for language in ('id','en'):
    for state in ('cold','revisit'):
        for group in ('before','after'):
            measured=[r['metrics']for r in data if (r['language'],r['cache'],r['group'])==(language,state,group)]
            assert len(measured)==6
            central={k:statistics.median(r[k]for r in measured)for k in measured[0]}
            medians.append(dict(language=language,cache=state,group=group,**central))
dump(X/'atlas.json',dict(website_sha256=baseline['website_sha256'],baseline=baseline['before'],started=started,completed=now(),browser=version,system=platform.platform(),errors=errors,summary=medians,samples=data,probe=instrument,scope='Six paired series per language in alternating order. Each fresh context visits the same URL twice. CDP durations are seconds, Performance Observer and navigation use ms. The startup accessor counter is a separate diagnostic. No origin or network guarantee.'))
assert len(data)==48 and not errors,errors
print([(r['language'],r['group'],r['lcp'],r['transfer'])for r in medians if r['cache']=='cold'])
