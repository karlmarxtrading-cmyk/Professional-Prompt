from pre import *
import math
from itertools import product
x=read('bi.json')
source=next(z for z in x if z['t']=='python')['id']
assert (D/'score.py').read_text(encoding='utf8').strip()==source.strip()
subprocess.run([sys.executable,'-B','-I',str(D/'score.py')],check=True)
sys.path.insert(0,str(D));from score import score
for ans in product([None,2,4,6],repeat=3):assert score([2,4,6],ans)==(ans[0]==2)+(ans[1]==4)+(ans[2]==6)
assert (3/4,2/4)==(.75,.5) and 27/30==.9 and 21/30==.7
assert round(.95**5*100,2)==77.38
assert 12*20==240 and 11*20==220
assert (200+80*.5)/80==3 and 180/75==2.4
assert 600/(50-20)==20 and 600/(50-20-10)==30
assert round(40/45*100,2)==88.89
assert round((80/100)*(70/80)*(63/70),2)==.63
assert (360-90)/8==33.75 and (90+8*33,90+8*34)==(354,362)
assert 360-(30+60+12*8)==174 and 100-80==20 and 15*(12-10)==30
assert round(8/14*100,2)==57.14 and round(16/24*100,2)==66.67 and (2*20+6,20+15)==(46,35)
assert math.isclose(1-.2**3,.992) and math.isclose(.8**3,.512)
print('score.py original assertions + 64 synthetic combinations, arithmetic checks OK')
for name in ['inputs','base']:pass
verify=[]
for f,*_ in read(E/'BASELINE/build-diff.json'):
 if f.endswith('.zip'):
  with zipfile.ZipFile(B/f) as z,zipfile.ZipFile('rebuilt/'+f[8:]) as y:
   assert z.namelist()==y.namelist() and all(z.read(i)==y.read(i) for i in z.namelist())
   verify.append([f,sha(B/f),sha(P('rebuilt')/f[8:])])
for f,*_ in read(E/'BASELINE/build-diff.json'):
 if not f.endswith('.zip'):
  b=(B/f).read_bytes()
  for _,o,n in verify:b=b.replace(o.encode(),n.encode())
  assert b==(P('rebuilt')/f[8:]).read_bytes(),f
write(E/'BASELINE/equivalent.json',verify)
print('20 ZIP contents identical. All other 41 file differences limited to hashes.')

