"""Compare the language, control labels and source text of both rendered editions."""
from common import *
from lxml import html
from collections import Counter
import re
out=E/'release8'
site=stamp();start=now()
records=[];exceptions=[];examples=[];modes=Counter()
def metadata(doc):
    return [doc.findtext('.//title'),doc.xpath('//meta[@name="description"]/@content')[0],doc.xpath('//h1')[0].text_content()]
def norm(selector,doc):
    return [s.strip()for s in doc.xpath(selector)]
for k,paths in routes.items():
    pair=[]
    for lang,path in paths.items():
        raw=read(W/path)
        page=html.fromstring(raw)
        assert page.get('lang')==lang and page.get('data-page')==k
        meta=metadata(page)
        assert all(x.strip()for x in meta)
        names=page.xpath('//*[@aria-label]/@aria-label|//*[@placeholder]/@placeholder|//img/@alt')
        controls=page.xpath('//input|//select|//textarea|//button|//summary')
        assert not page.xpath('//img[not(@alt)]')
        assert all(s.strip() for s in page.xpath('//*[@aria-label]/@aria-label|//*[@placeholder]/@placeholder'))
        langs={}
        for node in page.xpath('//*[@lang]'):
            label=node.get('lang')
            assert label and label.strip()
            langs[label]=langs.get(label,0)+1
        outline=[el.tag for el in page.xpath('//h1|//h2|//h3|//h4|//h5|//h6')]
        assert outline[0]=='h1' and outline.count('h1')==1
        assert all(int(t[1])<=int(s[1])+1 for s,t in zip(outline,outline[1:]))
        prompt=[]
        if k.startswith('rec:'):
            options=page.xpath('//select[@id="variant"]/option')
            assert len(options) in (2,3),k
            for op in options:
                source=page.get_element_by_id(op.get('value'))
                code=source.get('lang')
                assert code==op.get('lang') and code in ('id','en','hi','ko')
                assert ('selected'in op.attrib)==(code==lang)
                digest_text=sha(source.text_content().encode())
                prompt.append((code,digest_text))
                if op.get('value')=='original' and k!='rec:GM099':
                    assert digest_text==digest(W/'data/original'/(k[4:]+'.txt')),k
                modes['variants']+=1
            assert {x[0]for x in prompt} in ({'id','en'},{'id','en','hi'},{'id','en','ko'})
        for draft in page.xpath('//textarea[@id="draft"]'):
            origin=page.get_element_by_id('exact')
            assert draft.get('lang')==origin.get('lang') and draft.text_content()==origin.text_content()
            modes['drafts']+=1
        if k=='MC10':
            assert len(page.xpath('//details[@class="mc-gate"]/summary/span[@lang="en"]'))==50
        col=dict(key=k,lang=lang,path=path,title=meta[0],description=meta[1],heading=meta[2],outline=' '.join(outline),names=len(names),controls=len(controls),languages=json.dumps(langs),labels_hash=sha(json.dumps(names,ensure_ascii=False).encode()),sha256=digest(W/path),website_sha256=site)
        records.append(col)
        pair.append((meta,controls,prompt))
    assert sorted(pair[0][2])==sorted(pair[1][2]),k
    same=[name for name,a,b in zip(('title','meta','heading'),pair[0][0],pair[1][0])if a==b]
    if same or len(pair[0][1])!=len(pair[1][1]):
        exceptions.append(dict(id=k,shared=same,title=pair[0][0][0],counts=[len(r[1])for r in pair]))
assert len(records)==1772 and modes['variants']==1780
table(out/'language-structure.csv',records)
summary=dict(website_sha256=site,started=start,ended=now(),routes=len(routes),pages=len(records),variants=modes['variants'],drafts=modes['drafts'],controls=sum(r['controls']for r in records),labels=sum(r['names']for r in records),review=exceptions,human_review=False,scope='Control and metadata structure and literal code equality, not a human semantic assessment.')
dump(out/'locale8.json',summary)
print(len(records),modes,len(exceptions),exceptions[:2])
