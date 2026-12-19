"""Short, supervised local reader session. No microphone or recording. Keep raw DOM events separate from sound."""
from common import *
from playwright.sync_api import sync_playwright
X=E/'release8'
scratch=R.parent/'prep8-live'
scratch.mkdir(exist_ok=True)
events=[]
obs=[]
v=stamp()
begin=now()
with serving()as base,sync_playwright()as pw:
    b=pw.chromium.launch(channel='msedge' if 'edge' in sys.argv else None,headless=False,args=['--force-renderer-accessibility','--no-first-run','--disable-background-networking','--window-size=1110,840','--disable-sync'])
    ctx=b.new_context(viewport={'width':1070,'height':720},reduced_motion='reduce',color_scheme='light')
    p=ctx.new_page()
    p.on('pageerror',lambda exc:obs.append(str(exc)))
    p.on('request',lambda req:obs.append(req.url) if not req.url.startswith(base)else None)
    p.expose_function('jpNote',lambda info:events.append(dict(time=now(),**info)))
    p.add_init_script("""for(const kind of ['focusin','toggle','change','keydown'])document.addEventListener(kind,e=>{
        if(e.target.nodeType!==1)return
        jpNote({kind,control:e.target.localName,anchor:e.target.closest('[id]')?.id,lang:document.documentElement.lang,
         state:e.target.open,name:(e.target.getAttribute('aria-label')||e.target.textContent||'').trim().slice(0,95),
         key:['Tab','Escape','Enter',' '].includes(e.key)?e.key:undefined})
    },true)""")
    def visit(lang):
        p.goto(base+routes['PA08'][lang]+'#fieldwork-B13')
        p.bring_to_front()
        p.locator('#fieldwork-B13>summary').focus()
        p.locator('#fieldwork-B13').evaluate("e=>e.scrollIntoView({block:'center'})")
    visit('en')
    print('Ready',b.version,p.title(),flush=True)
    deadline=time.monotonic()+640
    start=time.monotonic()
    last=-1
    sequence=('focus','Enter','Tab','Enter','Space','Shift+Tab','Enter')
    print('Local server',base,flush=True)
    try:
        while time.monotonic()<deadline and not p.is_closed():
            if (scratch/'finish-speech').exists():break
            if (scratch/'step').exists():
                val=read(scratch/'step').strip()
                if last!=val:
                    last=val
                    act=val.split()[-1]
                    if act in ('id','en'):visit(act)
                    elif act in ('Tab','Space','Enter','Shift+Tab','Escape','Home'):
                        p.bring_to_front()
                        if p.evaluate('document.hasFocus()'):p.keyboard.press(act)
                    elif act=='focus':p.bring_to_front()
                    print(act,p.evaluate('document.hasFocus()'),now(),flush=True)
            elif 'cycle' in sys.argv:
                tick=int((time.monotonic()-start)//6)
                if tick!=last:
                    last=tick
                    act=sequence[tick%len(sequence)]
                    if act=='focus':
                        lang=('en','id')[(tick//len(sequence))%2]
                        visit(lang)
                        print(lang,now(),flush=True)
                    elif p.evaluate('document.hasFocus()'):
                        p.keyboard.press(act)
                    else:
                        obs.append('Keyboard step skipped, test app is not active')
            else:
                if (scratch/'reader-id').exists()and p.locator('html').get_attribute('lang')!='id':visit('id')
            p.wait_for_timeout(500)
            if len(events)>0 and not (scratch/("event-%d"%len(events))).exists():
                (scratch/("event-%d"%len(events))).touch()
                dump(scratch/'reader-trace.json',dict(started=begin,observed=now(),website_sha256=v,events=events,errors=obs))
    finally:
        dump(X/'reader-live-events.json',dict(started=begin,ended=now(),version=b.version,website_sha256=v,events=events,errors=obs,scope='DOM events only. Confirm spoken output separately. No microphone.'))
        b.close()
