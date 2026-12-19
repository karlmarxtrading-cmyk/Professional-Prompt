"""Make and test a minimal private implementation ZIP before assembling the full evidence archive."""
from common import *
import tempfile,zipfile
from package import verify,manifest
def freeze():
    started=now()
    with tempfile.TemporaryDirectory(dir=R.parent,prefix='trial7-')as folder:
        target=Path(folder)/'implementation.zip'
        hashes={}
        with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_STORED)as z:
            for name in ['src','tests','website','projects','qa']:
                for f in (R/name).rglob('*'):
                    if not f.is_file()or f.suffix=='.pyc'or '__pycache__'in f.parts:continue
                    k=f.relative_to(R).as_posix()
                    data=f.read_bytes()
                    hashes[k]=sha(data)
                    z.writestr(k,data)
            k='evidence/final/website-hashes.json'
            data=(R/k).read_bytes()
            hashes[k]=sha(data)
            z.writestr(k,data)
            idx='EVIDENCE_INDEX.csv'
            data=('path,sha256\n'+k+','+hashes[k]+'\n').encode()
            hashes[idx]=sha(data)
            z.writestr(idx,data)
            z.writestr(manifest,''.join(hashes[k]+'  '+k+'\n'for k in sorted(hashes)))
        print('Implementation archive created',len(hashes),flush=True)
        receipt=verify(target,trial=True)
        assert receipt['rebuild_hash']==stamp() and receipt['crc']=='OK'
        receipt.update(snapshot_started=started,purpose='Implementation, build scripts and automated tests. Final archive includes private reports and has its own mandatory verification after sealing.')
        dump(Y/'clean-install.json',receipt)
        print('Trial OK',receipt['zip_sha256'],receipt['rebuild_files'],len(receipt['smoke']['visited']))
if __name__=='__main__':
    freeze()
