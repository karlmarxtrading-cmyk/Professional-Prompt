from browser import *
import re
errs=[];checks=[];issues=[];coverage=read(out/'coverage.json')['rendered']
keys=list(common.routes)
def groups(k):
 if re.fullmatch('rec:.*',k):return 'records'
 if re.fullmatch(r'page:.+',k):return 'library-page'
 if re.fullmatch('[SDVG][0-9]+',k):return k[0]
 return k
groups_seen=set()
outlog=out/'views.json'
with browser() as (b,u):
 for l in ('id','en'):
  p=b.new_page(viewport=dict(width=390,height=850),reduced_motion='reduce',color_scheme='dark'if l=='en'else'light')
  audit(p,errs);p.set_default_timeout(15000)
  for k,pair in common.routes.items():
   g=groups(k)
   if (g,l) in groups_seen and k not in ('rec:P098','rec:GM099','rec:GM128','rec:GM127','rec:GM124'):continue
   groups_seen.add((g,l))
   f=pair[l];r=p.goto(u+f,wait_until='load')
   if r.status!=200:issues.append([k,l,r.status])
   expected=[c['anchor']for c in coverage.values() if c[l]['file']==f]
   info=p.evaluate("""async ([k,l,ids])=>{
      const root=document.documentElement;
      const missing=ids.filter(x=>!document.getElementById(x));
      await document.fonts.ready;
      const checks=[root.lang===l,root.dataset.page===k,!!document.querySelector('main h1'),!!document.querySelector('a[data-locale]:not([aria-current])')];
      const broken=Array.from(document.images).filter(im=>im.complete&&!im.naturalWidth).map(im=>im.src);
      return {missing,checks,broken,title:document.title,controls:document.querySelectorAll('button,summary,input,textarea,select').length}
    }""",[k,l,expected])
   if info['missing'] or not all(info['checks']) or info['broken']:issues.append([k,l,info])
   if k.startswith('SX'):p.evaluate("document.querySelectorAll('main details').forEach(el=>el.open=true)")
   widths=[320,390,768,1024,1440] if k.startswith('SX') or k in ['home','MC','MC10','image','find','MC16','studio','builder','library','practice','methods','academy','PA20','VC08'] else [390]
   sizes=[]
   for w in widths:
    p.set_viewport_size(dict(width=w,height=850));scroll=p.evaluate("document.documentElement.scrollWidth")
    sizes.append([w,scroll])
    if scroll>w:issues.append([k,l,w,scroll])
   if len(widths)>1:p.set_viewport_size(dict(width=390,height=850))
   checks.append(dict(page=k,lang=l,path=f,expected=len(expected),sizes=sizes,**info))
   if len(checks)%25==0:
    print(len(checks),k,len(issues),len(errs),flush=True);write(outlog,dict(at=now(),results=checks,findings=issues,errors=errs))
  p.close()
 write(outlog,dict(at=now(),browser=b.version,results=checks,findings=issues,errors=errs))
print('checked',len(checks),len(issues),issues[:6],errs[:5])
assert sum(c['expected']for c in checks)==2706
assert not issues and not errs

