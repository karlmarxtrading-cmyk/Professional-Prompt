"""python -B -X utf8 tests/archive.py <zip> verifies without extraction. --seal is for this exact staging tree only."""
from validate import *
import io,sys,os,collections
name='HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RC4.zip'
omit={'tests/'+k+'.py' for k in ['baseline','audit','gates','pack','verify_inputs','design']}
roots={'evidence','projects','src','tests','website','README_DEPLOY.md','README_OWNER.md','RELEASE_STATUS.md','SHA256SUMS.txt'}
def allowed(p):
 k=p.relative_to(R)
 return k.parts[0] in roots and k.as_posix() not in omit and not (set(k.parts)&{'.git','__pycache__','.pytest_cache','node_modules'}) and p.suffix!='.pyc' and p.is_file()
def check(target):
 with zipfile.ZipFile(target) as z:
  names=z.namelist()
  assert len(names)==len({p.casefold() for p in names}) and roots=={q.split('/')[0] for q in names}
  assert all(not set(p.split('/')).intersection(['.','..','']) and not any(c in p for c in '\\:\r\n') for p in names)
  assert not set(names)&omit
  assert z.testzip() is None
  lines=z.read('SHA256SUMS.txt').decode().splitlines();ref={row[66:]:row[:64] for row in lines}
  assert len(lines)==len(ref)==len(names)-1 and set(ref)==set(names)-{'SHA256SUMS.txt'}
  assert all(re.match(r'^[a-f0-9]{64}  .+$',r) for r in lines)
  for k,v in ref.items():assert sha(z.read(k))==v,k
  def data(k):return json.loads(z.read('evidence/final/'+k+'.json'))
  hashes={k[8:]:h for k,h in ref.items() if k.startswith('website/')}
  tree_hash=treeID(hashes);info=data('build_identity')
  assert hashes==data('website-hashes') and tree_hash==info['website_sha256']==info['clean_sha256']
  ix=data('evidence-index');assert ix['website_sha256']==tree_hash
  assert {k:v for k,v in ref.items() if k.startswith('evidence/') and k!='evidence/final/evidence-index.json'}==ix['files']
  assert z.read('RELEASE_STATUS.md')==z.read('evidence/final/RELEASE_STATUS.md')
  g=data('gate-results');assert len({r['id'] for r in g})==len(g)==100 and all(r['website_sha256']==tree_hash for r in g)
  assert all(p in ref or any(x.startswith(p+'/') for x in ref) for r in g for p in r['evidence'].split(' | '))
  observed=dict(collections.Counter(r['status'] for r in g));assert data('decision')['counts']['all']==observed
  return dict(crc='OK',verified_manifest_rows=len(ref),archive_entries=len(names),website_sha256=tree_hash,site_files=len(hashes),evidence_hashed=len(ix['files']),gate_totals=observed)
def make(target):
 index={p.relative_to(R).as_posix():digest(p) for p in sorted((R/'evidence').rglob('*')) if allowed(p) and p!=E/'evidence-index.json'}
 dump(E/'evidence-index.json',dict(website_sha256=get(E/'build_identity.json')['website_sha256'],scope='All supplied evidence except this index. evidence/source = frozen provenance only. design/reference = historic screenshots. All gate decisions refer to this website digest.',files=index))
 manifest={p.relative_to(R).as_posix():digest(p) for p in R.rglob('*') if allowed(p) and p!=R/'SHA256SUMS.txt'}
 (R/'SHA256SUMS.txt').write_bytes(''.join(manifest[k]+'  '+k+'\n' for k in sorted(manifest)).encode())
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for key in sorted([*manifest,'SHA256SUMS.txt']):
   i=zipfile.ZipInfo(key,(2026,12,14,0,0,0));i.create_system=3;i.external_attr=0o100644<<16
   z.writestr(i,(R/key).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
 return check(target)
def seal():
 from report import report
 from delivery import release
 dest=R.parent/'Final'/name
 dest.parent.mkdir(exist_ok=True)
 assert not dest.exists(),'Choose a clean staging parent to preserve the previous archive'
 dump(F/'packaging.json',dict(state='candidate closure pending',program='tests/archive.py'))
 release(report(False))
 from check_extraction import run as smoke
 with tempfile.TemporaryDirectory(dir=R.parent) as tmp:
  candidate=P(tmp)/name
  tested=make(candidate)
  proof=smoke(candidate)
  assert proof['website_sha256']==tested['website_sha256'] and len(proof['visited'])==34 and not proof['errors']
 print('candidate',tested,flush=True)
 dump(F/'packaging.json',dict(verified_candidate=tested,candidate_extraction=proof,reviewed=datetime.datetime.now(datetime.timezone.utc).isoformat(),procedure='First close and verify candidate. Only then update artifact gates. Rebuild and close disk archive, read back every entry, compare SHA, CRC and evidence, then promote and re-read under delivery name. Candidate has two pending archive gates. Outer hash is external to avoid recursion.',command='python -B -X utf8 tests/archive.py --seal',standalone='python -B -X utf8 tests/archive.py <path-to-zip>'))
 release(report(True))
 with tempfile.TemporaryDirectory(dir=R.parent) as tmp:
  stage=P(tmp)/name
  checked=make(stage)
  assert checked['archive_entries']==tested['archive_entries']
  assert checked['gate_totals']['PASS']==tested['gate_totals']['PASS']+2
  print('disk',checked,flush=True)
  assert not dest.exists()
  full=smoke(stage)
  assert full['website_sha256']==tested['website_sha256'] and len(full['visited'])==34 and not full['errors']
  stage.rename(dest)
 assert check(dest)==checked
 return dest
if __name__=='__main__':
 assert sys.flags.optimize==0,'Do not use optimized Python. Checks use assert.'
 assert len(sys.argv)==2
 f=seal() if sys.argv[1]=='--seal' else P(sys.argv[1])
 print(json.dumps(dict(**check(f),zip_bytes=f.stat().st_size,zip_sha256=digest(f)),indent=2))
