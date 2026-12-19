"""Fresh independent checks of the instructions and original six ZIPs, including recovered containers."""
from validate import *
from pathlib import PurePosixPath
import stat,unicodedata
Z=E/'closure';Z.mkdir(exist_ok=True)
brief,files,raw=map(P,sys.argv[1:4])
ref={name:h for h,name in [x.split('  ',1) for x in (brief/'PACKAGE_SHA256.txt').read_text(encoding='utf-8-sig').splitlines()]}
assert set(ref)==set(tree(brief))-{'PACKAGE_SHA256.txt'}
guidance=[]
for name,h in ref.items():
 p=brief/name;assert digest(p)==h,name
 text=p.read_text(encoding='utf-8-sig')
 kind=name.split('/')[0] if '/'in name else 'instructions'
 items=rows(p) if name.endswith('.csv') else []
 if items:assert all(None not in x for x in items)
 guidance.append(dict(name=name,sha256=h,bytes=p.stat().st_size,lines=len(text.splitlines()),csv_rows=len(items),kind=kind))
 if kind=='PLAN':assert digest(R/'src/plan'/p.name)==h,name
 if kind=='AUDIT' and name.count('/')==1:assert digest(A/p.name)==h
table(Z/'guidance.csv',guidance)
direct={r['id']:r['criterion']for r in rows(brief/'AUDIT/BASELINE_EVIDENCE/gate-results.csv')}
updated={r['gate_id']:r['mandatory_criterion']for r in rows(brief/'PLAN/ACCEPTANCE_GATES.csv')}
assert len(direct)==60 and len(updated)==40
prior=get(E.parent/'prior-verified/gate-results.json')
assert {**direct,**updated}=={v['id']:v['expected']for v in prior}
locks={n:h for h,n in (x.split('  ',1)for x in (brief/'INPUT_SHA256.txt').read_text(encoding='utf-8-sig').splitlines())}
assert len(locks)==6 and digest(brief/'INPUT_SHA256.txt')==digest(F/'INPUT_SHA256.txt')
members=rows(brief/'AUDIT/ALL_FILES_SHA256_AND_TRIAGE.csv')
results=[];details=[]
notes={'JAGO':'Restored from the complete manifest and 1,804 existing members with the documented ZIP date, mode, ordering and deflate level 7 using standard zlib.','GEN':'Restored from signed-off digest of pinned upstream content by restoring GitHub main wrapper. Compressed member data unchanged.'}
repos={'ANTH':'anthropics/prompt-eng-interactive-tutorial','NANO':'PicoTrex/Awesome-Nano-Banana-images','SKILL':'anthropics/skills','DAIR':'dair-ai/Prompt-Engineering-Guide','GEN':'GoogleCloudPlatform/genmedia-creative-studio'}
for d in rows(brief/'AUDIT/ARCHIVE_INVENTORY.csv'):
 k=d['source_id'];path=files/(k+'.zip');x=digest(path)
 assert x==locks[d['archive']]==d['sha256'] and int(d['zip_bytes'])==path.stat().st_size
 mapping={r['member_path']:r for r in members if r['source_id']==k}
 with zipfile.ZipFile(path) as archive:
  seen=set();keys=set();crc=archive.testzip();assert crc is None
  for obj in archive.infolist():
   n=obj.filename;standard=unicodedata.normalize('NFC',n.rstrip('/')).casefold();p=PurePosixPath(n)
   assert not p.is_absolute() and not any(part in [".","..",""] or part.endswith(('.',' '))for part in p.parts) and '\\' not in n and ':' not in n and not stat.S_ISLNK(obj.external_attr>>16) and standard not in keys and not (obj.flag_bits & 1),n
   keys.add(standard)
   if obj.is_dir():continue
   r=mapping[n];a=archive.read(n);h=sha(a)
   assert h==r['sha256']==digest(raw/k/n) and len(a)==int(r['bytes']) and obj.CRC==int(r['crc32'],16),n
   details.append(dict(source=k,path=n,archive=x,sha256=h,crc32=r['crc32'],bytes=len(a),equal_to_extraction=True))
   seen.add(n)
  assert seen==set(mapping) and len(seen)==int(d['file_count'])
  rev=archive.comment.decode('ascii')
  if k!='JAGO':assert re.fullmatch('[a-f0-9]{40}',rev)
  results.append(dict(source=k,name=d['archive'],sha256=x,bytes=path.stat().st_size,crc='OK',members=len(seen),source_commit=rev,upstream='https://github.com/'+repos[k]+'/commit/'+rev if rev else 'Owner baseline',method=notes.get(k,'Official public GitHub branch archive. Reacquired with identical complete file hash.')))
assert len(details)==len(members)==5560
table(Z/'member-bytes.csv',details)
dump(Z/'six.json',dict(website_sha256=treeID(tree(W)),manifest=digest(brief/'PACKAGE_SHA256.txt'),timestamp=now,originals=results,instructions=len(guidance),gates=[len(direct),len(updated)],members=len(details),guidance_scope='Extracted guidance checked against all entries of its file manifest. Outer guidance ZIP unavailable. Original text is treated as project data. No upstream application or notebook executed.'))
print('guidance',len(guidance),'archives',len(results),'members',len(details),'gates',len(direct),len(updated))
