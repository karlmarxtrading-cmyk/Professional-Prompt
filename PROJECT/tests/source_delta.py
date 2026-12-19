"""Offline secondary comparison. An aligned URL never establishes equivalent meaning."""
from validate import *
root=P(sys.argv[1]);dest=E/'parity';dest.mkdir(exist_ok=True)
members=rows(E/'source-member-ledger.csv');guide=rows(E/'dair-locales.csv')
assert len(members)==5560 and len(guide)==1099
index={r['path']:r for r in members if r['source']=='DAIR'}
eng={x['path']:x for x in guide if x['comparison']=='EN source'}
def components(p):
 t=(root/'DAIR'/p).read_bytes()
 assert sha(t)==index[p]['sha256']
 u=t.decode('utf-8-sig').replace('\r','');units=[];fence=[];start=None
 for line,s in enumerate(u.split('\n'),1):
  if s.strip().startswith(('~~~','\x60\x60\x60')):
   if start is None:start=line;fence=[]
   else:
    if fence:units.append(('example',start,sha('\n'.join(fence).strip().encode())))
    start=None
   continue
  if start is not None:fence.append(s);continue
  s=' '.join(s.strip().split())
  if not s:continue
  kind='heading' if s.startswith('#') else 'markup' if s.startswith(('<','import ','export ','![')) else 'line'
  units.append((kind,line,sha(s.encode())))
 if start is not None:units.append(('open fence',start,sha('\n'.join(fence).encode())))
 return units
entries={x['path']:components(x['path']) for x in guide}
canonical={token for p in eng for _,_,token in entries[p]}
unique={};out=[];counts=collections.Counter()
for record in guide:
 path=record['path']
 a=path.replace('/ar-pages/','/pages/').replace('/pages/course.','/pages/courses.')
 c=path if path in eng else record['canonical'] or re.sub(r'\.[a-z]+\.mdx$','.en.mdx',a)
 assert c in eng,c
 method='canonical' if c==path else 'Arabic route root' if '/ar-pages/' in path else 'historic course announcement' if '/course.' in path else 'locale suffix'
 content={t for _,_,t in entries[c]};extra=[];match=0
 for kind,n,d in entries[path]:
  if d in content:match+=1;continue
  if d in canonical:continue
  extra.append(d)
  if d not in unique:unique[d]=dict(file=path,line=n,kind=kind,digest=d,reference=c,seen=0,disposition='Distinct localized form. Meaning and applicability unresolved.')
  unique[d]['seen']+=1
 counts[method]+=1
 outcome='English reference' if path==c else 'Course promotion and links, exclude from training examples. Different edition from EN.' if method.startswith('historic') else 'Check meaning before reuse' if extra else 'No localized-only exact units, verify omissions and context'
 out.append(dict(path=path,sha256=index[path]['sha256'],en=c,method=method,en_sha256=index[c]['sha256'],count=len(entries[path]),reference_count=len(entries[c]),identical_units=match,different_from_all_en=len(set(extra)),module=record['module'],review=outcome))
table(dest/'dair.csv',out);table(dest/'dair-units.csv',list(unique.values()))
hist=collections.Counter(d['kind']for d in unique.values())
recheck=[]
for r in members:
 f=root/r['source']/r['path']
 assert f.is_file() and digest(f)==r['sha256'],f
 recheck.append(dict(corpus=r['source'],path=r['path'],digest=r['sha256'],review=r['method']))
table(dest/'verified-files.csv',recheck)
print(len(recheck),counts,hist)
dump(dest/'sources.json',dict(website_sha256=treeID(tree(W)),date=now,member_bytes_verified=len(recheck),canonical_counts=counts,unique_forms=hist,rows=len(out),unresolved_paths=0,semantic_review='BLOCKED'))
