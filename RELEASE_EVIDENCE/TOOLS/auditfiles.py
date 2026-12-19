from pre import *
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from lxml import html
import re,posixpath
from urllib.parse import unquote,urlsplit
out=E/'CANDIDATE'
def fhash(p):
 data=p.read_bytes();return [len(data),hashlib.sha256(data).hexdigest()]
def audit_files():
 pre=read(E/'BASELINE/files.json');snap=read(S)['candidate_snapshot']
 with ThreadPoolExecutor(8)as pool:
  def item(p):
   k=p.relative_to(B).as_posix();v=fhash(p)
   assert pre[k]==v,k
   return k
  base=set(pool.map(item,(p for p in B.rglob('*')if p.is_file())))
  print('baseline verified',len(base),now(),flush=True);assert base==set(pre)
  cur=dict(pool.map(lambda p:(p.relative_to(C).as_posix(),fhash(p)),(p for p in C.rglob('*') if p.is_file())))
 assert base<=cur.keys()
 write(out/'files.json',cur)
 pub={k[8:]:v for k,v in cur.items() if k.startswith('website/')}
 assert pub==read(out/'webfiles.json')
 assert {k:v[1] for k,v in pub.items()}==read(out/'legacy/website-hashes.json')
 assert not any(set(P(p).parts)&{'.git','node_modules','__pycache__','.aws','.env','.ssh','.cache'}for p in cur)
 assert not any('file://' in (C/'website'/f).read_text(encoding='utf8') for f in ['js/systems.js','css/systems.css'])
 assert not any(k.startswith(('src/','tests/','qa/','evidence/','review/','MASTER_KNOWLEDGE')) for k in pub)
 prior=read(E/'BASELINE/routes.json');after=read(out/'routes.json')
 controls={r['path']:r['counts'] for r in after}
 for r in prior:
  assert controls[r['path']]==r['counts'],r['path']
 assert not read(out/'removed.json')
 media=Counter();download=[];changes=Counter();reasons=Counter();rows=[]
 records=read(C/'website/data/routes.json')
 for k in sorted(cur.keys()|pre.keys()):
  new=cur.get(k,['','']);old=pre.get(k,['',''])
  added=k not in pre
  typ='ADDED'if added else 'UNCHANGED'if new==old else 'MODIFIED'
  changes[typ]+=1
  if k.startswith('website/') and k.split('/')[1] in ('assets','archive','edition4','field','sound','portfolio'):
   assert typ=='UNCHANGED';media[P(k).suffix]+=1
  if typ=='UNCHANGED':reason=['Identik','Identical']
  elif k.startswith('src/')or k.startswith('website/'):
   if k.endswith('.zip'):
    with zipfile.ZipFile(B/k)as z,zipfile.ZipFile(C/k)as y:
     assert sorted(z.namelist())==sorted(y.namelist()) and all(z.read(n)==y.read(n) for n in z.namelist())
     download.append([k,len(y.namelist())])
    reason=['Kompresi ulang saat build Python, isi identik','Python build compression differs, identical members']
   elif 'pro/projects.json'in k:reason=['Hash unduhan latihan','Practice download hashes']
   elif k.endswith('education.css'):reason=['Ruang kontrol pada lebar sempit','Narrow-screen reflow at larger text sizes']
   elif k.endswith('routes.json'):reason=['Daftarkan jalur baru','Extend route registry']
   elif k.endswith('-topics.json'):reason=['Kode kompetensi di pencarian','Index skill IDs']
   elif added:reason=['Materi, tampilan dan pencarian lokal','Local content, presentation and search']
   elif k.endswith('.html'):
    p=k[8:]
    if p in {v for key,pair in records.items() if key in ('home','find','learn','academy','MC') or key.startswith('MC') for v in pair.values()}:
     reason=['Tautan pengayaan dan versi CSS','Study path integration and CSS version']
    elif p in {v for key,pair in records.items()if key.startswith('VC')for v in pair.values()}:reason=['Versi CSS dan hash proyek','Stylesheet version and project hashes']
    else:reason=['Pembaruan versi stylesheet dalam shell','Updated stylesheet version in shell']
   else:reason=['Integrasi registry, shell dan bab','Registry, page shell and chapter integration']
  elif k.startswith(('qa/','evidence/systems/')):reason=['Indeks tinjauan privat 936 pasangan','Private review desk index for 936 pairs']
  else:raise ValueError(k)
  reasons[reason[1]]+=1
  rows.append([k,typ,old[1],new[1],old[0],new[0],*reason,'site'if k.startswith('website/') else 'project','T-ASSET;T-RUNTIME','CANDIDATE/files.json'])
 assert len(download)==20
 assert len(pub)<20000 and max(v[0]for v in pub.values())<25*1024*1024
 m=read(I)
 for x in m['inputs']:
  h=sha(x['actual_path']);assert h==x['sha256_before'];x.update(sha256_after=h,validation_status='PASS',checked_at=now())
 write(I,m)
 master=next(D.glob('MASTER_K*'));assert sha(master)==m['inputs'][1]['sha256_before']
 table(E,'FILE_DIFF',rows)
 paths={'PROJECT/'+k:v[1] for k,v in cur.items()}
 paths['PROJECT_DOCUMENTATION/'+master.name]=sha(master)
 (E/'PROJECT_FILE_MANIFEST_SHA256.txt').write_text(''.join(paths[k]+'  '+k+'\n' for k in sorted(paths)),encoding='utf8',newline='\n')
 results=dict(checked=now(),snapshot=snap,original=len(pre),candidate=len(cur),delta=changes,classified=reasons,stable_assets=media,verified_zips=download,matched_control_counts=len(prior),public_files=len(pub),public_bytes=sum(r[0]for r in pub.values()),largest=max((v[0],k)for k,v in pub.items()))
 write(out/'audit.json',results);print(changes,len(pub),sum(media.values()),flush=True)
if __name__=='__main__':audit_files()

