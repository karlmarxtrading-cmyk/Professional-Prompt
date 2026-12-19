"""Offline verification. No external services or model. Replay image conversion, video frames and RC3 inventory comparisons."""
from validate import *
import zlib,itertools,math,concurrent.futures as cf
H=E/'rc4';O=E.parent/'prior-rc3';M=E.parent/'media/rc4'
stamp=treeID(tree(W));assert stamp==get(E/'build_identity.json')['website_sha256']
old=rows(O/'media-rights.csv');rights=rows(H/'rights.csv')
reg=get(D/'edition4.json');cust=get(H/'sources.json');records=get(H/'derivatives.json')
assert len(old)==860 and len(records)==len(rights)==42
assert len(reg)==len(cust)==34 and len({x['original']for x in reg.values()})==34
assert all(digest(W/x['path'])==x['sha256'] for x in old+rights)
assert not {r['sha256']for r in rights}&{x['sha256']for x in old}
assert not {r['original']for r in reg.values()}&{x['sha256']for x in old}
for p in ['Apache-2.0.txt','GenAI-Bench-MIT.txt']:assert digest(H/'proof'/p)==digest(W/p)
def ff(*args):
 return sp.check_output([os.environ['FFMPEG'],'-v','error','-xerror','-threads','1','-filter_threads','1',*map(str,args)])
def pic(p):return ff('-i',p,'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-')
def gray(p):return ff('-i',p,'-vf','scale=160:90:flags=area,format=gray','-f','rawvideo','-')
def verify(a):
 k,x=a;r=cust[k];o=M/r['saved_as'];view=W/x['path'];h=digest(o)
 assert h==r['sha256']==x['original'] and x['prompt_hash']==sha(x['prompt'].encode())
 assert (R/x['proof']).is_file()
 if 'entry'in r:
  assert r['entry']['crc']==zlib.crc32(o.read_bytes()) and r['row']['prompt']==x['prompt']
  assert all(r['row'][t]==v for t,v in x['settings'].items())
 else:
  z=r['container'];name=x['proof'].split('card')[-1].split('.')[0]
  item=next(f for f in get(H/f'proof/tree{name}.json')if f['path']==z['member'])
  assert item['lfs']['oid']==z['container_lfs_sha256']and x['dataset_revision']==z['revision']
  lic=x['license'].lower()
  assert 'license: '+lic in (R/x['proof']).read_text(encoding='utf8')
  if 'meta'in r:
   assert x['prompt']==r['meta']['prompt'] and zlib.crc32(o.read_bytes())==r['central_entry'][4]
   if name=='3':
    assert r['screen']['index_size']==1672243 and r['screen']['shared']<=4
    if r['screen']['shared']:assert r['phrase_review']['similarity']<.20
  else:assert x['prompt']==r['prompt'] and x['model']==r['column']
 result=dict(id=k,path=x['path'],original=h,web=digest(view),prompt_sha256=x['prompt_hash'],proof=x['proof'])
 if not k.startswith('V'):
  a=pic(o);assert a==pic(view) and len(a)==3*x['width']*x['height'];result['rgb_sha256']=sha(a)
 else:
  info=next(r for r in records if r['path']==x['path'])
  assert info['ssim']>=.98 and info['frame_count']==info['unique_gray_samples']
  a=gray(view);n=len(a)//14400;assert n>1 and n==info['frame_count'] and len(a)==n*14400
  for f in [view,o]:
   streams=json.loads(sp.check_output([os.environ['FFPROBE'],'-v','error','-show_streams','-of','json',str(f)]))['streams']
   assert len(streams)==1 and streams[0]['codec_type']=='video'and streams[0]['codec_name']=='h264'
   assert int(streams[0]['nb_frames'])==n and streams[0]['avg_frame_rate']==x['fps']
  result.update(frames=n,gray_sha256=sha(a),audio_streams=0,ssim=info['ssim'])
 return result
def signature(x):
 p=x['path'];v=x['mime']=='video/mp4'
 b=ff('-i',W/p,'-vf','scale=9:8:flags=area,format=gray','-frames:v','2000' if v else '1','-f','rawvideo','-')
 assert b and len(b)%72==0
 n=len(b)//72
 samples=[int(t*(n-1)) for t in [0,.25,.5,.75,1]] if v else [0]
 return p,[sum((b[72*t+i]>b[72*t+i+1])<<j for j,i in enumerate(i for i in range(72) if i%9!=8))for t in samples]
with cf.ThreadPoolExecutor(2)as pool:
 evidence=list(pool.map(verify,reg.items()))
 assert len({x['rgb_sha256']for x in evidence if 'rgb_sha256'in x})==26
 imvid=[x for x in old if x['mime'].startswith(('video/','image/'))]
 assert len(imvid)==844 and len([x for x in imvid if x['mime']=='video/mp4'])==82
 sig=dict(pool.map(signature,imvid+rights))
flags=[];count=0
for vid in [True,False]:
 prior=[x['path']for x in imvid if (x['mime']=='video/mp4')==vid]
 extra=[x['path']for x in rights if (x['mime']=='video/mp4')==vid and x['role']!='study_poster']
 for i,j in itertools.chain(itertools.product(extra,prior),itertools.combinations(extra,2)):
  diff=[(a^b).bit_count()for a,b in zip(sig[i],sig[j])]
  count+=1
  if sum(diff)<=6*len(diff):flags.append(dict(a=i,b=j,bits=diff))
summary=dict(website_sha256=stamp,utc=now,old_verified=len(old),new_verified=len(rights),distinct_originals=evidence,older_images=762,older_mp4=82,visual_comparisons=count,flags=flags,method='SHA-256 of all registered files. Perceptual 64-bit horizontal dHash on 9 × 8 grayscale samples. For videos average over first, quartiles, last. At most 6 different bits flags for inspection. Poster excluded as new work.',hashes=sig)
dump(H/'offline-check.json',summary);print(len(evidence),count,flags,flush=True)
