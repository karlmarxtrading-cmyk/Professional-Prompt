"""Complete public HTML census. Missing labels and manual checks remain inspectable."""
from validate import *
from lxml import html
from locked_translation import checked_edition
z=E/'parity';records=get(D/'records.json')
comments={
'P074':'404s is the English plural of the same HTTP status.',
'P095':'The source rejects a 100% claim based on counts. English requires more evidence than heading counts.',
'P097':'Six-column and 6 kolom specify the same table. The two mobile widths agree.',
'P164':'Complete security preserves the prohibited absolute claim.',
'P181':'Full meaning preserves the source demand for semantic completeness.',
'P188':'Ten screenshots, written as words in English.',
'GM004':'Late 1960s matches akhir 1960-an.',
'GM005':'Late 1960s matches akhir 1960-an.',
'GM018':'Three friends rendered as tiga sahabat.',
'GM047':'Late 1990s matches akhir 1990-an.',
'GM055':'Five colors rendered as lima warna.',
'GM056':'Space in 35 mm follows unit notation.',
'GM063':'Lens range 10–24 mm retained, followed by aperture f/4.',
'GM077':'Late 1990s matches akhir 1990-an.',
'GM097':'80s and 1980-an name the same decade. Repetition differs.',
'GM098':'Same hex code and 85 mm lens, unit spacing varies.',
'GM102':'Five-year-old rendered as anak usia lima tahun.'}
pairs=[]
for r in records:
 checked_edition(r)
 a,b=[sorted(re.findall(r'\b\d+\b',r.get('public_adaptation',r['translations'])[s])) for s in ('id','en')]
 if a!=b:assert r['id'] in comments,r['id']
 pairs.append(dict(key=r['id'],ID=' '.join(a),EN=' '.join(b),reason=comments.get(r['id'],'Same numeric tokens')))
table(z/'numerals.csv',pairs)
changed=rows(z/'changes.csv')
assert [(r['key'],r['locale']) for r in changed if r['mode']=='copy']==[('library:P098','en')]
media=[];summary=[];buttons=collections.Counter();issues=[]
for path in sorted(W.rglob('*.html')):
 k=path.relative_to(W).as_posix();doc=html.fromstring(path.read_text(encoding='utf8'))
 nodes=doc.xpath('//img|//video|//audio|//svg|//table')
 count=collections.Counter(e.tag for e in nodes)
 for x in nodes:
  tag=x.tag;flag='';alt=x.get('alt',x.get('aria-label',x.get('aria-labelledby','')))
  if tag=='img':
   if 'alt'not in x.attrib:flag='missing alt'
   elif not alt:flag='check decorative'
  if tag=='svg' and x.get('aria-hidden','')!='true' and not alt and not x.xpath('.//title'):flag='check SVG'
  if tag=='table' and not x.xpath('.//th'):flag='check header'
  if tag in ['video','audio'] and not x.xpath('.//track'):flag='check transcript or silent source'
  if flag:issues.append(dict(page=k,tag=tag,flag=flag,locator=x.get('src',x.get('class','')),line=x.sourceline))
  if tag=='svg' and x.get('aria-hidden')=='true':continue
  media.append(dict(page=k,tag=tag,src=x.get('src',x.get('data-src','')),alt=alt,heading_cells=len(x.xpath('.//th')),tracks=len(x.xpath('.//track')),review=flag,line=x.sourceline))
 for v in doc.xpath('//button'):
  a=v.get('id','') or ' '.join(sorted(k for k in v.attrib if k.startswith('data-'))) or v.get('class','') or v.get('type','') or 'native button'
  buttons[a]+=1
 summary.append(dict(page=k,links=len(doc.xpath('//a[@href]')),buttons=len(doc.xpath('//button')),images=count['img'],audio=count['audio'],video=count['video'],svg=count['svg'],tables=count['table'],live=len(doc.xpath('//*[@aria-live or @role="status"]'))))
assert len(summary)==1730
table(z/'public-pages.csv',summary);table(z/'media.csv',media)
t={k:sum(x[k]for x in summary) for k in summary[0]if k!='page'}
i=collections.Counter(a['flag']for a in issues)
dump(z/'census.json',dict(time=now,website_sha256=treeID(tree(W)),pages=len(summary),numeric_pairs=len(pairs),totals=t,button_inventory=buttons,review=i,observations=issues))
print(len(summary),t,i)
assert not i['missing alt']
proof=collections.Counter();problem=[];specific=[]
for path in sorted(W.rglob('*.html')):
 k=path.relative_to(W).as_posix()
 if not any(r['page']==k and any(int(r[c]) for c in ['images','audio','video','tables']) for r in summary):continue
 doc=html.fromstring(path.read_text(encoding='utf8'))
 for i in doc.xpath('//img[@alt=""]'):
  if i.get('id')=='lightbox-img':assert i.xpath('ancestor::dialog');proof['dialog gets source alt when opened']+=1
  else:
   a=i.xpath('ancestor::a[@data-study]');assert len(a)==1 and a[0].xpath('./strong') and a[0].get('data-study') in a[0].text_content()
   proof['card thumbnail carries adjacent linked text']+=1
 for i in doc.xpath('//video|//audio'):
  assert i.get('aria-label') and 'controls' in i.attrib and i.get('preload')=='none'
  if i.tag=='video' and i.get('src'):
   des=i.get('aria-describedby');text=doc.get_element_by_id(des).text_content().strip();assert len(text)>30
   assert i.get('poster') and not i.xpath('.//track')
   proof['silent plus editorial description']+=1
   specific.append(dict(page=k,source=i.get('src'),role=i.get('aria-label'),description=text))
  elif i.tag=='video':
   assert i.get('data-file') and {j.get('srclang') for j in i.xpath('.//track[@kind="captions"]')}=={'id','en'}
   proof['two caption tracks on screen recording']+=1
  else:
   assert len(doc.xpath('//*[contains(@class,"jc-cues")]/p/time'))==2
   assert len(doc.xpath('//a[contains(@href,".vtt")]'))>=2
   proof['timecoded transcript plus two VTT links']+=1
 for i in doc.xpath('//table'):
  if not i.xpath('.//th[normalize-space()]'):problem.append(k)
  else:proof['tables with named headers']+=1
 for i in doc.xpath('//a[@href]'):
  v=i.get('href','').strip()
  if not v or v=='#' or v.startswith(('javascript:','mailto:','tel:')):problem.append([k,v])
  if v.startswith(('http://','https://')):proof['external links outside local reachability test']+=1
 for i in doc.xpath('//button'):
  if not (i.text_content().strip() or i.get('aria-label') or i.get('aria-labelledby') or i.get('title')):problem.append([k,'unnamed button',i.get('id')])
table(z/'silent-description.csv',specific)
dump(z/'labels.json',dict(website_sha256=treeID(tree(W)),time=now,checks=proof,unresolved=problem))
print(proof,len(problem),problem[:2])
assert len(specific)==148 and not problem
