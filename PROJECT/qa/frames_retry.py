"""Compare Chromium playback counters with a full read of every video, keeping both observations."""
from common import *
import subprocess
from playwright.sync_api import sync_playwright
B=E/'revision'
logs=E/'final/curated-browser'
probe=Path(sys.argv[1]).resolve()
evidence={}
prior=get(B/'frames.json')
assert prior['website_sha256']==stamp()and digest(probe)==prior['ffprobe_sha']
dump(E/'release7/interim/frames-first.json',prior)
for r in rows(B/'ffprobe.csv'):
    assert digest(W/r['path'])==r['sha256']
    evidence[Path(r['path']).name]=r
assert len(evidence)==90
verified=get(E/'release7/paired-retest.json')
assert verified['unchanged_original_sha256']==digest(logs/'replay.json') and verified['website_sha256']==stamp()
normal=verified['playback'];assert len(normal)==74
discrepancies=[]
for m in normal:
    rec=evidence[m['src']]
    rec['browser_frames']=m['frames']
    assert not m['dropped']and m['ended']and not m['error']
    if int(rec['nb_read_frames'])!=m['frames']:discrepancies.append(m['src'])
table(B/'ffprobe.csv',[{**{'browser_frames':''},**r}for r in evidence.values()])
samples=[t["file"]for t in prior["isolated"]if t["dropped"] or t["frames"]!=t["decoded"]]
checks=[t for t in prior["isolated"] if t["file"] not in samples];errors=[]
with serving()as base,sync_playwright()as pw:
    browser=pw.chromium.launch()
    for name in samples:
        expected=evidence[name]
        p=browser.new_page()
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.on('request',lambda req:errors.append(req.url) if not req.url.startswith(base)else None)
        # Use a single fresh video element apart from the synchronized paired player.
        p.goto(base)
        p.wait_for_timeout(950)
        m=p.evaluate("""async path=>{
            const v=document.createElement('video')
            v.muted=true
            v.controls=true
            document.body.replaceChildren(v)
            v.src=new URL('/'+path,location.origin)
            const ended=new Promise((ok,no)=>{
                v.onended=ok
                v.onerror=()=>no(Error('Playback failed'))
                setTimeout(()=>no(Error('Timeout')),120000)
            })
            await v.play()
            await ended
            const q=v.getVideoPlaybackQuality()
            return {ended:v.ended,rate:v.playbackRate,frames:q.totalVideoFrames,dropped:q.droppedVideoFrames,duration:v.duration}
        }""",expected['path'])
        checks.append(dict(file=name,decoded=int(expected['nb_read_frames']),**m))
        print(checks[-1],flush=True)
        p.close()
    browser.close()
dump(B/'frames.json',dict(utc=now(),website_sha256=stamp(),ffprobe_sha=digest(probe),count=len(evidence),counter_difference=discrepancies,isolated=checks,errors=errors))
assert not errors and all(m['ended']and m['rate']==1 and m['dropped']==0 and m['frames']==m['decoded']for m in checks)
