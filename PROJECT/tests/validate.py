"""Final build identity, clean comparison, contract checks, rights, media, legacy locks."""
import csv,sys,re,io,subprocess as sp,json,hashlib,zipfile,os,datetime,collections,mimetypes,platform,tempfile,threading,urllib.request
from pathlib import Path as P
from serve import server
R=P(__file__).resolve().parents[1];W=R/'website';E=R/'evidence/final';D=R/'src/data';A=R/'tests/locks';F=E/'tests';now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def get(p):return json.loads(p.read_text(encoding='utf8'))
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8')
def table(p,seq):
 with p.open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=seq[0].keys());w.writeheader();w.writerows(seq)
def tree(t):
 return {p.relative_to(t).as_posix():digest(p) for p in sorted(t.rglob('*'),key=lambda p:p.as_posix()) if p.is_file()}
def treeID(t):return sha(''.join(v+'  '+k+'\n' for k,v in sorted(t.items())).encode())
def media():
 ff=os.environ.get('FFMPEG','ffmpeg')
 baseline={v['asset']:v for v in rows(R/'evidence/source/rights.csv') if v['disposition']=='included'}
 photos={r['key']:r for r in get(D/'pilot.json')};records=[];parts=[];clips={};reviews={
 'IMG001':'All edges inside frame. Two silver rivets. View closer to profile than three-quarter.',
 'IMG002':'Same 3:2 as draft. Clear wall on left. Leaf shadows and an extra bread basket can compete with the subject.',
 'IMG003':'Same 3:2 as draft. Brass fastener and pores visible. Tightly framed. Full identity cannot be checked.',
 'IMG001-before':'Full catalogue view. Less upper margin and a different knob.',
 'IMG002-before':'Crowded breakfast scene with filter on left.',
 'IMG003-before':'Kettle still fills frame rather than isolating the join.',
 'IMG133':'Deep teal enamel. Silver fasteners and pale grip remain visible.',
 'IMG134':'Hard light and cast shadow on right. Handle underside is darker.'}
 for k,x in photos.items():
  p=R/'evidence/media/originals'/(k+'.png');assert digest(p)==x['sha256']
  x['path']=p.relative_to(R).as_posix();x['review']=reviews[k];x['reviewer']='Codex visual review';x['permission']='https://openai.com/policies/terms-of-use/ · Content, subject to account terms and owner approval for public launch'
  x['countable_order']=k in ['IMG001','IMG002','IMG003','IMG133','IMG134']
  x['derivatives']=[]
 assert len(set(v['sha256'] for v in photos.values()))==8
 for p in sorted((W/'assets').rglob('*')):
  if not p.is_file() or p.suffix=='.txt':continue
  rel=p.relative_to(W).as_posix();d=digest(p);link='';key=p.stem;status='cleared_local';reviewer='Codex';method='SHA-256'
  if rel in baseline:
   b=baseline[rel];assert b['sha256']==d;role=b['role'];basis=b['rights_basis'];link='evidence/source/rights.csv'
  elif p.parent.name=='images':
   k=re.sub('-(480|960)$','',key);x=photos[k];link=x['receipt'];role='thumbnail' if key!=k else 'generated_output'
   basis='OpenAI image_gen. Original fictional concept, no external source asset, visible person, name, claim or logo. Owner review before public use. See media-manifest.json.'
   x['derivatives'].append(dict(path=rel,sha256=d,bytes=p.stat().st_size,role=role,derivative_of=x['sha256']))
  elif p.parent.name=='demo':
   role='screenshot';basis='First-party project UI captured in browser. Not a generated image.';link='tests/previews.py · '+p.stem.split('-')[0]
  elif p.name.startswith('screen-'):
   role={'.vtt':'caption','.webp':'poster','.mp4':'screen_recording'}[p.suffix];link='tests/record.py'
   basis='First-party VC12 browser interaction and two original synthesized timing tones. No voice, music, people or brand assets.'
  else:raise ValueError(rel)
  if p.suffix in ('.webp','.png','.mp4'):
   result=sp.run([ff,'-hide_banner','-nostdin','-threads','2','-xerror','-i',str(p),'-f','null','-'],capture_output=True)
   result.check_returncode();method='FFmpeg full decode and SHA-256'
   if p.suffix=='.mp4':
    raw=result.stderr.decode(errors='replace')
    assert 'h264' in raw and 'aac' in raw and '960x760' in raw
    v=get(D/'capture.json')[key[-2:]];v.update(raw_capture_sha256=digest(R/'evidence/media/originals'/(key+'.webm')),sha256=d,decode=raw.replace(str(p),rel))
    sam=sp.run([ff,'-v','error','-i',str(p),'-vf','fps=2,scale=80:60,format=gray','-f','rawvideo','-'],check=True,capture_output=True).stdout
    v['frames_2fps']=[sha(sam[j:j+4800]) for j in range(0,len(sam),4800)];assert len(set(v['frames_2fps']))>4
    clips[key]=v
  records.append(dict(path=rel,role=role,sha256=d,bytes=p.stat().st_size,mime=mimetypes.guess_type(rel)[0],basis=basis,reference=link,reviewer=reviewer,date=now,status=status,method=method))
 extra=rows(E/'acquisition/rights.csv')
 assert {v['path'] for v in extra}=={'archive/'+q for q in tree(W/'archive')} and len(extra)==632
 for v in extra:
  p=W/v['path'];assert digest(p)==v['sha256'] and p.stat().st_size==int(v['bytes']) and (R/v['reference']).is_file()
  v['bytes']=int(v['bytes'])
 audio=rows(E/'sound/rights.csv')
 assert len(audio)==7 and {v['path'] for v in audio}=={'sound/'+q for q in tree(W/'sound')}
 for v in audio:
  assert digest(W/v['path'])==v['sha256'] and v['status']=='cleared_local'
  v['bytes']=int(v['bytes'])
 records.extend(audio)
 records.extend(extra)
 add=rows(E/'closure/production-rights.csv')
 assert len(add)==46 and {v['path']for v in add}=={'portfolio/'+k for k in tree(W/'portfolio')}
 for v in add:
  p=W/v['path'];v['bytes']=int(v['bytes'])
  assert digest(p)==v['sha256'] and p.stat().st_size==v['bytes'] and (R/v['reference']).is_file()
  sp.run([ff,'-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 records.extend(add)
 field=rows(E/'final-review/rights.csv')
 assert len(field)==51 and {r['path']for r in field}=={'field/'+k for k in tree(W/'field')}
 for v in field:
  p=W/v['path'];v['bytes']=int(v['bytes'])
  assert digest(p)==v['sha256']and p.stat().st_size==v['bytes'] and (R/v['reference']).is_file()
  assert v['status']=='cleared_local' and v['sha256'] not in {x['sha256']for x in records}
  sp.run([ff,'-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 records.extend(field)
 latest=rows(E/'rc4/rights.csv')
 assert len(latest)==42 and {v['path']for v in latest}=={'edition4/'+k for k in tree(W/'edition4')}
 for v in latest:
  p=W/v['path'];v['bytes']=int(v['bytes'])
  assert digest(p)==v['sha256']and p.stat().st_size==v['bytes'] and (R/v['reference']).is_file()
  assert v['status']=='cleared_local'and v['sha256'] not in {x['sha256']for x in records}
  sp.run([ff,'-v','error','-xerror','-threads','2','-i',str(p),'-f','null','-'],check=True)
  records.append(v)
 table(E/'media-rights.csv',records)
 dump(E/'media-manifest.json',dict(pilot=photos,clips=clips,all_assets=records,conversion='Original PNG → sharp resize without enlargement, no crop, WebP 480 and 960 quality 80, full size quality 92. tests/images.cjs. No thumbnail or screen capture counted.',field_generated_video=sum(v['role']=='study_video'for v in field),field_sources='final-review/sources.json',archive_generated_video=sum(v['role']=='generated_video' for v in extra),generated_video=sum(v['role'] in ('generated_video','study_video')for v in records),rc4_generated_video=sum(v['role']=='study_video' for v in latest),rc4_sources='rc4/sources.json',contract_scope='See rc4/work-orders.csv for PLAN fulfillment. These are actual collection counts, not matched orders.',field_derivatives='final-review/derivatives.json',archive_proofs='acquisition/custody.json, video-probe.json, originals.csv, rights.csv, prompts.csv',clip_probe='FFmpeg decode + stream inspection + PCM and frame sampling. Independent ffprobe report in tests.'))
def validate():
 initial=tree(W);site_hash=treeID(initial)
 with tempfile.TemporaryDirectory() as temp:
  result=sp.run([sys.executable,'-X','utf8','-B',str(R/'src/build.py'),'--out',temp],capture_output=True,check=True)
  other=tree(P(temp));assert initial==other, list(initial.keys()^other.keys())[:20]
 data=dict(website_sha256=site_hash,clean_sha256=treeID(other),algorithm='SHA256 of sorted lines: lower-case SHA256, two spaces, POSIX website-relative path, LF',files=len(initial),bytes=sum((W/p).stat().st_size for p in initial),largest=sorted([(p,(W/p).stat().st_size) for p in initial],key=lambda x:-x[1])[:12],timestamp=now,environment=platform.platform(),python=sys.version,node=sp.check_output(['node','-v'],text=True).strip(),build=result.stdout.decode().strip())
 dump(E/'build_identity.json',data);dump(E/'website-hashes.json',initial)
 routes=get(W/'data/routes.json');legacy=rows(A/'BASELINE_ROUTE_LOCK.csv')
 existing={p for v in routes.values() for p in v.values()}
 assert len(existing)==2*len(routes)==len(list(W.rglob('*.html')))
 assert all(v['path'][8:] in existing for v in legacy) and len(legacy)==1040
 brand=rows(A/'BRAND_LOCK.csv')
 assert len(brand)==11 and all(digest(R/v['path'])==initial[v['path'][11:]]==v['sha256'] for v in brand)
 entries={v['id']:v for v in get(D/'records.json')}
 for r in rows(A/'BASELINE_RECORD_LOCK.csv'):
  assert r['source_text_sha256']==sha(entries[r['id']]['original']['text'].encode())
 def canon(x):return re.sub(r'\s+',' ',x)
 private=entries['GM099']['original']['text'];assert not (W/'data/original/GM099.txt').exists()
 blocked=[private,json.dumps(private)[1:-1],json.dumps(private,ensure_ascii=False)[1:-1],__import__('html').escape(private)]
 sus=re.compile(r'AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----|sk-(?:proj-)?[A-Za-z0-9_-]{32,}|AIza[0-9A-Za-z_-]{35}')
 hits=[];leaks=[];oldanchors=[];extra=0;checked=0;syntax=[]
 for rel in initial:
  p=W/rel
  if p.suffix=='.js':sp.run(['node','--check',str(p)],check=True);syntax.append(rel)
  if p.suffix=='.zip':
   with zipfile.ZipFile(p) as z:
    assert not z.testzip();texts=[z.read(q).decode() for q in z.namelist()]
  elif p.suffix in ('.html','.js','.txt','.json','.md','.css','.vtt'):texts=[p.read_text()]
  else:continue
  for t in texts:
   checked+=1
   if any(x in t for x in blocked):leaks.append(rel)
   if sus.search(t):hits.append(rel)
  if p.suffix=='.html':
   assert "script-src 'self'" in t and "object-src 'none'" in t and "noindex, follow" in t
   for attr in re.findall(r'srcset="([^"]+)"',t):
    for part in attr.split(','):
     target=(p.parent/part.strip().split(' ')[0]).resolve().relative_to(W).as_posix()
     assert target in initial,target;extra+=1
 assert not hits and not leaks
 legacydata={r['member_path']:r['sha256'] for r in rows(A/'ALL_FILES_SHA256_AND_TRIAGE.csv') if r['source_id']=='JAGO' and r['member_path'].startswith('src/data/')}
 assert all(digest(R/p)==h for p,h in legacydata.items())
 defs=get(W/'data/pro/prompts.json');assert len(defs)==40
 for r in defs:
  assert re.fullmatch(r'(?:DAIR|GEX|ANTH|NANO|SK)\d{4}',r['id'])
  assert r['original']['sha256']==sha(r['original']['text'].encode()) and all(r['translations'][l] for l in ['en','id'])
  assert r['routes']==routes[r['module_ids'][0]]
 for k,v in get(W/'data/pro/modules.json').items():
  assert all(x in routes for x in v['lab']+v['project'])
 for p,sym,loc,k,labs in get(D/'priority.json'):
  assert k in routes and all(sym in (W/routes[k][l]).read_text() for l in ('id','en')),sym
  assert all(z in routes for z in labs.split())
 server1=server();threading.Thread(target=server1.serve_forever,daemon=True).start()
 try:
  for l in ('id','en'):
   u='http://127.0.0.1:%d/assets/media/screen-%s.mp4'%(server1.server_port,l)
   res=urllib.request.urlopen(urllib.request.Request(u,headers={'Range':'bytes=24-159'}))
   assert res.status==206 and res.read()==(W/('assets/media/screen-'+l+'.mp4')).read_bytes()[24:160]
 finally:server1.shutdown();server1.server_close()
 dump(E/'baseline-regression.json',dict(routes=len(legacy),pairs=len(legacy)//2,brand=brand,canonical_data=legacydata,text_hashes=len(entries),chapters=len(get(D/'lessons.json')),glossary=len(get(D/'glossary.json')),legacy_labs=len([k for k in routes if k.startswith('lab:')]),builder_modes=re.findall('data-composer="([^"]+)"',(W/routes['builder']['id']).read_text()),checked_public_texts=checked,private_matches=leaks,secret_pattern_matches=hits,extra_srcset_targets=extra,node_syntax=syntax,range='206 both screen captures',additional_prompt_schema=len(defs),priority_locators=len(get(D/'priority.json'))))
 print(data['build'],site_hash,data['bytes'])
if __name__=='__main__':validate();media()
