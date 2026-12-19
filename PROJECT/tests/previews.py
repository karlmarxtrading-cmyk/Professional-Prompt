"""Capture the real standalone projects, light and dark, for gallery thumbnails."""
from pathlib import Path
import subprocess,os,threading,json,functools
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
R=Path(__file__).resolve().parents[1];base=R/'src/static/assets/media/demo';base.mkdir(exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'projects')));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for l in ['id','en']:
  for scheme in ['light','dark']:
   p=b.new_page(viewport={'width':780,'height':840},color_scheme=scheme)
   for j in ([int(os.environ['PREVIEW_ID'])] if 'PREVIEW_ID' in os.environ else range(1,21)):
    k=f'VC{j:02}';p.goto('http://127.0.0.1:%d/'%s.server_port+k+'/'+('index' if l=='id' else 'en')+'.html')
    r=p.locator('[data-demo]')
    if j==1:r.locator('button').first.click()
    if j==4:
     r.locator('input').first.fill('Riset' if l=='id' else 'Research');r.locator('input').last.fill('2027-01-08');r.locator('button').first.click()
    if j==11:
     r.locator('input').first.fill('Teko' if l=='id' else 'Kettle');r.locator('input').last.fill('Enamel')
    if j==13:r.locator('input').first.fill('Nama' if l=='id' else 'Name');r.locator('button').first.click()
    if j==17:r.locator('input').fill('52')
    if j==18:r.locator('input').first.fill('Tim' if l=='id' else 'Team')
    q=r.bounding_box()
    data=p.screenshot(clip={'x':q['x']+8,'y':q['y']+8,'width':q['width']-16,'height':min(344,q['height']-16)})
    subprocess.run([os.environ.get('FFMPEG','ffmpeg'),'-hide_banner','-loglevel','error','-y','-i','pipe:0','-vf','scale=600:-2,pad=600:300:0:(oh-ih)/2:color='+('0x2a2526' if scheme=='dark' else 'white'),'-quality','84',str(base/(k+'-'+l+'-'+scheme+'.webp'))],input=data,check=True)
   p.close()
 b.close()
s.shutdown()
