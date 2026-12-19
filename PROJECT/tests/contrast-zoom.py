"""Resolve the manual contrast flags over photography and exercise Firefox native scale and text size."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,re,threading,os
from serve import server
R=Path(__file__).resolve().parents[1];E=R/'evidence/browser';s=server();threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}/';checks=[];obs={}
def check(g,n,ok,d):checks.append({'gate':g,'case':n,'pass':bool(ok),'detail':d})
def rgb(v):return [float(x) for x in re.findall(r'(?:\d+\.?\d*|\.\d+)',v)]
def lum(values):
 vals=[x/255 for x in values];ln=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals];return sum(i*j for i,j in zip(ln,[.2126,.7152,.0722]))
def ratio(a,b):
 x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox'])
 for l in ['id','en']:
  for t in ['light','dark']:
   p=b.new_page(viewport={'width':1024,'height':820},color_scheme=t);p.goto(url+('en/' if l=='en' else ''));p.evaluate('document.fonts.ready')
   colors=p.locator('.jp-screen').evaluate_all('els=>els.map(e=>[getComputedStyle(e).color,getComputedStyle(e).backgroundColor])');values=[]
   for fg,bg in colors:
    r,g,bl,alpha=(rgb(bg)+[1])[:4];fgs=rgb(fg);bgmax=[v*alpha+255*(1-alpha)for v in [r,g,bl]];values.append(round(ratio(fgs,bgmax),3))
   check('A11Y03',l+'-'+t+' image-overlay text, worst-case white photograph behind caption background',len(values)==1 and min(values)>=4.5,{'measured_css':colors,'minimum_contrast_ratios':values})
   p.close()
 b.close()
 binary=R.parent/'engines/firefox-1572/firefox/firefox.exe'
 for factor in (1,2,4):
  b=w.firefox.launch(executable_path=str(binary) if binary.exists() else None,firefox_user_prefs={'layout.css.devPixelsPerPx':str(factor)})
  ctx=b.new_context(no_viewport=True);p=ctx.new_page();p.goto(url+'en/learn/06/index.html');obs[str(factor)]=p.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth,scale:devicePixelRatio,font:getComputedStyle(document.body).fontSize})')
  p.screenshot(path=str(E/'screenshots'/f'firefox-native-scale-{factor}.jpg'),quality=68);ctx.close();b.close()
 for f in (2,4):
  baseline=obs['1'];o=obs[str(f)];check('A11Y04',f'Firefox native device-pixel preference {f*100}% with default browser window: usable layout',o['scale']==f and o['scroll']<=o['width'] and o['width']<=baseline['width'],{'baseline':baseline,'measurement':o})
 b=w.firefox.launch(executable_path=str(binary) if binary.exists() else None,firefox_user_prefs={'font.size.variable.x-western':32,'font.minimum-size.x-western':24});ct=b.new_context(viewport={'width':390,'height':844});p=ct.new_page();p.goto(url+'en/learn/06/index.html');v=p.evaluate("({root:getComputedStyle(document.documentElement).fontSize,scroll:document.documentElement.scrollWidth,viewport:innerWidth})");check('A11Y04','Firefox enlarged default text at mobile width',float(v['root'].replace('px',''))>=24 and v['scroll']<=v['viewport'],v);ct.close();b.close()
s.shutdown();(E/'contrast-zoom.json').write_text(json.dumps({'checks':checks,'native_scale':obs},indent=2));print([(c['case'],c['detail']) for c in checks if not c['pass']])
