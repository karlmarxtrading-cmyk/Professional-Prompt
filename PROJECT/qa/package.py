"""Create private handoff and verify exactly the bytes extracted. Never publish. No dependency beyond the stdlib until browser smoke."""
from common import *
import tempfile,subprocess,zipfile,shutil
from pathlib import PurePosixPath
NAME='HASIL_JAGO_PROMPT_PROFESSIONAL_ACADEMY_RELEASE_CANDIDATE_FINAL.zip'
DEST=R.parent/'Final'/'Release'
manifest='SHA256SUMS.txt'
alias='evidence/rc4/evidence/media/'

def included():
    found={}
    for p in R.rglob('*'):
        if not p.is_file():continue
        k=p.relative_to(R).as_posix()
        if k==manifest or '__pycache__' in p.parts or '.git' in p.parts or p.suffix=='.pyc':continue
        assert not p.is_symlink()
        if k.startswith(alias):
            assert digest(p)==digest(E/'media'/k[len(alias):])
            continue
        found[k]=p
    return found

def seal(target,trial):
    paths=included()
    catalog=[]
    hashes={}
    index='EVIDENCE_INDEX.csv'
    for k in sorted(paths):
        p=paths[k]
        hashes[k]=digest(p)
        if k.startswith('evidence/'):
            scope=('release candidate history' if k.startswith('evidence/candidate-history/') else 'final review' if k.startswith('evidence/release8/') else 'previous candidate history' if k.startswith('evidence/prior-revision/') else 'source review and repeated checks' if k.startswith('evidence/release7/') else 'FINAL history' if k.startswith('evidence/prior-release/') else 'revision review' if k.startswith('evidence/revision/') else 'RC4 history' if k.startswith('evidence/rc4/') else 'release review'if k.startswith('evidence/release/') else 'source and provenance' if k.startswith(('evidence/source/','evidence/media/','evidence/prior-rc3/','evidence/before/')) else 'check or source fixture, see QA report')
            catalog.append(dict(path=k,classification=scope,bytes=p.stat().st_size,sha256=hashes[k]))
    table(R/index,catalog)
    hashes[index]=digest(R/index);paths[index]=R/index
    site={k[8:]:v for k,v in hashes.items() if k.startswith('website/')}
    assert site==get(E/'final/website-hashes.json')
    if not trial:assert root_hash(site)==get(Y/'integrity.json')['website_sha256']
    assert len(site)==3180
    if not trial:
        for doc in ['PRD.md','PRODUCT_OWNER_SCOPE_CHANGE.md','README_DEPLOY.md','README_OWNER.md','ACCEPTANCE_GATES_REGISTER.csv','PRODUCTION_READINESS_GATES_50.csv','REQUIREMENT_TRACEABILITY_MATRIX.csv','DEFECT_REGISTER.csv','QA_REPORT.md','UI_UX_REPORT.md','PERFORMANCE_REPORT.md','MEDIA_RIGHTS_REGISTER.csv','GO_HOLD.md','QUALITY_GATES.csv','SOURCE_REVIEW.md','evidence/release8/attestation.csv','evidence/final/gate-results.csv','evidence/release/clean-install.json','evidence/final/source-coverage.json','evidence/final/semantic-unit-ledger.csv','evidence/final/source-member-ledger.csv','evidence/final/translation-review.csv','evidence/final/blockers.csv','evidence/final/RELEASE_STATUS.md','evidence/release8/resolution.csv','SECURITY_AUDIT.md']:
            assert doc in paths,doc
        assert len(rows(R/'ACCEPTANCE_GATES_REGISTER.csv'))==100
        assert len(rows(R/'PRODUCTION_READINESS_GATES_50.csv'))==50
    save(R/manifest,''.join(hashes[k]+'  '+k+'\n'for k in sorted(hashes)))
    paths[manifest]=R/manifest
    print('Sealing',len(paths),'files',flush=True)
    with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=5,allowZip64=True) as z:
        for k in sorted(paths):
            fast=paths[k].suffix.lower() in {'.zip','.mp4','.webp','.png','.jpg','.woff2','.pdf','.gz'}
            z.write(paths[k],k,compress_type=zipfile.ZIP_STORED if fast else zipfile.ZIP_DEFLATED)
    print('Archive',target.stat().st_size,flush=True)

def verify(path,trial=False,cleanup=None):
    from journeys import run
    started=now()
    # Fail before extraction on unsafe paths, collisions, an absent manifest or unexplained files.
    with zipfile.ZipFile(path) as z:
        names=z.namelist()
        assert len(names)==len(set(k.casefold()for k in names))
        for name in names:
            pathkey=PurePosixPath(name)
            assert not (pathkey.is_absolute() or '\\'in name or ':'in name or '..'in pathkey.parts or str(pathkey)!=name)
        lines=z.read(manifest).decode().splitlines()
        hashes={row[66:]:row[:64]for row in lines}
        assert len(hashes)==len(lines)==len(names)-1 and set(names)==set(hashes)|{manifest}
        assert z.testzip() is None
        print('CRC passed',len(names),flush=True)
        temp=tempfile.TemporaryDirectory(dir=R.parent,prefix='jp-')
        # The final rename follows verification and precedes deletion of the scratch extraction.
        with (temp if cleanup is None else contextlib.nullcontext(cleanup.enter_context(temp)))as folder:
            root=Path(folder)
            z.extractall(root)
            raw=tree(root)
            assert raw.pop(manifest)==sha(z.read(manifest))
            assert raw==hashes
            evidence=rows(root/'EVIDENCE_INDEX.csv')
            assert {q['path']:q['sha256'] for q in evidence}=={k:v for k,v in hashes.items()if k.startswith('evidence/')}
            for q in ([] if trial else rows(root/'evidence/release/rc4-evidence.csv')):
                assert hashes[q['preserved_at']]==q['sha256']
            original=get(root/'evidence/final/website-hashes.json')
            assert {k[8:]:v for k,v in raw.items()if k.startswith('website/')}==original
            print('Rebuilding extracted source',flush=True)
            subprocess.run([sys.executable,'-B','-X','utf8','src/build.py','--out','rebuilt'],cwd=root,check=True)
            assert tree(root/'rebuilt')==original
            # journeys.run hashes the extracted website independently after smoke.
            assert tree(root/'projects')=={k[9:]:v for k,v in hashes.items()if k.startswith('projects/')}
            print('Rebuild match',root_hash(original),flush=True)
            record=run(base=root)
            assert record['website_sha256']==root_hash(original) and not record['errors']
            result=dict(scope='complete candidate, before release documentation'if trial else 'sealed package',started=started,ended=now(),crc='OK',entries=len(names),sha256_matches=len(lines),evidence=len(evidence),rebuild_files=len(original),rebuild_hash=root_hash(original),source_hash=root_hash({k:v for k,v in hashes.items()if k.startswith(('src/','projects/','website/','tests/'))}),zip_sha256=digest(path),bytes=path.stat().st_size,smoke=record)
            if not trial:
                first=get(root/'evidence/release/clean-install.json')
                assert first['source_hash']==result['source_hash']
                for item in rows(root/'evidence/release8/attestation.csv'):
                    assert item['website_sha256']==result['rebuild_hash'] and hashes[item['path']]==item['sha256']
                for item in rows(root/'evidence/release/verified-results.csv'):
                    assert item['website_sha256']==result['rebuild_hash'] and hashes[item['artifact']]==item['artifact_sha256']
                decision=get(root/'evidence/release/decision.json')
                actual=collections.Counter(t['status']for t in rows(root/'ACCEPTANCE_GATES_REGISTER.csv'))
                assert actual==decision['project'] and decision['decision']=='HOLD'
                assert decision['website_sha256']==result['rebuild_hash']
                assert len(rows(root/'evidence/final/gate-results.csv'))==100
                assert get(root/'evidence/release8/desk-test.json')['desk']==tree(root/'review')
                assert len(rows(root/'evidence/release8/resolution.csv'))==10
                assert len(rows(root/'evidence/release8/rights-trace.csv'))==902
            print(json.dumps(result,ensure_ascii=True),flush=True)
            return result

if __name__=='__main__':
    assert not sys.flags.optimize
    mode=sys.argv[1]
    if mode=='verify':
        verify(Path(sys.argv[2]))
    else:
        assert mode in ('trial','final')
        trial=mode=='trial'
        if not trial:DEST.mkdir(exist_ok=True,parents=True)
        with contextlib.ExitStack() as cleanup, tempfile.TemporaryDirectory(dir=R.parent,prefix='seal-') as d:
            candidate=Path(d)/NAME
            seal(candidate,trial)
            record=verify(candidate,trial,cleanup)
            if trial:
                dump(Y/'clean-install.json',record)
            else:
                assert not (DEST/NAME).exists()
                candidate.rename(DEST/NAME)
                assert digest(DEST/NAME)==record['zip_sha256']
                dump(R.parent/'prep8/verification-final.json',record)
                print('FINAL VERIFIED',record['zip_sha256'],record['bytes'],record['entries'],flush=True)
