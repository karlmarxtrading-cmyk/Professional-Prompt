"""Internal editorial review grounded in hash-pinned source lines, without loading or executing repository code."""
from pathlib import Path
import json,csv,re,hashlib,sys,os
from functools import lru_cache
from collections import Counter,defaultdict
base=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Validation requires Python assertions. Remove -O.")
def find_project():
    if os.getenv('JAGO_RELEASE'):
        return Path(os.environ['JAGO_RELEASE']).resolve()
    for folder in base.parents:
        for candidate in (folder,folder/'emergency'):
            if (candidate/'evidence/revision/dair-remaining.csv').is_file() and (candidate/'website/data/routes.json').is_file():
                return candidate
    raise FileNotFoundError("Set JAGO_RELEASE to the private project root containing website and evidence/revision.")
E=find_project()
root=E.parent
W=E/'website'
B=E/'evidence/revision'
R=Path(os.getenv('JAGO_DAIR',str(root/'raw/DAIR'))).resolve()
def read(p):return p.read_text(encoding='utf-8-sig')
def rows(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def dump(p,obj):p.write_text(json.dumps(obj,indent=1,ensure_ascii=False),encoding='utf-8',newline='\n')
def table(p,items):
 with p.open('w',encoding='utf-8-sig',newline='')as f:
  w=csv.DictWriter(f,fieldnames=items[0].keys());w.writeheader();w.writerows(items)
def sha(data):return hashlib.sha256(data).hexdigest()
def norm(s):return ' '.join(s.split())
frozen={r['path']:r['sha256']for r in rows(B/'members.csv')if r['corpus']=='DAIR'}
@lru_cache(None)
def lines(file):
 p=(R/file).resolve()
 assert p.is_relative_to(R.resolve()) and sha(p.read_bytes())==frozen[file],file
 return ['']+[norm(s)for s in read(p).split('\n')]
todo=sorted([r for r in rows(B/'dair-remaining.csv') if r['topic'].split('/')[0] in ['techniques','applications','introduction']],key=lambda x:(x['topic'],x['language'],int(x['line'])))
maps=defaultdict(lambda:defaultdict(list));refer={}
for r in todo:
 t=lines(r['file'])[int(r['line'])]
 assert sha(t.encode())==r['digest'] and r['kind']=='line'
 r['s']=t
 maps[r['topic']][r['language']].append(r)
 if r['topic']in refer:assert refer[r['topic']]==r['reference']
 refer[r['topic']]=r['reference']
assert len(todo)==len({r['digest']for r in todo})==1986
topics=list(maps)
def rawtopic(k):return topics[k]if isinstance(k,int)else k
def clip(t,cap=None):
 s=re.sub(r'https?://[^)>\s]*','URL',t)
 return s if not cap or len(s)<=cap else s[:cap]+'…'
def en(k,cap=None,show_code=False):
 name=rawtopic(k)
 fenced=False
 for j,s in enumerate(lines(refer[name])):
  if s.startswith(('~~~',chr(96)*3)):fenced=not fenced;continue
  if not s or (fenced and not show_code):continue
  print(j,clip(s,cap))
def view(k,langs='',cap=20,ids=False):
 for lang,rr in maps[rawtopic(k)].items():
  if langs and lang not in langs.split():continue
  print(lang,' '.join(str(z['line'] if ids else j)+'='+clip(z['s'],cap)for j,z in enumerate(rr)))
