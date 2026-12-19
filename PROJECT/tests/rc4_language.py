"""Resolve only headings reviewed by digest. Verify every localized record against the source before using it."""
from validate import *
from functools import lru_cache
H=E/'rc4';V=E/'final-review'
root=(P(sys.argv[1])/'DAIR').resolve()
hashes={r['path']:r['sha256']for r in rows(E/'source-member-ledger.csv')if r['source']=='DAIR'}
@lru_cache(maxsize=60)
def page(k):
 p=(root/k).resolve()
 assert p.is_relative_to(root) and digest(p)==hashes[k]
 return ['']+[' '.join(t.split())for t in p.read_text(encoding='utf-8-sig').split('\n')]
stamp=treeID(tree(W))
labels=rows(R/'tests/rc4-heading-review.csv')
whitelist={(r['digest'],r['topic'],r['route_module']):r['family'] for r in labels}
items=rows(V/'localized.csv');picked=[];missing=[]
for r in items:
 assert r['website_sha256']==stamp
 key=(r['digest'],r['topic'],r['target'])
 if r['current']!='OPEN' or r['kind']!='heading' or key not in whitelist:continue
 line=page(r['file'])[int(r['line'])]
 assert line.startswith('#') and sha(line.encode())==key[0]
 if r['reference'] not in hashes:
  missing.append(key);continue
 en=page(r['reference'])
 headings=[(n,sha(s.encode()))for n,s in enumerate(en) if s.startswith('#')]
 if not headings:continue
 assert (W/r['route']).is_file() and (W/r['counterpart']).is_file()
 picked.append(key)
 r.update(current='TOPIC_HEADING',review='Internal index review. Localized heading belongs to '+whitelist[key]+'. Topic family only. No equivalence claim about body, examples, results or route coverage.',proof=hashes[r['reference']]+' / '+whitelist[key],reviewer='Codex internal')
counts=collections.Counter(r['current'] for r in items)
assert sum(counts.values())==11757 and sum([len(picked),counts['OPEN']])==10467 and len(picked)>0
table(H/'localized.csv',items);table(H/'localized-open.csv',[r for r in items if r['current']=='OPEN'])
dump(H/'locale.json',dict(website_sha256=stamp,utc=now,before=10467,after=counts['OPEN'],reviewed=len(labels),resolved=len(picked),counts=counts,scope='Review restricted to selected heading digests. Original assignments are unchanged. Open units retain their own review status. No automatic acceptance of any localized file.'))
print(counts)
