"""Offline join and chain of custody for recovered commissions. No generation or network."""
from validate import *
import zlib,shutil
L=P('localmedia');B=P('recovered-inputs');C=E/'closure';O=E.parent/'media/commission';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(L/'deps'))
import duckdb
assert digest(L/'metadata.parquet')=='eecd341187bc91c07f5994ad0660d40228ea025616fd57a509bef8323677c68f'
db=duckdb.connect();db.execute("set threads=2;set memory_limit='550MB';set temp_directory='localmedia/tmp';create view dd as select * from 'localmedia/metadata.parquet'")
assert db.execute('select count(*) from dd').fetchone()[0]==2000000
old={x['key']:x for o in get(D/'curated.json').values()for x in o['assets']}
lock={x['row']['image_name']:x for x in get(E/'acquisition/custody.json') if 'row' in x}
pick={a['label']:a for a in get(B/'list1.json')+get(B/'list2.json')}
line=[l.split('|')[:2] for l in (D/'portfolio.txt').read_text(encoding='utf8').splitlines()]
selection={'IMG'+n:pick[v] for n,v in line if '-' in v}
assert len(line)==len(set(v for n,v in line))==88
for n,v in line:
 if '-' not in v:assert old[v]['prompt_hash']==sha(old[v]['prompt'].encode()) and old[v]['license'].startswith('CC0')
selection['CMP18A']=pick['018-A']
q=db.execute('select image_name, prompt, seed, step, cfg, sampler, width, height, part_id, epoch(timestamp)::bigint as unix_s, hash(user_name) bucket from dd where image_name in (select unnest(?))',[[x['image_name']for x in selection.values()]])
keys=[d[0]for d in q.description];join={i[0]:dict(zip(keys,i))for i in q.fetchall()};assert len(join)==len(selection)
a,b=[join[selection[k]['image_name']]for k in ['CMP18A','IMG018']]
assert all(a[k]==b[k]for k in 'bucket seed step cfg sampler width height'.split()) and b['unix_s']-a['unix_s']==180
assert old['S017']['file'].endswith(a['image_name'])
receipts={};data={};basis=E/'acquisition/proof/DB-card.md';assert 'cc0-1.0' in basis.read_text(encoding='utf8')
for key,v in selection.items():
 name=v['image_name'];m=join[name]
 assert all(v[k]==m[k]for k in keys[:-1])
 if key=='CMP18A':continue
 assert name not in lock
 p=L/'files'/name;x=get(p.with_suffix('.json'));ent=x['entry']
 assert all(x['row'][k]==v[k] for k in keys[:-1])
 assert x['source']==f"https://huggingface.co/datasets/poloclub/diffusiondb/resolve/fb620fbe49fa4420e0734bd9c0df11f51176b61f/images/part-{v['part_id']:06}.zip"
 assert ent['name']==name and zlib.crc32(p.read_bytes())==ent['crc'] and p.stat().st_size==ent['bytes'] and digest(p)==x['sha256']
 assert x['sha256'] not in {e['original']for e in old.values()}
 target=O/(key+'.png');shutil.copyfile(p,target);assert digest(target)==digest(p)
 receipts[key]=x
 data[v['label']]=dict(key=key,path='portfolio/'+key+'.webp',width=v['width'],height=v['height'],original=x['sha256'],license='CC0 1.0',ref=old['S017']['ref'],file=x['source'].rsplit('/',1)[-1]+' / '+name,model='Stable Diffusion',proof=basis.name,credit=old['S017']['credit'],prompt=v['prompt'],settings={k:v[k] for k in 'seed step cfg sampler width height'.split()},prompt_hash=sha(v['prompt'].encode()))
assert len({v['original']for v in data.values()})==len(data)
dump(C/'custody.json',receipts);dump(D/'commission.json',data)
dump(C/'candidate-check.json',dict(utc=now,parquet=digest(L/'metadata.parquet'),dataset_card=digest(basis),rows=2000000,added=len(data),old_image_assignments=sum('-' not in v and not n.startswith('V')for n,v in line),old_video_assignments=sum(n.startswith('V')for n,v in line),matches=len(join),CMP18=dict(first='S017',second='IMG018',author_hash_equal=True,seconds=180,controls={k:a[k]for k in 'seed step cfg sampler width height'.split()},limit='Checkpoint, uploader intent and server internals absent. No causal attribution to a single edit.')))
print(get(C/'candidate-check.json'))
