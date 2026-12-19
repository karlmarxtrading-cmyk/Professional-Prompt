"""Restore a byte-identical private source ZIP using the documented pack format. Use classic zlib."""
from pathlib import Path as P
import sys,zipfile,hashlib,io,zlib
source=P(sys.argv[1])
destination=P(sys.argv[2])
sums={f:h for h,f in (l.split('  ',1) for l in (source/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines())}
sha=lambda b:hashlib.sha256(b).hexdigest()
sums['SHA256SUMS.txt']=sha((source/'SHA256SUMS.txt').read_bytes())
assert len(sums)==1804
buffer=io.BytesIO()
with zipfile.ZipFile(buffer,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
 for f,expected in sorted(sums.items()):
  fp=(source/f).resolve()
  assert fp.is_relative_to(source.resolve())
  payload=fp.read_bytes()
  assert sha(payload)==expected
  i=zipfile.ZipInfo(f,(2026,12,13,0,0,0));i.create_system=3;i.external_attr=0o100644<<16
  z.writestr(i,payload,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
body=buffer.getvalue();print(zlib.ZLIB_RUNTIME_VERSION,len(sums),len(body),sha(body))
assert sha(body)=='469e8513505c8eab012fd48fa5005b5e64d95b066ba28e04e011fcdf93d1ca09'
destination.write_bytes(body)
