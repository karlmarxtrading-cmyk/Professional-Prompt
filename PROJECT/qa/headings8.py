"""Read the original candidate archive and output heading changes for both locales."""
from common import *
from zipfile import ZipFile
from html import unescape
import re
archive=Path(sys.argv[1])
J=E/'release8'
v=stamp()
assert digest(archive)==get(J/'baseline.json')['sha256']
def links(page):
    prior=0
    findings=[]
    for m in re.finditer(r'<h([1-6])\b[^>]*>(.*?)</h\1>',page,re.S):
        level=int(m[1])
        if level>prior+1:
            findings.append((prior,level,unescape(re.sub('<[^>]*>','',m[2]))))
        prior=level
    return findings
delta=[]
with ZipFile(archive)as z:
    for key,pair in routes.items():
        for lang,path in pair.items():
            old=links(z.read('website/'+path).decode('utf-8-sig'))
            assert not links(read(W/path)),path
            for a,b,c in old:
                delta.append(dict(key=key,language=lang,file=path,prior=a,skipped_to=b,original_text=c,current_outline_skips=0,website_sha256=v))
assert len(delta)==90
table(J/'heading-changes.csv',delta)
print(len(delta),len(routes)*2,v)
