from pre import *
from lxml import html
from collections import Counter
from urllib.parse import urlsplit,unquote
import re,posixpath
def audit(root,out):
 w=root/'website';r=read(w/'data/routes.json');d=read(B/'website/data/routes.json');assert r.items()>=d.items()
 paths={p.relative_to(w).as_posix() for p in w.rglob('*') if p.is_file()}
 assert {p for pair in r.values() for p in pair.values()}=={p for p in paths if p.endswith('.html')}
 index={};refs=set();assets=Counter();errors=[];external=set();rep=[];gaps=[]
 for key,pair in r.items():
  meta=[]
  for lang,path in pair.items():
   doc=html.fromstring((w/path).read_text(encoding='utf8'));ids=doc.xpath('//@id')
   assert doc.get('lang')==lang and doc.get('data-page')==key and len(ids)==len(set(ids)),path
   index[path]=ids
   main=doc.xpath('//main')[0]
   info=dict(key=key,lang=lang,path=path,title=doc.findtext('.//title'),h1=main.xpath('string(.//h1[1])'),anchors=len(ids),scripts=doc.xpath('//script/@src'),counts=dict(Counter(x.tag for x in main.iter() if x.tag in ('input','button','details','select','textarea','video','audio','table','img','pre'))))
   rep.append(info);meta.append(info)
   for src in doc.xpath('//@src|//@href|//@poster|//@data-src')+[s.strip().split()[0] for t in doc.xpath('//@srcset') for s in t.split(',')]:
    u=urlsplit(src)
    if u.scheme or u.netloc:external.add(src);continue
    target=unquote(u.path)
    f=posixpath.normpath(posixpath.join(posixpath.dirname(path),target)).lstrip('/') if target else path
    if target.endswith('/'):f+='/index.html'
    refs.add((path,f,unquote(u.fragment)))
   if not main.xpath('.//h1') or main.xpath('.//img[not(@alt)]'):errors.append([path,'h1/alt'])
   if lang=='en':
    for n in main.xpath('.//p|.//summary|.//button|.//h2|.//li[not(./*)]'):
     if n.xpath('ancestor-or-self::*[@lang="id"]'):continue
     text=' '.join(n.text_content().split())
     if len(re.findall(r'\b(?:yang|untuk|sebelum|sebagai|dengan|adalah|tidak|dalam|pada|sebuah|harus|dari|dan|apabila|namun|kembali)\b',text.lower()))>=3:gaps.append([path,text[:130]])
  if meta[0]['counts']!=meta[1]['counts']:gaps.append([key,'control difference'])
 for src,f,anchor in sorted(refs):
  if f not in paths or (anchor and f in index and anchor not in index[f]):errors.append([src,f,anchor])
  assets[f]+=1
 for css in w.glob('css/*.css'):
  for src in re.findall(r'url\(["\']?([^)"\']+)',css.read_text(encoding='utf8')):
   if not src.startswith('data:') and posixpath.normpath(posixpath.join('css',src)) not in paths:errors.append([css.name,src])
 write(out/'routes.json',rep);write(out/'anchors.json',index)
 write(out/'crawl.json',dict(at=now(),pairs=len(r),files=len(paths),refs=len(refs),anchors=sum(map(len,index.values())),external=sorted(external),errors=errors,language_flags=gaps))
 print('refs',len(refs),'errors',len(errors),errors[:3],'flagged',len(gaps),gaps[:3])
 if root!=B:
  original=read(E/'BASELINE/anchors.json')
  removed={path:sorted(set(ids)-set(index[path])) for path,ids in original.items() if not set(ids)<=set(index[path])}
  write(out/'removed.json',removed);assert not removed
if __name__=='__main__':
 root=B if sys.argv[1]=='BASELINE' else C
 out=E/sys.argv[1]
 audit(root,out)
 sys.path.insert(0,str(root/'qa'));import common
 common.E=out/'legacy';common.routes={k:v for k,v in common.routes.items() if k in read(B/'website/data/routes.json')}
 import locale8
