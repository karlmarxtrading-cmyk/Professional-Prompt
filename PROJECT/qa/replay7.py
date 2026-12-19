"""Replay any pair with a dropped frame on an isolated page. Keep every first-run observation."""
from common import *
from playwright.sync_api import sync_playwright
X=E/'release7'
src=E/'final/curated-browser/replay.json'
original=get(src)
v=stamp()
assert original['website_sha256']==v and not original['errors'] and not original['external']
clips=original['playback']
assert len(clips)==74 and all(t['ended']and not t['error'] and t['initial_requests_mp4']==0 for t in clips)
flagged=sorted({(r['key'][:3],r['lang'])for r in clips if r['dropped']})
rechecked={};errors=[]
with serving()as base,sync_playwright()as pw:
    browser=pw.chromium.launch()
    for key,lang in flagged:
        p=browser.new_page(viewport={'width':390 if lang=='id' else 1280,'height':850})
        requests=[]
        p.on('request',lambda r:requests.append(r.url))
        p.on('pageerror',lambda e:errors.append(str(e)))
        assert p.goto(base+routes[key][lang]).status==200
        assert not any(url.endswith('.mp4')for url in requests)
        p.evaluate('document.fonts.ready')
        p.wait_for_timeout(800)
        p.locator('#jf-play').press('Enter')
        p.wait_for_function("()=>Array.from(document.querySelectorAll('video')).every(v=>v.ended||v.error)",timeout=30000)
        result=p.evaluate("""()=>Array.from(document.querySelectorAll('video'),v=>({src:v.currentSrc.split('/').pop(),rate:v.playbackRate,duration:v.duration,width:v.videoWidth,height:v.videoHeight,ended:v.ended,frames:v.getVideoPlaybackQuality().totalVideoFrames,dropped:v.getVideoPlaybackQuality().droppedVideoFrames,error:v.error?.message??null}))""")
        assert len(result)==2 and all(u.startswith(base)for u in requests)
        for r in result:
            name=r['src']
            old=next(t for t in clips if t['src']==name)
            assert old['lang']==lang and old['key'].startswith(key)
            assert any(url.endswith('/'+name)for url in requests)
            assert all(r[t]==old[t]for t in ['src','width','height','duration'])
            rechecked[name]=dict(key=old['key'],lang=lang,initial_requests_mp4=0,**r)
        print(key,result)
        p.close()
    browser.close()
combined=[rechecked.get(t['src'],t)for t in clips]
result=dict(utc=now(),website_sha256=v,unchanged_original_sha256=digest(src),original_path='evidence/final/curated-browser/replay.json',triggered=flagged,retested=rechecked,playback=combined,errors=errors,scope='All 74 initial sessions are preserved. Only the pairs with a reported drop are replaced by a complete new playback in the final observation column.')
dump(X/'paired-retest.json',result)
assert not errors and len(combined)==74 and all(not t['dropped']and t['ended']and not t['error']and t.get('rate',1)==1 for t in combined)
