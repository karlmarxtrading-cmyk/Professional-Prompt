from acquire import *
import os
E=P('recovery/evidence/final/acquisition');E.mkdir(exist_ok=True)
W=P('recovery/src/static/archive');W.mkdir(exist_ok=True)
(L/'strips').mkdir(exist_ok=True)
V=obj('video-picks.json')
FF=os.environ['FFMPEG'];FP=os.environ['FFPROBE']
def probe(x):
 k=x['key'];f=L/'movies'/(k+'.mp4')
 info=json.loads(sp.check_output([FP,'-v','error','-show_streams','-show_format','-of','json',str(f)]))
 info['format']['filename']='archive/'+f.name
 assert sha(f.read_bytes())==x['lfs']
 assert len(info['streams'])==1
 v=info['streams'][0];assert v['codec_name']=='h264'
 def export(*command):return sp.check_output([FF,'-v','error','-nostdin','-xerror','-threads','2','-i',str(f),*command])
 raw=export('-vf','scale=72:48,format=gray','-f','rawvideo','-')
 step=72*48;frames=[raw[i:i+step] for i in range(0,len(raw),step)]
 assert len(frames)==int(v['nb_frames'])
 dist=[round(sum(abs(x-y) for x,y in zip(a,b))/step,3) for a,b in zip(frames,frames[1:])]
 export('-vf','select=not(mod(n\\,10)),scale=192:128,tile=5x1','-frames:v','1','-q:v','2','-y',str(L/'strips'/(k+'.jpg')))
 poster=W/(k+'.webp')
 export('-vf','select=eq(n\\,10),scale=480:320','-frames:v','1','-c:v','libwebp','-quality','84','-y',str(poster))
 (W/f.name).write_bytes(f.read_bytes())
 return dict(**obj('movies/'+k+'.json'),ffprobe=info,decode='full, FFmpeg -xerror',sample='72 × 48 grayscale each frame',mean_luma=[round(sum(f)/step,2) for f in frames],frame_sha=[sha(f) for f in frames],unique=len(set(frames)),frame_mae=dist,poster_digest=sha(poster.read_bytes()),poster_frame=10)
with concurrent.futures.ThreadPoolExecutor(2) as pool:results=list(pool.map(probe,V))
out(E/'video-probe.json',results)
print(len(results),collections.Counter(x['unique'] for x in results),min(min(x['mean_luma']) for x in results),min(sum(x['frame_mae'])/len(x['frame_mae']) for x in results))
print('suspicious',[(x['key'],x['unique']) for x in results if x['unique']<36])
