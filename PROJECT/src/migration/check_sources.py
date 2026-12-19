"""Reconcile the frozen release against the owner's actual HTML and nested GenMedia ZIP; no source programs are executed."""
from pathlib import Path
from lxml import html
import argparse,csv,hashlib,io,json,re,zipfile
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[2];p=argparse.ArgumentParser();p.add_argument('guidance_zip',type=Path);p.add_argument('--output',type=Path);args=p.parse_args()
def sha(z):return hashlib.sha256(z).hexdigest()
rmap={r['id']:r for r in json.loads((R/'src/data/records.json').read_text())}
checks=[]
def check(g,c,ok,detail=None):checks.append(dict(gate=g,case=c,**{'pass':bool(ok),'detail':detail}))
with zipfile.ZipFile(args.guidance_zip) as g:
 pre=next(f for f in g.namelist() if f.endswith('00_START_HERE.md')).removesuffix('00_START_HERE.md')
 msg=g.read(pre+'DATA/practical_prompts_286.json');ps=json.loads(msg)
 raw=next(n for n in g.namelist() if n.startswith(pre+'INPUTS/PERPUS') and n.endswith('.html'));reader=html.fromstring(g.read(raw),parser=html.HTMLParser(encoding='utf-8'));prompts=reader.xpath('//*[@id="pf-content"]//pre')
 check('SRC02','All 286 practical originals compared directly with pre.textContent in the owner HTML',len(prompts)==len(ps)==286 and all(n.text_content()==rmap[z['id']]['original']['text'] for n,z in zip(prompts,ps)))
 raw=next(n for n in g.namelist() if n.startswith(pre+'INPUTS/genmedia') and n.endswith('.zip'))
 with zipfile.ZipFile(io.BytesIO(g.read(raw))) as gm:
  files={p.split('/',1)[1]:p for p in gm.namelist() if '/' in p and not p.endswith('/')};survey=list(csv.DictReader((R/'evidence/source/genmedia-survey.csv').open()));bad=[]
  for a in survey:
   pth=files.get(a['path'])
   if not pth or gm.getinfo(pth).file_size!=int(a['bytes']) or sha(gm.read(pth))!=a['sha256']:bad.append(a['path'])
  check('SRC07','All actual GenMedia members agree with the full survey hash and byte count',not bad and len(survey)==len(files)==1410,{'members':len(files),'mismatches':bad})
  from_guides=[];aliases=[];quote_witness=[]
  for i,rec in rmap.items():
   if rec['collection']=='genmedia' and int(i[2:])>=128:
    src=rec['sources'][0];line=gm.read(files[src['path']]).decode().splitlines()[int(src['locator'].split()[1])-1]
    if rec['original']['text'] not in line:from_guides.append(i)
   if i.startswith('GM'):
    for a in rec['sources']:
     if a['path'] not in files:aliases.append([i,a['path']])
  for rr in json.loads(g.read(pre+'DATA/genmedia_prompt_seeds.json')):
   if sha(rr['prompt_original_en'].encode())!=rmap[rr['id']]['original']['sha256']:quote_witness.append(rr['id'])
  check('SRC06','All 127 baseline extracts and alias paths; new 25 direct source-line matches',not from_guides and not aliases and not quote_witness,{'new':25,'baseline':127,'line_mismatch':from_guides,'alias_mismatch':aliases,'digest_mismatch':quote_witness})
  bad=[]
  for r in rmap.values():
   for m in r['media']:
    if m['path'] in files and sha(gm.read(files[m['path']]))==m['sha256']:continue
    # A documented notebook output may be embedded instead of a separately named archive member.
    if not m['path'].endswith('.ipynb'):bad.append([r['id'],m['path']]);continue
    doc=json.loads(gm.read(files[m['path']]));import base64
    bits=[data for cell in doc.get('cells',[]) for out in cell.get('outputs',[]) for key,data in out.get('data',{}).items() if key.startswith('image/')]
    if m['sha256'] not in {sha(base64.b64decode(''.join(v) if isinstance(v,list) else v)) for v in bits}:bad.append([r['id'],m['path']])
  check('MED01','Every documentary output and input reference matches an original archive member or notebook output',not bad,bad)
if args.output:args.output.write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'checks':checks},indent=2)+'\n')
print([(r['gate'],r['case'],r['detail']) for r in checks if not r['pass']]);raise SystemExit(any(not r['pass'] for r in checks))
