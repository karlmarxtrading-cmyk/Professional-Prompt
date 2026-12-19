"""Exercise the native disclosure and media button in a single task, before toggle fires."""
from common import *
from playwright.sync_api import sync_playwright,expect
J=E/'release8'
from serve import Handler
from urllib.parse import urlsplit
from contextlib import contextmanager
class Measured(Handler):
    def send_head(self):
        name=urlsplit(self.path).path
        if name.endswith('.mp4'):self.server.media.append(name)
        return super().send_head()

@contextmanager
def measured():
    host=server(W)
    from functools import partial
    host.RequestHandlerClass=partial(Measured,directory=str(W))
    host.media=[]
    threading.Thread(target=host.serve_forever,daemon=True).start()
    try:yield 'http://127.0.0.1:'+str(host.server_port)+'/',host.media
    finally:host.shutdown();host.server_close()

start=now()
v=stamp()

proof=[];errors=[]
with measured()as (base,network),sync_playwright() as pw:
    for engine in (('webkit',) if 'probe'in sys.argv else ('chromium','firefox','webkit')):
        exe={'webkit':'webkit-2388/Playwright.exe','firefox':'firefox-1572/firefox/firefox.exe'}.get(engine)
        loc=(R.parent/'engines'/exe)if exe else None
        b=getattr(pw,engine).launch(executable_path=str(loc)if loc and loc.exists()else None)
        for lang,width,theme in [('id',390,'dark'),('en',1366,'light')]:
            p=b.new_page(viewport=dict(width=width,height=900),has_touch=width<1000,color_scheme=theme,reduced_motion='reduce')
            requests=[];network.clear()
            p.on('pageerror',lambda ex:errors.append(str(ex)))
            p.on('request',lambda r:requests.append(r.url)if r.url.endswith('.mp4')else errors.append(r.url)if not r.url.startswith((base,'blob:'+base))else None)
            assert p.goto(base+routes['video'][lang]).ok
            p.locator('[data-select-set=latest]').press('Enter')
            ids=p.locator('.pf-piece:visible').evaluate_all('a=>a.map(n=>n.id)')
            assert len(ids)==8 and not network and not requests and not p.locator('.pf-screen video').count()
            for key in ids:
                el=p.locator('#'+key)
                observed=el.evaluate("""item=>{
                  const hasTools=()=>!!item.querySelector('textarea');
                  const count=selector=>item.querySelectorAll(selector).length;
                  const hit=selector=>item.querySelector(selector).click();
                  const before=hasTools();
                  hit('summary');
                  const began=hasTools();
                  hit('.pf-play');
                  const mounted=count('video');
                  hit('.pf-play');
                  const focus=document.activeElement===item.querySelector('video');
                  return {before,began,mounted,after:count('video'),cues:count('.pf-checkpoints button'),editors:count('textarea'),focus}
                }""")
                assert observed==dict(before=False,began=False,mounted=1,after=1,cues=3,editors=1,focus=True),(engine,key,observed)
                expect(el.locator('.pf-checkpoints button').nth(1)).to_be_enabled(timeout=14000)
                vid=el.locator('video')
                vid.evaluate('''v=>{window.vlog=[];for(const e of ['seeked','seeking','pause','playing','error','waiting','ended'])v.addEventListener(e,()=>vlog.push([e,v.currentTime,v.readyState,v.paused,v.seeking]))}''')
                p.wait_for_function('v=>v.readyState>=2',arg=vid.element_handle(),timeout=14000)
                el.locator('.pf-checkpoints button').nth(1).press('Enter')
                # A seek completes asynchronously. Read the settled position as in portfolio_test.
                try:
                    p.wait_for_function('v=>v.paused && !v.seeking && Math.abs(v.currentTime-v.duration/2)<.08',arg=vid.element_handle(),timeout=14000)
                except Exception:
                    state=vid.evaluate('v=>({time:v.currentTime,duration:v.duration,paused:v.paused,seeking:v.seeking,ready:v.readyState,error:v.error?.code,log:vlog,focus:document.activeElement.innerText.slice(0,55)})')
                    print('Failed',key,state,flush=True)
                    dump(J/'panel8-timeout.json',dict(website_sha256=v,lang=lang,engine=engine,key=key,observed=state))
                    raise
                observed['src']=vid.evaluate('v=>v.currentSrc')
                assert observed['src'].startswith(base) and urlsplit(observed['src']).path in network
                observed['position']=el.locator('video').evaluate('v=>[v.paused,v.duration,v.currentTime,v.error?.code]')
                paused,duration,cursor,err=observed['position']
                assert paused and not err and duration>0 and abs(cursor-duration/2)<.08,observed
                proof.append(dict(engine=engine,version=b.version,width=width,lang=lang,id=key,**observed))
                dump(J/('panel8-diagnostic.json' if 'probe'in sys.argv else 'panel8.json'),dict(website_sha256=v,started=start,updated=now(),results=proof,errors=errors,scope='Synchronous DOM activation is a deliberate ordering test. Physical keyboard and native user timing are measured separately.'))
            assert len(set(network))==8
            assert {urlsplit(t['src']).path for t in proof[-8:]}==set(network)
            assert all(urlsplit(url).path in network and url.startswith(base)for url in requests)
            p.close()
        print(engine,len(proof),errors,flush=True)
        b.close()
assert not errors and len(proof)==(16 if 'probe'in sys.argv else 48)
