"""Original bilingual transfer cases tied to archived source fragments."""
from audit import *
cases=[]
for ln in read(base/'cases.txt').splitlines():
 k,refs,it,et,iq,eq,ia,ea=ln.split('|')
 items=[]
 for key in refs.split(','):
  n,i=map(int,key.split(':'))
  items.append(maps[topics[n]]['de'][i]['digest'])
 cases.append(dict(target='PA'+k,id=[it,iq,ia],en=[et,eq,ea],refs=items))
assert len(cases)==15
dump(base/'lessons.json',cases)
