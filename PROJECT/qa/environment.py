"""Local server contract, a bounded concurrency probe and repeated filtering. No connection beyond loopback."""
from common import *
import urllib.request,urllib.error,statistics,concurrent.futures,os,re
from playwright.sync_api import sync_playwright
def fetch(k,header=None):
    req=urllib.request.Request(base+k,headers=header or {})
    start=time.perf_counter()
    try:
        response=urllib.request.urlopen(req,timeout=15)
    except urllib.error.HTTPError as e:
        response=e
    with response:
        payload=response.read()
        return dict(path=k,status=response.status,mime=response.headers['Content-Type'],ms=round(1000*(time.perf_counter()-start),2),size=len(payload),content_range=response.headers.get('Content-Range'),hash=sha(payload))
def sample(key):
    data=fetch(key)
    assert data['status']==200 and data['hash']==expected[key]
    return data
proof=[];loads=[];memory=[];access=[];errors=[]
with serving() as base:
    expected=tree(W)
    files=[routes[k][lang] for lang in ['id','en']for k in ('home','MC','MC10','MC16','library','image','find','PA01','VC08','LABP04')]
    for k in ('/','/en/','/vibe-coding/10/','/en/vibe-coding/10/'):
        q=fetch(k[1:])
        assert q['status']==200 and q['hash']==expected[k[1:]+'index.html']
        proof.append(q)
    for k in ('missing','en/missing','src/build.py','evidence/final/media-rights.csv','.env','qa/common.py','tests/serve.py','SHA256SUMS.txt'):
        r=fetch(k)
        assert r['status']==404 and r['hash']==expected['en/404.html' if k.startswith('en/')else '404.html']
        proof.append(r)
    for ext,pattern in [('js','javascript'),('css','text/css'),('webp','image/webp'),('mp4','video/mp4'),('json','application/json'),('woff2','font/woff2'),('vtt','text/vtt'),('wav','wav'),('zip','zip')]:
        key=next(k for k in expected if k.endswith('.'+ext))
        q=sample(key)
        assert pattern in q['mime'],q
        proof.append(q)
        if ext=='mp4':
            payload=(W/key).read_bytes()
            for a,b in [(0,23),(len(payload)//2,len(payload)//2+2047),(len(payload)-24,len(payload)-1),(len(payload)+1,len(payload)+2)]:
                check=fetch(key,{'Range':f'bytes={a}-{b}'})
                if a>=len(payload):assert check['status']==416
                else:assert check['status']==206 and check['hash']==sha(payload[a:b+1])
                proof.append(check)
    for clients in (1,4,8):
        start=time.perf_counter()
        with concurrent.futures.ThreadPoolExecutor(max_workers=clients)as pool:
            results=list(pool.map(sample,files*3))
        times=sorted(x['ms']for x in results)
        loads.append(dict(clients=clients,total=len(times),seconds=time.perf_counter()-start,median_ms=statistics.median(times),p95_ms=times[int(.95*len(times))-1],max_ms=max(times)))
    print('HTTP',loads,flush=True)
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        p=b.new_page(reduced_motion='reduce')
        p.on('pageerror',lambda e:errors.append(str(e)))
        s=p.context.new_cdp_session(p)
        for k,control in [('MC10','#mc-filter'),('MC18','#mc-math'),('MC20','#mc-filter')]:
            p.goto(base+routes[k]['en'])
            s.send('Accessibility.enable')
            for n in range(5):
                p.eval_on_selector(control,"e=>{for(let i=0;i<50;i++){e.value=i%2?'':'G33';e.dispatchEvent(new Event('input'))}}")
                p.wait_for_timeout(100)
                s.send('HeapProfiler.collectGarbage')
                count=s.send('Memory.getDOMCounters')
                memory.append(dict(route=k,inputs=50*(n+1),used_heap=s.send('Runtime.getHeapUsage')['usedSize'],**count))
            a,c=memory[-5],memory[-1]
            assert c['jsEventListeners']<=a['jsEventListeners']+2 and c['nodes']<=a['nodes']+5
            assert c['used_heap']-a['used_heap']<1024*1024
        for lang in ('id','en'):
            for k in ['MC','MC07','MC10','MC13','MC16','MC18','MC19','MC20']:
                p.goto(base+routes[k][lang])
                p.eval_on_selector_all('.mc details','xs=>xs.forEach(x=>x.open=true)')
                ax=s.send('Accessibility.getFullAXTree')['nodes']
                require={'button','combobox','textbox','checkbox','searchbox','slider','spinbutton','link','DisclosureTriangle','progressbar'}
                interactive=[x for x in ax if x.get('role',{}).get('value')in require and not x['ignored']]
                missing=[x['role']['value']for x in interactive if not x.get('name',{}).get('value','').strip()]
                access.append(dict(lang=lang,key=k,total=len(interactive),empty=missing))
        b.close()
result=dict(website_sha256=stamp(),time=now(),http=proof,load=loads,heap=memory,ax=access,errors=errors,limits='Loopback only. Browser heap after forced collection. Accessibility names are not human screen-reader validation. No live capacity estimate.')
dump(Y/'environment.json',result)
assert not errors and all(x['total'] and not x['empty'] for x in access),access
print('HTTP',len(proof),'AX',sum(x['total']for x in access))
