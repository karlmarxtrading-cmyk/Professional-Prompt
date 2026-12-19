"""Offline replay of retained receipts and decoded output identities, without model code, caches or network."""
from validate import *
import itertools,struct,zlib
V=E/'final-review';O=E.parent/'media/field';stamp=treeID(tree(W))
reg=get(D/'fieldwork.json');records=get(V/'sources.json');master={r['path']:r for r in rows(E/'media-rights.csv')};db=get(V/'proof/zen23072784.json')
assert db['metadata']['license']['id']=='cc-by-4.0'and db['metadata']['doi']=='10.5281/zenodo.23072784'
assert 'cc0-1.0' in (E/'acquisition/proof/DB-card.md').read_text(encoding='utf8')
assert len(records)==len(reg)==41 and sum(r.get('reuse')=='D14A'for r in reg.values())==1
assert stamp==get(V/'normal-playback.json')['website_sha256']==get(E/'build_identity.json')['website_sha256']
def raw(f,w=0):
 vf=['-vf','scale=9:8:flags=area,format=gray']if w else []
 return sp.check_output([os.environ.get('FFMPEG','ffmpeg'),'-v','error','-xerror','-threads','2','-i',str(f),*vf,'-frames:v','1','-pix_fmt','gray'if w else 'rgb24','-f','rawvideo','-'])
def signature(f):
 t=raw(f,1);assert len(t)==72
 return ''.join('1'if t[i]>t[i+1]else '0' for i in range(72) if i%9<8)
data={};seen=set();outputs=[];trace=get(V/'derivatives.json')
assert len(trace)==len(rows(V/'rights.csv'))==51 and {r['path']for r in trace}=={k for k in master if k.startswith('field/')}
for x in trace:assert digest(W/x['path'])==x['sha256']==master[x['path']]['sha256']
for k,x in reg.items():
 meta=records[k];vid=k.startswith('VID');src=E.parent/'media/curated/D14A.png' if x.get('reuse') else O/meta.get('original',k+'.png')
 assert digest(src)==x['original']==meta['sha256'] and x['original']not in seen
 seen.add(x['original']);display=W/x['path']
 assert digest(display)==master[x['path']]['sha256'] and master[x['path']]['status']=='cleared_local'
 assert x['prompt']and x['prompt_hash']==sha(x['prompt'].encode())and (R/x['proof']).is_file()
 if not vid:
  assert meta['entry']['name']==meta['row']['image_name'] and meta['entry']['crc']==zlib.crc32(src.read_bytes())
  assert x['prompt']==meta['row']['prompt'] and all(meta['row'][n]==v for n,v in x['settings'].items())
  if not x.get('reuse'):
   a=raw(src);assert a==raw(display) and len(a)==3*x['width']*x['height']
   data[k]=signature(display)
 elif k=='VID003':
  assert hashlib.sha1(src.read_bytes()).hexdigest()==meta['metadata']['imageinfo'][0]['sha1']
  t=meta['description']['revisions'][0]['slots']['main']['content']
  assert 'Cc-zero' in t and x['prompt'] in t and 'FallingGravity' in t
 else:
  assert x['original']==meta['proof']['sha256']==digest(display)
  assert meta['record']['prompt']==x['prompt'] and meta['record']['model_version']==x['model']
  assert meta['conditioning']['prompt']==x['input_prompt']
  f=O/(k+'-input.png');assert digest(f)==meta['input_sha256']==x['input_sha256'] and raw(f)==raw(W/x['input'])
 outputs.append(dict(key=k,original=x['original'],derivative=digest(display),hash_d64=data.get(k),receipt=x['proof']))
prior=[v['path']for v in get(D/'commission.json').values()]+[v['path'] for t in get(D/'curated.json').values()for v in t['assets']if v['path'].endswith('.webp')]+['assets/media/images/'+k+'.webp'for k,x in get(E/'media-manifest.json')['pilot'].items()if x['countable_order']]
old={k:signature(W/k)for k in prior}
assert len(old)==293
near=[];distance=lambda u,v:sum(i!=j for i,j in zip(u,v))
for a,b in itertools.chain(itertools.combinations(data.keys(),2),itertools.product(data.keys(),old.keys())):
 dist=distance(data[a],data.get(b,old.get(b)))
 if dist<=6:near.append(dict(a=a,b=b,distance=dist))
result=dict(utc=now,website_sha256=stamp,originals=outputs,existing_images=len(old),new_images=len(data),comparisons=len(old)*len(data)+len(data)*(len(data)-1)//2,method='64 horizontal differences, 9 by 8 area-filtered gray. Flag at most six differing bits for review. Diagnostic only.',flags=near)
print(len(outputs),'chains',len(old),len(data),'dHash flags',near,flush=True)
if '--write' in sys.argv:dump(V/'offline-check.json',result)
