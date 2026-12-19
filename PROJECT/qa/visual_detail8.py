"""Inspect a screenshot delta and repeat the observations on both builds."""
from common import *
import base64
from playwright.sync_api import sync_playwright
old=Path(sys.argv[1]).resolve()
J=E/'release8';v=stamp()
assert root_hash(tree(old))==get(J/'baseline.json')['website_sha256']
a=get(Y/'visual.json')
assert a['website_sha256']==v
r=next(t for t in a['pairs'] if t['k']=='VC08' and t['width']==1366)
def url(data):return 'data:image/png;base64,'+base64.b64encode(data).decode()
def retrieve(tag):
    name,h=r[tag];p=Y/'views'/name
    assert digest(p)==h
    return url(p.read_bytes())
delta="""async images=>{
 let [a,b]=await Promise.all(images.map(async src=>{let im=new Image();im.src=src;await im.decode();let c=document.createElement('canvas');c.width=im.width;c.height=im.height;let g=c.getContext('2d');g.drawImage(im,0,0);return g.getImageData(0,0,c.width,c.height)}))
 let count=0,top=a.height,bottom=0,left=a.width,right=0,high=0
 for(let i=0;i<a.data.length;i+=4){
   let d=Math.max(...[0,1,2].map(c=>Math.abs(a.data[i+c]-b.data[i+c])))
   high=Math.max(high,d)
   if(d>4){
     count++;let y=Math.floor(i/4/a.width),x=i/4%a.width;top=Math.min(y,top);bottom=Math.max(y,bottom);left=Math.min(x,left);right=Math.max(x,right)
   }
 }
 return {count,range:count?[left,top,right,bottom]:null,peak:high}
}"""
with serving(old) as before,serving() as after,sync_playwright()as pw:
    b=pw.chromium.launch();calc=b.new_page()
    first=calc.evaluate(delta,[retrieve('old'),retrieve('new')])
    assert first['count']==r['diff']
    print('First',first)
    snapshots=[];layout=[]
    for i in range(3):
        pair=[]
        for base in [before,after]:
            p=b.new_page(viewport={'width':1366,'height':860},reduced_motion='reduce',color_scheme='dark')
            p.goto(base+routes['VC08']['id'])
            p.evaluate('document.fonts.ready')
            p.evaluate('Promise.all([...document.images].filter(e=>e.complete).map(e=>e.decode()))')
            p.wait_for_timeout(480)
            layout.append(p.evaluate("""() => [...document.querySelectorAll('header img,header a,header button,header select,header svg')].map(e=>{let r=e.getBoundingClientRect();return [e.tagName,e.alt||e.title||e.innerText||e.getAttribute('aria-label'),r.x,r.y,r.width,r.height]}).filter(v=>v[5]>0&&v[3]<75)"""))
            pair.append(p.screenshot(animations='disabled'))
            p.close()
        snapshots.append(dict(before=sha(pair[0]),after=sha(pair[1]),layout_match=layout[-1]==layout[-2],delta=calc.evaluate(delta,list(map(url,pair)))))
    b.close()
dump(J/'visual-detail.json',dict(utc=now(),website_sha256=v,route='VC08',initial=r,bounds=first,repeats=snapshots,layout=layout))
print(layout[-1],[(s['layout_match'],s['delta'])for s in snapshots])
