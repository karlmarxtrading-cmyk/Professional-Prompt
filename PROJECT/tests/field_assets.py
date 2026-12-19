"""Convert local originals for display. Keep native frames and conditioning evidence. No publication."""
from validate import *
import zlib,struct,shutil
V=E/'final-review';O=E.parent/'media/field';S=R/'src/static';ff=os.environ['FFMPEG'];fp=os.environ['FFPROBE']
reg=get(V/'register.json');src=get(V/'sources.json');records=[];trace=[]
def run(*args):return sp.check_output([ff,'-nostdin','-v','error','-xerror','-y',*map(str,args)])
def probe(file):
 a=json.loads(sp.check_output([fp,'-v','error','-show_streams','-show_format','-print_format','json',str(file)]))
 assert len(a['streams'])==1 and a['streams'][0]['codec_type']=='video'
 return {k:v for k,v in a['streams'][0].items() if k in ['width','height','duration','avg_frame_rate','nb_frames','codec_name','pix_fmt']}|dict(seconds=float(a['format']['duration']))
def add(rel,role,source,method):
 p=S/rel;assert p.stat().st_size>0
 basis=x['credit']+' · '+x['license']+' · '+x['ref']+' · '+k+'. Local study, no brand or likeness endorsement. See final-review/sources.json.'
 records.append(dict(path=rel,role=role,sha256=digest(p),bytes=p.stat().st_size,mime='image/webp' if rel.endswith('.webp')else'video/mp4',basis=basis,reference=x['proof'],reviewer='Codex internal',date=now,status='cleared_local',method=method))
 assert (R/x['proof']).exists()
 trace.append(dict(key=k,role=role,original=digest(source),path=rel,sha256=digest(p),method=method))
def image(source,dest):
 run('-i',source,'-frames:v','1','-map_metadata','-1','-c:v','libwebp','-lossless','1','-compression_level','5','-pix_fmt','bgra',dest)
 a,b=[run('-i',p,'-pix_fmt','rgb24','-frames:v','1','-f','rawvideo','-')for p in (source,dest)]
 assert a==b and a
for k,x in reg.items():
 if x.get('reuse'):
  assert digest(E.parent/'media/curated/D14A.png')==x['original'] and x['path']=='archive/D14A.webp';continue
 p=S/x['path'];original=O/src[k]['original']if k.startswith('VID')else O/(k+'.png')
 assert digest(original)==x['original']==src[k]['sha256']
 if not k.startswith('VID'):
  image(original,p);add(x['path'],'baseline_comparison'if k.startswith('CMP')else 'brief_output',original,'Lossless WebP. All decoded RGB values equal.')
  continue
 a=probe(original)
 if original.suffix=='.webm':
  run('-i',original,'-map_metadata','-1','-an','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',p)
  how='WebM VP9 to H.264 CRF17, full size, silent, faststart. Original retained.'
 else:
  shutil.copyfile(original,p);how='Byte-identical H.264, silent. Original metadata retained.'
  assert digest(p)==x['original']
  r=O/(k+'-input.png');assert digest(r)==x['input_sha256']
  image(r,S/x['input']);add(x['input'],'conditioning_image',r,'Lossless WebP from the exact panel. RGB verified.')
 b=probe(p);assert all(a[c]==b[c]for c in ['width','height','avg_frame_rate'])and abs(a['seconds']-b['seconds'])<=0.05
 assert b['codec_name']=='h264'and b['pix_fmt']=='yuv420p'
 w,h=b['width'],b['height'];x.update(width=w,height=h,fps=b['avg_frame_rate'],seconds=b['seconds'])
 raw=run('-i',p,'-vf','scale=160:90:flags=area,format=gray','-f','rawvideo','-')
 d=160*90;frames=[raw[i:i+d]for i in range(0,len(raw),d)];n=len(frames)
 assert n==int(b['nb_frames'])and len(set(frames))>=n*0.9
 diffs=[round(sum(abs(u-v)for u,v in zip(f,g))/d,5)for f,g in zip(frames,frames[1:])]
 assert max(diffs)>.15 and all(2<sum(f)/d<253 for f in frames)
 run('-i',p,'-threads','2','-frames:v','1','-map_metadata','-1','-c:v','libwebp','-quality','87',S/x['poster'])
 run('-i',p,'-vf',"select='"+'+'.join('eq(n,'+str(j)+')'for j in [0,n//4,n//2,n*3//4,n-1])+"',scale=320:-1,tile=5x1",'-frames:v','1','-q:v','2',V/(k+'.jpg'))
 add(x['path'],'study_video',original,how);trace[-1].update(probe=b,source_probe=a,frame_count=n,unique_gray_samples=len(set(frames)),successive_mean_absolute_delta_160x90=diffs)
 add(x['poster'],'study_poster',original,'Opening frame, WebP q87, full size, excluded from orders.')
 assert all(x['prompt_hash']==sha(x['prompt'].encode())for x in reg.values())
 print(k,b,n,len(set(frames)),max(diffs),flush=True)
assert len(set(x['sha256']for x in records))==len(records) and set(p['path'] for p in records)=={'field/'+f for f in tree(S/'field')}
dump(D/'fieldwork.json',reg);table(V/'rights.csv',records);dump(V/'derivatives.json',trace)
print(len(records),'local derivatives verified',collections.Counter(x['role']for x in records))
