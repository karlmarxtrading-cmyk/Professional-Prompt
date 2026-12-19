from verify import *
import unicodedata
def identifiers(s):return sorted(set(re.findall(r'(?<!\w)(?:[A-Z]{2,8}(?:[0-9]+)?|[A-Z]\d{2,})(?![a-zA-Z])',s)) - {'ID','EN','YA','KE','DI','ITU','AI','AHLI','JENIUS','MANUSIA','BENAR','SALAH','DAN','INI','ATAU','DARI','PADA','UNTUK','ADALAH'})
def words(s):return re.findall(r'[\w]+',s.lower())
outcomes=[];risk=[];active=read('content3.json')
for k,v in m.items():
 assert v['title']==active[k]['title']
 for x in v['blocks']:
  i=x['i'];b=next(y for y in a if y['i']==i)
  if not b['units']:continue
  one=x['id'];two=x['en']
  ids=sorted(set(identifiers(one))-set(identifiers(two)))
  neg=bool(re.search(r'\b(tidak|kecuali|bukan|jangan|tanpa|belum|hindari)\b',one.lower()))
  lit=re.findall(chr(96)+'([^'+chr(96)+']+)'+chr(96),one)
  missing_literals=[s for s in lit if s not in two]
  risk_mark=[]
  if ids:risk_mark.append(['terms',ids])
  if missing_literals:risk_mark.append(['literals',missing_literals])
  if re.search(r'\b(jika|bila|kalau|apabila|ketika)\b',one.lower()) and not re.search(r'\b(where|when|if|for|with|on|once|after|before|in|unless|while|given|at|only|as|during|case|pending|under)\b',two.lower()):risk_mark.append(['condition'])
  if len(words(two))<len(words(one))*.63:risk_mark.append(['compression'])
  if risk_mark:risk.append([i,risk_mark])
  assert refs(one)==refs(two)
  assert nums(one)==nums(two) or (i==1721 and nums(one)==nums(two.replace(':','.')))
  assert r'&lt;' not in two
  assert all(s in two for s in re.findall(r'\]\((.*?)\)',one))
  for unit in b['units']:
   entry=next(u for u in units if u[0]==unit)
   assert entry[5] in b['id'] or (b['t']=='row'and b['tag'].startswith('G'))
   outcomes.append([unit,i,x['tag'],k,refs(two),nums(two),neg,risk_mark])
assert len(outcomes)==2823
write(o/'pair-checks.json',dict(snap=read(S)['candidate_snapshot'],date=now(),fields=['unit','line','anchor','module','codes','numbers','negative_ID','review_signals'],pairs=outcomes))
print(len(risk),risk)

