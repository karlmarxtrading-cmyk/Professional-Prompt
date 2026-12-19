"""Pinned local inputs only. No models, credentials or network. Extraction workbook is separate from offline reproduction."""
from validate import *
import struct,zlib,shutil
sys.path.insert(0,'localmedia/deps')
import duckdb
T=P('rc4work');L=P('localmedia');H=E/'rc4';M=E.parent/'media/rc4';S=R/'src/static/edition4'
for f in [H/'proof',M,S]:f.mkdir(exist_ok=True,parents=True)
def copy(p,f):
 if f.exists() and digest(f)==digest(p):return
 shutil.copyfile(p,f)
getT=lambda p:get(T/p)
meta={int(i):getT('hf'+i+'.json')for i in '012348'}
def base(i):return 'https://huggingface.co/datasets/'+meta[i]['id']
reg={};cust={};cases=[]
for i,v in meta.items():
 copy(T/f'card{i}.md',H/f'proof/card{i}.md')
 dump(H/f'proof/tree{i}.json',getT(f'tree{i}.json'))
copy(T/'vpcard.md',H/'proof/VidProM.md');copy(T/'apache.txt',H/'proof/Apache-2.0.txt')
copy(T/'apache.txt',R/'src/static/Apache-2.0.txt')
d={}
for n in ['first','comb','third','four']:d.update(getT(n+'.json'))
ig=getT('ig.json');g=getT('gadata.json')
choices={('VID'+p[0][1:] if p[0].startswith('V')else 'IMG'+p[0]):p[1]for p in (x.split('|') for x in (D/'edition4.txt').read_text(encoding='utf8').splitlines())if len(p)==8}
pairs=get(D/'edition4-pairs.json')
for name,spec in pairs.items():choices[name+'A']=spec['before']
par=L/'metadata.parquet'
assert digest(par)=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
db=duckdb.connect()
names=[d[k]['image_name']for k in choices.values()if k in d]
sql="select image_name,prompt,seed,step,cfg,sampler,width,height,part_id,epoch(timestamp)::bigint as unix_s,hash(user_name) uid from 'localmedia/metadata.parquet' where image_name in (select unnest(?))"
q=db.execute(sql,[names]);cols=[x[0]for x in q.description]
verified={a[0]:dict(zip(cols,a))for a in q.fetchall()};assert len(verified)==len(names)
uids={};seen={x['original']for x in get(D/'commission.json').values()}|{x['original']for c in get(D/'curated.json').values()for x in c['assets']}|{x['original']for x in get(D/'fieldwork.json').values()}
vf=getT('v2meta.json');vp=getT('fullscan.json')
score={vf[k]['prompt']:v for k,v in vp['compared'].items()}
assert vp['records']==1672243
test=getT('vf2.json')
def locate(i,name):
 entry=next(x for x in getT(f'tree{i}.json')if x['path']==name)
 return dict(dataset=meta[i]['id'],revision=meta[i]['sha'],commit_utc=meta[i]['lastModified'],member=name,container_bytes=entry['size'],git_oid=entry['oid'],container_lfs_sha256=entry.get('lfs',{}).get('oid'),url=base(i)+'/resolve/'+meta[i]['sha']+'/'+name)
for k,sel in choices.items():
 vid=k.startswith('VID');x=dict(key=k,path='edition4/'+k+('.mp4' if vid else '.webp'),settings={},selector=sel)
 if sel in d:
  p=L/'files'/d[sel]['image_name'];a=verified[p.name];uids[k]=a.pop('uid');rec=get(p.with_suffix('.json'))
  assert a==rec['row'] and all(a[c]==d[sel][c]for c in a)
  assert rec['sha256']==digest(p)and rec['entry']['name']==p.name and rec['entry']['crc']==zlib.crc32(p.read_bytes())
  assert struct.unpack('>II',p.read_bytes()[16:24])==(a['width'],a['height'])
  x.update(model='Stable Diffusion',credit='DiffusionDB · Wang et al. · Stable Diffusion Discord',prompt=a['prompt'],settings={n:a[n] for n in ['seed','step','cfg','sampler']},date=datetime.datetime.fromtimestamp(a['unix_s'],datetime.timezone.utc).isoformat(),ref='https://huggingface.co/datasets/poloclub/diffusiondb',license='CC0 1.0',file=P(rec['source']).name+' / '+p.name,proof='evidence/final/acquisition/proof/DB-card.md')
  ext='.png'
 elif sel in ig:
  i=0;y=ig[sel];key=y['row'];col=y['column'];r=g[key];part,row=key.split('-');n=int(row)
  p=P(y['src']);ext='.png'if p.read_bytes()[:4]==b'\x89PNG'else '.jpg'
  assert y['model']==col and y['sha256']==digest(p)and y['prompt']==r['Prompt']
  _,name,footer=getT(part+'.idx');src=locate(i,name)
  b=next(m for m in getT(part+'.schema') if m['g']==n//100 and m['c']==col+', bytes')
  rec=dict(container=src,row=n,column=col,source_index=r['Index'],prompt=r['Prompt'],prompt_ratings=r['HumanRatings'][col],scale='1–5, source ratings of prompt alignment',column_range=[b['a'],b['a']+b['l']-1],footer=footer)
  x.update(model=col,credit='Baiqi Li et al. · GenAI-Bench',prompt=y['prompt'],file=f"{name} · #{r['Index']} · {col}",ratings=rec['prompt_ratings'])
 else:
  assert vid
  rec=getT(sel+'.receipt');p=T/(sel+'.mp4');ext='.mp4'
  i=8 if sel.startswith('B') else 3
  z=locate(i,rec['zip']);a=rec['meta'];assert z['url']==rec['url']and rec['sha256']==digest(p)
  assert zlib.crc32(p.read_bytes())==rec['central_entry'][4]and p.stat().st_size==rec['central_entry'][3]
  rec['container']=z
  if i==3:
   assert vf[sel]==a and a['prompt'].encode() in (T/a['file']).read_bytes() or vf[sel]==a and json.dumps(a['prompt'],ensure_ascii=False)[1:-1].encode()in(T/a['file']).read_bytes()
   rec['annotation']=locate(i,'data_27k_train_SFT_no_CoT.json')
   rec['model_key']=next(dict(id=v['video_name'],url=v['video_url'])for v in test if v['video_name'][-1]==sel[-1] and v['video_url'].split('/')[-2] in a['model'])
   overlap=score[a['prompt']];assert overlap['shared']<=4
   if overlap['shared']:
    comp=getT('align.json')[sel];assert comp['similarity']<.2;rec['phrase_review']=comp
   rec['screen']={t:v for t,v in overlap.items()if t!='fragments'}
   rec['screen']['index_size']=vp['records']
   model=' / '.join(a['model']);credit='TIGER-Lab · VideoFeedback2 · He et al.'
  else:
   m=getT('gv.json')[a['id']]
   raw=(T/'gv.json').read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==locate(i,'genai_video.json')['git_oid']
   assert a['prompt']==m['prompt']and m['models'][a['model']]==a['scores']and P(rec['member']).stem==a['id']
   rec['annotation']=locate(i,'genai_video.json');model=a['model'];credit='Zhiqiu Lin · GenAI-Bench-800 · Li et al.'
  x.update(credit=credit,model=model,prompt=a['prompt'],poster='edition4/'+k+'-poster.webp',file=rec['zip']+' / '+rec['member'],ratings=a['scores'])
 if sel not in d:
  lic=meta[i]['cardData']['license'];assert lic in ('mit','apache-2.0')
  x.update(date=meta[i]['lastModified'][:10],dataset_revision=meta[i]['sha'],license='MIT'if lic=='mit'else 'Apache-2.0',ref=base(i)+'/tree/'+meta[i]['sha'],proof=f'evidence/final/rc4/proof/card{i}.md')
 y=k+ext
 copy(p,M/y)
 h=digest(p);assert h not in seen,(k,h)
 seen.add(h)
 rec.update(saved_as=y,sha256=h,selector=sel)
 x.update(original=h,prompt_hash=sha(x['prompt'].encode()))
 reg[k]=x;cust[k]=rec
for c,s in pairs.items():
 k='IMG0'+c[-2:];a=c+'A'
 assert uids[k]==uids[a] and reg[k]['settings']==reg[a]['settings']
 A,B=[cust[t]['row']for t in (a,k)]
 assert all(A[f]==B[f]for f in ['step','sampler','width','height','seed','cfg'])
 delta=B['unix_s']-A['unix_s'];assert delta>0
 normalize=lambda u:re.findall(r'\w+',u.lower())
 assert normalize(A['prompt'])==normalize(B['prompt'].lower().replace(s['code'],'',1)),c
 cases.append(dict(id=c,primary=k,baseline=reg[a],revision=reg[k],seconds=delta,same_recorded_author_hash=True,changed=s['code'],scores=s['scores'],review=s['lesson'],scale='0 absent, 1 partial, 2 clear. Task fit, integrity (higher = fewer artifacts), clarity, task-specific criterion.',scope='Internal retrospective evaluation of two archived text-to-image trials. Same contributor hash, seed, sampler, steps, CFG and dimensions. One lexical insertion. Checkpoint, original intent and server internals unknown. A failed revision is a valid experiment.'))
dump(H/'sources.json',cust);dump(H/'register.json',reg);dump(H/'case-reviews.json',cases)
print(len(reg),'unique',len(cases),'pair checks')
