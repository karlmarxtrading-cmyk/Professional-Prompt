from pathlib import Path
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
import zipfile,hashlib,sys,json,traceback
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'))
from project_test import run
import workshops
if '--prepare' in sys.argv:workshops.prepare(R/'website')
report={}
with sync_playwright() as pw:
 b=pw.chromium.launch()
 for n in workshops.projects:
  try:
   f=R/'website/downloads'/(n+'.zip')
   with zipfile.ZipFile(f) as z,TemporaryDirectory() as tmp:
    assert z.testzip()==None and 'test.py' in z.namelist()
    for name in z.namelist():assert z.read(name)==(R/'projects'/n/name).read_bytes()
    z.extractall(tmp);res=run(b,Path(tmp),n)
    res.update(sha256=hashlib.sha256(f.read_bytes()).hexdigest(),passed=res['revision'] and not res.get('draft',False))
    report[n]=res;print(n,res['passed'],flush=True)
  except Exception as exc:traceback.print_exc();report[n]={'passed':False,'error':str(exc)[:300]}
 b.close()
(R/'evidence/final/tests/projects.json').write_text(json.dumps(report,indent=1))
assert all(x['passed'] for x in report.values())
