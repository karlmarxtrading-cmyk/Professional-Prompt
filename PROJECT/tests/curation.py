"""Create the evidence ledgers and source cards from selected, acquired assets. No network."""
from validate import *
import shutil,difflib,zlib
L=P('localmedia');IN=P('incoming');GI=IN/'awesome-gpt4o-images-main';VI=IN/'awesome-ai-video-prompts-main'
Q=E/'acquisition';Z=R/'src/static';ev=Q/'proof';ev.mkdir(exist_ok=True)
def obj(k):return get(L/(k+'.json'))
def text(p):return p.read_text(encoding='utf-8-sig')
def inventory():
 summaries=[];ledger=[]
 for src in sorted(IN.iterdir()):
  package=P.home()/'Downloads'/(src.name+'.zip');ms=[]
  with zipfile.ZipFile(package) as z:
   for item in z.infolist():
    if item.is_dir():continue
    assert item.filename.startswith(src.name+'/') and '..' not in P(item.filename).parts
    p=IN/item.filename;raw=z.read(item);assert sha(raw)==digest(p)
    ext=p.suffix.lower();lines=''
    if ext in ['.md','.txt','.yml','.yaml','.js','.py','.json','.css','.html','.ts','.sh','.ipynb'] or p.name=='LICENSE':
     lines=len(raw.decode('utf-8-sig').splitlines())
    ms.append(dict(zip=package.name,member=item.filename,bytes=item.file_size,crc32=f'{item.CRC:08x}',sha256=sha(raw),lines_utf8=lines))
  assert len(ms)==len(tree(src))
  ledger.extend(ms);summaries.append(dict(file=package.name,sha256=digest(package),members=len(ms),bytes=package.stat().st_size,uncompressed=sum(i['bytes'] for i in ms),crc_matches=len(ms)))
 table(Q/'members.csv',ledger);dump(Q/'supplemental-inputs.json',summaries)
 entries=[];cats=collections.Counter()
 for p in sorted(VI.glob('models/*/cases/*.md')):
  if p.name.count('.')!=1:continue
  versions={lang: text(p.with_name(p.stem+lang+'.md')) for lang in ['','.ja','.zh-CN']}
  parsed=re.split(r'(?m)^### Case (\d+):',versions[''])
  for n,seg in zip(parsed[1::2],parsed[2::2]):
   prompts=re.findall(r'~~~~text\n(.*?)\n~~~~',seg,flags=re.S)
   cats[p.stem]+=1
   entries.append(dict(model=p.parents[1].name,category=p.stem,case=n,source=p.relative_to(VI).as_posix(),segment=sha(seg.encode()),blocks=len(prompts),prompt_sha256=' '.join(sha(t.encode()) for t in prompts),has_preview='preview.webp' in seg,versions=sum(('case-'+n+'"') in v for v in versions.values()),use='structural study only, no external rights inferred'))
 print(len(entries),cats,collections.Counter(e['blocks'] for e in entries))
 assert len(entries)==478
 table(Q/'ofox.csv',entries);dump(D/'field-counts.json',cats)
 for f in ['DB-card.md','multi.md','db-lock.json','dependencies.json']:shutil.copy(L/f,ev/f)
 shutil.copy(GI/'LICENSE',ev/'image-collection-LICENSE.txt')
 out=R/'tests/acquisition';out.mkdir(exist_ok=True)
 for f in ['acquire.py','selectdb.py','curate.py','probe_movies.py','encode.cjs','contact.cjs']:shutil.copy(L/f,out/f)
 for p in L.glob('movies*.jpg'):shutil.copy(p,Q/p.name)
 for p in [L/'metadata.parquet',L/'multi.jsonl',L/'maven.jsonl']:print(p,digest(p))
 assert digest(L/'multi.jsonl')==digest(L/'maven.jsonl')
 assert digest(L/'metadata.parquet')=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
 dump(Q/'selection.json',dict(dataset_metadata=[dict(file=p.name,bytes=p.stat().st_size,sha256=digest(p)) for p in [L/'metadata.parquet',L/'multi.jsonl',L/'maven.jsonl',L/'maven.md']],source_index_rows=2000000,screened_candidates=len(obj('safe')),candidate_pairs=len(obj('pairs')),selected_for_review=len(obj('selected')),video_index_rows=len(text(L/'multi.jsonl').splitlines()),static_previews=len(list(VI.rglob('*.webp')))))
def bi(a,b):return dict(id=a,en=b)
db='https://huggingface.co/datasets/poloclub/diffusiondb'
mv='https://huggingface.co/datasets/sl-scu/multicultural_multiagent_videos'
gt='https://github.com/jamez-bondos/awesome-gpt4o-images'
def build():
 rights=[];assets={};custody=[];lessons={};mov=get(Q/'video-probe.json');stills=get(Q/'encoded.json')
 def record(a,role,path,h,method):
  p=Z/path;assert digest(p)==h
  rights.append(dict(path=path,role=role,sha256=h,bytes=p.stat().st_size,mime='video/mp4' if p.suffix=='.mp4' else 'image/webp',basis=a['license']+' · '+a['credit']+' · '+a['ref'],reference='evidence/final/acquisition/proof/'+a['proof'],reviewer='Codex, local scope',date=now,status='cleared_local',method=method))
 def add(a):
  assert a['key'] not in assets
  a['prompt_hash']=sha(a['prompt'].encode()) if 'prompt' in a else a['prompt_hash']
  assets[a['key']]=a
 for x in stills:
  k=x['key'];p=R/x['original'];assert digest(p)==x['original_sha']==digest(P(x['src']))
  f,t=x['derivatives'];a=dict(key=k,path=f['path'],poster=t['path'],width=f['width'],height=f['height'],sha=f['sha256'],original=x['original_sha'],license='CC0 1.0')
  if k[0]=='G':
   i=int(k[1:]);q=obj('gpt')[i-1];assert q['case']==i
   c=q['credit'];assert c['license']=='CC-BY-4.0'
   folder=GI/'cases'/str(i);proof=k+'-ATTRIBUTION.yml';shutil.copy(folder/'ATTRIBUTION.yml',ev/proof)
   a.update(ref=gt+'/tree/main/cases/'+str(i),file='cases/'+str(i)+'/case.yml',model=c['creation_tool'],proof=proof,license='CC BY 4.0',credit='© 2025 '+c['image_author']+' · Prompt '+str(c['prompt_author']),author=c['image_author_link'],title=c['title_en'],prompt_hash=sha(str(q['content']['prompt']).encode()),category='credit')
   custody.append(dict(key=k,source=gt,case=i,attribution=c,case_sha256=digest(folder/'case.yml'),image_file=P(x['src']).name))
  else:
   m=get(P(x['src']).with_suffix('.json'));r=m['row']
   assert r['key']==k and m['sha256']==x['original_sha'] and zlib.crc32(p.read_bytes())==m['entry']['crc']
   a.update(ref=db,file='part-%06d.zip / '%r['part_id']+r['image_name'],model='Stable Diffusion',proof='DB-card.md',credit='DiffusionDB · Wang et al. · Stable Diffusion Discord',category=str(r['group']),prompt=r['prompt'],settings={q:r[q] for q in ['seed','step','cfg','sampler','width','height']})
   custody.append(dict(key=k,**m))
  add(a)
  for v in (f,t):record(a,v['role'],v['path'],v['sha256'],'WebP Q'+('92' if v is f else '81')+', scaled to fit without crop, metadata stripped')
 for x in mov:
  k=x['key'];r=x['record'];p='archive/'+k
  assert x['unique']>10 and len(x['frame_sha'])==41
  a=dict(key=k,path=p+'.mp4',poster=p+'.webp',width=720,height=480,sha=x['lfs'],original=x['lfs'],license='CC0 1.0',ref=mv,file=r['file_name'],model='CogVideoX-5B',credit='sl-scu · Multicultural Multiagent Videos · MAVEN',category=r['action_type'],prompt=r['refined_prompt'],pipeline=r['pipeline'],proof='multi.md')
  record(a,'generated_video',a['path'],a['sha'],'LFS match, original H.264 without sound')
  record(a,'poster',a['poster'],x['poster_digest'],'FFmpeg WebP frame '+str(x['poster_frame']))
  add(a)
 for mode,name in zip('SDVG',['still','paired','motion','credit']):
  for idx,line in enumerate(text(D/(name+'-review.txt')).splitlines(),1):
   fields=line.split('|');n=idx if mode=='V' else int(fields.pop(0))
   k=mode+str(n).zfill(3 if mode=='S' else 2);two=mode in 'DV'
   items=[assets[k+s] for s in ('AB' if two else [''])]
   item=items[-1];cat=item['category']
   doc=dict(title=bi(*fields[:2]),category=cat,assets=items,kind=mode)
   if mode=='G':
    item['summary']=bi(*fields[2:4]);fields[2:4]=[]
   doc['note']=bi(*fields[2:4])
   if two:
    a,b=items;assert a['prompt']!=b['prompt'] and a['category']==b['category']
    if mode=='D':
     assert a['settings']==b['settings']
     u,v=[re.findall(r'\w+',j['prompt'].lower()) for j in items]
     ops=[z for z in difflib.SequenceMatcher(None,u,v).get_opcodes() if z[0]!='equal']
     assert len(ops)==1
     kind,i,j,p,q=ops[0];doc['change']=[' '.join(u[i:j]),' '.join(v[p:q])]
    else:
     m=[x['record'] for x in mov if x['key'][:-1]==k];assert m[0]['original_prompt']==a['prompt']==m[1]['original_prompt']
    assert re.fullmatch('[0-4]{4} [0-4]{4}',fields[4]),k
    doc['scores']=[list(map(int,s)) for s in fields[4].split()]
   lessons[k]=doc
 assert sorted(a['key'] for card in lessons.values() for a in card['assets'])==sorted(assets)
 assert len(set(a['original'] for a in assets.values()))==len(assets)==316 and len(rights)==632
 table(Q/'rights.csv',rights);dump(Q/'custody.json',custody);dump(D/'curated.json',lessons)
 table(Q/'gpt.csv',[dict(case=i['case'],license=i['credit'].get('license'),image_author=i['credit'].get('image_author'),case_sha256=digest(GI/'cases'/str(i['case'])/'case.yml'),use='licensed reference, editorial summary only' if ('G%02d'%i['case']) in assets else 'withheld, outside visually selected and rights-reviewed set') for i in obj('gpt')])
 table(Q/'originals.csv',[dict(key=x['key'],file=x['original'],sha256=x['original_sha'],license=assets[x['key']]['license'],source=assets[x['key']]['ref'],credit=assets[x['key']]['credit'],proof=assets[x['key']]['proof']) for x in stills])
 table(Q/'prompts.csv',[dict(key=k,source=a['file'],sha256=a['prompt_hash'],kind='source prompt hash only, summary on site' if 'summary' in a else 'exact',model=a['model'],original_sha256=a['original'],path=a['path']) for k,a in assets.items()])
 print(len(lessons),len(assets),collections.Counter(c['kind'] for c in lessons.values()))
if __name__=='__main__':
 if 'cards' not in sys.argv:inventory()
 build()
