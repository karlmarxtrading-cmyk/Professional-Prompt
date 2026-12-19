from pre import *
from concurrent.futures import ThreadPoolExecutor
import time
def manifest(a):
 paths={}
 for row in (a/'RELEASE_EVIDENCE/PROJECT_FILE_MANIFEST_SHA256.txt').read_text('utf8').splitlines():
  h,n=row.split('  ',1)
  assert n not in paths;paths[n]=h
 return paths
def site_hash(item):return hashlib.sha256(''.join(item[k]+'  '+k+'\n' for k in sorted(item)).encode()).hexdigest()
def test(name):
 started=now();s=read(S);snap=s['candidate_snapshot'];print(started,snap,flush=True)
 assert s['milestones'][8]['status']=='PASS' and all(x['status']=='PASS'for x in s['milestones'][:9])
 master=next(D.glob('MASTER_K*'))
 assert all(sha(r['actual_path'])==r['sha256_before'] for r in read(I)['inputs'])
 tmp=P(name+'.part');dest=P(name);new=P('rebuilt-'+name)
 assert not dest.exists()and not tmp.exists() and not new.exists()
 expected=manifest(A);hashes={};start=time.monotonic()
 paths=sorted(p for p in A.rglob('*')if p.is_file())
 assert not any(set(p.parts)&{'__pycache__','.git','node_modules','.cache','qa-local'} for p in paths)
 def load(p):return p.relative_to(A).as_posix(),p.read_bytes()
 with zipfile.ZipFile(tmp,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=4)as z,ThreadPoolExecutor(10)as pool:
  for i in range(0,len(paths),150):
   for k,data in pool.map(load,paths[i:i+150]):
    h=hashlib.sha256(data).hexdigest();hashes[k]=h
    if k in expected:assert h==expected[k],k
    plain=k.lower().endswith(('.mp4','.webp','.woff2','.webm','.mp3','.png','.zip','.jpg','.jpeg','.gif','.pdf','.ogg','.gz','.m4a'))
    z.writestr(k,data,compress_type=zipfile.ZIP_STORED if plain else zipfile.ZIP_DEFLATED,compresslevel=None if plain else 4)
   if i%1500==0:print(now(),'written',i,flush=True)
 assert expected.items()<=hashes.items() and all(k in expected for k in hashes if k.startswith('PROJECT/'))
 dest.mkdir();print(now(),'written',len(hashes),tmp.stat().st_size,flush=True)
 with zipfile.ZipFile(tmp)as z:
  audit=inspectzip(z);assert set(z.namelist())==set(hashes)
  for d in sorted({(dest/n).parent for n in hashes}):d.mkdir(parents=True,exist_ok=True)
  def unpack(n):
   f=dest/n
   with f.open('xb')as handle:handle.write(z.read(n))
   assert sha(f)==hashes[n],n
  with ThreadPoolExecutor(10)as pool:
   for i,_ in enumerate(pool.map(unpack,z.namelist())):
    if i%2000==0:print(now(),'read back',i,flush=True)
 assert manifest(dest)==expected and (dest/'START_HERE.md').is_file()
 website={p[16:]:h for p,h in expected.items() if p.startswith('PROJECT/website/')}
 assert site_hash(website)==snap
 print(now(),'rebuilding extracted',flush=True)
 with P(name+'-build.log').open('w',encoding='utf8')as f:
  subprocess.run([sys.executable,'-B','-X','utf8',str(dest/'PROJECT/src/build.py'),'--out',str(new)],stdout=f,stderr=subprocess.STDOUT,check=True)
 with ThreadPoolExecutor(10)as pool:
  result=dict(pool.map(lambda p:(p.relative_to(new).as_posix(),sha(p)),[p for p in new.rglob('*')if p.is_file()]))
 assert result==website,(len(result),len(website))
 print(now(),'rebuilt',len(result),flush=True)
 for command in (['learn.py',name],['browser.py',name,'legacy']):
  p=P(name+'-'+command[0]+'.log')
  with p.open('w',encoding='utf8')as f:subprocess.run([sys.executable,'-u',*command],stdout=f,stderr=subprocess.STDOUT,check=True)
  assert 'Traceback' not in p.read_text() and ('SUCCESS 10' if command[0]=='learn.py' else 'DONE legacy') in p.read_text()
  print(now(),'smoke',command,flush=True)
 P('journeys.json').rename(name+'-journeys.json')
 j=read(name+'-journeys.json');assert j['website_sha256']==snap and len(j['visited'])==58 and not j['errors']
 assert not read(name+'-learn.json')['errors']
 assert all(sha(r['actual_path'])==r['sha256_before'] for r in read(I)['inputs'])
 evidence=dict(trial=name,started=started,ended=now(),snapshot=snap,archive_check=audit,sha256_readback_files=len(hashes),manifest=len(expected),website=len(result),clean_sha256=site_hash(result),legacy_visits=len(j['visited']),learning_checkpoints=10,errors=[],raw=[name+'-journeys.json',name+'-learn.json',name+'-build.log'])
 write(name+'-audit.json',evidence);print(evidence,flush=True)
 if name=='pack2':
  assert s['decision']=='GO' and all(x['status']=='PASS'for x in s['milestones'])
  assert not list(P('..').glob('HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_VIBE_CODING_*.zip'))
  final=P.cwd().parent/'HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_VIBE_CODING_FINAL.zip'
  prev=sha(tmp);tmp.rename(final);assert sha(final)==prev
  with zipfile.ZipFile(final) as z:assert len(z.namelist())==len(hashes) and z.read('START_HERE.md')
  receipt=dict(path=str(final),bytes=final.stat().st_size,sha256=prev,finished=now());write('receipt.json',receipt);print(receipt)
if __name__=='__main__':test(sys.argv[1])

