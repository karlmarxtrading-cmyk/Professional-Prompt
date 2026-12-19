"""Compile release documents from verified observations. Run after registers.py."""
from common import *
import statistics,platform
from collections import Counter
X=E/'release7'
F=E/'final'
O=E/'prior-revision'
B=E/'revision'
utc=now()
site=stamp()
record=get(Y/'decision.json')
assert record['website_sha256']==site
gates={t['id']:t for t in rows(F/'gate-results.csv')}
assert list(gates.values())==get(F/'gate-results.json')==rows(R/'ACCEPTANCE_GATES_REGISTER.csv')
prior={r['id']:r for r in rows(O/'ACCEPTANCE_GATES_REGISTER.csv')}
assert prior.keys()==gates.keys()
blocking={k:t for k,t in gates.items()if t['status']=='BLOCKED'}
previous=Counter(t['status']for t in prior.values())
totals=Counter(t['status']for t in gates.values())
assert record['project']==totals
retained=sum(t['status']=='PASS'for k,t in gates.items() if prior[k]['status']=='PASS')
assert sum(totals.values())==100
sup='SUPERSEDED BY PRODUCT OWNER DECISION'
assert totals[sup]==3
status=record['project']
scope=get(F/'source-coverage.json')
nr=get(X/'nonreg.json')
fw=get(X/'fieldwork.json')
browser=get(F/'accessibility.json')
operations=get(X/'operational.json')
frames=get(B/'frames.json')
ship=get(Y/'clean-install.json')
media=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
course=get(Y/'interactions.json')
assert all(t['website_sha256']==site for t in [scope,nr,fw,browser,operations,frames,course])
commands=get(X/'execution.json')['completed_artifacts']
exposure=get(X/'gen/security/static-final.json')
deployment=get(F/'deployment/local.json')
initial=rows(X/'investigation.csv')
assert len(initial)==12 and {x['id']for x in initial}=={k for k,r in prior.items() if r['status']=='BLOCKED'}
analysis=[]
for t in initial:
    key=t['id']
    found=gates[key]
    assert t['original']==found['requirement']
    t['command']={'NEW-I18N01':'qa/nonreg7.py FINAL_REVISI.zip, tests/parity.py, qa/fieldwork_test.py, qa/records7.py','NEW-A11Y01':'tests/browser.py axe, tests/contrast-zoom.py, qa/checkpoints_test.py cross, qa/fieldwork_test.py, qa/records7.py','NEW-SRC02':'qa/spans.py raw, qa/archive_check.py recovered-inputs, qa/members.py raw, qa/source_release.py raw','NEW-SRC04':'qa/dair_review.py raw, qa/source_release.py raw'}.get(key,t['command'])
    t['proof']=found['evidence']
    t['expected']=found['expected']+' / '+found['required_evidence']
    t['actual']=found['assessment']
    t['status']=found['status']
    t['action']={'NEW-SRC02':'Telaah keputusan per berkas, uji rentang dan cek atribusi, pasangan rute serta penerapan ke 47 latihan.','NEW-SRC04':'Bandingkan dokumen Inggris dan lokal pada teks, contoh dan posisi berulang. Cocokkan penerapan dengan HTML kedua bahasa.','NEW-A11Y01':'Uji fokus, nama, kontrol dan axe. Upaya menjalankan Narrator tidak menghasilkan rekaman ucapan. Perlu sesi manual.','NEW-I18N01':'Periksa 886 pasangan, dua tautan bahasa per halaman dan teks, uji draf lintas bahasa. Editor manusia belum mengesahkan.'}.get(key,t['action'])
    if key.startswith('NEW-SRC'):t['affected']='evidence/final/source-member-ledger.csv | evidence/final/semantic-unit-ledger.csv | evidence/final/locale-review.csv | src/curriculum/fieldwork.json | src/fieldwork.py'
    if key=='NEW-A11Y01':t['affected']='src/static/css/academy.css | evidence/final/accessibility.json'
    if key=='NEW-I18N01':t['affected']='evidence/final/translation-review.csv | evidence/release7/fieldwork-language.csv | src/static/js/app.js'
    if 'PUB'in key:t['affected']='tests/serve.py | evidence/final/deployment/local.json'
    t.update(reviewer='Codex AI',utc=utc,environment=found['environment'],website_sha256=site)
    analysis.append(t)
table(X/'resolution.csv',analysis)
table(X/'changes.csv',[dict(id=k,before=prior[k]['status'],after=gates[k]['status'],changed=prior[k]['status']!=gates[k]['status'],evidence=gates[k]['evidence'],site=site) for k in gates])
assert {t['id'] for t in analysis if t['status']=='PASS'}=={'NEW-SRC02','NEW-SRC04'}
# Benchmark evidence has a separate, reproducible baseline for both Atlas routes.
samples=get(E/'browser/performance.json')['measurements']['runs']
lcp=statistics.median(s['lcp']for s in samples)
cls=statistics.median(s['cls']for s in samples)
maximum=max(s['transfer']for s in samples)
assert len(samples)==3
assert (lcp<=2500 and cls<=.1 and maximum<=600000)==(gates['ENG05']['status']=='PASS')
atlas=get(X/'atlas.json')
observations=atlas['summary']
assert atlas['website_sha256']==site and atlas['baseline']==nr['before']
body=[f"""# Performa lokal

Kandidat {site}. Sistem {atlas['system']}, Chromium {atlas['browser']}. Detail tiga kunjungan dingin terpisah ke beranda ada di evidence/browser/performance.json. LCP median {lcp:.0f} ms, CLS median {cls:.5f}, transfer maksimum {maximum:,} byte. Batas kontrak masing-masing 2.500 ms, 0,1 dan 600.000 byte. Lihat pengukuran tambahan 18 kombinasi halaman dan bahasa di evidence/release/performance-after.json.

## Atlas sebelum dan sesudah

Pembacaan innerText pada 36 kartu meminta teks berlayout saat pemuatan. Pemeriksaan akses pada sesi terpisah mencatat 36 pembacaan awal di versi lama dan nol setelah perubahan. Pencarian kini membaca textContent setelah masukan pertama yang berisi teks. Penanganan pageshow dibatasi pada pemulihan riwayat. Dua sumber daya yang tidak dipakai di Atlas, demos.css dan academy.js, tidak lagi dimuat di kedua bahasa. Seluruh 36 kartu dan 21 latihan tetap tersedia. Uji diagnostik membandingkan indeks hasil lima kueri, termasuk hasil kosong dan reset.

Untuk setiap bahasa, ukur enam rangkaian berpasangan. Urutan awal dan akhir berselang-seling. Setiap konteks baru melakukan satu kunjungan dingin dan satu kunjungan ulang pada server HTTP lokal. Lebar 390 untuk ID dan 1.366 untuk EN. Timings dalam milidetik. Pengamatan menunggu font dan 800 ms. Pengukuran CDP tiap navigasi dan semua permintaan tersedia dalam evidence/release7/atlas.json. Kunjungan ulang belum tentu dilayani cache.

| Bahasa | Kondisi | Situs | LCP | CLS | Byte | Permintaan | DOM | Skrip | Layout | Hitung gaya | Blok >50 ms |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"""]
for t in observations:
    body.append(f"| {t['language']} | {t['cache']} | {t['group']} | {t['lcp']:.0f} | {t['cls']:.4f} | {t['transfer']:.0f} | {t['requests']:.0f} | {t['elements']:.0f} | {t['ScriptDuration']*1000:.1f} | {t['LayoutDuration']*1000:.1f} | {t['RecalcStyleDuration']*1000:.1f} | {t['blocks']:.1f} |")
for lang in ('id','en'):
    a,c=[next(t for t in observations if t['language']==lang and t['cache']=='cold' and t['group']==g)for g in ('before','after')]
    body.append(f"\nPerubahan dingin {lang.upper()} menghasilkan selisih LCP {c['lcp']-a['lcp']:+.0f} ms dan transfer {c['transfer']-a['transfer']:+.0f} byte. Selisih positif berarti kenaikan.")
body.append('\\nSaat tes lain aktif, tiga pengukuran awal memberi LCP 2.800, 3.608 dan 2.520 ms, melampaui batas. Keduanya dipertahankan di evidence/release7/interim/home-under-load*.json. Pengukuran terakhir memakai parameter kontrak yang sama. Interpretasikan hasil beserta variasi beban mesin.')
body.append(f"""
Tidak ada permintaan MP4 otomatis pada sampel Atlas dan pengujian awal galeri. Pengukuran loopback dapat dipengaruhi penjadwalan CPU, sistem berkas, cache dan proses browser. Pengurangan pembacaan teks dan permintaan dapat diperiksa langsung. Pengaruh masing-masing perubahan terhadap LCP historis tidak dapat dipisahkan secara pasti.

Web root berisi {deployment['files']} berkas dengan ukuran {deployment['bytes']:,} byte. Berkas terbesar {deployment['largest'][0]} berukuran {deployment['largest'][1]:,} byte. Batas unggah, biaya dan kapasitas layanan produksi menunggu persetujuan host. Hasil lokal tidak memberi jaminan kapasitas produksi.
""")
save(R/'PERFORMANCE_REPORT.md','\n'.join(body))
dump(X/'benchmarks.json',dict(homepage_median_lcp_ms=lcp,homepage_median_cls=cls,homepage_max_bytes=maximum,website_sha256=site,atlas_cold=[r for r in observations if r['cache']=='cold']))
save(R/'SOURCE_REVIEW.md',f"""# Tinjauan sumber dan penerapan kurikulum

**NEW-SRC02 dan NEW-SRC04** diselesaikan melalui tinjauan internal Codex AI. Status ini mencakup disposisi pendidikan, pengaitan dan pengecualian atas sumber yang teridentifikasi. Penerjemah manusia belum memberi persetujuan pada NEW-I18N01. Lisensi perangkat lunak tidak digunakan sebagai izin umum untuk isi media.

## Rekonsiliasi

| Objek | Cakupan akhir |
|---|---:|
| ZIP sumber yang identitas dan CRC-nya diperiksa | {scope['source_archives']} |
| Anggota sumber | {scope['raw_members']} |
| Rentang struktural yang direkonstruksi | {scope['structural_spans']} |
| Anggota dalam antrean sebelum dan sesudah | {scope['member_queue_in']} → {scope['member_queue_out']} |
| Halaman Inggris dan halaman lokal DAIR | {scope['english_pages']} dan {scope['localized_pages']} |
| Identitas konten lokal dan seluruh posisi yang dirujuk | {scope['localized_units']} dan {scope['normalized_occurrences']} |
| Antrean identitas DAIR sebelum dan sesudah | {scope['locale_queue_in']} → {scope['locale_queue_out']} |
| Penerapan | {scope['exercises']} latihan dan {scope['citations']} rujukan |

**Disposisi anggota** {json.dumps(scope['dispositions'],ensure_ascii=False)}.

**Telaah GEN** {json.dumps(scope['gen_decisions'],ensure_ascii=False)}.

**Telaah tambahan DAIR** {json.dumps(scope['new_locale_decisions'],ensure_ascii=False)}.

## Cara memeriksa keputusan

1. Cari sumber pada evidence/final/source-member-ledger.csv menggunakan gabungan source dan path. Hash archive_sha256 merujuk pada arsip asal. Hash sha256 mengacu ke byte anggota. Verifikasi ulang terdapat dalam evidence/revision/archives.json dan spans-verified.csv. Salinan identik diperiksa sebagai byte, termasuk berkas kosong atau lisensi yang sama pada dua arsip. Gunakan alias_source bersama alias. Kolom licence tetap spesifik lokasi.
2. Di semantic-unit-ledger.csv, periksa locator, metode ekstraksi, simbol dan hash rentang. Jumlah 97.140 adalah rentang struktur, bukan jumlah gagasan pedagogis unik. Keputusan berkas berlaku untuk bagian struktural, sedangkan local_decisions menautkan identitas konten yang lebih rinci. Disposisi per bagian lokal mengendalikan penggunaan. Rentang yang identik tidak secara otomatis memiliki kegunaan yang identik.
3. Untuk 512 anggota DAIR dari antrean, ikuti file dan line di locale-positions.csv menuju digest di locale-review.csv. Bandingkan reference dan english_line dengan dokumen asal. Normalisasi menggabungkan spasi untuk baris biasa dan mempertahankan isi blok kode sesuai qa/dair_review.py. Kemunculan ulang ditandai dengan alamat utama. Seluruh halaman acuan memiliki catatan di evidence/release7/dairb/english.csv. Lihat alignment.csv untuk bagian A serta comparison.csv dan repetitions.csv untuk bagian B. Pemeriksaan tambahan atas contoh aritmetika, satuan, negasi dan batas klaim ada dalam fixture-checks.csv, teaching-checks.csv dan checks.csv.
4. Untuk 640 anggota GEN dari antrean, buka evidence/release7/gen/review.csv. Kolom locator dipasangkan dengan {scope['gen_spans']} rentang dan hash pada anchors.csv. Baca keputusan substantif sebelum mengecek hasil pemrosesan otomatis. Catatan verification menjelaskan cara menguji konsep, tidak mengklaim setiap layanan atau program pihak ketiga dijalankan.
5. Di evidence/release7/concept-application.csv, periksa dua URL dari setiap rujukan dan pertanyaan aslinya di src/curriculum/fieldwork.json. Contoh B13 mengikat tinjauan lokal Jerman dengan proposisi Inggris pada L15. Penerapan mengoreksi klaim yang gagal di nol. Pada A13, catatan pembatasan justru menjelaskan mengapa hasil penelitian tidak dipakai sebagai bukti lokal. Seluruh rujukan aset dipisahkan dari izin penerbitan.

**Batas temuan** Semua keputusan dalam antrean yang teridentifikasi punya tujuan penggunaan atau alasan pengecualian. Tidak ditemukan konsep relevan terbuka pada inventaris ini. Tidak ada klaim setiap unit sintaks merupakan pelajaran terpisah atau semua kalimat lintas bahasa setara. Materi teknis, sumber historis, ilustrasi tanpa izin dan isi berisiko dapat dikecualikan. Tautan modul pada baris yang dikecualikan menjelaskan konteks penelaahan. Laporan tahap sebelumnya dengan baris OPEN tetap tersedia agar rekonsiliasi dapat diulang.

**Kustodi** FINAL_REVISI cocok dengan SHA-256 dan CRC serta 8.122 hash anggota. Enam ZIP sumber tersedia dan telah diperiksa. Berkas luar ZIP pengarahan tidak ditemukan saat penelusuran. Sebanyak 38 berkas yang diekstrak diverifikasi dari PACKAGE_SHA256 dan disalin di evidence/release7/brief. CRC pembungkus pengarahan tidak dapat diuji ulang. Lihat intake.json, brief-check.csv serta contract.csv.
""")
security=[]
for engine,file in [('Chromium','after.json'),('Firefox','after-firefox.json'),('WebKit','after-webkit.json')]:
    z=get(X/'gen/security'/file)
    assert len(z['results'])==60 and all(t['ok']for t in z['results'])and not(z['pageErrors']or z['blockedRequestReasons']or z['overlay'])
    assert all(digest(W/k)==h for k,h in z['runtime_js_sha256'].items())
    security.append(f"| {engine} {z['browserVersion']} | {len(z['results'])} | {len(z['pageErrors'])} | {file} |")
save(R/'SECURITY_AUDIT.md',f"""# Tinjauan keamanan lokal

Scope kandidat {site}. Pemeriksa internal Codex AI pada {utc}. Temuan di bawah berlaku untuk kondisi lokal yang dijalankan. Tidak ada pengujian terhadap domain eksternal.

| Mesin | Observasi lulus | Galat halaman | Berkas di evidence/release7/gen/security |
| --- | ---: | ---: | --- |
"""+'\n'.join(security)+f"""

- Draf bahasa rusak sebelumnya menghasilkan dua galat halaman pada uji terisolasi. Pemulihan sekarang memvalidasi bahasa, halaman, waktu, indeks dan daftar opsi sebelum mengubah kolom. Draf tidak sah dibuang. Uji awal menghasilkan 39 dari 60 observasi sesuai.
- Tab lain harus menghormati persetujuan simpan. Aplikasi memeriksa izin saat menulis, membuang salinan sementara yang tidak diizinkan dan menghindari penimpaan data saat sekadar membuka halaman.
- VC04 memvalidasi jenis, panjang judul dan kalender Gregorian saat membaca maupun menyimpan. Pada uji pertama, WebKit menerima 30 Februari dan masukan non-tanggal. Bukti di evidence/release7/interim/after-webkit.json. Validasi mandiri atas bulan, hari dan tahun kabisat digunakan pada situs dan ZIP demonstrasi. Dua hash revisi skrip dan perubahan baris dikunci. Lihat VC04.patch.
- Audit statis membaca {exposure['stats']['website_html_pages']} HTML dan {exposure['stats']['zip_members_read_with_crc']} anggota dari 20 ZIP proyek. Jumlah temuan pola yang dicatat {exposure['findings']}. Pengecekan meliputi rujukan sumber daya, tujuan navigasi, URL, penanganan input, CSP dan pemisahan berkas. Tidak ada kredensial yang terdeteksi dengan pola pada cakupan ini. GM099 asli disimpan privat. Tampilan adaptasi tidak mengungkap teks sumber yang dibatasi.
- Kebijakan self, larangan objek, bingkai, pengiriman formulir dan nosniff diperiksa di server pratinjau. Root privat ditolak. 11 jalur di luar isi yang boleh disajikan memberi 404. Browser memakai berkas lokal dan profil sementara. Tidak ada layanan aplikasi, basis data atau API produksi yang perlu dijalankan.
- Parser dan alat pengujian hanya dibutuhkan untuk QA. Tinjauan ini tidak memeriksa advisori terbaru secara daring. Uji host, TLS, aturan cache, kontrol akses dan otorisasi penerbitan harus dilakukan pada target yang disetujui. Tidak ada jaminan bebas kelemahan di luar cakupan.

Uraian perubahan pertama di gen/security/README.md adalah riwayat sebelum validasi eksplisit kalender. Pengujian ulang membaca skrip hasil build langsung, tanpa overlay. Bukti final dipetakan di execution.json.
""")
save(R/'UI_UX_REPORT.md',read(X/'visual-review.md')+f"""
## Interaksi dan batas

Seluruh 886 pasangan tetap menggunakan ID konten yang sama saat berpindah bahasa. Pada 56 halaman modul, penambahan ditempatkan sesudah materi inti, memakai pengungkapan bertingkat. Jawaban dibuka dari keyboard. {len(fw['tests'])} pemeriksaan latihan, {len(fw['changes'])} pengalihan bahasa, serta {len(fw['without_js'])} skenario tanpa JavaScript dijalankan. Antarmuka ringan tidak memerlukan pengunduhan data baru.

Pada sampel keyboard, {browser['reachable']} dari {browser['tab_order']} posisi tercapai. Untuk sentuhan terdapat {browser['touch']} keadaan. Terdapat {browser['axe_cases']} sampel axe dasar dan {browser['fieldwork_axe']} pemeriksaan axe pada materi baru. Hasil incomplete tetap disimpan. Kekurangan yang memerlukan bukti ucapan tercatat di evidence/release7/reader-attempts.json. Ketiadaan pelanggaran serius atau kritis yang dilaporkan tidak menutup NEW-A11Y01.
""")

pass_count=totals['PASS']
defect=rows(O/'DEFECT_REGISTER.csv')
for entry in defect:
    entry['scope']='Historical · '+entry['scope']
    if (O/entry['evidence']).is_file():entry['evidence']='evidence/prior-revision/'+entry['evidence']
def found(code,area,problem,resolution,result,p):
    assert (R/p).is_file(),p
    defect.append(dict(id=code,area=area,finding=problem,action=resolution,retest=result,scope='candidate '+site,status='RETEST PASSED',evidence=p))
found('D17','Storage','Draf bahasa yang rusak memicu dua galat halaman','Validasi tipe data, pilihan, halaman dan masa berlaku sebelum mengubah kolom','Draf sah tetap dapat dipindah dan data rusak diabaikan','evidence/release7/gen/security/after.json')
found('D18','Privacy','Persetujuan penyimpanan dapat berbeda antar-tab','Periksa ulang sebelum menulis dan abaikan tema lama saat penyimpanan mati','Kasus pencabutan, pemulihan dan penghapusan selektif diuji','evidence/release7/gen/security/after-firefox.json')
found('D19','VC04','Nama kosong dan tanggal tidak mungkin. Dua kasus masih gagal pada pilot WebKit','Validasi hari, bulan dan tahun kabisat sebelum baca dan simpan. Pertahankan data saat membuka saja','Validasi akhir tiga mesin tanpa penggantian skrip','evidence/release7/gen/security/after-webkit.json')
found('D20','Visual','Indikator pengungkapan ganda pada pilot','Pertahankan satu indikator dan gunakan elemen native','Pertanyaan dan jawaban dibuka dengan keyboard','evidence/release7/fieldwork.json')
found('D21','Atlas','Pembacaan teks berlayout saat membuka halaman','Gunakan indeks teks sesuai permintaan dan pangkas dua sumber tidak terpakai','Perbandingan indeks dan pengukuran beban dua bahasa','evidence/release7/atlas.json')
found('D22','Boundary','Server pratinjau perlu menolak root privat dan indeks direktori','Validasi akar, cakupan berkas dan respons 404','Root privat ditolak, 11 jalur tidak tersedia','evidence/release7/operational.json')
table(R/'DEFECT_REGISTER.csv',defect)
closed=[t['id']for t in analysis if t['status']=='PASS']
summary=f"""# Keputusan rilis privat

**RELEASE_CANDIDATE · HOLD**  
14 Desember 2026. Evaluasi UTC {utc}. Build SHA-256 {site}.

| Bidang | Status | Bukti yang masih diperlukan |
|---|---|---|
| Engineering | HOLD | NEW-A11Y01 memerlukan sesi pembaca layar dengan ucapan nyata pada build ini. |
| Product | HOLD | NEW-I18N01 memerlukan pengesahan editor manusia. MED03 dan NEW-MED04 memerlukan keputusan hak publikasi media per aset. |
| Public release | HOLD | PUB01–03 serta NEW-PUB01–03 menunggu otorisasi host, domain, merek, indeks, penerapan dan pengujian publik. Pemilik membatasi pekerjaan ke lokal. |

| Inventaris 100 gerbang | FINAL_REVISI | Kandidat |
|---|---:|---:|
| PASS | {previous['PASS']} | {pass_count} |
| FAIL | {previous['FAIL']} | {totals['FAIL']} |
| BLOCKED | {previous['BLOCKED']} | {totals['BLOCKED']} |
| NOT_RUN | {previous['NOT_RUN']} | {totals['NOT_RUN']} |
| Digantikan pemilik | {previous[sup]} | {totals[sup]} |

Sebanyak {pass_count} dari {100-totals[sup]} gerbang yang masih berlaku lulus. Sebanyak {retained} dari 85 gerbang lulus sebelumnya terkonfirmasi pada cakupan yang dicatat. Gerbang baru yang ditutup adalah {', '.join(closed)}. Sisa penghambat tercatat dalam evidence/final/blockers.csv. Lihat evidence/release7/resolution.csv untuk diagnosis awal, tindakan dan bukti 12 penghambat, serta changes.csv untuk semua perbedaan.

Klasifikasi BLOCKED berarti pemeriksaan setempat telah dilakukan semaksimal cakupan yang dicatat, dengan syarat lanjutan yang masih belum dipenuhi. Jumlah NOT_RUN pada inventaris tidak menyatakan pengujian manusia atau publik sudah dilakukan. Aktivitas tersebut belum terlaksana. Tidak ada pengeluaran, pendaftaran host, publikasi, penambahan media atau penggunaan layanan generatif.

Tiga kuota lama tetap berstatus {sup}. Keputusan tertulis dan hash sumber ada di evidence/release7/owner-decisions.csv. Jumlah pencocokan kontrak yang dipertahankan adalah 122 gambar, 16 video dan 21 studi kasus. Penghitungan ini terpisah dari jumlah berkas, pasangan bahasa dan latihan. Matriks 50 butir kesiapan dan 8 pemeriksaan kualitas memiliki lingkup sendiri. Lihat PRODUCTION_READINESS_GATES_50.csv dan QUALITY_GATES.csv.
"""
summary+='\\nGerbang di luar sepuluh pembatasan eksternal yang belum lulus pada penutupan pengujian lokal adalah '+(', '.join(k+' '+r['status']for k,r in gates.items() if r['status'] in ('FAIL','BLOCKED') and k not in {t['id']for t in analysis})or 'tidak ada')+'.\\n'
save(R/'GO_HOLD.md',summary)
save(F/'RELEASE_STATUS.md',summary)
save(R/'QA_REPORT.md',summary+f"""
## Identitas dan pelaksanaan

Mulai dari FINAL_REVISI dengan SHA-256 {nr['baseline']} dan 8.122 hash manifes. Hash pohon web sebelumnya {nr['before']}. Nama berkas tepat sama untuk {nr['files']} keluaran. Terdapat {nr['unchanged']} berkas identik secara byte. Penambahan versi aset pada URL berpengaruh pada HTML secara luas. Perubahan substansi di luar latihan menyangkut informasi penyimpanan dan sidik unduhan demo. Daftar lengkap ada di tree-differences.csv.

- Tercatat {len(commands)} laporan pemeriksaan akhir di evidence/release7/execution.json. Pemrosesan hasil aktual menggunakan qa/evaluate.py, qa/records7.py, qa/release_checks.py, qa/registers.py dan qa/reports7.py. Hanya jalur bukti yang ditautkan register terbaru yang dipakai untuk keputusan terkini. Pilot dan bukti historis dipertahankan sebagai pembanding.
- Perbaikan data rusak telah diuji dari build akhir dalam 3 mesin, masing-masing 60 observasi. Pemeriksaan URL, skrip, ZIP demo dan isolasi didokumentasikan dalam SECURITY_AUDIT.md. Lihat DEFECT_REGISTER.csv untuk atribusi status uji ulang.
- 1.772 dokumen, 886 pasangan rute dan {nr['preserved_ids']} ID lama diperiksa. Tidak ada kegagalan tautan internal pada pengujian statis. Tidak ada navigasi antarbahasa tak diharapkan pada pemeriksaan tautan. Tidak ada galat JavaScript yang belum ditangani pada cakupan lulus. Komponen yang belum divalidasi manusia tetap diberi batas.
- 40 modul profesional, 20 proyek demo, 34 lab dan 20 bab masterclass. {len(course['log'])} kunjungan bab interaktif dan {len(course['clipboard_downloads'])} pemeriksaan salin atau unduh. Lihat REQUIREMENT_TRACEABILITY_MATRIX.csv untuk 21 latihan Atlas dan 47 latihan penerapan tambahan.
- Ke-902 aset beserta hash tetap sama. Seluruh 90 MP4 diperiksa dengan FFprobe dan aliran audio maupun video didekode dengan FFmpeg. Dari 90 MP4 terdapat 74 klip generatif arsip, 14 klip studi dan dua rekaman layar. Sebanyak {operations['silent']} tidak memiliki aliran audio. Ada {len(operations['captions'])} berkas VTT dan {len(operations['valid_ranges'])} hasil 206 yang diperiksa per byte. Pemeriksaan struktur dan waktu tidak menggantikan pendengaran manusia.
- Perbedaan jumlah bingkai pemutar pasangan pada uji 1× terhadap pembacaan aliran tercatat untuk {len(frames['counter_difference'])} klip. Uji terpisah mencakup {len(frames['isolated'])} berkas termasuk dua rekaman layar. Jalur bukti ada pada evidence/revision/ffprobe.csv dan frames.json. Angka kodek dan durasi mengikuti hasil ukur.
- Median beranda {lcp:.0f} ms untuk LCP dan {cls:.5f} untuk CLS. Transfer maksimum {maximum:,} byte. Baca PERFORMANCE_REPORT.md untuk pengukuran per halaman, variasi dan batas mesin.
- Telaah sumber atas 5.560 anggota dan 97.140 rentang mengacu ke SOURCE_REVIEW.md. Antrean yang diselesaikan berjumlah 1.152 anggota dan 3.926 identitas bahasa. Kedua hitungan memiliki satuan yang berbeda.

## Verifikasi pengemasan

Uji pendahuluan dari ekstraksi arsip implementasi menghasilkan {ship['rebuild_files']} hasil build identik dan {len(ship['smoke']['visited'])} kunjungan tanpa galat. Identitas implementasi {ship['source_hash']}. Berkas bukti uji pendahuluan berada pada evidence/release/clean-install.json. Arsip akhir harus lulus verifikasi terpisah. Skrip qa/stage7.py seal melalui qa/package.py memeriksa CRC semua entri, seluruh baris SHA256SUMS, isi EVIDENCE_INDEX, kecocokan sidik sumber, build ulang dalam direktori baru serta kunjungan browser dari hasil ekstraksi sebelum memindahkan berkas ke tujuan. Ringkasan hash ZIP akhir berada di luar ZIP agar tidak bersifat melingkar. Gunakan mode verify sesuai README_DEPLOY.md.
""")
save(E/'README.md',"""# Menemukan bukti yang berlaku

Baca ../GO_HOLD.md dan final/gate-results.csv terlebih dahulu. release7/resolution.csv memetakan 12 penghambat semula ke hasil akhir. release7/attestation.csv mengikat bukti yang dikutip ke hash build. release7/execution.json dan release/verified-results.csv berisi pelaksanaan serta pemeriksaan hasil. Identitas build terdapat di final/build_identity.json.

final/source-member-ledger.csv, final/semantic-unit-ledger.csv, final/locale-review.csv, final/locale-positions.csv dan final/source-coverage.json adalah hasil rekonsiliasi akhir. Tabel source-proof, members, dair, *-remaining dan topic-review dari tahapan sebelumnya mempertahankan antrean masuk. Untuk hak publikasi gunakan ../MEDIA_RIGHTS_REGISTER.csv dan final/recovery/release-rights.csv.

prior-revision, prior-release, rc4, before, prior-rc3, release7/interim dan berkas pilot merupakan riwayat. Berkas lain yang masih mengacu pada identitas lama dipertahankan untuk audit. Bukti riwayat tidak menjadi dasar tunggal kelulusan baru. Jangan mengunggah direktori ini.
""")
for n in ['ACCEPTANCE_GATES_REGISTER','QUALITY_GATES','REQUIREMENT_TRACEABILITY_MATRIX','PRODUCTION_READINESS_GATES_50','DEFECT_REGISTER']:
    for row in rows(R/(n+'.csv')):
        for key in ['record','proof','evidence']:
            if key in row:
                for ref in row[key].split(' | '):
                    assert (R/ref).is_file(),(n,ref)
proofs={k for t in gates.values()for k in t['evidence'].split(' | ')}
proofs.update(r['artifact'] for r in rows(Y/'verified-results.csv'))
proofs.update(r['path'] for r in rows(X/'check-results.csv'))
for p in [*R.glob('*.md'),*R.glob('*.csv'),*X.glob('*.csv'),*X.glob('*.json'),*X.glob('*.md'),*X.glob('*.png'),*(R/'qa').glob('*.py'),*X.glob('gen/security/after*.json'),*F.glob('gate-results.*'),F/'RELEASE_STATUS.md',F/'blockers.csv',F/'build_identity.json',F/'website-hashes.json',Y/'decision.json']:
    if p.name not in ('EVIDENCE_INDEX.csv','attestation.csv'):proofs.add(p.relative_to(R).as_posix())
table(X/'attestation.csv',[dict(path=k,sha256=digest(R/k),website_sha256=site,recorded_utc=utc)for k in sorted(proofs)])
print('Verified evidence',len(proofs),totals,'LCP CLS bytes',lcp,cls,maximum)
