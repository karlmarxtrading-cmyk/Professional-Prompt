"""Trace only the private scope granted in the input materials. No implicit public grants."""
from common import *
from collections import Counter
J=E/'release8';F=E/'final'
site=stamp()
source=rows(E/'candidate-history/MEDIA_RIGHTS_REGISTER.csv')
proof=rows(F/'recovery/release-rights.csv')
indexed={row['path']:row for row in proof}
assert len(source)==len(indexed)==len(proof)==902
record=[]
cache={}
operations=get(E/'release7/operational.json')
assert operations['website_sha256']==site
for item in source:
    k=item['path']
    r=indexed[k]
    path=(R/r['resolved_path']).resolve()
    assert path.is_relative_to(R) and path.is_file()
    if path not in cache:cache[path]=digest(path)
    assert cache[path]==r['reference_sha256']==item['reference_sha256'],path
    assert item['status']==r['status']=='cleared_local'
    assert item['public_authorization']==r['public_authorization']=='WITHHELD'
    assert digest(W/k)==r['sha256']==item['sha256']
    assert (W/k).stat().st_size==int(item['bytes'])
    for label in ['basis','voice_check','music_check','likeness_check','publication_review']:
        assert r[label].strip() and item[label]==r[label]
    if k.endswith(('.mp4','.wav')):assert k in operations['decoded']
    if k.endswith('.vtt'):assert k in operations['captions']
    family=r['role']
    if family=='brand':owner='Keputusan pemilik merek atas pemakaian publik dan indeks.'
    elif family=='font':owner='Sertakan teks lisensi fon dalam paket publik dan cocokkan cakupan berkas.'
    elif family in ('narration_excerpt','listening_mix','caption'):owner='Periksa sumber suara, musik, izin rekaman dan kecocokan takarir dengan keluaran yang akan diterbitkan.'
    elif family in ('screenshot','screen_recording'):owner='Konfirmasi hak proyek, antarmuka serta elemen yang terlihat pada rekaman layar.'
    else:owner='Cocokkan cakupan izin aset dengan penggunaan komersial, materi masukan, perubahan, kredit dan identitas yang terlihat.'
    record.append(dict(path=k,role=family,asset_sha256=r['sha256'],reference=r['resolved_path'],reference_sha256=cache[path],basis=r['basis'],local_scope=r['status'],publication=r['public_authorization'],review=r['publication_review'],action=owner,website_sha256=site))
table(J/'rights-trace.csv',record)
data=dict(website_sha256=site,utc=now(),matched=len(record),distinct_references=len(cache),roles=Counter(r['role'] for r in source),publication=Counter(r['publication']for r in record),scope='Local register, hashes and references. Publication is outside the authorization. No inference that all licenses are restrictive or that a license grants likeness clearance.')
dump(J/'rights.json',data)
print(data)
