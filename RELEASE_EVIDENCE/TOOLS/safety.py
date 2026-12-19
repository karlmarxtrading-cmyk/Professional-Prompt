from pre import *
import re,html,io,concurrent.futures as ft
private=next(r for r in read(C/'src/data/records.json') if r['id']=='GM099')['original']['text']
blocked=[private,json.dumps(private)[1:-1],json.dumps(private,ensure_ascii=False)[1:-1],html.escape(private)]
sus=re.compile(r'AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----|sk-(?:proj-)?[A-Za-z0-9_-]{32,}|AIza[0-9A-Za-z_-]{35}')
print('protected length',len(private))
def scan(p):
 if p.suffix not in ('.html','.js','.json','.md','.txt','.css','.vtt','.zip','.py','.csv','.ts','.cjs'):return
 if p.suffix=='.zip':
  with zipfile.ZipFile(p)as z:t='\n'.join(z.read(i).decode('utf8',errors='ignore') for i in z.namelist())
 else:t=p.read_text(encoding='utf8',errors='ignore')
 matches=sus.findall(t);leak=any(x in t for x in blocked)
 if matches or leak:return [str(p),[len(x)for x in matches],leak]
def run():
 with ft.ThreadPoolExecutor(12)as ex:
  r=[x for x in ex.map(scan,(f for f in C.rglob('*')if f.is_file()))if x]
 print(len(r),r[:12]);write('sec.json',r)
if __name__=='__main__':run()

