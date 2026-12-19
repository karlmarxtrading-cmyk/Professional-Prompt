"""Prepare the boundary between automated QA, editorial judgment and missing approvals."""
from common import *
from collections import Counter
X=E/'release7'
F=E/'final'
B=E/'revision'
O=E/'prior-revision'
ver=stamp()
utc=now()
def current(path):
    obj=get(path)
    assert obj['website_sha256']==ver and not obj.get('errors'),path
    return obj
run=current(X/'execution.json')
assert get(X/'intake.json')['hashes']==8122
assert len(rows(X/'contract.csv'))==100
info=current(F/'build_identity.json')
for item in rows(Y/'verified-results.csv'):
    assert item['website_sha256']==ver and item['artifact_sha256']==digest(R/item['artifact'])
owner=D/'curriculum/OWNER_RELEASE_REQUEST.txt'
assert digest(owner)==get(Y/'baseline.json')['request_sha256']
authority=next((i for i,t in enumerate(read(owner).splitlines(),1) if 'Tiga gerbang kuantitas lama harus dicatat' in t),None)
assert authority and 'SUPERSEDED BY PRODUCT OWNER DECISION'in read(owner)
tally=Counter(r['id'][:3]for r in rows(Y/'retained-work-orders.csv'))
assert tally=={'IMG':122,'VID':16,'CMP':21}
table(X/'owner-decisions.csv',[dict(id=k,former_target=n,actual_local=tally[p],status='SUPERSEDED BY PRODUCT OWNER DECISION',evidence='src/curriculum/OWNER_RELEASE_REQUEST.txt',line=authority,request_sha256=digest(owner),reviewed=utc,website_sha256=ver)for k,p,n in [('NEW-MED01','IMG',200),('NEW-MED02','VID',50),('NEW-PED03','CMP',50)]])
active=current(Y/'environment.json')
operation=current(X/'operational.json')
scope=current(F/'recovery/release-rights.json')
media=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
assert scope['resolved_local_evidence']==902 and not scope['public_authorized']
assert len(media)==902 and all(t['website_sha256']==ver and t['public_authorization']=='WITHHELD' and t['reference_sha256'] and t['basis'] and t['voice_check']and t['music_check']and t['likeness_check']for t in media)
assert {x['path']:x['sha256']for x in media}=={x['path']:x['sha256']for x in rows(O/'MEDIA_RIGHTS_REGISTER.csv')}
assert {x['path']:x['sha256']for x in media}=={x['path']:x['sha256']for x in rows(F/'media-rights.csv')}
table(X/'media-baseline.csv',[dict(path=t['path'],sha256=t['sha256'],role=t['role'],local=t['status'],public=t['public_authorization'],permission_basis=t['basis'],limitation=t['publication_review'],proof=t['resolved_path'],reference_sha256=t['reference_sha256'],website_sha256=ver)for t in media])
dump(F/'deployment/local.json',dict(website_sha256=ver,utc=utc,domain=None,host=None,public_requests=0,publication='explicitly held by owner',environment=info['environment'],private_deliverable='website/ only',bytes=info['bytes'],files=info['files'],largest=info['largest'][0],ranges=len(operation['valid_ranges']),loopback_http=active['http'],not_found=operation['not_found'],load=active['load'],public_authorized=0,scope='Loopback HTTP only. This is not a production TLS, origin, hosting capacity or CDN test. Domain, host approval, branding, indexing and public media permissions are absent.'))
reader=get(X/'reader-events.json')
notes=dict(website_sha256=ver,review_utc=utc,pilot_website=reader['website_sha256'],pilot_start=reader['started'],pilot_end=reader['ended'],pilot_events=len(reader['events']),source='release7/reader-events.json',available='Windows Narrator installed. NVDA not found in checked locations.',attempts=['Chrome control lost the window binding. No announcement recorded.','Native application control for Edge timed out. No reading session was established.','Native Narrator launch returned an expired continuation. No running reader or speech evidence was confirmed.','A headed local browser recorded control and focus events in the pilot. Those are browser events, not spoken output.'],speech_capture=None,actual_reader_test=False,status='BLOCKED',required='Manual keyboard and screen-reader session, device and versions, actual heard output and retest on this build. See HUMAN_VALIDATION.md.')
dump(X/'reader-attempts.json',notes)
checks=current(B/'checks.json')
positions=current(B/'navigation.json')
ex=current(X/'fieldwork.json')
key=current(F/'parity/keyboard.json')['states']
touch=current(F/'parity/touch.json')['states']
audits=get(E/'browser/axe.json')['measurements']['axe']
violations=[z for a in audits for z in a[-1]['violations']]
assert not violations and not checks['axe']and not any(a[-1]for a in ex['checks'])
portfolio=current(F/'closure/portfolio-qa.json')
assert not any(item['violations']for item in portfolio['axe'])
dump(F/'accessibility.json',dict(website_sha256=ver,review=utc,technical='automated observations within documented scope',axe_cases=len(audits),violations=violations,incomplete=sum(bool(a[-1]['incomplete']) for a in audits),portfolio_axe=len(portfolio['axe']),fieldwork_axe=len(ex['checks']),masterclass_axe=current(Y/'readability.json')['counts']['axe'],states=len(key),reachable=sum(s['reached']for s in key),tab_order=sum(s['count']for s in key),touch=len(touch),current_controls=sum(r['total']for r in active['ax']),atlas_states=len(checks['states']),atlas_language=len(positions['states']),new_states=len(ex['tests']),new_switches=len(ex['changes']),new_script_disabled=len(ex['without_js']),manual_reader='BLOCKED',reader=notes,scope='Zero serious or critical violations in reported axe samples. Incomplete automated rules remain distinct from passes. See browser/contrast-zoom.json and manual validation protocol.'))
language=rows(F/'translation-review.csv')
assert len(language)==1772 and len(set(t['content'] for t in language))==886
parity=current(F/'parity/counts.json')
assert parity['records']==444 and not parity['intent_differences']and not parity['variable_differences']
work=[]
for row in get(D/'curriculum/fieldwork.json'):
    values={}
    for lang in ('id','en'):
        href=routes[row['target']][lang]
        assert row['key'] in read(W/href)
        values.update({lang+'_path':href+'#'+row['key'],lang+'_title':row[lang][0],lang+'_question':row[lang][1],lang+'_answer':row[lang][2]})
    work.append(dict(key=row['key'],module=row['target'],credit=row['credit'],**values,ai_review='paired editorial and rendered text, exact source references',independent_human='NOT RUN',website_sha256=ver))
assert len(work)==47
table(X/'fieldwork-language.csv',work)
visual=get(Y/'visual.json')
pairs=visual['pairs']
assert len(pairs)==28
reviewed=[(r['k'],r['width'],r['lang'],r['theme'],r['diff'])for r in pairs if r['diff']]
save(X/'visual-review.md',f"""# Rubrik tampilan kandidat

Penelaah internal Codex AI pada {utc}. Build {ver}.

- Merek dan tipografi dipertahankan. Hash logo serta berkas font sesuai daftar aset. Kontrol tema tetap berada di header. Fokus terlihat pada tindakan di tangkapan desktop gelap.
- Lebar 320 piksel, Indonesia, gelap. Kasus impor json menampilkan tindakan dan jawaban dalam satu kolom. Penanda buka tunggal, atribusi dan kasus berikutnya terbaca. Judul bagian di atas daerah gulir tidak dijadikan bukti keterbacaan.
- Lebar 390 piksel, Inggris, terang. Pertanyaan tentang spasi akhir dapat dibuka sendiri. Nama kontrol dan alasan tidak saling menumpuk.
- Lebar 768 piksel, Indonesia, terang, dan 1.366 piksel, Inggris, gelap. Kasus kontinuitas video menampilkan bukti yang harus dicari dan atribusi sebelum tindakan penyelesaian. Tombol lanjut dan unduh terpisah.
- Perbandingan otomatis {('pada kandidat ini' if visual['website_sha256']==ver else 'historis saja, tidak dipakai sebagai bukti terkini')} mencakup 28 pasangan historis pada 390, 768 serta 1.366 piksel. Perbedaan piksel di atas toleransi empat per kanal tercatat untuk {len(reviewed)} pasangan. Rincian memakai nama rute, lebar, bahasa, tema, lalu jumlah piksel.
  
{json.dumps(reviewed,ensure_ascii=False)}

Lihat exercise-*.png dan ../release/visual.json. Tinjauan internal ini membatasi kesimpulan pada ukuran sampel dan berkas yang ditinjau. Penerimaan visual pemilik dan pengujian pada perangkat fisik belum direkam.
""")
print('Reviewed',len(language),len(work),'visual differences',reviewed,'Axe cases',len(audits))
