from browser import *
import runpy,validate,imageio_ffmpeg
common.E=out/'legacy';common.Y=common.E/'release'
os.environ['FFMPEG']=imageio_ffmpeg.get_ffmpeg_exe()
validate.E=out/'legacy';validate.F=validate.E/'tests'
if phase=='BASELINE':
 pairs=read(E/'BASELINE/files.json')
 diff=[]
 for p in P('rebuilt').rglob('*'):
  if not p.is_file():continue
  path='website/'+p.relative_to('rebuilt').as_posix()
  if sha(p)!=pairs[path][1]:
   a=(B/path).read_bytes();b=p.read_bytes();i=next((i for i,(c,d)in enumerate(zip(a,b)) if c!=d),min(len(a),len(b)))
   diff.append([path,len(a),len(b),i,str(a[i:i+120]),str(b[i:i+120])])
 write(out/'build-diff.json',diff);print(len(diff),diff[:2])
for task in sys.argv[2:]:
 print(now(),task,flush=True)
 try:
  if task=='media':validate.media()
  elif task=='validate':validate.validate()
  else:
   sys.argv=['qa/'+task+'.py','after']
   runpy.run_path(str(root/'qa'/(task+'.py')),run_name='__main__')
  print('OK',task,flush=True)
 except Exception:traceback.print_exc()
