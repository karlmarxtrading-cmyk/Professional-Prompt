"""Full field-level capture, translation edits, runtime string inventory and anomaly dispositions."""
from validate import *
from lxml import html
z=E/'recovery'
routes=get(W/'data/routes.json')
pmap={t:(id_,en) for t,id_,en in (x.split('|')for x in (D/'field-labels.txt').read_text(encoding='utf8').splitlines())}
assert len(pmap)==177 and all(x.strip()for q in pmap.values()for x in q)
fields=[];edits={}
for rec in get(D/'records.json'):
 k='rec:'+rec['id']
 for lang in ['id','en']:
  doc=html.fromstring((W/routes[k][lang]).read_text(encoding='utf8'))
  inputs=doc.xpath('//input[@data-token]')
  assert [f.get('data-token')for f in inputs]==[x['token']for x in rec['variables']]
  for f in inputs:
   tok=f.get('data-token');label=f.xpath('ancestor::label')[0]
   expected=pmap[tok][lang=='en']
   assert label.text_content().strip()==expected+' '+tok and f.get('required')is not None
   fields.append(dict(record=k,locale=lang,token=tok,caption=expected,html=routes[k][lang]))
assert len(fields)==618 and {k['token']for k in fields}==set(pmap)
table(z/'field-usage.csv',fields)
correct=get(D/'classroom-en.json')
for k,v in routes.items():
 text=(W/v['en']).read_text(encoding='utf8')
 for a,fragment in correct.items():
  if fragment in text:edits.setdefault(a,[]).append(k)
assert set(correct)==set(edits),set(correct)-set(edits)
table(z/'copy-edits.csv',[dict(anchor=k,english_html=correct[k],routes=' '.join(v))for k,v in edits.items()])
pairs=[];unpaired=[]
for p in sorted(W.rglob('*.js')):
 txt=p.read_text(encoding='utf8')
 for n,s in enumerate(txt.splitlines(),1):
  if re.search(r"\b(?:tr|bi|t|L|say|i18n|choose)\s*\(|(?:[Ll]ang|indo|isID|isId|langID|id|isID)\s*\?",s):
   pairs.append(dict(file=p.name,line=n,line_sha=sha(s.encode()),sample=s.strip()[:175]))
  elif re.search(r"""(?:textContent\s*=\s*['"]|setAttribute\(['"](?:aria-label|title)['"],\s*['"]|\.placeholder\s*=\s*['"]|\.title\s*=\s*['"])[A-Za-z]{3}""",s):
   unpaired.append(dict(file=p.name,line=n,text=s.strip()[:260]))
table(z/'runtime-lines.csv',pairs)
out=[]
for f in ['flags','shared']:
 for r in rows(z/('locale-'+f+'.csv')):
  t=r['value'];key=r['role'];lang=r.get('lang','both')
  if f=='shared':
   if key=='dt.caption':reason='Glossary headword retained. Definitions use the selected language.'
   elif key=='figcaption.caption':reason='Source or experiment identifier.'
   elif key=='summary.caption':reason='Skill package identifier or common technical term.'
   elif key in ['button.caption','a.aria-label']:reason='Download format or endonym in the locale switch.'
   elif key.startswith('a.'):reason='Proper name, source title, file name, handle or technical term.'
   elif key in ['h4.caption','h3.caption']:reason='Technical heading, model, or named example.'
   elif key in ['label.caption','option.caption']:reason='Standard technical term, endonym, format, product name or common spelling.'
   else:reason='Product identity, technical name or same spelling.'
  elif lang=='en':
   if t.startswith('h-'):reason='Original fragment ID retained in the inventory for link parity.'
   elif 'HASIL.' in t.upper():reason='Specified deliverable filename in an English instruction or example.'
   elif 'Kelas' in t:reason='Quoted string preserved by the test or bilingual sample output.'
   elif '[DAFTAR PERUBAHAN]'in t:reason='Original prompt token with English worked substitution.'
   else:reason='CHECK'
  elif 'IMG0' in t:reason='Experiment code, source filename or technical heading.'
  elif key.startswith(('h','title','summary','dt','figcaption','meta','a.')):reason='Source or method name, English technical term or standard Indonesian loanword in a localized heading.'
  elif key=='label.caption':reason='Indonesian question with shared words or a named control.'
  else:reason='Body-text candidate. Technical vocabulary, borrowed words and example strings lie outside the interface gate.'
  out.append(dict(list=f,lang=lang,key=key,value=t,first=r.get('example',''),decision=reason))
table(z/'locale-dispositions.csv',out)
unknown=[o for o in out if o['decision']=='CHECK']
rid=treeID(tree(W))
assert rid==get(z/'locale-stats.json')['website_sha256']
dump(z/'locale-extra.json',dict(website_sha256=rid,time=now,field_count=len(fields),tokens=len(pmap),additional_edits=len(edits),dispositions=len(out),unclassified=unknown,runtime_sites=len(pairs),runtime_literals=unpaired))
print('fields',len(fields),'updated fragments',len(edits),'review entries',len(out),'unclassified',len(unknown),'runtime',len(pairs),'literals',len(unpaired))
print([(v['first'],v['value'][:95])for v in unknown][:4],unpaired[:2])
assert not unknown
