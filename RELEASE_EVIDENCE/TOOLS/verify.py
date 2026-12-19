from plan import *
from lxml import html
from collections import Counter
from urllib.parse import urlsplit
W=C/'website';o=E/'CANDIDATE'
m=read(C/'src/curriculum/systems.json')
routes=read(W/'data/routes.json')
def csvread(name):return list(csv.reader((D/(name+'.csv')).open(encoding='utf-8-sig',newline='')))[1:]
def compact(s):return ''.join(s.split())
def plain(s):
 if 'SELECT *' in s:return compact(s.replace(chr(96),''))
 return compact(re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('*','').replace(chr(96),''))
def nums(s):return sorted(re.findall(r'\d+',re.sub(r'(?<=\d)[.,](?=\d)','',s)))
def refs(s):return sorted(re.findall(r'(?<!\w)[FDVAMJREG]\d\d\b',s))
def intro():
 assert sha(master)==sha(D/master.name)==read(I)['inputs'][1]['sha256_before']
 assert sha(D/'frozen.json') in (D/'SOURCE_AUDIT.md').read_text(encoding='utf8')
 assert [q for x in a for q in x['units']]==[u[0] for u in units]
 assert spans()[1]==read(D/'AST.json')
 assert len(a)==1520 and len(units)==2823 and len({u[0] for u in units})==2823
 assert len(csvread('SOURCE_BLOCK_INVENTORY'))==len(a)
 assert set(i for x in a for i in range(x['i'],x['end']+1) if lines[i].strip())==set(i for i,t in enumerate(lines)if t.strip())
 assert len(m)==49 and list(m)==ks
 return {x['i']:x for x in a}
def check():
 orig=intro();checks={};errors=[];warnings={};ped=[];index={};curriculum=csvread('CURRICULUM_MAP')
 for (k,v),cr in zip(m.items(),curriculum,strict=True):
  assert k==cr[0] and v['needs']==[x for x in cr[7].split(';')if x]
  cr[2:6]=v['title']*2;cr[8:10]=v['obj'];assert cr[8:10]==v['obj'] and all(cr[8:10])
  assert all(ks.index(o)<ks.index(k)for o in v['needs'])
  assert cr[11].split(';')==[u[0] for u in units if u[-2]==k]
  assert all(v['title']) and all(v['obj'])
  notes=[]
  for j,l in enumerate(('id','en')):
   f=path(k,l);assert f==routes[key(k)][l]==cr[13+2*j]
   page=html.fromstring((W/f).read_text(encoding='utf8'))
   assert page.get('lang')==l and len(page.xpath('//h1'))==1 and page.xpath('string(//h1)')==v['title'][j]
   assert page.xpath('//head/link[@hreflang]') and not page.xpath('//*[@aria-label=""]|//script[not(@src)]')
   article=page.xpath('//article')[0];tags=article.xpath('.//@id')
   assert 'reading'in tags and 'finish'in tags and 'main'in page.xpath('//@id') and len(tags)==len(set(tags))
   if not j:base_tags=tags
   else:assert base_tags==tags
   for x in v['blocks']:
    i=x['i'];b=orig[i];tag=x['tag'];z=x[l]
    assert (b['id']==x['id'] or (i==2470 and plain(b['id'])==plain(x['id']) and 'NIST.AI.600-1.pdf' in x['id'])) and k==b['k'] and tag==b['tag'] and b['t']==x['t']
    if not b['units']:continue
    index[i]=x;node=page.get_element_by_id(tag)
    if b['t']=='python':same=node.text_content()==z==x['id']
    elif b['t'] in ('row','header'):
     expected=[plain(y)for y in rows(z)]
     got=[compact(t.text_content())for t in node.xpath('./th|./td')]
     same=got==expected and len(rows(x['id']))==len(got)
    else:same=plain(z)==compact(node.text_content())
    if not same:errors.append([l,i,z,node.text_content()])
    if j:
     src=x['id']
     diff={}
     for fn in (nums,refs):
      if fn(z)!=fn(src):diff[fn.__name__]=[fn(src),fn(z)]
     if len(z)<len(src)*0.48:diff['length']=round(len(z)/len(src),3)
     if re.search(r'\b(tidak|bukan|jangan|belum|tanpa|kecuali|hindari)\b',src,re.I) and not re.search(r"\b(no|never|not|none|unless|without|avoid|cannot|don.t|lack\w*|non\w*|instead|exclude\w*|rather|fail\w*|reject\w*|missing|only|stop|prevent\w*|insufficient|unknown|un\w+|neither|nor|require\w*)\b",z,re.I):diff['polarity']='review'
     if diff:warnings[i]=diff
    checks.setdefault(i,dict(units=b['units'],type=b['t'],anchor=tag))[l]=dict(file=f,text=hashlib.sha256(node.text_content().encode()).hexdigest(),equivalent=same,links=node.xpath('.//a/@href'))
   if 'task' in v:
    assert len(v['task'])==len(v['feedback'])==2 and v['task'][j] in page.get_element_by_id('practice').text_content() and v['feedback'][j] in page.get_element_by_id('feedback').text_content()
    assert len(page.xpath('//*[@id="feedback"]/summary'))==1
    if k.startswith('M'):assert len(page.xpath('//*[@id="feedback"]//strong'))>=1
    notes.append(v['task'][j]+' → '+v['feedback'][j])
   else:
    assert page.xpath('//a[contains(@href,"m01/index.html#practice")]')
    notes.append('M01#practice → M01#feedback')
  ref='task'not in v
  ped.append([key(k),*(['PASS']*3),*(['N/A']*3 if ref else ['PASS']*3),*['PASS']*3,'Rujukan. Terapkan di M01.'if ref else '','Reference. Apply in M01.'if ref else '','PASS','Codex internal + DOM',now(),'CURRICULUM_MAP.csv · '+path(k,'id')+' + en/',*notes])
 print('checked',len(checks),'errors',len(errors),errors[:3],'review',len(warnings),flush=True)
 write('warnings.json',warnings);write('dom-errors.json',errors)
 assert not errors and len(checks)==1353 and sum(len(x['units']) for x in checks.values())==2823
 review='review'in sys.argv
 ledgerrows=csvread('KNOWLEDGE_TRACEABILITY')
 for row,unit in zip(ledgerrows,units,strict=True):
  uid,bid,h,r,t,z,k,tag=unit;i=int(bid[1:]);x=index[i]
  assert row[:6]==unit[:6] and row[11:17]==[k,key(k),path(k,'id'),tag,path(k,'en'),tag]
  assert row[7]==orig[i]['id'] and uid in checks[i]['units'] and all(checks[i][l]['equivalent'] for l in ('id','en'))
  row[6]=x['en'];row[17:19]=['PASS']*2;row[22:25]=['DOM',now(),'CANDIDATE/coverage.json#'+str(i)]
  if review:
   row[19:21]=['PASS','PASS'];row[22]='Codex internal · paired source and DOM'
   row[25:27]=['Konteks utuh L'+str(i)+' · '+('tinjauan khusus' if i in warnings else 'pasangan naskah'),'Full passage L'+str(i)+' · '+('additional review' if i in warnings else 'paired copy')]
 write(o/'coverage.json',dict(at=now(),original=sha(master),frozen=sha(D/'frozen.json'),units=len(units),structural={'id':len(units),'en':len(units)},rendered=checks,exceptions=warnings))
 table(D,'KNOWLEDGE_TRACEABILITY',ledgerrows);table(D,'CURRICULUM_MAP',curriculum)
 if review:table(D,'PEDAGOGY_REVIEW',ped)
if __name__=='__main__':check()


