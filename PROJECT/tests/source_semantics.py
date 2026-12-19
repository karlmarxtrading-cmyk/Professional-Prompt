"""Link topic-level editorial notes to the verified DAIR distribution and isolate distinct forms."""
from validate import *
z=E/'recovery'
raw=P(sys.argv[1]);ref=rows(A/'DAIR_ENGLISH_MAP.csv')
guide=rows(E/'parity/dair.csv')
units=rows(E/'parity/dair-units.csv')
lessons=get(W/'data/pro/modules.json')
index={x.split('|')[0]:x.split('|')[1:] for x in (R/'tests/source-guide.txt').read_text(encoding='utf8').splitlines()}
lab={x.split('|')[0]:i for i,x in enumerate((D/'atlas-practice.txt').read_text(encoding='utf8').splitlines(),1)}
slug=lambda v:v.split('pages/')[-1][:-7]
assert len(ref)==len(index)==134 and set(index)=={slug(o['path'])for o in ref}
byid={o['path']:o for o in ref}
canon={};alts=[];notes=[]
ext=collections.defaultdict(list)
for r in units:ext[r['file']].append(r)
for f in sorted(guide,key=lambda x:(x['en']!=x['path'],x['path'])):
 p=f['path'];key=slug(f['en']);rs=byid[f['en']]
 body=(raw/'DAIR'/p).read_bytes();assert sha(body)==f['sha256']and f['en_sha256']==rs['sha256']
 m,note=index[key];m='PA%02d'%int(m) if int(m) else ''
 if m:assert m in lessons
 if p==f['en']:notes.append(dict(en=p,sha=rs['sha256'],heading_map=rs['headings'],editorial_target=m,topic=note,atlas_exercise=lab.get(key,''),scope='topic decision, not a claim that every source unit is implemented'))
 first=canon.setdefault(f['sha256'],p)
 text=body.decode('utf-8-sig').replace('\r','').split('\n')
 es=ext[p];q=collections.Counter(o['kind'] for o in es)
 for u in es:
  span=text[int(u['line'])-1]
  if u['kind'] not in ['open fence','example']:assert sha(' '.join(span.strip().split()).encode())==u['digest']
  typ=u['kind']
  u.update(topic=key,locale=p.rsplit('.',2)[1],candidate=m,atlas=lab.get(key,''),action={'open fence':'Do not import incomplete code. Inspect closing delimiter and output pairing.','example':'Compare the task, example inputs, labels and expected output before reuse.','heading':'Check section scope, order and missing subsections.','markup':'Check linked destinations and third-party rights before adoption.','line':'Check whether constraints, exceptions or claims change in translation.'}[typ],status='OPEN')
 alts.append(dict(path=p,sha=f['sha256'],paired=f['en'],target=m,atlas=lab.get(key,''),exact_copy_of=first if first!=p else '',same_as_paired=f['sha256']==f['en_sha256'],novel_units=int(f['different_from_all_en']),first_occurrences=len(es),new_examples=q['example'],damaged_fence=q['open fence'],disposition='English topic record' if p==f['en'] else 'Byte-identical to English' if f['sha256']==f['en_sha256'] else 'Alias, inherit canonical review' if first!=p else 'Historical course offer, exclude from course content' if '/course.' in p else 'Needs comparison for scope and semantic differences'))
assert len(notes)==134 and len(alts)==1099 and len(units)==11757 and all('action'in r for r in units)
table(z/'topic-review.csv',notes);table(z/'localized-pages.csv',alts);table(z/'localized-queue.csv',units)
source=rows(E/'source-member-ledger.csv');assert len(source)==5560
domains=collections.Counter();count=collections.Counter();unique={};totals=collections.Counter()
for u in rows(E/'semantic-unit-ledger.csv'):
 k=(u['source'],u['path']);count[k]+=1;domains[u['source'],u['disposition']]+=1
 unique.setdefault((u['source'],u['span_sha256']),k)
 totals[u['source']]+=1
assert sum(count.values())==97140
anchor=collections.Counter(unique.values());aliases={};report=[]
for r in source:
 k=(r['source'],r['path']);first=aliases.setdefault(r['sha256'],k)
 report.append(dict(source=k[0],file=k[1],sha256=r['sha256'],identical_to='/'.join(first) if first!=k else '',structural_units=count[k],first_source_spans=anchor[k],repeated_spans=count[k]-anchor[k],decision=r['disposition'],notes='See corresponding byte-identical path. Check contextual use separately.' if first!=k else 'See topic-review and localized-pages for page-level review.' if k[1]in {f['path']for f in guide} else r['reason']))
table(z/'member-comparison.csv',report)
data=dict(website_sha256=treeID(tree(W)),time=now,english_topics=len(notes),practice=len(lab),locale_records=len(alts)-len(notes),aliases=sum(bool(a['exact_copy_of'])for a in alts),exact_english=sum(a['same_as_paired']for a in alts)-134,localized_unit_queue=len(units),localized_types=dict(collections.Counter(x['kind']for x in units)),members=len(report),file_aliases=sum(bool(a['identical_to'])for a in report),structural_units=dict(totals),distinct_spans_per_corpus=len(unique),unmapped_or_unreviewed='Not closed by hash equality or topic assignment. Read the queues and inherited ledger.')
dump(z/'source-review.json',data);print(data)
