"""Use a real browser and the real localhost clipboard for every catalogue entry."""
from pathlib import Path
import json,os,threading,time
from playwright.sync_api import sync_playwright
from serve import server
r=Path(__file__).resolve().parents[1];e=r/'evidence/browser';records=json.loads((r/'src/data/records.json').read_text());routes=json.loads((r/'website/data/routes.json').read_text());s=server();threading.Thread(target=s.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{s.server_port}/';details=[];checks=[]
def copy(p,code,target):
 p.locator('[data-copy="'+code+'"]').click(timeout=5000)
 for _ in range(12):
  if p.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')==target and p.evaluate('window.sent')==target:return True
  p.wait_for_timeout(40)
 return False
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(permissions=['clipboard-read','clipboard-write'],viewport={'width':1120,'height':820});p=c.new_page()
 p.add_init_script("const write=navigator.clipboard.writeText.bind(navigator.clipboard);navigator.clipboard.writeText=(s)=>{window.sent=s;return write(s)}")

 for i,v in enumerate(records):
  from locked_translation import checked_edition
  checked_edition(v)
  k=v['id'];lang=['id','en'][i%2];p.goto(base+routes['rec:'+k][lang]);adapt=v.get('public_adaptation');orig=v['original'];tr=adapt or v['translations'];loc=('id' if orig['language']=='en' else 'en') if orig['language'] in ('en','id') else lang
  ok=copy(p,'original',adapt['en'] if adapt else orig['text']);ok2=copy(p,'translation',tr[loc]);details.append([k,lang,ok,ok2])
 for key in ['B01','GM123','P224']:
  v=next(x for x in records if x['id']==key);p.goto(base+routes['rec:'+key]['en']);p.locator('#variant').select_option('original');expected=v['original']['text'];values={}
  for j,t in enumerate(v['variables']):
   token=t['token'];value=('X $& <b> ½ 日本🇮🇩 '+str(j));values[token]=value;p.locator('[data-token]').nth(j).fill(value)
  import re
  expected=re.sub('|'.join(re.escape(k) for k in sorted(values,key=len,reverse=True)),lambda m:values[m[0]],expected)
  checks.append({'gate':'FUN05','case':key+' customized full text and Unicode/HTML-like literal replacements','pass':copy(p,'filled',expected),'detail':{'fields':len(values)}})
 b.close()
s.shutdown()
checks.extend([{'gate':'LOC05','case':'One genuine clipboard round trip per record: original (443) or explicitly labeled class adaptation (1)','pass':all(i[2] for i in details),'detail':len(details)}, {'gate':'FUN04','case':'Translated clipboard text exact writeText payload plus Windows CRLF-normalized readback equivalent to its target for all records, alternating UI locale','pass':all(i[3] for i in details),'detail':len(details)}])
(e/'copy-integrity.json').write_text(json.dumps({'checks':checks,'columns':['id','UI_locale','original_or_labeled_class_copy','translation_copy'],'results':details},indent=1))
print(len(details),[(c['case'],c['detail']) for c in checks if not c['pass']])
