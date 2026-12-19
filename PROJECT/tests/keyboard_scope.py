"""Compare types of control in exhaustive static census against pages traversed."""
from validate import *
from lxml import html
z=E/'parity'
routes=get(W/'data/routes.json')
tested={routes[t['key']][t['lang']]for t in get(z/'keyboard.json')['states']}
items={};opened=set()
for path in sorted(W.rglob('*.html')):
 rel=path.relative_to(W).as_posix();doc=html.fromstring(path.read_text(encoding='utf8'))
 for v in doc.xpath('//a[@href]|//button|//summary|//textarea|//audio|//video|//select|//input[not(@type="hidden")]|//*[@tabindex="0"]|//*[@role="button"]'):
  tag=v.tag
  attrs=' '.join(sorted(k for k in v.attrib if k.startswith('data-')))
  sig=(tag,v.get('type',''),v.get('role',''),attrs,' '.join(sorted((v.get('class')or'').split())))
  row=items.setdefault(sig,dict(tag=tag,type=sig[1],role=sig[2],attrs=sig[3],css=sig[4],count=0,example=rel,represented=''))
  row['count']+=1
  if rel in tested:row['represented']=rel;opened.add(sig)
table(z/'keyboard-scope.csv',list(items.values()))
missing=[items[x] for x in items if x not in opened]
print('signature coverage',len(opened),len(items),'missing',missing[:3])
dump(z/'keyboard-scope.json',dict(website_sha256=treeID(tree(W)),when=now,total=len(items),tested=len(opened),missing=missing))
