"""Reconcile historical facts, fresh tests, and decisions. Never transform quantity failures into passes."""
from common import *
from mc_content import table_items
import release_checks
from observations import observed
from collections import Counter
ver=stamp()
release_checks.main()
X=E/"release7"
F=E/"final"
contract={r["id"]:r for r in rows(X/"contract.csv")}
assert len(contract)==100
coverage=get(F/"source-coverage.json")
B=E/'revision'
sources=get(B/'members.json')
translations=get(B/'dair.json')
incoming={r['id']:r for r in rows(E/'prior-revision/ACCEPTANCE_GATES_REGISTER.csv')}
assert len(incoming)==100
for r in rows(X/'check-results.csv'):
    assert r['website_sha256']==ver and digest(R/r['path'])==r['sha256']
def fmt(num):return format(num,',').replace(',','.')
baseline=get(Y/'baseline.json')
firm=get(Y/'integrity.json')
old=rows(H/'gate-results.csv')
rows_ok=rows(Y/'verified-results.csv')
assert len(rows_ok)==36 and len(old)==100
for item in rows_ok:
    assert item['website_sha256']==ver and item['artifact_sha256']==digest(R/item['artifact'])
clean=get(Y/'clean-install.json')
assert clean['crc']=='OK' and clean['rebuild_hash']==ver==firm['website_sha256'] and len(clean['smoke']['visited'])==58
reports=get(Y/'direct-checks.json')
proof=get(Y/'source-proof.json')
assert proof['current_file_decisions']['OPEN']==2225 and proof['localized']['OPEN']==9033
assert len(rows(Y/'retained-work-orders.csv'))==159
sup='SUPERSEDED BY PRODUCT OWNER DECISION'
removed={'NEW-MED01','NEW-MED02','NEW-PED03'}
block={
'MED03':'Seluruh 902 berkas diperiksa ulang untuk penggunaan lokal. Paket publik ditahan seluruhnya sampai izin per aset dinyatakan jelas.',
'NEW-MED04':'Bukti sumber lokal untuk 902 baris. Diperlukan persetujuan merek dan tinjauan terpisah atas atribusi, suara, sosok dan hak komersial.',
'NEW-I18N01':'886 pasang rute diverifikasi. Tinjauan internal mencakup struktur 20 bab, komponen, istilah, gerbang, jawaban dan latihan. Persetujuan makna oleh editor bilingual independen belum ada.',
'NEW-A11Y01':'Uji keyboard, fokus, tampilan, AX, cetak, kontras dan axe lulus pada sampel yang dicatat. Percobaan Windows Narrator belum menghasilkan bukti ucapan. Pengujian manual tetap diperlukan.',
}
for i,reason in enumerate(['Belum ada domain, host atau persetujuan penerapan. Pemilik mengizinkan pekerjaan lokal saja.','Penerbitan merek, izin aset dan pengindeksan belum disetujui. Profil lokal menolak pengindeksan.','HTTPS, MIME, cache, 404 dan Range pada domain publik belum dapat diuji. Bukti hanya untuk loopback.'],1):
    for prefix in ('','NEW-'):block[prefix+'PUB0'+str(i)]=reason
assert {r['id']for r in old if r['status']=='FAIL'}==removed
assert {r['id']for r in old if r['status']=='BLOCKED'}==set(block)|{'NEW-SRC02','NEW-SRC04'}
# Each group below links to additional evidence beyond direct assertions keyed by gate ID.
groups={}
def group(keys,description,paths):
    for k in keys.split():
        assert k not in groups,k
        groups[k]=(description,paths.split())
group('SRC01 SRC02 SRC03 SRC04 SRC05 SRC06 SRC07 SRC08 SRC09 NEW-SRC01 NEW-SRC02 NEW-SRC03 NEW-SRC04 NEW-SRC05 NEW-SRC06 NEW-SRC07',
      'Hash sumber diperiksa ulang. Peta keputusan spesifik sebelumnya tetap berlaku untuk masukan identik. Periksa rekonsiliasi, hasil modul dan cakupan yang dikecualikan.',
      'final/source-coverage.json final/source-member-ledger.csv final/semantic-unit-ledger.csv release7/brief-check.csv final/teaching/results.json final/recovery/decisions.json')
group('VIS01 VIS02 VIS03 VIS04 VIS05 VIS06 NEW-DES01 NEW-DES02 NEW-UX01',
      'Rubrik visual internal dan perbandingan dengan RC4. Rute terkait diperiksa pada dua bahasa, tema terang dan gelap. Lihat sampel dan batasan dalam laporan UI.',
      'release7/visual-review.md release/visual.json release/readability.json browser/layout.json release/journeys.json')
group('LOC01 LOC02 LOC03 LOC04 LOC05 LOC06 NEW-I18N01 NEW-I18N02',
      'Rute dua bahasa, kode sumber, istilah, variabel, soal dan isi unduhan. Pemeriksaan editorial internal.',
      'final/translation-review.csv final/parity/counts.json release/course.csv release/interactions.json browser/copy-integrity.json')
group('FUN01 FUN02 FUN03 FUN04 FUN05 FUN06 FUN07 FUN08 FUN09 FUN10 FUN11 FUN12 FUN13 FUN14 FUN15 NEW-UX02 NEW-UX03 NEW-UX04',
      'Uji interaksi langsung, jalur galat dan pemulihan. Kontrol baru dicakup uji kursus tersendiri.',
      'browser/interaction.json browser/journeys.json release/interactions.json final/parity/actions.json final/closure/portfolio-qa.json')
group('A11Y01 A11Y02 A11Y03 A11Y04 A11Y05 A11Y06 NEW-A11Y01 NEW-A11Y02',
      'Pelacakan Tab, kontras, zoom, cetak, nama aksesibel, kendali media dan interaksi sentuh. Cakupan terbatas pada alat dan ukuran yang diuji.',
      'final/accessibility.json browser/axe.json browser/contrast-zoom.json final/parity/keyboard.json final/parity/touch.json final/recovery/accessible.json final/rc4/accessibility.json release/environment.json release/readability.json')
group('ENG01 ENG02 ENG03 ENG04 ENG09 ENG10 NEW-TECH01 NEW-TECH03 NEW-SEC01 NEW-BASE01 NEW-BASE02 NEW-BASE03',
      'Semua rute lama dan 26.684 ID elemen dipertahankan. Pemeriksaan hasil build, pemisahan berkas, kode, CSP, navigasi dan respons lokal.',
      'release7/nonreg.json release7/gen/security/static-final.json release/integrity.json static-results.json final/baseline-regression.json release/environment.json release/journeys.json')
group('ENG05 NEW-PERF01 NEW-PERF02',
      'Tiga putaran beranda dengan pembatasan sumber daya dan pengamatan pemuatan media. Bandingkan dengan pengukuran berpasangan tanpa pembatasan.',
      'browser/performance.json final/performance/requests.json release/performance-after.json release7/atlas.json')
group('ENG06 ENG07 ENG08 NEW-TECH02',
      'Tiga mesin browser. Uji situs dan program baru dijalankan terpisah, termasuk dua ukuran layar dan dua bahasa.',
      'browser/engines.json final/browser/extras.json release/engines.json')
group('ENG11 NEW-TECH04',
      'Ekstraksi, CRC, hash semua anggota, build bersih dan smoke atas kandidat. Prosedur rilis mengulangnya pada ZIP akhir sebelum nama final diberikan.',
      'release/clean-install.json release/verified-results.csv release/rc4-evidence.csv')
group('MED01 MED02 MED03 MED04 NEW-MED03 NEW-MED04 NEW-MED05',
      'Bukti lokal per aset, identitas berkas, label sumber, pemeriksaan materi dan pemutaran pada build yang diuji.',
      'release7/operational.json final/recovery/release-rights.csv final/rc4/offline-check.json final/curated-browser/video.json final/final-review/normal-playback.json final/rc4/normal-playback.json release/retained-work-orders.csv')
group('NEW-CODE01 NEW-CODE02 NEW-PED01 NEW-PED02',
      'Modul, contoh, respons, proyek dan laboratorium diuji ulang dengan data RC4 yang dipertahankan.',
      'final/tests/projects.json final/tests/legacy-models.json final/browser/labs.json final/browser/demos.json final/teaching/results.json final/learners/results.json release/module-integrity.csv release7/fieldwork.json release7/concept-application.csv')
group('PUB01 PUB02 PUB03 NEW-PUB01 NEW-PUB02 NEW-PUB03','Persetujuan dan verifikasi eksternal diperlukan.','final/deployment/local.json release/environment.json final/recovery/release-rights.json')
for k in removed:group(k,'Keputusan pemilik mengganti kuota dengan Q01 sampai Q06. Capaian lama tetap tercatat.','release/baseline.json release7/owner-decisions.csv release/retained-work-orders.csv')
assert len(groups)==100
def attach(keys,paths):
    for k in keys.split():
        why,base=groups[k]
        groups[k]=(why,base+['revision/'+p for p in paths.split()])
attach('NEW-SRC01 NEW-SRC02 NEW-SRC03 NEW-SRC04 NEW-SRC05 NEW-SRC06 NEW-SRC07','archives.json spans.json members.json members.csv')
attach('NEW-SRC02','spans-verified.csv syntax.json guide-cells.csv genmedia.csv')
attach('NEW-SRC03','genmedia.csv checkpoints.csv checks.json')
attach('NEW-SRC04','dair-pages.csv lecture.csv')
attach('NEW-A11Y01 NEW-I18N01 NEW-PED01 NEW-PED02 NEW-UX02 NEW-UX03 FUN01 LOC01 NEW-BASE03','navigation.json checks.json checkpoints.csv')
attach('MED01 MED02 NEW-MED03 NEW-MED05','frames.json ffprobe.csv')
def link(keys,files):
    for k in keys.split():
        why,base=groups[k]
        groups[k]=(why,base+files.split())
link('NEW-SRC02 NEW-SRC03 NEW-SRC04','release7/member-closure.csv release7/gen/review.csv release7/gen/anchors.csv release7/daira/review.csv release7/dairb/review.csv release7/concept-application.csv')
link('NEW-SRC02 NEW-SRC04','final/locale-review.csv final/locale-positions.csv release7/dairb/english.csv release7/dairb/comparison.csv release7/daira/alignment.csv')
link('NEW-BASE01 NEW-BASE02 NEW-TECH04 MED03 NEW-MED04 ENG11','release7/nonreg.json')
link('NEW-UX03 NEW-SEC01 NEW-CODE02 ENG03 ENG04 FUN06 FUN08 FUN09 FUN11','release7/gen/security/after.json release7/gen/security/static-final.json release7/VC04.patch')
link('PUB01 PUB02 PUB03 NEW-PUB01 NEW-PUB02 NEW-PUB03 ENG09 NEW-TECH03 NEW-MED05','release7/operational.json')
link('NEW-I18N01 NEW-A11Y01 NEW-UX02 NEW-UX03 NEW-TECH02','release7/fieldwork.json')
link('NEW-A11Y01','release7/reader-attempts.json')
link('NEW-I18N02','final/parity/counts.json final/browser/copy.json')
assert incoming.keys()==contract.keys()==groups.keys()
assert {k for k,v in incoming.items()if v['status']=='BLOCKED'}==set(block)|{'NEW-SRC02','NEW-SRC04'}
assert {k for k,v in incoming.items()if v['status']==sup}==removed
assert Counter(q['status']for q in incoming.values())=={'PASS':85,'BLOCKED':12,sup:3}
assert all(v['status']=='PASS' and v['id'] not in block for v in incoming.values()if v['status']=='PASS')
details=observed(firm,coverage)
direct=collections.defaultdict(list)
for key,items in get(E/'static-results.json')['results'].items():
    assert all(r['pass']for r in items)
    direct[key].append(f'{len(items)} pemeriksaan statis lulus')
for name in ['axe','contrast-zoom','engines','layout','copy-integrity','journeys','interaction','performance']:
    current=get(E/'browser'/(name+'.json'))
    assert all(t['pass']for t in current['checks'])
    for key,n in Counter(t['gate']for t in current['checks']).items():
        direct[key].append(f'{name} {n} lulus')
register=[]
timestamp=now()
build=get(F/'build_identity.json')
assert build['website_sha256']==ver==build['clean_sha256']
for item in old:
    k=item['id']
    method,paths=groups[k]
    assert item['expected']==contract[k]['criterion']==incoming[k]['requirement'],k
    assert k in details or k in block or direct[k],k
    found=block.get(k,details.get(k,''))
    if direct[k]:found=(' • '.join(direct[k])+'. '+found).strip()
    # Superseded is a written decision, never a technical pass. Local checks alone cannot clear external evidence.
    if k in removed:state=sup
    elif k in block:state='BLOCKED'
    else:
        assert found and paths and (direct[k] or k in details)
        state='PASS'
    paths=sorted(set(reports.get(k,[])+['evidence/'+p for p in paths]+['evidence/release7/execution.json','evidence/release7/check-results.csv','evidence/release/verified-results.csv']))
    assert all((R/p).is_file() for p in paths),[p for p in paths if not(R/p).is_file()]
    register.append(dict(id=k,group=item['class'],requirement=item['expected'],status_RC4=item['status'],status_previous=incoming[k]['status'],status=state,assessment=found,expected=contract[k]['criterion'],required_evidence=contract[k]['evidence'],method=method+' Lihat perintah aktual dalam execution.json dan pemeriksaan pada qa/evaluate.py, qa/release_checks.py dan qa/registers.py.',environment=build['environment']+' · loopback · Python '+build['python'].split()[0]+' · Node '+build['node'],reviewed_utc=timestamp,evidence=' | '.join(paths),historic_record='evidence/prior-revision/ACCEPTANCE_GATES_REGISTER.csv#'+k,scope='local, internal review',reviewer='Codex AI',website_sha256=ver))
assert len(register)==len(set(r['id'] for r in register))==100
assert not [r for r in register if r['status_previous']=='PASS'and r['status']!='PASS']
table(F/'gate-results.csv',register)
dump(F/'gate-results.json',register)
table(F/'blockers.csv',[t for t in register if t['status']=='BLOCKED'])
table(R/'ACCEPTANCE_GATES_REGISTER.csv',register)
quality=[
 ('Q01','Relevansi media terhadap tujuan belajar','PASS','159 kontrak dengan rute bilingual, 40 modul dan penjelasan yang ditautkan ke bukti. Tinjauan internal menggunakan materi RC4 tanpa perubahan aset.','evidence/release/retained-work-orders.csv'),
 ('Q02','Media dapat ditampilkan atau diputar','PASS','Koleksi gambar, poster, suara, 88 video tanpa suara dan dua rekaman demonstrasi. Uji beban bersamaan serta hasil pemutaran ulang dicatat terpisah.','QA_REPORT.md'),
 ('Q03','Dasar penggunaan seluruh media untuk publikasi','BLOCKED','Bukti sumber tersedia untuk studi lokal. Otorisasi penerbitan tetap ditahan per berkas. Tidak ada keluaran publik.','MEDIA_RIGHTS_REGISTER.csv'),
 ('Q04','Setiap contoh menyediakan analisis dan penerapan yang relevan','PASS','Contoh RC4 dipertahankan dengan kajian dan latihan sebelumnya. 21 latihan Atlas dan bab Masterclass mengaitkan contoh dengan kriteria dan keputusan yang dapat diuji. Penilaian internal.','CURRICULUM_REVIEW.md'),
 ('Q05','Keaslian, simulasi berlabel dan tidak ada duplikasi pengisi','PASS','Hash piksel dan riwayat tinjauan kemiripan dipertahankan. Dua pasang teks takarir sama digunakan untuk dua rekaman setara. Tidak menambah hitungan.','evidence/release/integrity.json'),
 ('Q06','Tidak menjanjikan keluaran media yang tidak tersedia','PASS','Rute materi yang dipertahankan dapat dibuka. Kursus baru menggunakan data latihan dan blok terunduh. Tidak ada janji generasi langsung.','evidence/release/journeys.json'),
 ('Q07','Masterclass ID dan EN beserta 20 bab, 50 gerbang, 20 soal dan 31 istilah','PASS','Dua sumber terstruktur diperiksa terhadap hasil build. Persetujuan editorial independen dilacak pada NEW-I18N01.','evidence/release/course.csv'),
 ('Q08','Navigasi, latihan, evaluasi, ekspor dan pemulihan berfungsi','PASS','336 pemeriksaan Atlas, 42 perpindahan bahasa, 80 kunjungan bab interaktif, 96 uji salin serta unduh dan validasi status saat penyimpanan dibatasi.','evidence/release/interactions.json')]
table(R/'QUALITY_GATES.csv',[dict(id=k,requirement=n,status=v,observation=o,evidence=p,website_sha256=ver)for k,n,v,o,p in quality])
# G01..G50 stay separate from the project inventory and the in-class example.
matrix="""BLOCKED|NEW-SRC02 NEW-SRC04 NEW-I18N01 NEW-MED04 NEW-A11Y01|REQUIREMENT_TRACEABILITY_MATRIX.csv|Persyaratan lokal ditelusuri. Audit isi sumber selesai. Validasi manusia dan keputusan hak publik masih ditahan.
PASS|ENG04 NEW-SEC01|evidence/release/integrity.json|Perubahan terbatas pada generator, materi, pencarian dan komponen kursus. Pemeriksaan sintaks semua skrip runtime.
PASS|ENG01 NEW-TECH01|README_DEPLOY.md|Pemisahan pembangun, data, tampilan, progres peramban dan paket statis.
PASS|ENG04 NEW-CODE02|evidence/final/baseline-regression.json|Validasi generator, sintaks JavaScript dan uji perilaku pada cabang galat.
BLOCKED|ENG04 NEW-TECH01|ENGINEERING.md|Inventaris lokal diperiksa. Belum ada bukti pemeriksaan advisori kerentanan terkini terhadap perangkat QA dan host.
PASS|FUN01 FUN12 FUN13|evidence/release/interactions.json|Navigasi, latihan, pencarian, ekspor dan pemulihan.
PASS|FUN12 NEW-CODE02|evidence/final/tests/legacy-models.json|Model lokal dan batas masukan. Pengurai kurikulum juga memverifikasi struktur dua bahasa.
PASS|FUN09 NEW-PED02|evidence/final/browser/labs.json|Integrasi materi, state dan kontrol pada halaman hasil build.
PASS|ENG09 NEW-TECH03|evidence/release/environment.json|Server privat dan peramban mengakses berkas nyata, respons 404 dan byte Range.
PASS|NEW-UX02 NEW-UX03|evidence/release/journeys.json|Dua belas kombinasi tampilan dan perangkat lunak, dua bahasa dan tema.
PASS|NEW-BASE01 NEW-BASE02|evidence/release/integrity.json|865 pasang rute lama, 26.684 ID dan semua aset dipertahankan.
PASS|ENG11|evidence/release/clean-install.json|58 kunjungan setelah ekstraksi arsip kandidat.
PASS|NEW-UX03|evidence/release/readability.json|Uji fokus perubahan, label satu baris dan pencarian gerbang lintas bahasa.
BLOCKED|NEW-PUB02|HUMAN_VALIDATION.md|Belum ada persetujuan perwakilan peserta dan pemilik.
PASS|VIS01 VIS03 VIS05|UI_UX_REPORT.md|Rubrik internal dan sampel primer di dua tema.
BLOCKED|NEW-UX01 NEW-UX02|HUMAN_VALIDATION.md|Perjalanan otomatis berhasil. Belum ada pengamatan manusia tentang kemudahan tugas.
PASS|VIS05 NEW-DES02|evidence/release/readability.json|Uji ukuran kecil hingga desktop dan materi yang dibuka.
PASS|ENG06 ENG07 ENG08 NEW-TECH02|evidence/release/engines.json|Tiga mesin aktual pada Windows, sampel peramban dan kursus.
BLOCKED|NEW-TECH02|HUMAN_VALIDATION.md|Viewport dan sentuhan disimulasikan. Perangkat fisik sasaran belum diperiksa.
PASS|A11Y05|evidence/final/parity/touch.json|Ketukan dan jarak diuji pada emulasi browser. G19 melacak perangkat asli.
BLOCKED|NEW-A11Y01|evidence/release/environment.json|AX dan axe diuji. Belum ada pengguna pembaca layar.
BLOCKED|VIS02 VIS06|evidence/release/visual.json|28 pasang layar dibandingkan. Penerimaan visual independen belum direkam.
PASS|ENG02 NEW-BASE02|evidence/static-results.json|Periksa kapitalisasi, target lokal, fragmen dan berkas unduhan yang dibentuk browser.
BLOCKED|NEW-I18N01 NEW-SRC04|CURRICULUM_REVIEW.md|Kelengkapan struktur terbukti. Tinjauan makna dan persetujuan hak publik masih diperlukan.
PASS|MED01 NEW-BASE03|evidence/release/rc4-evidence.csv|Hash sumber dan hasil dicocokkan. Pengecualian privat tetap dilindungi.
PASS|LOC03 NEW-CODE01|evidence/static-results.json|Skema data prompt, kunci rute, kode gerbang dan dimensi tabel.
N/A|ENG01|ENGINEERING.md|Tidak ada basis data persisten pada server.
N/A|ENG01|ENGINEERING.md|Tidak ada API aplikasi. Permintaan file JSON statis diuji terpisah.
PASS|FUN06 FUN07 FUN08|evidence/release/interactions.json|Uji progres, nilai, preferensi dan penyimpanan ditolak.
PASS|FUN06 FUN07|evidence/release/interactions.json|Muat ulang dan pindah bahasa mempertahankan progres dalam profil yang sama.
N/A|FUN13|evidence/release/interactions.json|Tidak ada impor ulang status peserta. Ekspor satu arah diperiksa dengan parser CSV dan perbandingan byte sumber.
N/A|ENG01|ENGINEERING.md|Tidak ada akun atau proses login.
N/A|ENG01|ENGINEERING.md|Tidak ada kebijakan akses server per akun. Dynanca hanya simulasi.
N/A|ENG01|ENGINEERING.md|Preferensi lokal tanpa sesi terautentikasi.
BLOCKED|NEW-SEC01 ENG04|ENGINEERING.md|CSP, penanganan data, privasi dan respons lokal diuji. Keamanan konfigurasi host tujuan belum terverifikasi.
PASS|ENG03 NEW-BASE03|evidence/release/environment.json|Tanpa akun dan telemetri. Penyimpanan progres lokal dapat dinonaktifkan. Distribusi dibatasi.
N/A|ENG01|ENGINEERING.md|Tidak ada pembayaran, penagihan atau aktivasi paket.
PASS|FUN11|evidence/release/interactions.json|Uji input salah, daftar kosong, unduhan tanpa bukti, storage mati dan pemulihan.
PASS|FUN11 NEW-UX03|evidence/release/interactions.json|Gangguan permintaan indeks, coba lagi dan jalur baca statis. Tidak menjanjikan PWA offline.
PASS|ENG05 NEW-PERF01|PERFORMANCE_REPORT.md|Anggaran lokal beranda dan perbandingan halaman diukur ulang.
BLOCKED|NEW-PERF01|evidence/release/environment.json|Uji terbatas 180 GET lokal sampai 8 klien. Belum ada profil kapasitas target dan pengujian beban host.
PASS|NEW-PERF02|evidence/release/environment.json|Batas lokal untuk pertumbuhan heap, simpul dan listener serta permintaan video sebelum interaksi. Tidak mengukur kapasitas host.
PASS|ENG01 ENG11|evidence/release/clean-install.json|Pemulihan rilis statis dari arsip, build kedua cocok. Tidak ada pencadangan progres lokal peserta.
PASS|LOC01 PUB02|README_DEPLOY.md|Profil privat memakai noindex dan robots disallow, pasangan hreflang dan metadata. Domain belum diaktifkan.
PASS|ENG11 NEW-TECH04|evidence/release/clean-install.json|Ekstraksi bersih pada mesin yang memiliki Python dan Playwright. Tidak memerlukan instalasi paket runtime situs.
PASS|ENG01 NEW-TECH01|evidence/final/build_identity.json|3.180 berkas identik setelah build ulang.
BLOCKED|PUB01 NEW-PUB01|README_DEPLOY.md|Kontrak statis diuji pada loopback. Host dan pengaturan tujuan belum disetujui.
BLOCKED|PUB01 NEW-PUB01|README_DEPLOY.md|Pratinjau lokal berhasil. Staging yang mewakili lingkungan tujuan belum diizinkan.
DEFERRED|PUB03 NEW-PUB03|GO_HOLD.md|Ditunda oleh instruksi pemilik untuk tidak melakukan publikasi.
BLOCKED|NEW-PUB02 NEW-PUB03|GO_HOLD.md|Audit mencapai HOLD. Penerimaan final belum diberikan."""
mapping=[]
for i,line in enumerate(matrix.splitlines(),1):
    status,keys,file,note=line.split('|')
    en=table_items(10,'en')[i-1]
    local=table_items(10,'id')[i-1]
    assert en[0]==local[0]==f'G{i:02}' and all(k in groups for k in keys.split())
    mapping.append(dict(id=en[0],name=en[1],requirement_id=local[2],requirement_en=en[2],minimum_evidence=local[3],project_gates=keys,status=status,explanation=note,record=file,website_sha256=ver))
assert len(mapping)==50
table(R/'PRODUCTION_READINESS_GATES_50.csv',mapping)
trace=[]
for item in register:
    k=item['id']
    trace.append(dict(requirement=k,subject=item['requirement'],status=item['status'],mapped=' '.join(m['id'] for m in mapping if k in m['project_gates'].split())or 'PRD / project inventory',proof=item['evidence'],website_sha256=ver))
for k,n,v,o,p in quality:
    trace.append(dict(requirement=k,subject=n,status=v,mapped='PRD / final scope',proof=p,website_sha256=ver))
for ch in range(1,21):
    k=f'MC{ch:02}'
    trace.append(dict(requirement=k,subject=next(q['title']for q in rows(Y/'course.csv')if q['id']==k and q['language']=='id'),status='PASS',mapped='Q07 Q08 / G06 G10 G26',proof=' | '.join(['website/'+routes[k][l]for l in ['id','en']]+['evidence/release/interactions.json','evidence/release/course.csv']),website_sha256=ver))
for t in rows(B/'checkpoints.csv'):
    trace.append(dict(requirement='check-'+t['id'],subject=t['id_title']+' / '+t['en_title'],status='PASS',mapped='Q04 Q08 / activation and bilingual rendering',proof='evidence/revision/checkpoints.csv | evidence/revision/checks.json | evidence/revision/navigation.json',website_sha256=ver))
for item in get(D/'curriculum/fieldwork.json'):
    trace.append(dict(requirement=item['key'],subject=item['id'][0]+' / '+item['en'][0],status='PASS',mapped='NEW-PED01 / '+item['target'],proof='evidence/release7/fieldwork.json | evidence/release7/concept-application.csv',website_sha256=ver))
table(R/'REQUIREMENT_TRACEABILITY_MATRIX.csv',trace)
summary={name:dict(Counter(r['status'] for r in recs))for name,recs in [('historical',old),('project',register),('quality',rows(R/'QUALITY_GATES.csv')),('audit',mapping)]}
summary.update(utc=now(),website_sha256=ver,decision='HOLD',engineering='HOLD',product='HOLD',public_release='HOLD',not_run=0,failed=0,baseline=Counter(q['status'] for q in incoming.values()))
dump(Y/'decision.json',summary)
print(summary)
