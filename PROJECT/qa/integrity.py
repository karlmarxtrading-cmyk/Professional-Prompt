"""Compare the immutable owner package, current source, delivered bytes, reader anchors and learning components."""
from common import *
import re,zipfile,subprocess as sp,platform
from mc_content import SOURCE,verify,content,chapters,table_items,EXERCISES
verify()
baseline=get(Y/'baseline.json')
archive=Path(sys.argv[1])
assert digest(archive)==baseline['zip_sha256']
site=tree(W)
version=root_hash(site)
assert version==get(E/'final/build_identity.json')['website_sha256']
prior=E/'rc4'
hist=[];locked=[];anchors=0;changes=[];old={}
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for name in z.namelist():
        if name.endswith('/'):continue
        data=z.read(name)
        h=sha(data)
        if name.startswith('website/'):
            rel=name[len('website/'):]
            old[rel]=h
            assert rel in site,rel
            if rel.endswith('.html'):
                ids=lambda b:set(re.findall(rb'\sid=["\']([^"\']+)["\']',b))
                keep=ids(data)
                missing=keep-ids((W/rel).read_bytes())
                assert not missing,(rel,missing)
                anchors+=len(keep)
            if h!=site[rel]:changes.append(rel)
        elif name.startswith(('src/','projects/','tests/')):
            item=R/name
            if name=='projects/VC04/demo.js':
                # Both sides are pinned. Only the reviewed VC04 validation patch may differ.
                assert h=='e2a740fc37a6bf686ffdcfef9ed7dbcc1b2925e9a7362b8e64fe046f212ef56f'
                assert digest(item)=='a3796901b1d888c39d039f5725a8b0aca211ef7d9415d2fd77150b1630f1c14f'
                import difflib
                patch=''.join(difflib.unified_diff(data.decode().splitlines(True),read(item).splitlines(True),fromfile='RC4/demo.js',tofile='VC04/demo.js'))
                assert patch==read(E/'release7/VC04.patch')
                changes.append(name)
            elif name.startswith(('projects/','src/data/','src/plan/','tests/locks/')):
                assert digest(item)==h,name
                locked.append(name)
            elif digest(item)!=h:changes.append(name)
        else:
            item=prior/name
            if name.startswith('evidence/media/'):item=R/name
            assert digest(item)==h,name
            hist.append(dict(rc4=name,preserved_at=item.relative_to(R).as_posix(),sha256=h))
    previous=json.loads(z.read('website/data/routes.json'))
assert root_hash(old)==baseline['website_sha256']
assert len(previous)==865 and all(routes.get(k)==v for k,v in previous.items())
assert len(routes)==886
table(Y/'rc4-evidence.csv',hist)
before=set(k for k in old if Path(k).suffix.lower() in {'.png','.jpg','.jpeg','.webp','.avif','.webm','.mp4','.gif','.wav','.ogg','.mp3','.woff2','.vtt','.svg','.ico'})
rights=rows(E/'final/recovery/release-rights.csv')
assert set(r['path']for r in rights)==before and len(before)==902
assert all(site[k]==old[k]for k in before)
extra=sorted(set(site)-set(old))
assert not [k for k in extra if not k.endswith(('.js','.css','.html','.json'))],extra
assert not [k for k in changes if k in before]
assert not any(k.startswith(('evidence/','src/','qa/','tests/')) for k in site)
norm=lambda flags:sorted((x['a'],x['b'],x['bits'])for x in flags)
review=get(H/'rc4/flag-review.json')['flags']
assert norm(review)==norm(get(E/'final/rc4/offline-check.json')['flags'])
assert all(x['review'] and not x['accepted_as_duplicate']for x in review)
for r in rights:
    assert r['status']=='cleared_local'and r['public_authorization']=='WITHHELD' and r['basis']and r['reference_sha256']
    r['website_sha256']=version
table(R/'MEDIA_RIGHTS_REGISTER.csv',rights)
copies={h:[x['path'] for x in rights if x['sha256']==h] for h,n in collections.Counter(x['sha256']for x in rights).items() if n>1}
course=[]
for i in range(21):
    key='MC'+(f'{i:02}' if i else '')
    for lang in ('id','en'):
        raw=read(W/routes[key][lang])
        parts=chapters(lang)[i]['sections']
        stats=collections.Counter(t for t,_,_ in content(i,lang))
        if i:
            assert 'data-complete="'+key+'"'in raw and 'data-correct='in raw
            assert parts[0][0]=='' and raw.count('class="mc-section"')==len(parts)-1
            assert all('id="part-'+str(j)+'"'in raw for j in range(1,len(parts)))
            if any(s.strip()for s in parts[0][1]):assert '<div class="mc-prose">'in raw
            assert raw.count('data-mc-copy')==raw.count('data-file=')==stats['code']
        course.append(dict(id=key,language=lang,title=chapters(lang)[i]['title'],file=routes[key][lang],sections=len(parts)-1,code=stats['code'],tables=stats['table'],questions=stats['question'],source_sha=digest(SOURCE[lang]),render_sha=site[routes[key][lang]],website_sha256=version))
table(Y/'course.csv',course)
assert digest(SOURCE['id'])==baseline['masterclass_sha256']
assert digest(D/'curriculum/OWNER_RELEASE_REQUEST.txt')==baseline['request_sha256']
modules=get(W/'data/pro/modules.json')
assert len(modules)==40
proof=[]
for k,mod in modules.items():
    for lang in ['id','en']:
        basic=[mod[n][lang].strip() for n in ['goal','weak','prompt','sample','why','transfer']]
        extra_checks=[mod['workshop'][n][lang] for n in ['concept','test','feedback','transferTest','transferFeedback']]
        assert all(basic+extra_checks) and basic[1]!=basic[2]
        proof.append(dict(id=k,lang=lang,goal=basic[0],comparison_sha=sha(json.dumps(basic).encode()),prompt=mod['prompt_id'],assessment_sha=sha(json.dumps(extra_checks).encode()),html=routes[k][lang],identical_RC4=old[routes[k][lang]]==site[routes[k][lang]]))
table(Y/'module-integrity.csv',proof)
html=[k for k in site if k.endswith('.html')]
indexing=[k for k in html if 'noindex'not in read(W/k).lower()]
assert not indexing,indexing[:10]
js=sorted(W.rglob('*.js'))
assert len(js)>=13
for f in js:sp.run(['node','--check',str(f)],check=True)
changes=sorted(changes)
save(Y/'changed-files.txt','\n'.join(changes)+'\n')
summary=dict(website_sha256=version,rc4_site=root_hash(old),utc=now(),unchanged_registered_files=len(before),duplicate_paths=copies,visual_flags_reconciled=len(review),extra=extra,changed=len(changes),legacy_anchors=anchors,locked=len(locked),original_reports_and_inputs=len(hist),routes=len(routes),pages=len(html),noindex=len(html)-len(indexing),old_routes=len(previous),scripts=[p.name for p in js],runtime='Local static CSS, JavaScript, HTML and JSON',node=sp.check_output(['node','--version'],text=True).strip(),python=sys.version,system=platform.platform(),chapters=20,modules=len(modules),glossary=len(table_items(20,'id')),learning_checks=20)
dump(Y/'integrity.json',summary)
print(changes[:19],len(extra),copies,len(hist),anchors,len(locked),len(js))
