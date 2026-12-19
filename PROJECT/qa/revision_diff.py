"""Prove that only the signed-off exercise inserts differ from the incoming site."""
from common import *
from checkpoints import checkpoints,challenge
import zipfile
B=E/'revision'
previous=Path(sys.argv[1]);baseline=get(B/'baseline.json')
assert digest(previous)==baseline['sha256']
before={};after=tree(W);changes=[];matched=0
with zipfile.ZipFile(previous)as z:
    names=z.namelist();assert len(names)==baseline['CRC']and z.testzip() is None
    listed={v[66:]:v[:64] for v in z.read('SHA256SUMS.txt').decode().splitlines()}
    assert set(listed)==set(names)-{'SHA256SUMS.txt'} and len(listed)==baseline['verified']
    for path,expected in listed.items():
        data=z.read(path)
        assert sha(data)==expected
        if path.startswith('website/'):before[path[8:]]=expected
        q=E/'prior-release'/path
        if q.is_file():
            assert digest(q)==expected,path
            matched+=1
    assert set(before)==set(after) and root_hash(before)==baseline['website_sha256']
    assert len(before)==3180 and matched>100
    diff=sorted(p for p in after if before[p]!=after[p])
    assert diff==sorted(routes['methods'].values()),diff
    for lang in ('id','en'):
        path=routes['methods'][lang]
        old=z.read('website/'+path)
        site=(W/path).read_bytes()
        current=site
        for key in checkpoints():
            ins=challenge(key,lambda a,b:a if lang=='id' else b).encode()
            assert current.count(ins)==1,(key,lang)
            current=current.replace(ins,b'')
        assert current==old,(path,len(current),len(old))
        changes.append(dict(lang=lang,path=path,before=before[path],after=after[path],bytes_before=len(old),bytes_after=len(site),inserts=len(checkpoints()),baseline_restored=sha(current)))
media=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
assert len(media)==902 and all(before[r['path']]==r['sha256']==after[r['path']] for r in media)
report=dict(utc=now(),archive=baseline,website_sha256=root_hash(after),same_files=len(before)-len(diff),changes=changes,media_unchanged=len(media),history_verified=matched,scope='Byte for byte comparison. Removing each known insertion must reconstruct the complete original file. No asset changes permitted.')
dump(B/'diff.json',report)
print(report)
