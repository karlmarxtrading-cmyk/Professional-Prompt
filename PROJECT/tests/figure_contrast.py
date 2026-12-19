"""Resolve axe indeterminate SVG text contrast via rendered fill against the opaque panel."""
from validate import *
from playwright.sync_api import sync_playwright
trials=get(E/'teaching/results.json')['axe'];opaque=[x for x in trials if x['incomplete']]
assert len(opaque)==2 and all(x['key']=='PA31' and len(x['incomplete'])==1 and x['incomplete'][0][0]=='color-contrast' for x in opaque)
def lum(c):
 assert c.startswith('rgb(')
 red,green,blue=[int(x) / 255 for x in re.findall(r'\d+',c)]
 lin=lambda a:a/12.92 if a<=0.04045 else ((a+0.055)/1.055)**2.4
 return .2126*lin(red)+.7152*lin(green)+.0722*lin(blue)
routes=get(W/'data/routes.json');record=[];api=server();threading.Thread(target=api.serve_forever,daemon=True).start()
try:
 with sync_playwright()as pw:
  b=pw.chromium.launch()
  for lang in ('id','en'):
   for theme,width in [('light',1280),('dark',320)]:
    p=b.new_page(viewport=dict(width=width,height=840),color_scheme=theme)
    p.goto(f'http://127.0.0.1:{api.server_port}/'+routes['PA31'][lang])
    for x in range(40,301,65):
     a=p.locator('.jc-drawing text[x="%s"]'%x)
     proof=a.evaluate("""el=>{
       const svg=el.closest('svg'),r=el.getBBox(),st=getComputedStyle(el),parent=getComputedStyle(svg)
       return {fill:st.fill,opacity:st.opacity,fillOpacity:st.fillOpacity,background:parent.backgroundColor,y:r.y,end:r.y+r.height,limit:svg.viewBox.baseVal.height,digit:el.textContent}
     }""")
     d,e=sorted([lum(proof['fill']),lum(proof['background'])])
     contrast=(e+.05)/(d+.05)
     assert proof['opacity']==proof['fillOpacity']=='1' and proof['y']>113 and proof['end']<=proof['limit'] and contrast>=4.5
     record.append(dict(lang=lang,theme=theme,x=x,contrast=round(contrast,3),**proof))
    p.close()
  b.close()
finally:api.shutdown();api.server_close()
dump(E/'teaching/figure-contrast.json',dict(website_sha256=treeID(tree(W)),when=now,measurements=record))
print(len(record),min(t['contrast'] for t in record))
