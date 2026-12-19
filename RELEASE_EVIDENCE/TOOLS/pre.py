from pathlib import Path as P
import sys,datetime as dt,hashlib,shutil,json,zipfile,os,platform,subprocess,csv
T=next(P('guide').iterdir())/'TEMPLATES'
A=P('archive'); E=A/'RELEASE_EVIDENCE'; D=A/'PROJECT_DOCUMENTATION'; B=P('base'); C=A/'PROJECT'
I=E/'INPUT_MANIFEST.json'; S=E/'MILESTONE_STATUS.json'
def now():return dt.datetime.now().astimezone().isoformat(timespec='seconds')
def read(p):return json.loads(P(p).read_text(encoding='utf-8-sig'))
def write(p,o):P(p).write_text(json.dumps(o,ensure_ascii=False,indent=1),encoding='utf-8')
def sha(p):
 with P(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def status(i,paths,st='PASS',why=[],snap=None):
 s=read(S);m=s['milestones'][i];m.update(status=st,evidence_paths=paths,finished_at=now(),blockers=why,candidate_snapshot=snap)
 if i<9:
  n=s['milestones'][i+1];n.update(status='IN_PROGRESS',started_at=now());m.update(next_action_en=n['id'],next_action_id=n['id'])
 if snap:s['candidate_snapshot']=snap
 write(S,s)
def table(dest,name,rows,extra=[]):
 with (dest/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);cols=(T/(name+'.csv')).read_text().splitlines()[0].split(',')+extra;w.writerow(cols)
  for row in rows:
   assert len(row)==len(cols),(name,len(row),len(cols),row)
   w.writerow(row)
def inspectzip(z):
 seen=set()
 for i in z.infolist():
  n=i.filename.replace('\\','/').rstrip('/');k=n.casefold()
  assert not n.startswith('/') and not any(x in ('','..','.') or x.endswith((' ','.')) or ':' in x for x in n.split('/')) and k not in seen and i.external_attr>>28 !=10,n
  seen.add(k)
 total=sum(i.file_size for i in z.infolist());free=shutil.disk_usage('.').free
 assert free>total*4
 assert z.testzip() is None
 return dict(count=len(seen),unpacked=total,free_bytes=free,crc='OK',names='safe, unique')
def tree(p):
 return {q.relative_to(p).as_posix():[q.stat().st_size,sha(q)] for q in sorted(p.rglob('*')) if q.is_file()}
if __name__=='__main__':
 for p in [E,D,E/'BASELINE',E/'CANDIDATE']:p.mkdir(parents=True,exist_ok=True)
 m=read(T/I.name);s=read(T/S.name);s['milestones'][0]['started_at']=now()
 m.update(working_directory=str(P.cwd().parent),workspace_directory=str(P.cwd()),baseline_path=str(B.absolute()),candidate_path=str(C.absolute()),tool_versions={'OS':platform.platform(),'python':platform.python_version(),'node':subprocess.check_output(['node','-v']).decode().strip(),'playwright':subprocess.check_output(['node','-p','require("playwright/package.json").version']).decode().strip()})
 m['inputs'].append({'role':'guide','expected_filename':'PAKET_PENGARAHAN_CODEX_VIBE_CODING.zip'})
 for item,r in zip(m['inputs'],read('inputs.json')):
  p=P(r['Path']);matches=list(P.cwd().parent.rglob(item['expected_filename']));assert p in matches and p.parent==P.cwd().parent;item["matches"]=[dict(path=str(x),bytes=x.stat().st_size,sha256=sha(x),mtime=dt.datetime.fromtimestamp(x.stat().st_mtime).isoformat()) for x in matches];item["selection"]="Root file as requested. contract/02_KNOWLEDGE is older, conceptual and from prior guidance. No merge."
  assert sha(p)==r['Hash'].lower()
  item.update(actual_path=str(p),relative=p.name,sha256_before=r['Hash'].lower(),size_bytes=p.stat().st_size,validation_status='FOUND')
  if p.suffix=='.zip':
   with zipfile.ZipFile(p) as z:
    item['evidence']=inspectzip(z)
    if item['role']=='baseline':assert all((B/i.filename).read_bytes()==z.read(i) for i in z.infolist() if not i.is_dir())
    else:
     assert all(z.read(f)==(P('guide')/f).read_bytes() for f in z.namelist() if not f.endswith('/'))
     item['sequence_note']='Initial PowerShell extraction before manual inspection. Rechecked path safety, CRC and bytes, then extracted again after validation.'
     z.extractall('validated')
  else:p.read_text(encoding='utf-8')
 write(I,m);s['input_snapshot']=[x['sha256_before'] for x in m['inputs']];write(S,s)
 files=tree(B);write(E/'BASELINE/files.json',files)
 shutil.copytree(B,C);assert tree(C)==files
 status(0,[I.name,'BASELINE/files.json'])
 print(m)

