"""Paired observation of native media seek after a 2s clip has ended in WebKit on Windows."""
from common import *
from playwright.sync_api import sync_playwright
J=E/'release8'
start=now()
v=stamp()
old=Path(sys.argv[1]).resolve()
prior=root_hash(tree(old))
assert prior==get(J/'baseline.json')['website_sha256']
observed=[]
errors=[]
driver=R.parent/'engines/webkit-2388/Playwright.exe'
with serving(old)as initial,serving()as new,sync_playwright()as pw:
    browser=pw.webkit.launch(executable_path=str(driver) if driver.exists() else None)
    rev=browser.version
    for i in range(4):
        for label,base in [('candidate',initial),('revision',new)][::1 if i%2==0 else -1]:
            p=browser.new_page(viewport=dict(width=390,height=900),has_touch=True,color_scheme='dark',reduced_motion='reduce')
            p.set_default_timeout(14000)
            p.on('pageerror',lambda exc:errors.append(str(exc)))
            p.on('request',lambda req:errors.append(req.url) if not req.url.startswith((base,'blob:'+base)) else None)
            assert p.goto(base+routes['video']['id']+'#proof-VID032').ok
            el=p.locator('#proof-VID032')
            el.locator('textarea').wait_for()
            assert not el.locator('video').count()
            el.locator('.pf-play').press('Enter')
            vhandle=el.locator('video').element_handle()
            p.wait_for_function('v=>v.ended',arg=vhandle)
            vhandle.evaluate("""v=>{window.measures=[];for(const kind of ['seeking','seeked','playing','error'])v.addEventListener(kind,()=>measures.push([kind,v.currentTime,v.paused]))}""")
            el.locator('.pf-checkpoints button').nth(1).press('Enter')
            p.wait_for_function("v=>v.paused&&!v.seeking&&measures.some(x=>x[0]==='seeked')",arg=vhandle)
            raw=vhandle.evaluate('v=>({duration:v.duration,position:v.currentTime,paused:v.paused,error:v.error?.code,measures})')
            raw['deviation']=abs(raw['duration']/2-raw['position'])
            observed.append(dict(build=label,iteration=i+1,within_80ms=raw['deviation']<.08,**raw))
            print(label,raw['position'],raw['deviation'],flush=True)
            p.close()
    browser.close()
dump(J/'seek8.json',dict(website_sha256=v,before=prior,started=start,end=now(),engine='WebKit '+rev,results=observed,errors=errors,scope='Paired VID032 midpoint after ended, isolated test pages using native Windows decoder in Playwright WebKit.'))
assert len(observed)==8 and not errors and all(x['paused']and not x.get('error')for x in observed)
assert all(x['within_80ms']for x in observed if x['build']=='revision')
