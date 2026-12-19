"""Trace intake and delivery delta without trusting the previous gate verdicts."""
from validate import *
import archive
def read_inputs(loc,previous):
 data=get(E/'inputs.json');current=[]
 for q in data:
  p=loc/q['name']
  if q['name'].endswith('.zip') and not q['name'].startswith('PAKET_'):
   p=loc/(next(r['source_id'] for r in rows(A/'ARCHIVE_INVENTORY.csv') if r['sha256']==q['expected'])+'.zip')
   assert p.is_file()
  if q['name'].endswith('.txt'):p=P('brief/PROMPT_EKSEKUSI.txt')
  if not p.exists():
   assert q['expected']==q['actual']
   current.append(dict(file=p.name,sha256=q['actual'],bytes=q['bytes'],source='hash-checked predecessor evidence only',checked_at=q['compared_at']))
   continue
  with p.open('rb') as f:a=hashlib.file_digest(f,'sha256').hexdigest()
  assert a==q['expected']==q['actual'] and p.stat().st_size==q['bytes']
  current.append(dict(file=p.name,sha256=a,bytes=p.stat().st_size))
 assert len(current)==8
 assert digest(previous)=='fca7d05c9dd97e998587a805e69524ae598345a550683c27091d0197cd100179'
 info=archive.check(previous)
 with zipfile.ZipFile(previous) as z:
  prior=json.loads(z.read('evidence/final/gate-results.json'))
  assert z.read('evidence/final/inputs.json')==(E/'inputs.json').read_bytes()
  old={r['id']:r['status'] for r in prior}
  p=json.loads(z.read('evidence/final/website-hashes.json'))
  n=tree(W)
  changed=sorted(k for k in p.keys() & n.keys() if n[k]!=p[k])
  lost=sorted(p.keys()-n.keys());added=sorted(n.keys()-p.keys())
  assert not lost
  assert z.read('src/data/blocks.json')==(D/'blocks.json').read_bytes()
  assert z.read('src/data/records.json')==(D/'records.json').read_bytes()
  for k in ['IMG002','IMG003']:
   assert z.read('evidence/media/originals/'+k+'.png')==(R/'evidence/media/originals'/(k+'.png')).read_bytes()
  assert z.read('src/data/pilot.json')==(D/'pilot.json').read_bytes()
 assert treeID(n)==get(E/'build_identity.json')['website_sha256']
 dump(E/'revision.json',dict(inputs=current,supplemental=get(E/'acquisition/supplemental-inputs.json'),previous_archive=digest(previous),previous_test=info,previous_status=old,checked=now,website_sha256=treeID(n),changed=changed,removed=lost,added=added))
 print('Inputs',len(current),'prior',info,'changed, added, lost',len(changed),len(added),len(lost))
if __name__=='__main__':read_inputs(P(sys.argv[1]),P(sys.argv[2]))
