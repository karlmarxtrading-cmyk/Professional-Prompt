"""Revalidate six original archive containers and every non-directory member, without extracting."""
from common import *
import zipfile
from pathlib import PurePosixPath
base=Path(sys.argv[1])
B=E/'revision'; outcomes=[]
known=rows(B/'members.csv')
for entry in rows(R/'tests/locks/ARCHIVE_INVENTORY.csv'):
    source=entry['source_id']
    path=base/(source+'.zip')
    expected={r['path']:r['sha256']for r in known if r['corpus']==source}
    assert digest(path)==entry['sha256']and path.stat().st_size==int(entry['zip_bytes'])
    with zipfile.ZipFile(path)as z:
        actual={};size=0
        for x in z.infolist():
            key=x.filename
            p=PurePosixPath(key)
            assert not p.is_absolute() and '..'not in p.parts and '\\'not in key and ':'not in key
            assert (x.external_attr>>16)&0o170000!=0o120000
            if x.is_dir():continue
            assert key not in actual and key in expected and str(p)==key
            actual[key]=sha(z.read(x))
            size+=x.file_size
        assert len(actual)==len({n.casefold()for n in actual})==int(entry['file_count'])
        assert actual==expected and size==int(entry['uncompressed_bytes'])
        outcomes.append(dict(corpus=source,name=entry['archive'],sha256=entry['sha256'],bytes=size,crc_and_hash=len(actual),contents=root_hash(actual)))
assert len(outcomes)==6 and sum(q['crc_and_hash']for q in outcomes)==5560
dump(B/'archives.json',dict(utc=now(),website_sha256=stamp(),archives=outcomes))
print([(r['corpus'],r['crc_and_hash'])for r in outcomes])
