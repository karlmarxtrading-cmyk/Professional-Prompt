"""Anchor, table, code and locale trace from the frozen predecessor to finished pages."""
from validate import *
from lxml import html
from functools import lru_cache
dest=E/'parity';dest.mkdir(exist_ok=True)
book=get(D/'blocks.json');lessons=get(D/'lessons.json');routes=get(W/'data/routes.json')
records={r['id']:r for r in get(D/'records.json')}
from locked_translation import checked_edition
checked_edition(records['P098'])
ledger={(r['source'],int(r['ordinal'])):r for r in rows(E.parent/'source/block-ledger.csv')}
assert len(ledger)==2088==sum(map(len,book.values()))
@lru_cache(8)
def page(k,lang):return html.fromstring((W/routes[k][lang]).read_text(encoding='utf8'))
def txt(h):return ' '.join(h.text_content().split())
def one(doc,an):
 found=doc.xpath('//*[@id=$a]',a=an)
 assert len(found)==1,(an,len(found))
 return found[0]
def hashed(t):return sha(t.encode())
trace=[];pairs=[];changes=[];observations=[]
for key,blocks in book.items():
 src,k=key.split(':');lesson=src=='curriculum' or k=='library-guide';route=('lesson:' if lesson else 'rec:')+k
 for block in blocks:
  row=ledger.pop((src,block['index']));an=block['anchor'];tag=block['tag']
  assert row['anchor']==an and row['block_id']==block['key'] and row['route_key']==k and row['tag']==tag
  n={**row,'route':route}
  for loc in ('id','en'):
   orig=html.fragment_fromstring(block['content'][loc])
   doc=page(route,loc);node=one(doc,an);mode='anchor';target=an
   if not lesson and tag=='pre':
    target='translation' if loc!=records[k]['original']['language'] else 'original'
    node=one(doc,target);mode='copy'
   if k in lessons and lessons[k]['anchor']==an:mode='lesson title'
   if not lesson and tag=='h3' and loc=='en':mode='catalog title'
   before=txt(orig);after=txt(node)
   if before!=after:changes.append(dict(key=key,locale=loc,anchor=an,mode=mode,before=before,after=after))
   for el in ('table','tr','th','td','math'):
    nb=len(orig.xpath('.//'+el));na=len(node.xpath('.//'+el))
    assert nb==na,(an,el,nb,na)
    if loc=='id':n[el]=na
    else:assert n[el]==na
   n[loc+'_url']=routes[route][loc]+'#'+target;n[loc+'_mode']=mode
   n[loc+'_source_text']=hashed(before);n[loc+'_page_text']=hashed(after)
   n[loc+'_math']=hashed('\n'.join(txt(m) for m in node.xpath('.//math')))
  assert n['id_math']==n['en_math'],an
  trace.append(n)
assert not ledger
table(dest/'blocks.csv',trace);table(dest/'changes.csv',changes)
print(len(trace),collections.Counter((v['locale'],v['mode']) for v in changes))
for k,r in records.items():
 key='rec:'+k;source=r['original']['language'];s=r.get('public_adaptation',r['translations'])
 n={'key':k,'source':source,'adaptation':'public_adaptation' in r,'variables':len(r['variables'])}
 for lang in ('id','en'):
  doc=page(key,lang);prompt=one(doc,'original' if source==lang else 'translation').text_content()
  assert prompt==s[lang],(k,lang,repr(prompt[:80]),repr(s[lang][:80]))
  for v in r['variables']:
   token=v['token']
   if prompt.count(token)!=s[source].count(token) or not prompt.count(token):observations.append([k,lang,token,prompt.count(token),s[source].count(token)])
   assert v['label'][lang].strip()
  n[lang+'_prompt']=hashed(prompt)
  n[lang+'_metadata']=hashed('\n'.join(txt(z) for z in doc.xpath('//aside')))
  for field in ['title','usage','purpose','category','what_to_check']:
   assert r[field][lang].strip(),(k,field)
  if lang=='en':assert not any(a in txt(doc) for a in ['Kanon staging','Pola Novel Helper','Practice pattern (adapted/adapted)'])
  for m in r['source_metadata']:assert m['label'][lang].strip() and m['value'][lang].strip()
 pairs.append(n)
table(dest/'copies.csv',pairs)
print(len(pairs),'variables',len(observations),observations[:7])
dump(dest/'counts.json',dict(website_sha256=treeID(tree(W)),timestamp=now,records=len(pairs),blocks=len(trace),changed_texts=len(changes),counts={k:sum(x[k] for x in trace)for k in ['table','tr','th','td','math']},variables=sum(x['variables']for x in pairs),variable_differences=observations))
reviewed=get(D/'exercise-en.json');corrections=get(D/'english-corrections.json')
allowed=set(get(D/'classroom-en.json'))|set(corrections)|set(reviewed)|{v['anchor']for k,g in book.items() if k.startswith('library:') for v in g if v['tag']=='p' and any(a in v['content']['en'] for a in ['Kanon staging','Pola Novel Helper','Practice pattern (adapted/adapted)'])}
assert not [v for v in changes if v['mode']=='anchor' and v['anchor'] not in allowed]
assert not observations
for an,expected in reviewed.items():assert expected in (W/routes['lesson:exercises']['en']).read_text(encoding='utf8')
source_code=[];langs=[]
for k,blocks in book.items():
 if not k.startswith('curriculum:'):continue
 key='lesson:'+k.split(':')[1]
 for b in blocks:
  x=one(page(key,'id'),b['anchor']);y=one(page(key,'en'),b['anchor'])
  assert len(x.xpath('.//li'))==len(y.xpath('.//li'))
  if b['tag']=='pre' and x.get('data-lang')in ('javascript','html','python','bash'):
   def code(n):return '\n'.join(l.split(' #',1)[0].rstrip() if n.get('data-lang')=='bash' else l for l in n.text_content().splitlines())
   assert code(x)==code(y)
   source_code.append(dict(key=key,anchor=b['anchor'],language=x.get('data-lang'),commands_digest=hashed(code(x))))
  if key=='lesson:exercises':
   for lang,doc in [('id',x),('en',y)]:
    if b['index']in [789,800]:assert len(doc.xpath('.//li'))=={789:10,800:8}[b['index']]
    if b['index']in [*range(791,799),*range(802,808),*range(809,815),789,800]:
     assert ('jawaban' if lang=='id' else 'answer') in txt(doc).lower()
table(dest/'executable.csv',source_code)
assert len(source_code)==16
for k,r in records.items():
 s=r.get('public_adaptation',r['translations'])
 def markers(v):
  return [key for key,regex in [('ID','indonesia'),('EN','inggris|english'),('JSON',r'\bjson\b'),('CSV',r'\bcsv\b'),('HTML',r'\bhtml\b'),('Markdown',r'\bmarkdown\b'),('Python',r'\bpython\b')] if re.search(regex,v,re.I)]
 a=markers(s['id']);b=markers(s['en'])
 langs.append(dict(key=k,id_markers=' '.join(a),en_markers=' '.join(b),same=a==b))
table(dest/'intent.csv',langs)
diff=[x for x in langs if not x['same']];print('intent',len(diff),diff[:5])
extension=[]
for k,v in get(W/'data/pro/modules.json').items():
 for loc in ('id','en'):
  doc=page(k,loc);full=txt(doc)
  for field in ['goal','weak','prompt','sample','why','transfer','title']:
   assert v[field][loc].strip() and (v[field]['id']!=v[field]['en'] or (field=='sample' and k in ('PA05','PA11'))),(k,field)
  assert one(doc,'exact').text_content() in v['prompt'].values()
  extension.append(dict(key=k,locale=loc,type='module',prompt_sha=hashed(one(doc,'exact').text_content()),note_sha=hashed(v['why'][loc])))
for k,v in get(D/'curated.json').items():
 for loc in ('id','en'):
  doc=page(k,loc);full=txt(doc)
  assert v['note'][loc].strip() and v['title'][loc].strip() and v['note']['en']!=v['note']['id']
  assert ' '.join(v['note'][loc].split()) in full,(k,loc)
  for a in v['assets']:
   pre=one(doc,'raw-'+a['key']);summary='summary' in a
   assert pre.text_content()==(a['summary'][loc] if summary else a['prompt'])
   assert pre.get('lang')==(loc if summary else 'en')
   extension.append(dict(key=a['key'],locale=loc,type='summary' if summary else 'original',prompt_sha=hashed(pre.text_content()),note_sha=hashed(v['note'][loc])))
table(dest/'extended.csv',extension)
assert len(extension)==712
info=get(dest/'counts.json')
info.update(timestamp=now,matched_answers=38,reviewed_exercise_blocks=len(reviewed),code=len(source_code),extension=len(extension),intent_differences=diff,build=treeID(tree(W)))
assert info['build']==info['website_sha256']
dump(dest/'counts.json',info)
print(info['counts'],len(extension))

assert not diff
