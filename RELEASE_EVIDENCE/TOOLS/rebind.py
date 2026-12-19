from pre import *
from lxml import html
o=E/'CANDIDATE'
snap=read(S)['candidate_snapshot'];m=read(o/'legacy/build_identity.json');assert snap==m['website_sha256']
checks=read(o/'webfiles.json');r=read(C/'website/data/routes.json');base=read(B/'website/data/routes.json')
assert len(r)==936 and len(base)==886 and base.items()<=r.items()
f=C/'evidence/systems';f.mkdir(exist_ok=True)
write(f/'build_identity.json',m)
old=list(csv.reader((B/'evidence/final/translation-review.csv').open(encoding='utf-8-sig',newline='')))
prev={(x[0],x[1]):x for x in old[1:]}
inv=read(E/'BASELINE/files.json')
with (f/'translation-review.csv').open('w',encoding='utf-8',newline='')as handle:
 writer=csv.writer(handle);writer.writerow(old[0])
 for k,pair in r.items():
  for l,p in pair.items():
   doc=html.fromstring((C/'website'/p).read_text(encoding='utf8'));other='id' if l=='en'else'en'
   assert doc.xpath('//a[@data-locale="'+other+'"]') and doc.xpath('//link[@hreflang="'+other+'"]')
   info=[k,l,p,pair[other],"same ID",other,doc.findtext('.//title'),doc.xpath('//meta[@name="description"]/@content')[0],doc.xpath('string(//main//h1[1])'),len(doc.xpath('//input|//button|//textarea|//select|//summary')),prev.get((k,l),['']*11)[10] or '0','paired addition' if k not in base else ('preserved' if inv['website/'+p][1]==checks[p][1] else 'rebuilt, prior route retained'),checks[p][1],snap,'Codex internal · structure, locale, continuity','not supplied']
   writer.writerow(info)
p='qa/review.py'
s=(B/p).read_text('utf8')
assert s.count("E/'final/")==2
(C/p).write_text(s.replace("E/'final/","E/'systems/"),encoding='utf8',newline='\n')
s=(B/'qa/review_test.py').read_text('utf8')
assert s.count('886')==2
s=s.replace('886','936').replace("with desk()as host","assert len(routes)==936 and sum(k.startswith('SX') for k in routes)==50\nwith desk()as host")
(C/'qa/review_systems_test.py').write_text(s,encoding='utf8',newline='\n')
print(snap,'desk index',len(r)*2)

