"""Inspect the real locally bundled streams after full decode."""
from validate import *
ffprobe=os.environ.get('FFPROBE','ffprobe');ffmpeg=os.environ.get('FFMPEG','ffmpeg')
outdir=E/'tests/streams';outdir.mkdir(exist_ok=True)
data=get(E/'media-manifest.json');data['clip_probe']='See tests/streams for ffprobe stream metadata, loudness and sample frames. Full FFmpeg decode in tests/validate.py.'
for p in (W/'assets/media').glob('*.mp4'):
 j=json.loads(sp.check_output([ffprobe,'-loglevel','error','-show_streams','-show_format','-of','json',p]))
 j['format']['filename']=p.name
 assert [s['codec_name'] for s in j['streams']]==['h264','aac']
 assert 7<=float(j['format']['duration'])<=11
 dump(outdir/(p.stem+'.json'),j)
 loud=sp.run([ffmpeg,'-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode(errors='replace').split('Summary:')[-1]
 (outdir/(p.stem+'-levels.txt')).write_text(loud)
 sp.run([ffmpeg,'-nostdin','-v','error','-y','-i',p,'-vf','fps=1,scale=320:-2,tile=3x3','-frames:v','1',outdir/(p.stem+'.jpg')],check=True)
 data['clips'][p.stem]['ffprobe']='tests/streams/'+p.stem+'.json'
 print(p.name,j['format']['duration'],[s['codec_name'] for s in j['streams']],loud[-85:])
dump(E/'media-manifest.json',data)
