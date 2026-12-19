"""Read-only verification of the four legacy inputs. No network calls or code execution."""
from validate import *
import struct
source=R/'evidence/source'
targets={l.split('  ',1)[1].split('/')[-1]:l.split('  ',1)[0] for l in (source/'INPUT_SHA256.txt').read_text().splitlines()}
premium,book,catalog,gen=map(P,sys.argv[1:5])
commit='6c5d8151a43316342ff515605b2083b3a0118851'
origin='https://codeload.github.com/GoogleCloudPlatform/genmedia-creative-studio/zip/'+commit
wanted='genmedia-creative-studio-main/'
expected={r['member_path']:r for r in rows(A/'ALL_FILES_SHA256_AND_TRIAGE.csv')if r['source_id']=='GEN'}
zdir=E/'recovery';zdir.mkdir(exist_ok=True)
def original_stream(p):
 # GitHub names the wrapper directory after the requested ref. Preserve every
 # compressed payload, timestamp, mode, comment and CRC. Change only the prefix
 # in local and central names, their lengths, and the resulting ZIP offsets.
 src=p.read_bytes();out=io.BytesIO();listing=[]
 with zipfile.ZipFile(io.BytesIO(src))as z:
  root=z.namelist()[0]
  assert root in ('genmedia-creative-studio-'+commit+'/',wanted) and z.comment.decode()==commit
  assert z.testzip() is None and len(z.infolist())==1723
  offsets={};pos=z.start_dir
  for a in z.infolist():
   assert a.filename.startswith(root) and a.flag_bits==0
   before=a.filename.encode();after=(wanted+a.filename[len(root):]).encode()
   if not a.is_dir():
    row=expected[after.decode()];actual=sha(z.read(a))
    assert actual==row['sha256'] and a.file_size==int(row['bytes']) and a.CRC==int(row['crc32'],16)
    listing.append(dict(name=after.decode(),sha256=actual,uncompressed=a.file_size,compressed=a.compress_size,crc32=row['crc32']))
   start=a.header_offset;offsets[start]=out.tell()
   assert src[start:start+4]==b'PK\x03\x04' and src[start+30:start+30+len(before)]==before
   size=struct.unpack_from('<H',src,start+28)[0]
   out.write(src[start:start+26]+struct.pack('<H',len(after))+src[start+28:start+30]+after)
   tail=start+30+len(before);out.write(src[tail:tail+size+a.compress_size])
  end_data=out.tell()
  for a in z.infolist():
   initial=src[pos:pos+46];assert initial.startswith(b'PK\x01\x02')
   n,x,c=struct.unpack_from('<HHH',initial,28);before=src[pos+46:pos+46+n]
   assert before==a.filename.encode() and struct.unpack_from('<I',initial,42)[0]==a.header_offset
   after=(wanted+a.filename[len(root):]).encode()
   out.write(initial[:28]+struct.pack('<H',len(after))+initial[30:42]+struct.pack('<I',offsets[a.header_offset])+after+src[pos+46+n:pos+46+n+x+c])
   pos+=46+n+x+c
  assert src[pos:pos+4]==b'PK\x05\x06'
  out.write(src[pos:pos+12]+struct.pack('<II',out.tell()-end_data,end_data)+src[pos+20:])
 assert len(listing)==len(expected)==1410
 table(zdir/'source-comparison.csv',listing)
 assert len(out.getvalue())==155296224
 with zipfile.ZipFile(out)as old:assert old.testzip() is None and old.comment.decode()==commit
 return out.getvalue(),root
result,root=original_stream(gen)
if len(sys.argv)==6:P(sys.argv[5]).write_bytes(result)
actual=[(premium,premium.read_bytes()),(book,book.read_bytes()),(catalog,catalog.read_bytes()),(gen,result)]
final=[]
for (p,contents),name in zip(actual,['JAGO_PROMPT_PREMIUM_BILINGUAL_RELEASE.zip','LES AI -1(2).html','PERPUS PROMPT(1).html','genmedia-creative-studio-main(2).zip']):
 method='Direct file bytes' if p!=gen or root==wanted else 'Verified reconstruction from public commit ZIP with branch wrapper restored'
 line=dict(input=name,source_filename=p.name,source_sha256=digest(p),method=method,checked_size=len(contents),expected=targets[name],observed=sha(contents),matched=sha(contents)==targets[name])
 if name.endswith('.zip'):
  with zipfile.ZipFile(io.BytesIO(contents))as z:
   assert z.testzip() is None
   line.update(crc='OK',members=sum(not v.is_dir()for v in z.infolist()))
 print(name,line['matched'],line['observed']);final.append(line)
assert len(final)==len(targets)==4 and all(r['matched']for r in final)
assert next(r['sha256']for r in rows(A/'ARCHIVE_INVENTORY.csv') if r['source_id']=='GEN')==sha(result)
dump(zdir/'verified-legacy.json',dict(verified=now,source_manifest=digest(source/'INPUT_SHA256.txt'),files=final,commit=commit,official_download=origin,root_replacement=[root,wanted],verified_member_rows=1410,method='Compare complete byte streams with the historical hashes, then compare uncompressed member contents and CRCs with the archive ledger. No input file is changed or supplied for publication.'))
