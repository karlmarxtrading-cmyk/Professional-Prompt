from pathlib import Path, PurePosixPath
from zipfile import ZipFile
import stat,sys,shutil
def unpack(src,dst):
    base=Path(dst).resolve()
    with ZipFile(src) as z:
        seen=set()
        if len(z.infolist())>20000 or sum(i.file_size for i in z.infolist())>2_000_000_000: raise ValueError('archive exceeds reviewed size limit')
        for i in z.infolist():
            p=PurePosixPath(i.filename)
            if p.is_absolute() or '..' in p.parts or '\\' in i.filename or ':' in i.filename or stat.S_ISLNK(i.external_attr>>16) or i.flag_bits & 1 or i.file_size>500_000_000 or i.file_size>1_000_000 and i.file_size>500*i.compress_size: raise ValueError(i.filename)
            target=(base/p).resolve()
            if not target.is_relative_to(base) or target in seen: raise ValueError(i.filename)
            seen.add(target)
            if i.is_dir(): target.mkdir(parents=True,exist_ok=True)
            else:
                target.parent.mkdir(parents=True,exist_ok=True)
                with z.open(i) as a,target.open('wb') as b: shutil.copyfileobj(a,b)
if __name__=='__main__': unpack(*sys.argv[1:])
