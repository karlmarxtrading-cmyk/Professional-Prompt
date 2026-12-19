"""Pre-compress immutable inputs. Verify a fresh extraction only after the last report is sealed."""
from common import *
from package import included,NAME,DEST,verify,manifest
import zipfile
scratch=R.parent/'prep7'
cache=scratch/'partial.bin'
def eligible(k):
    return k.startswith(('src/','website/','tests/','projects/','evidence/rc4/','evidence/prior-revision/','evidence/prior-release/','evidence/prior-rc3/','evidence/media/','evidence/source/','evidence/before/'))
def attach(z,p,k,rows0):
    buf=p.read_bytes()
    size=len(buf)
    rows0[k]=[sha(buf),size]
    fast=p.suffix.lower()in ('.mp4','.png','.zip','.webp','.jpg','.woff2','.pdf','.gz')
    z.writestr(k,buf,compress_type=zipfile.ZIP_STORED if fast else zipfile.ZIP_DEFLATED,compresslevel=None if fast else 3)
def begin():
    state={}
    with zipfile.ZipFile(cache,'x',allowZip64=True)as z:
        for k,p in sorted(included().items()):
            if eligible(k):attach(z,p,k,state)
    assert {k[8:]:v[0]for k,v in state.items()if k.startswith('website/')}==get(E/'final/website-hashes.json')
    assert root_hash({k:v[0]for k,v in state.items()if k.startswith(('src/','website/','tests/','projects/'))})==get(Y/'clean-install.json')['source_hash']
    dump(scratch/'staged.json',state)
    print('Frozen files',len(state),cache.stat().st_size,flush=True)

def seal():
    data=get(scratch/'staged.json')
    dest=DEST/NAME
    assert not dest.exists()
    candidate=scratch/'candidate-stage.zip'
    import shutil
    shutil.copyfile(cache,candidate)
    paths=included()
    assert {k for k in paths if eligible(k)}==set(data)
    with zipfile.ZipFile(candidate,'a',allowZip64=True)as z:
        for k,p in sorted(paths.items()):
            if k not in data and k!='EVIDENCE_INDEX.csv':attach(z,p,k,data)
        index='EVIDENCE_INDEX.csv'
        table(R/index,[dict(path=k,sha256=t[0],bytes=t[1],classification='historical'if k.startswith(('evidence/prior','evidence/rc4/','evidence/release7/interim/'))else 'see evidence/README.md and gate register')for k,t in sorted(data.items())if k.startswith('evidence/')])
        attach(z,R/index,index,data)
        save(R/manifest,''.join(t[0]+'  '+k+'\n'for k,t in sorted(data.items())))
        z.write(R/manifest,manifest)
    print('Archive complete',len(data),candidate.stat().st_size,flush=True)
    with contextlib.ExitStack() as cleanup:
        record=verify(candidate,False,cleanup)
        assert not dest.exists()
        dest.parent.mkdir(exist_ok=True,parents=True)
        candidate.rename(dest)
        assert digest(dest)==record['zip_sha256']
        dump(scratch/'verification-final.json',record)
        print('DELIVERED',record['zip_sha256'],record['bytes'],flush=True)
if __name__=='__main__':
    assert not sys.flags.optimize
    if sys.argv[1]=='begin':begin()
    elif sys.argv[1]=='seal':seal()
    else:raise ValueError('begin or seal')
