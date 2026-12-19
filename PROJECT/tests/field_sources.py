"""Reconcile only the fixed list of reviewed local files. Never runs any provider or repository program."""
from validate import *
import shutil,zlib,struct
U=P('round');L=P('localmedia');V=E/'final-review';O=E.parent/'media/field';st=R/'src/static/field'
for p in [V,O,st,V/'proof']:p.mkdir(exist_ok=True,parents=True)
sys.path.insert(0,str(L/'deps'))
import duckdb
par=L/'metadata.parquet'
assert digest(par)=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
db=duckdb.connect();db.execute("set threads=2;set memory_limit='550MB';set temp_directory='localmedia/tmp';create view dd as select * from 'localmedia/metadata.parquet'")
assert db.execute('select count(*) from dd').fetchone()[0]==2000000
lines=[line.split('|') for line in (D/'fieldwork.txt').read_text(encoding='utf8').splitlines()]
assert all(len(x)==8 and all(x) for x in lines)
keys={('VID'+k[1:] if k.startswith('V') else 'IMG'+k):s for k,s,*_ in lines}
cases=get(D/'field-pairs.json')
for c,x in cases.items():keys[c+'A']=x['before']
pool={t+k:x for t,g in [('a','trial'),('b','next')] for k,x in get(U/(g+'.json')).items()}
selection={k:pool[s] for k,s in keys.items() if not k.startswith('V')}
q=db.execute('select image_name,prompt,seed,step,cfg,sampler,width,height,part_id,epoch(timestamp)::bigint as unix_s, hash(user_name) bucket from dd where image_name in (select unnest(?))',[[x['image_name']for x in selection.values()]])
cols=[d[0]for d in q.description];rr={i[0]:dict(zip(cols,i))for i in q.fetchall()}
assert len(rr)==len(selection)
proof=V/'proof';cust={};reg={};used={x['original']for x in get(D/'commission.json').values()}|{x['original']for c in get(D/'curated.json').values()for x in c['assets']}
assert 'cc0-1.0' in (E/'acquisition/proof/DB-card.md').read_text(encoding='utf8')
for key,x in selection.items():
 name=x['image_name'];m=rr[name];p=L/'files'/name;entry=get(p.with_suffix('.json'));ent=entry['entry']
 assert all(x[k]==m[k]==entry['row'][k] for k in cols[:-1])
 assert entry['source']==f"https://huggingface.co/datasets/poloclub/diffusiondb/resolve/fb620fbe49fa4420e0734bd9c0df11f51176b61f/images/part-{x['part_id']:06}.zip"
 assert ent['name']==name and zlib.crc32(p.read_bytes())==ent['crc'] and p.stat().st_size==ent['bytes']
 assert digest(p)==entry['sha256'] and ((entry['sha256']not in used and key!='CMP21A') or (key=='CMP21A' and entry['sha256']==digest(E.parent/'media/curated/D14A.png')))
 assert struct.unpack('>II',p.read_bytes()[16:24])==(m['width'],m['height'])
 used.add(entry['sha256']);cust[key]=entry
 if key!='CMP21A':shutil.copyfile(p,O/(key+'.png'))
 reg[key]=dict(key=key,path='field/'+key+'.webp',width=m['width'],height=m['height'],original=entry['sha256'],license='CC0 1.0',ref='https://huggingface.co/datasets/poloclub/diffusiondb',file=P(entry['source']).name+' / '+name,model='Stable Diffusion',credit='DiffusionDB · Wang et al. · Stable Diffusion Discord',prompt=m['prompt'],settings={k:m[k]for k in cols[2:6]},prompt_hash=sha(m['prompt'].encode()),date=datetime.datetime.fromtimestamp(m['unix_s'],datetime.timezone.utc).isoformat(),proof='evidence/final/acquisition/proof/DB-card.md')
reg['CMP21A'].update(path='archive/D14A.webp',reuse='D14A')
cmp=[]
for c,s in cases.items():
 k='IMG0'+c[-2:];left=c+'A';a,b=[rr[selection[i]['image_name']]for i in (left,k)]
 assert all(a[n]==b[n]for n in ['bucket','seed','cfg','sampler','width','height','step']) and b['unix_s']>a['unix_s']
 norm=lambda t:re.findall(r'\w+',t.lower())
 assert norm(a['prompt'])==norm(b['prompt'].replace(s['code'],'',1)) and s['code']not in a['prompt']and s['code'] in b['prompt']
 cmp.append(dict(id=c,primary=k,baseline=reg[left],revision=reg[k],seconds=b['unix_s']-a['unix_s'],same_recorded_author_hash=True,changed=s['code'],scores=s['scores'],review=s['lesson'],scale='0 absent, 1 partial, 2 clear. Task fit, integrity (higher = fewer artifacts), legibility, specified editorial constraint.',scope='Internal visual review of the archive pair. Instructional criterion set retrospectively. Server internals, checkpoint and original author intent unreported. No inference of causal isolation beyond recorded controls.'))
dump(V/'case-reviews.json',cmp)
# The receipts below are records of pre-existing experiments. Historical costs belong to their producer.
src=get(U/'zen23072784.json')
assert 'cc-by-4.0' in json.dumps(src['metadata']['license']).lower()
z={}
for n in ['results','dataset','clips-wan22']:
 f=U/(n+'.zip');ref=next(i for i in src['files']if i['key']=='stilldrawn-'+n+'-v1.0.0.zip')
 assert ref['checksum']=='md5:'+hashlib.md5(f.read_bytes()).hexdigest() and f.stat().st_size==ref['size']
 z[n]=zipfile.ZipFile(f);assert z[n].testzip()is None
for name in ['NOTICE-PROVIDERS.md','dataset/DATASHEET.md','LICENSE-DATA']:
 if name in z['dataset'].namelist():(proof/P(name).name).write_bytes(z['dataset'].read(name))
for n in ('zen23072784.json','still.md'):shutil.copyfile(U/n,proof/n)
info={x['file']:x for x in csv.DictReader(io.StringIO(z['results'].read('runs/CLIP-HASHES.csv').decode()))}
manifest={v['out']:v for v in [json.loads(s)for s in z['results'].read('runs/manifest.jsonl').splitlines()]}
orig={**get(U/'wan.json'),**get(U/'zoom.json')}
for k,s in keys.items():
 if not k.startswith('VID'):continue
 if s=='clock':
  desc=get(U/'wcrights.json')['query']['pages'][0];txt=desc['revisions'][0]['slots']['main']['content']
  item=next(a for a in get(U/'wclist.json')['query']['pages']if a['title']==desc['title']);meta=item['imageinfo'][0]
  assert 'Cc-zero' in txt and 'FallingGravity' in txt and 'Veo 2' in txt
  p=U/'clock.webm';assert p.stat().st_size==meta['size']and hashlib.sha1(p.read_bytes()).hexdigest()==meta['sha1']
  prompt=re.search('prompt "([^"]+)"',txt)[1];receipt=dict(description=desc,metadata=item,source=meta['url'].split('?')[0],verified_at=now)
  proofname='evidence/final/final-review/proof/clock.json';dump(R/proofname,receipt)
  x=dict(credit='FallingGravity · Wikimedia Commons',model='Veo 2 · Gemini Advanced',file='Clock by Veo 2.webm',ref='https://commons.wikimedia.org/wiki/File:Clock_by_Veo_2.webm',license='CC0 1.0',proof=proofname,settings={},date='2025-05-18')
 else:
  p=U/(s+'.mp4');d=orig[s];a=d['manifest'];out=a['out'];panel=a['panel'];prompt=a['prompt']
  assert manifest[out]==a and digest(p)==info[out]['sha256']==d['hashes']['sha256']
  if a['engine']=='wan22':assert p.read_bytes()==z['clips-wan22'].read(out)
  srcpng=O/(k+'-input.png');srcpng.write_bytes(z['dataset'].read(panel))
  recipe=json.loads(z['dataset'].read('dataset/recipes/'+P(panel).stem+'.json'))
  assert d['recipe']==recipe and recipe['prompt']
  receipt=dict(source='https://doi.org/10.5281/zenodo.23072784',record=a,proof=info[out],conditioning=recipe,input_sha256=digest(srcpng),source_zip='stilldrawn-clips-'+a['engine']+'-v1.0.0.zip',range_bytes=d.get('range_bytes'),verified_at=now)
  x=dict(credit='StillDrawn dataset · Aaron Smiles (2026)',model=a['model_version'],file=out,ref=receipt['source'],license='CC BY 4.0',settings={'seed':a['seed']} if a['seed']is not None else {},proof='evidence/final/final-review/proof/zen23072784.json',input='field/'+k+'-input.webp',input_sha256=digest(srcpng),input_prompt=recipe['prompt'],input_model=recipe['model'],date=a['date'])
 assert digest(p)not in used;used.add(digest(p));shutil.copyfile(p,O/(k+p.suffix))
 cust[k]=dict(**receipt,sha256=digest(p),original=k+p.suffix)
 reg[k]=dict(key=k,original=digest(p),prompt=prompt,prompt_hash=sha(prompt.encode()),path='field/'+k+'.mp4',poster='field/'+k+'-poster.webp',**x)
assert len(keys)==len(reg)==len(cust)
dump(V/'sources.json',cust);dump(V/'register.json',reg)
print(len(reg),'verified sources',len(cmp),'paired comparisons',len(lines),'lessons')
