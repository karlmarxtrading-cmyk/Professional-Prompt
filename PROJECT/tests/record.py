"""Real, silent browser capture plus two synthesized timing cues. No generative video claim."""
from pathlib import Path as P
import subprocess as sp,os,sys,json,threading,functools,shutil,array,math,datetime
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
R=P(__file__).resolve().parents[1];dest=R/'src/static/assets/media';orig=R/'evidence/media/originals';log={}
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(R/'projects/VC12')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
ff=os.environ.get('FFMPEG','ffmpeg')
def call(*args):return sp.run([ff,'-v','error','-nostdin','-y',*map(str,args)],check=True,stdout=sp.PIPE).stdout
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for la in ['id','en']:
  name='screen-'+la;wh=dict(width=960,height=760)
  pg=b.new_page(viewport=wh,record_video_dir=orig,record_video_size=wh)
  pg.goto('http://127.0.0.1:%d/'%srv.server_port+('index' if la=='id' else 'en')+'.html')
  pg.wait_for_timeout(850);pg.locator('input').first.press_sequentially('Macro',delay=165)
  pg.wait_for_timeout(370);pg.locator('input').last.fill('2');pg.wait_for_timeout(900);pg.locator('button').first.click();pg.wait_for_timeout(750)
  pg.locator('button').filter(has_text='↑ Macro').click();pg.wait_for_timeout(1400)
  pg.locator('button').filter(has_text='× Macro').click();pg.wait_for_timeout(1450)
  v=pg.video;pg.close();p=orig/(name+'.webm');shutil.copyfile(v.path(),p);v.delete()
  out=dest/(name+'.mp4')
  call('-i',p,'-f','lavfi','-i',r'aevalsrc=0.10*sin(2*PI*660*t)*between(t\,1\,1.12)+0.10*sin(2*PI*880*t)*between(t\,3\,3.12):s=48000:d=14','-vf','fps=25,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-movflags','+faststart','-c:a','aac','-b:a','96k','-shortest',out)
  call('-ss','2','-i',out,'-frames:v','1',dest/(name+'.webp'))
  call('-i',out,'-f','null','-')
  a=array.array('f',call('-i',out,'-map','0:a:0','-f','f32le','-'));peaks=[round(max(map(abs,a[i:i+2400])),3) for i in range(0,len(a),2400)]
  log[la]=dict(id=name,kind='screen_recording',duration=len(a)/48000,hz=48000,peak_dbfs=round(20*math.log10(max(map(abs,a))),2),peaks_50ms=peaks,source='VC12 browser capture, local 660/880 Hz timing tones, no speech',date=str(datetime.datetime.now(datetime.timezone.utc)),browser=b.version)
  for l in ['id','en']:
   (dest/(name+'.'+l+'.vtt')).write_text('WEBVTT\n\n00:00:01.000 --> 00:00:02.750\n'+('[Nada rendah] Isi nama dan durasi.' if l=='id' else '[Low tone] Enter a name and duration.')+'\n\n00:00:03.000 --> 00:00:05.400\n'+('[Nada tinggi] Tambah lalu pindahkan Macro.' if l=='id' else '[High tone] Add and move Macro.')+'\n\n00:00:05.500 --> 00:00:06.900\n'+('Hapus Macro dan cek total.' if l=='id' else 'Remove Macro and check the total.')+'\n',newline='\n')
 b.close()
(R/'src/data/capture.json').write_text(json.dumps(log,indent=1))
