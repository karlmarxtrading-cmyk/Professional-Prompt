"""Paired viewport captures. Compare decoded sRGB pixels, not just PNG metadata."""
from common import *
import base64
from playwright.sync_api import sync_playwright
old=Path(sys.argv[1]).resolve()
assert root_hash(tree(old))==get(E/'release8/baseline.json')['website_sha256']
def screen(site,key,lang,width,theme,tag,ext=''):
    p=b.new_page(viewport=dict(width=width,height=860),reduced_motion='reduce',color_scheme=theme)
    p.goto(site+routes[key][lang]+ext)
    p.evaluate('document.fonts.ready')
    if key in ('library','find'):p.locator('#results a' if key=='library' else '#global-results a').first.wait_for()
    if key=='MC19':p.locator('.mc-qa').first.evaluate('e=>e.scrollIntoView({block:"center"})')
    p.wait_for_timeout(240)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    data=p.screenshot(animations='disabled')
    p.close()
    path=Y/'views'/f'{key.replace(chr(58),chr(45))}-{width}-{lang}-{theme}-{tag}.png'
    path.parent.mkdir(exist_ok=True);path.write_bytes(data)
    return (path.name,sha(data),'data:image/png;base64,'+base64.b64encode(data).decode())
compare="""async images=>{
 let [a,b]=await Promise.all(images.map(async src=>{let im=new Image();im.src=src;await im.decode();let c=document.createElement('canvas');c.width=im.width;c.height=im.height;let g=c.getContext('2d');g.drawImage(im,0,0);return g.getImageData(0,0,c.width,c.height)}))
 let diff=0,top=a.height,bot=0;
 for(let i=0;i<a.data.length;i+=4){
   if([0,1,2].some(c=>Math.abs(a.data[i+c]-b.data[i+c])>4)){
     diff++;let y=Math.floor(i/4/a.width);top=Math.min(y,top);bot=Math.max(y,bot)
   }
 }
 return {pixels:a.width*a.height,diff,first:diff?top:null,last:diff?bot:null}
}"""
pairs=[];screens=[]
with serving(old) as before, serving() as after, sync_playwright() as pw:
    b=pw.chromium.launch();diff=b.new_page()
    for w,l,t in [(390,'id','light'),(390,'en','dark'),(768,'en','light'),(1366,'id','dark')]:
        for k in ['home','academy','library','find','image','lesson:01','VC08']:
            a,c=[screen(url,k,l,w,t,label)for url,label in [(before,'candidate'),(after,'final')]]
            pairs.append(dict(k=k,width=w,lang=l,theme=t,old=a[:2],new=c[:2],**diff.evaluate(compare,[a[2],c[2]])))
        print(w,l,t,[v['diff'] for v in pairs[-7:]],flush=True)
    for k,w,l,t,ext in [('MC',1366,'id','light',''),('MC',390,'en','dark',''),('MC10',320,'id','dark','#G33'),('MC19',320,'en','light','#part-1'),('MC16',768,'id','dark','#part-3'),('MC18',1366,'en','light','')]:
        screens.append(screen(after,k,l,w,t,'new',ext)[:2])
    b.close()
dump(Y/'visual.json',dict(website_sha256=stamp(),utc=now(),pairs=pairs,additional=screens))
