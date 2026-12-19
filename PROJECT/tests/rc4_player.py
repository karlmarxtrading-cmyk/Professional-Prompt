"""Real-time playback from the final page in an isolated browser. Allow loopback requests only."""
from validate import *
from playwright.sync_api import sync_playwright
V=E/'rc4';routes=get(W/'data/routes.json');source={x['key']:x for x in get(V/'derivatives.json')if x['role']=='study_video'}
s=server();threading.Thread(target=s.serve_forever,daemon=True).start();root='http://127.0.0.1:%d/'%s.server_port
results=[];errors=[]
try:
 with sync_playwright()as pw:
  b=pw.chromium.launch()
  for n,(k,record)in enumerate(source.items()):
   anchor=k+'C' if k=='VID004'else k
   lang=['id','en'][n%2];width=[390,1280][n%2]
   p=b.new_page(viewport={'width':width,'height':860},reduced_motion='reduce',color_scheme=['light','dark'][n%2])
   media=[]
   p.on('request',lambda r:errors.append(r.url) if not r.url.startswith(root)else media.append(r.url)if '.mp4' in r.url else None)
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('response',lambda r:errors.append([r.url,r.status]) if r.status>=400 else None)
   assert p.goto(root+routes['video'][lang]+'#proof-'+anchor).status==200
   el=p.locator('#proof-'+anchor);el.locator('textarea').wait_for()
   assert not media and not p.locator('.pf-screen video').count()
   el.locator('.pf-play').press('Enter');v=el.locator('video')
   v.evaluate('v=>v.scrollIntoView({block:"center"})')
   p.wait_for_function('()=>document.querySelector(".pf-screen video")?.ended',timeout=28000)
   item=v.evaluate("""v=>({src:v.currentSrc.split('/').pop(),width:v.videoWidth,height:v.videoHeight,muted:v.muted,duration:v.duration,rate:v.playbackRate,ended:v.ended,frames:v.getVideoPlaybackQuality().totalVideoFrames,dropped:v.getVideoPlaybackQuality().droppedVideoFrames,error:!!v.error,controls:v.controls,desc:v.getAttribute('aria-describedby')})""")
   print(k,item,flush=True);results.append(dict(key=k,locale=lang,width=width,result=item,requests=[u[len(root):]for u in media],full_decode=record['frame_count']))
   assert item['ended']and item['controls']and item['rate']==1 and not item['error']and item['desc']=='observe-'+anchor
   assert item['src']==k+'.mp4'and item['width']==record['probe']['width']and item['height']==record['probe']['height']
   assert len(media)>0 and all(u==root+record['path']for u in media)
   assert v.evaluate('v=>v.getBoundingClientRect().width<=innerWidth')
   p.close()
  b.close()
finally:
 s.shutdown();s.server_close()
 dump(V/'normal-playback.json',dict(utc=now,website_sha256=treeID(tree(W)),checks=results,errors=errors))
assert len(results)==len(source)==8 and not errors and all(r['result']['dropped']==0 and r['result']['frames']==r['full_decode']for r in results),results
