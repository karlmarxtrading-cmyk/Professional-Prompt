"""Portable read-only release check. Python 3.12 and lxml. Run from any directory."""
import hashlib,json,csv,sys,re,posixpath,concurrent.futures as ft
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit,unquote
a=Path(__file__).resolve().parents[1]
e=a/'RELEASE_EVIDENCE';d=a/'PROJECT_DOCUMENTATION';w=a/'PROJECT/website'
def read(p):return json.loads(p.read_text(encoding='utf8'))
def csvrows(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def digest(b):return hashlib.sha256(b).hexdigest()
def inspect(name):
 f=a/name
 data=f.read_bytes();assert digest(data)==expected[name],name
 if f.suffix!='.html' or not name.startswith('PROJECT/website/'):return name,None
 path=name[16:];p=html.fromstring(data.decode('utf8'));lang=p.get('lang')
 assert p.get('data-page') in pairs and pairs[p.get('data-page')][lang]==path
 assert len(p.xpath('//main//h1'))==1
 ids=p.xpath('//@id');assert len(ids)==len(set(ids)),path
 targets=p.xpath('//@src|//@href|//@poster|//@data-src')+[s.strip().split()[0]for v in p.xpath('//@srcset')for s in v.split(',')]
 assert not p.xpath('//img[not(@alt)]')
 assert p.xpath('//a[@data-locale="id"]') and p.xpath('//a[@data-locale="en"]')
 other='en' if lang=='id' else'id'
 switch=p.xpath('//a[@data-locale="'+other+'"]/@href')[0]
 def absolute(href):
  u=urlsplit(href)
  if u.scheme or u.netloc:return
  t=unquote(u.path)
  k=posixpath.normpath(posixpath.join(posixpath.dirname(path),t)).lstrip('/')if t else path
  if t.endswith('/'):k+='/index.html'
  return k,unquote(u.fragment)
 assert absolute(switch)[0]==pairs[p.get('data-page')][other],path
 relevant=byfile.get(path,{})
 actual={n:digest(p.get_element_by_id(n).text_content().encode()) for n in relevant}
 assert actual==relevant,path
 return name,(set(ids),{t for href in targets if (t:=absolute(href))})
if __name__=='__main__':
 pairs=read(w/'data/routes.json');assert len(pairs)==936
 manifest=e/'PROJECT_FILE_MANIFEST_SHA256.txt'
 expected={n:h for h,n in (t.split('  ',1) for t in manifest.read_text().splitlines())}
 assert len(expected)==9483
 assert {p.relative_to(a).as_posix() for p in (a/'PROJECT').rglob('*') if p.is_file() and '__pycache__'not in p.parts}=={n for n in expected if n.startswith('PROJECT/')}
 web={n[16:]:v for n,v in expected.items()if n.startswith('PROJECT/website/')}
 s=read(e/'MILESTONE_STATUS.json')['candidate_snapshot']
 assert digest(''.join(web[k]+'  '+k+'\n'for k in sorted(web)).encode())==s
 byfile={};units=set()
 for entry in read(e/'CANDIDATE/coverage.json')['rendered'].values():
  units.update(entry['units'])
  for l in ('id','en'):
   v=entry[l];byfile.setdefault(v['file'],{})[entry['anchor']]=v['text']
 pages={}
 with ft.ThreadPoolExecutor(6)as ex:
  for k,v in ex.map(inspect,expected):
   if v:pages[k[16:]]=v
 assert len(pages)==1872 and len(web)==3284
 for path,(ids,refs) in pages.items():
  for target,anchor in refs:assert target in web and (not anchor or target not in pages or anchor in pages[target][0]),(path,target,anchor)
 ledger=csvrows(d/'KNOWLEDGE_TRACEABILITY.csv')
 assert len(units)==len(ledger)==2823 and units=={r[0]for r in read(d/'frozen.json')}=={x['unit_id']for x in ledger}
 for x in ledger:
  for l in ('id','en'):
   f=x[l+'_route'];tag=x[l+'_anchor']
   assert f==pairs[x['lesson_id']][l] and tag in byfile[f] and x[l+'_route_check']==x[l+'_semantic_check']=='PASS'
 assert len(csvrows(d/'SOURCE_BLOCK_INVENTORY.csv'))==1520
 print(json.dumps(dict(snapshot=s,manifest=len(expected),html=len(pages),checked_links=sum(len(y[1])for y in pages.values()),units=len(units),languages=2,rendered_hashes=sum(map(len,byfile.values())),errors=[])))

