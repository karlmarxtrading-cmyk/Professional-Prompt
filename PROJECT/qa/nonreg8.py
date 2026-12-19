"""Compare the frozen input ZIP with the deployable tree, including visible content."""
from common import *
import re,zipfile,html,posixpath
from urllib.parse import urlsplit,unquote
from collections import Counter
X=E/'release8'
F=E/'final'
archive=Path(sys.argv[1])
start=now()
baseline=get(X/'baseline.json')
assert digest(archive)==baseline['sha256'] and baseline['crc_verified_on_extraction']==baseline['entries']
site=tree(W);v=root_hash(site)
assert site==get(F/'website-hashes.json')
reverse={p:(k,l)for k,langs in routes.items()for l,p in langs.items()}
assert len(reverse)==len(routes)*2==1772
links=[];unchanged_text=0
exercised=[];deviations=[];compatible=0;preserved=0;headings=0
langs=Counter()
ids=re.compile(r'\sid="([^"]+)"')
def original_text(source):
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>', ' ', source))).strip()
def visible(source):
    return original_text(source.split('<body',1)[1])
def attrs(node):
    return {k:html.unescape(v) for k,v in re.findall(r'([\w-]+)="([^"]*)"',node)}
def local(current,link):
    parts=urlsplit(link)
    if parts.scheme or parts.netloc:return
    if not parts.path:return current
    return posixpath.normpath(posixpath.join(posixpath.dirname(current),unquote(parts.path))).lstrip('/')
with zipfile.ZipFile(archive)as z:
    manifest={row[66:]:row[:64]for row in z.read('SHA256SUMS.txt').decode().splitlines()}
    prior={k[8:]:x for k,x in manifest.items()if k.startswith('website/')}
    assert site.keys()==prior.keys()and len(prior)==3180
    assert routes==json.loads(z.read('website/data/routes.json'))
    old_build=json.loads(z.read('evidence/final/website-hashes.json'))
    assert prior==old_build
    old_projects={k:v for k,v in manifest.items()if k.startswith('projects/')}
    new_projects={'projects/'+k:v for k,v in tree(R/'projects').items()}
    assert old_projects.keys()==new_projects.keys()
    assert old_projects==new_projects
    assert all(site[k]==prior[k]for k in site if k.startswith(('assets/','data/','downloads/')))
    differences=[dict(path=k,before=prior[k],after=a) for k,a in site.items()if a!=prior[k]]
    changes=[r['path'] for r in differences if not r['path'].endswith('.html')]
    print('changed outside HTML',changes,flush=True)
    assert set(changes)<=set(['css/education.css','js/decisions.js','js/app.js','js/search.js','js/portfolio.js']),changes
    assets=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
    assert len(assets)==902 and all(prior[t['path']]==site[t['path']]==t['sha256'] for t in assets)
    for p,(key,lang) in reverse.items():
        alt='en' if lang=='id'else 'id'
        expected=routes[key][alt]
        content=read(W/p)
        original=z.read('website/'+p).decode('utf-8-sig')
        assert sha(z.read('website/'+p))==prior[p]
        then=set(ids.findall(original));present=ids.findall(content)
        assert then<=set(present)and len(set(present))==len(present),p
        preserved+=len(then)
        marker=attrs(re.search('<html [^>]*>',content)[0])
        assert marker['data-page']==key and marker['lang']==lang,p
        alternates=[attrs(x) for x in re.findall('<link [^>]+>',content) if 'hreflang='in x]
        anchors=[attrs(x) for x in re.findall('<a [^>]+>',content)]
        toggles=[a for a in anchors if 'data-locale'in a]
        assert len(alternates)==1 and len(toggles)==2 and {a['data-locale'] for a in toggles}=={lang,alt},p
        current=next(a for a in toggles if a['data-locale']==lang)
        assert current.get('aria-current')=='page' and local(p,current['href'])==p,p
        for a in alternates+[x for x in toggles if x['data-locale']==alt]:
            assert a['hreflang']==alt and local(p,a['href'])==expected,(p,a)
        for item in anchors:
            target=local(p,item.get('href',''))
            if target in reverse and reverse[target][1]!=lang and 'data-locale'not in item:
                deviations.append(dict(page=p,to=target,lang=item.get('lang'),anchor=item.get('aria-label')))
        h1=re.findall(r'<h1\b[^>]*>(.*?)</h1>',content,re.S)
        assert len(h1)==1 and original_text(h1[0]),p
        title=html.unescape(re.search(r'<title>(.*?)</title>',content,re.S)[1])
        desc=next(attrs(x)['content']for x in re.findall('<meta [^>]+>',content)if 'name="description"'in x)
        assert title.strip()and desc.strip()
        headings+=1
        additions={'id':('Daftar prompt','Hasil pencarian','Daftar kriteria dan bukti'),'en':('Prompt list','Search results','Criteria and evidence')}
        altered=content
        for label in additions[lang]:
            altered=altered.replace('<h2 class="sr-only">'+label+'</h2>','')
        assert visible(original)==visible(altered),p
        unchanged_text+=1
        if 'aria-labelledby="fieldwork"' in altered:exercised.append(p)
        def nav(src):
            return [attrs(a).get('href')for a in re.findall('<a [^>]+>',src)]
        assert nav(original)==nav(content),p
        def controls_order(src):
            return [(m[1],attrs(m[0]).get('id'),attrs(m[0]).get('data-token'))for m in re.finditer(r'<(button|input|select|textarea|summary)\b[^>]*>',src)]
        assert controls_order(original)==controls_order(content),p
        header=0
        for heading in re.findall(r'<h([1-6])\b',content):
            assert int(heading)<=header+1,(p,header,heading)
            header=int(heading)
        for attr,words in re.findall(r'\s(aria-labelledby|aria-describedby|aria-controls|for)="([^"]+)"',content):
            assert set(words.split())<=set(present),(p,attr,words)
        controls=len(re.findall(r'<(?:button|input|select|textarea|summary)\b',content))
        links.append(dict(content=key,lang=lang,path=p,paired=expected,language_switch='same ID',hreflang=alt,title=title,description=desc,h1=original_text(h1[0]),controls=controls,prior_anchors=len(then),body='preserved',sha256=site[p],website_sha256=v,reviewer='Codex internal, structure and text continuity',independent_human_review='not supplied'))
        langs[lang]+=1
    assert unchanged_text==1772
    files=[k for k in prior if k.startswith('data/original/')]
    assert len(files)==443 and all(site[k]==prior[k]for k in files)
    assert 'data/original/GM099.txt'not in site
    assert all(site[k]==prior[k] for k in site if k.startswith(('assets/','data/','downloads/')))
    assert not any(p.startswith(('src/','evidence/','qa/','.git/','tests/','raw/')) for p in site)
    print('Review navigation exceptions',len(deviations),deviations[:4],flush=True)
assert not deviations
assert root_hash(prior)==baseline['website_sha256']
table(X/'tree-differences.csv',differences)
table(F/'translation-review.csv',links)
dump(X/'nonreg.json',dict(started=start,completed=now(),baseline=baseline['sha256'],before=root_hash(prior),website_sha256=v,files=len(site),unchanged=len(site)-len(differences),non_html_changes=changes,html=len(reverse),retained_text_except_new_accessible_headings=unchanged_text,retained_exercise_pages=len(exercised),preserved_ids=preserved,routes=len(routes),regression='same path set, source data, project tree, assets, controls and text comparison',headings=headings,validated_toggles=langs,other_language_anchors=deviations,public_originals=len(files),private_original='GM099',media_unchanged=len(assets),media_mp4=sum(t['path'].endswith('.mp4')for t in assets),scope='Verifies technical parity and previous text. Independent editorial and screen-reader sessions are not provided by this test.'))
print(len(reverse),len(exercised),unchanged_text,preserved,v)
