"""Release notes are generated only after all observed checks are evaluated."""
from common import *
from collections import Counter
from statistics import median
J=E/'release8';X=E/'release7';F=E/'final';B=E/'revision';U=E/'candidate-history'
utc=now()
site=stamp()
decision=get(Y/'decision.json')
assert decision['website_sha256']==site
gates=rows(R/'ACCEPTANCE_GATES_REGISTER.csv')
assert gates==get(F/'gate-results.json')==rows(F/'gate-results.csv')
prior={r['id']:r for r in rows(U/'ACCEPTANCE_GATES_REGISTER.csv')}
assert len(gates)==len(prior)==len(set(x['id'] for x in gates))==100
for t in gates:
    old=prior[t['id']]
    for k in ('group','requirement','expected','required_evidence'):
        assert old[k]==t[k],(k,t['id'])
    assert t['website_sha256']==site and t['status_previous']==old['status']
before=Counter(r['status'] for r in prior.values())
counts=Counter(t['status'] for t in gates)
assert counts==decision['project']
sup='SUPERSEDED BY PRODUCT OWNER DECISION'
retained=sum(t['status']=='PASS' and t['status_previous']=='PASS'for t in gates)
assert counts[sup]==3
changes=rows(J/'resolution.csv')
assert {t['id']for t in changes}=={k for k,r in prior.items() if r['status']=='BLOCKED'}
assert [g for g in gates if g['status']=='BLOCKED']==rows(F/'blockers.csv')
checks=get(J/'execution.json')
assert not checks['unconfirmed'] and not checks['direct_failures'],checks['unconfirmed']
assert retained==87
advanced=[r['id'] for r in gates if r['status']=='PASS' and r['status_previous']=='BLOCKED']
assert advanced==['NEW-A11Y01'] and counts['FAIL']==counts['NOT_RUN']==0
assert counts['BLOCKED']==before['BLOCKED']-len(advanced)
assert decision['engineering']=='GO LOCAL' and all(r['status']=='PASS' for r in gates if r['id']in decision['engineering_scope'])
def current(p):
    obj=get(p)
    assert obj['website_sha256']==site,p
    return obj
scope=current(F/'source-coverage.json')
nr=current(J/'nonreg.json')
ops=current(X/'operational.json')
loc=current(J/'locale8.json')
access=current(J/'access8.json')
desk=current(J/'desk-test.json')
a11y=current(F/'accessibility.json')
fw=current(X/'fieldwork.json')
atlas=current(J/'atlas.json')
visual=current(Y/'visual.json')
delta_view=current(J/'visual-detail.json')
logo=current(J/'visual-logo.json')
assert [t['delta']['count'] for t in delta_view['repeats']]==[0,167,167]
assert delta_view['bounds']['range']==[99,12,150,63] and all(t['layout_match'] for t in delta_view['repeats'])
assert logo['sha256']==logo['candidate_sha256']==digest(W/'assets/brand/logo-jago-prompt-96.png')
rights=current(J/'rights.json')
frames=current(B/'frames.json')
member=rows(J/'rights-trace.csv')
assert len(member)==902 and all(r['website_sha256']==site and r['publication']=='WITHHELD'for r in member)
integrity=current(Y/'integrity.json')
assert all(row['website_sha256']==site for row in rows(Y/'course.csv'))
base=get(J/'baseline.json')
trial=get(Y/'clean-install.json')
assert trial['rebuild_hash']==site and trial['crc']=='OK'and len(trial['smoke']['visited'])==58
assert get(F/'website-hashes.json')==tree(W)
assert len(rows(J/'semantic-notes.csv'))==47
assert len(rows(J/'language-structure.csv'))==1772
assert len(rows(R/'MEDIA_RIGHTS_REGISTER.csv'))==902
assert len(rows(Y/'verified-results.csv'))==len(checks['completed_artifacts'])
assert not access['errors'] and not access['violations'] and not desk['errors'] and len(access['axe'])==22
keys=sum(t['reached'] for t in get(F/'parity/keyboard.json')['states'])
keyboard=len(get(F/'parity/keyboard.json')['states'])
assert len(get(Y/'journeys.json')['visited'])==348
assert nr['preserved_ids']==27600 and nr['retained_text_except_new_accessible_headings']==1772
assert len(get(B/'checks.json')['states'])==336
assert len(get(B/'navigation.json')['states'])==42
assert len(get(X/'paired-retest.json')['playback'])==74
assert len(ops['valid_ranges'])==180 and len(ops['decoded'])==93
assert len(atlas['samples'])==48
samples=get(E/'browser/performance.json')['measurements']['runs']
assert len(samples)==3
lcp=median(s['lcp']for s in samples)
cls=median(s['cls']for s in samples)
maximum=max(s['transfer']for s in samples)
assert 0<lcp<=2500 and cls<=.1 and maximum<=600000
assert get(Y/'performance-after.json')['index']==digest(W/'index.html')
assert not get(Y/'performance-after.json')['errors']
dump(J/'metrics.json',dict(website_sha256=site,verified_utc=utc,counts=counts,retained=retained,homepage_median_lcp_ms=lcp,homepage_median_cls=cls,homepage_max_bytes=maximum,keyboard_reached=keys,keyboard_states=keyboard,verified_artifacts=len(checks['completed_artifacts'])))
summary=f"""# Keputusan rilis · RELEASE_CANDIDATE_FINAL

**Engineering lokal GO. Produk, prapenerapan dan publikasi HOLD.** Sebanyak {len(decision['engineering_scope'])} gerbang teknis dalam cakupan lokal lulus. Daftarnya mencakup kelompok technical dan gerbang ENG serta A11Y lama di evidence/release/decision.json. Situs dapat dipakai untuk evaluasi privat. Tidak ada penerapan, permintaan ke host produksi, pembelian, inferensi media atau penambahan media pembelajaran.

Kerangka pendamping 50 gerbang masih memuat keterbatasan di luar cakupan teknis lokal. Di antaranya ada pemeriksaan advisori terkini perangkat QA, perangkat seluler fisik, penerimaan pengguna, kesesuaian visual dan verifikasi host. Lihat PRODUCTION_READINESS_GATES_50.csv.

Diperiksa {utc}. Sidik situs SHA-256 {site}. Arsip sumber {base['archive']} memiliki SHA-256 {base['sha256']}. Saat ekstraksi, {base['entries']} entri diperiksa dan {base['manifest_verified']} hash anggota cocok. Nama ZIP tujuan mempertahankan status kandidat.

| Gerbang | Kandidat awal | Revisi |
|---|---:|---:|
| PASS | {before['PASS']} | {counts['PASS']} |
| FAIL | {before['FAIL']} | {counts['FAIL']} |
| BLOCKED | {before['BLOCKED']} | {counts['BLOCKED']} |
| NOT_RUN | {before['NOT_RUN']} | {counts['NOT_RUN']} |
| Digantikan atas keputusan pemilik | {before[sup]} | {counts[sup]} |

Seluruh {retained} kelulusan kandidat dipertahankan dalam cakupan uji. Tidak ada persyaratan asli yang diubah. NEW-A11Y01 beralih dari BLOCKED ke PASS berdasarkan uji petik aktual. Sebanyak {counts['BLOCKED']} gerbang masih memerlukan bukti tambahan. Angka NOT_RUN menghitung status gerbang. Uji pengguna, persetujuan dan pengujian publik yang belum dilakukan tercatat sebagai syarat dalam gerbang BLOCKED.

| Gerbang | Bukti setempat dan syarat yang tersisa |
|---|---|
| NEW-A11Y01 · PASS | Windows Narrator membacakan konteks dua kontrol B13 pada Edge dalam bahasa Inggris. Peran dan status terbuka pada induk terdengar. Uji petik langsung oleh Codex AI dan hasil browser tercatat di evidence/release8/accessibility-matrix.csv serta reader-listening.json. Ucapan terakhir terpotong. Tidak ada pengesahan manusia. |
| NEW-I18N01 | Seluruh 886 pasangan tersedia. Pemeriksaan bahasa internal dan pengujian perpindahan selesai pada cakupan terdokumentasi. Editor manusia belum memberikan penilaian semantik. |
| MED03 dan NEW-MED04 | Sebanyak 902 aset cocok dengan register dan {rights['distinct_references']} berkas rujukan. Untuk penerbitan diperlukan penilaian hak per aset, penggunaan komersial, merek, suara, musik dan kemiripan sosok sesuai konteks. |
| PUB01 dan NEW-PUB01 | Domain, host dan wewenang penerapan belum tersedia. Pemilik membatasi pekerjaan ke lingkungan lokal. |
| PUB02 dan NEW-PUB02 | Diperlukan keputusan pemilik tentang penggunaan merek, hak, takarir dan pengindeksan. Situs tetap noindex. |
| PUB03 dan NEW-PUB03 | HTTPS, 404, MIME dan Range perlu diverifikasi di host yang disetujui. Pengujian alamat loopback hanya membuktikan perilaku lokal. |

Buka ACCEPTANCE_GATES_REGISTER.csv untuk 100 keputusan, evidence/release8/resolution.csv untuk sepuluh penyelidikan dan evidence/release8/changes.csv untuk perbandingan status. Tiga sasaran kuantitas lama tetap terlihat dengan bukti di PRODUCT_OWNER_SCOPE_CHANGE.md. Tabel pendamping 50 gerbang dan QUALITY_GATES.csv mempunyai cakupan sendiri dan tidak ditambahkan ke hitungan 100.
"""
save(R/'GO_HOLD.md',summary)
save(F/'RELEASE_STATUS.md',summary)
fast=get(F/'curated-browser/video.json')['playback']
first=get(F/'curated-browser/replay.json')['playback']
last=current(X/'paired-retest.json')['playback']
def losses(items):return sum(bool(t['dropped'])for t in items)
assert len(first)==len(last)==74 and not losses(last)
assert all(t['ended'] and not t['error']for t in last)
assert len(current(F/'rc4/accessibility.json')['checks'])==58
assert current(F/'rc4/orders.json')['all_orders']>0
cold=[t for t in atlas['summary'] if t['cache']=='cold']
perfs=['# Performa lokal','','Pengukuran untuk '+site+'. Hasil hanya berlaku untuk pengujian halaman lokal dalam profil yang disebutkan.','',
'| Pengukuran beranda | LCP (ms) | CLS | Transfer (byte) |','|---|---:|---:|---:|']
for i,m in enumerate(samples,1):perfs.append(f"| Kunjungan {i} | {m['lcp']:.0f} | {m['cls']:.5f} | {m['transfer']} |")
perfs+=['',f'LCP median {lcp:.0f} ms, CLS median {cls:.5f}, transfer maksimum {maximum} byte. Batas kontrak berurutan 2.500 ms, 0,1 dan 600.000 byte. Sumber di evidence/browser/performance.json. Kandidat sebelumnya mencatat 2.160 ms, 0 dan 295.811 byte. Kedua putaran terpisah dan dapat dipengaruhi beban mesin.','',
'## Atlas, kunjungan dingin dan berulang','','| Bahasa | Cache | Situs | LCP median (ms) | CLS | Transfer (byte) | Permintaan |','|---|---|---|---:|---:|---:|---:|']
for t in atlas['summary']:
    perfs.append(f"| {t['language']} | {t['cache']} | {t['group']} | {t['lcp']:.0f} | {t['cls']:.4f} | {t['transfer']:.0f} | {t['requests']:.0f} |")
perfs+=['','Sebanyak 48 pengamatan berselang-seling membandingkan situs dari RELEASE_CANDIDATE (before) dan revisi (after). Lihat evidence/release8/atlas.json dan pengukuran tambahan di evidence/release/performance-after.json. Nilai ini berlaku pada mesin lokal. Belum ada pengujian kapasitas host produksi.']
save(R/'PERFORMANCE_REPORT.md','\n'.join(perfs)+'\n')
diff=[(p['k'],p['width'],p['lang'],p['theme'],p['diff'])for p in visual['pairs'] if p['diff']]
assert len(visual['pairs'])==28
first_activation=get(J/'race-diagnostic.json')
assert sum(not t['mounted']for t in first_activation['results'])==9
assert all(any(msg[1]=='click' and msg[2]=='BUTTON'and not msg[3] for msg in rec['log'])for rec in first_activation['results']if not rec['mounted'])
quick=current(J/'race-after.json')
assert len(quick['results'])==48 and all(r['mounted']for r in quick['results'])
early_count=sum(any(msg[1]=='click' and msg[2]=='BUTTON'and not msg[3]for msg in rec['log'])for rec in quick['results'])
panel=current(J/'panel8.json')
native=current(J/'seek8.json')
assert len(panel['results'])==48 and len(native['results'])==8 and not panel['errors'] and not native['errors']
biggest=max(abs(r['position'][2]-r['position'][1]/2)*1000 for r in panel['results'])
assert biggest<80
seek_max=max(t['deviation']*1000 for t in native['results']if t['build']=='revision')
assert seek_max<80
assert get(J/'before-seek-fix/panel8-timeout.json')['observed']['time']<.08
save(R/'UI_UX_REPORT.md',f"""# Pengalaman belajar, bahasa dan aksesibilitas

## Perubahan teruji

- Menu seluler menutup saat fokus keluar dari navigasi. Escape kembali ke tombol pembuka. Rujukan galat kolom wajib ikut dilepas saat isian sudah lengkap.
- Editor dan pratinjau memakai bahasa versi prompt yang dipilih. Draf berbahasa Inggris serta contoh berbahasa Indonesia diberi penanda bahasa tersendiri. Hasil tunggal bahasa Inggris memakai kata result.
- Pemeriksaan awal mencatat 90 lompatan tingkat judul dalam 1.772 halaman statis. Judul materi lama sekarang mengikuti induk masing-masing. Pustaka dan daftar pencarian mendapat judul bagian yang bisa dikenali pembaca layar. Urutan heading hasil akhir diperiksa di qa/nonreg8.py dan qa/locale8.py.
- Antarmuka peninjau berdiri sendiri. Tombol, pencarian, nama halaman, tema sistem, pemisahan bahasa, catatan serta ekspor dan impor diuji pada 320 dan 1.280 piksel. Temuan saat pilot mengenai tautan tersembunyi diselesaikan sebelum pengujian ulang.

## Hasil yang dapat ditelusuri

| Cakupan | Hasil | Bukti |
|---|---|---|
| Mobilitas keyboard | {keys} dari {keys} kontrol pada {keyboard} keadaan | evidence/final/parity/keyboard.json |
| Perbaikan khusus | {len(access['proof'])} pemeriksaan, {len(access['axe'])} audit axe, tiga mesin browser | evidence/release8/access8.json |
| Latihan penerapan | {len(fw['tests'])} keadaan, {len(fw['changes'])} perpindahan bahasa, {len(fw['checks'])} audit axe | evidence/release7/fieldwork.json |
| Latihan Atlas | 336 keadaan dan 42 transisi | evidence/revision/checks.json dan navigation.json |
| Pasangan rute | {loc['routes']} pasangan, {loc['controls']} kontrol dan {loc['labels']} atribut label, petunjuk atau alt yang dihitung dari HTML | evidence/release8/language-structure.csv |
| Versi prompt | {loc['variants']} opsi dan {loc['drafts']} draf sesuai bahasa sumber | evidence/release8/locale8.json |

Nama Prompt Builder, Prompt Academy, Professional Vibe Coding dan 50 Production Readiness Gates dipertahankan sebagai nama modul resmi pada kedua versi. Teks pelajaran, deskripsi dan petunjuk diperiksa terpisah. Dua naskah asli berbahasa Hindi dan Korea masing-masing menyediakan tiga opsi versi. Kode, ID, nama alat, istilah baku, kredit dan kutipan sumber dipertahankan. Bukti telaah internal 47 pasangan latihan terdapat pada evidence/release8/semantic-notes.csv.

## Pembandingan visual

Pada 28 pasang tangkapan layar, {len(diff)} pasangan memiliki piksel berbeda di atas toleransi empat per kanal. Daftar berikut memuat rute, lebar, bahasa, tema dan jumlah piksel. Semua hasil disimpan di evidence/release/visual.json.

{json.dumps(diff,ensure_ascii=False)}

Selisih pada VC08 hanya terlihat dalam kotak logo 52 × 52 piksel, dari (99,12) sampai (150,63). Pada tiga pembandingan ulang setelah pemuatan gambar, jumlah piksel yang berbeda adalah 0, 167 dan 167 dari 1.174.760. Hash PNG, tag gambar, dimensi dan posisi kontrol header identik. Tidak ditemukan perubahan aset maupun pergeseran kontrol. Penyebab variasi piksel belum dipastikan. Rincian ada di evidence/release8/visual-detail.json dan visual-logo.json.

## Aktivasi panel video

Pada uji VID004C, dua Enter dikirim berturut-turut. Panel yang sudah terbuka kini menyiapkan handler sebelum tombol menerima klik. Video tetap menunggu permintaan. Perbandingan ada di evidence/release8/race-diagnostic.json dan race-after.json. Seluruh sembilan kegagalan awal muncul sebelum peristiwa toggle.

## Batas pengujian

Tidak ada pelanggaran serious atau critical pada audit axe yang digunakan untuk keputusan. Sebanyak {a11y['incomplete_base_rules']} pemeriksaan aturan dasar belum konklusif melalui otomatisasi. Percobaan awal dalam reader-events.json dan reader-attempts.json berasal dari build pertama. Sesi berikut dilakukan pada build yang dikirim. Belum ada persetujuan visual pemilik, hasil uji perangkat seluler fisik, atau penilaian editor manusia.

### Uji petik ucapan aktual

Codex AI mengendalikan Microsoft Edge 159.0.4402.55 dengan profil sementara dan mendengarkan Windows Narrator di Windows 10. Jalur lokal en/academy/pa08/index.html#fieldwork-B13. Satu sesi keluaran sistem berdurasi audio sekitar 16,62 detik. Tidak ada mikrofon, perubahan volume atau rekaman di arsip. Percobaan ini memenuhi permintaan uji petik pada kontrak NEW-A11Y01. Kontrak NEW-I18N01 masih membutuhkan editor manusia.

| Tindakan setelah B13 dibuka | Potongan ucapan yang terdengar | Hasil |
|---|---|---|
| Tab | Test your judgment … plus compare your answer | Bagian dan kontrol jawaban dapat dikenali. Simbol plus ikut terdengar. |
| Enter | Compare your answer check the boundary before asking for a proof | Nama dengan konteks sesuai. Jejak mencatat jawaban terbuka. |
| Shift+Tab | Check the boundary before asking for a proof … disclosure triangle … expanded | Nama, peran dan status terbuka sesuai dengan induk yang kembali mendapat fokus. |
| Enter | Plus check the boundary before asking for a … | DOM mencatat penutupan. Ucapan terpotong. Status tertutup secara lisan tidak dinilai. |

Urutan diperiksa dari isi ucapan dan peristiwa. Panjang sampel audio berbeda dari waktu dinding desktop. Tidak ada pengukuran latensi suara, pelafalan Indonesia, seluruh pesan dinamis, atau sertifikasi WCAG. Catatan pengamatan ada di evidence/release8/reader-listening.json dan peristiwa aplikasi di reader-live-events.json. Jalankan qa/reader_live.py edge pada salinan terpisah untuk memfokuskan kontrol. Skrip merekam peristiwa halaman saja. Jalankan pembaca layar secara terpisah, lakukan tindakan di tabel, kemudian tutup jendela uji. Penelaah perlu mendengar ucapan secara langsung.
""")
surface=get(X/'gen/security/static-final.json')
assert not surface['findings']
save(R/'SECURITY_AUDIT.md',f"""# Keamanan dan privasi dalam pengujian lokal

Situs {site}. Periksa evidence/release7/gen/security/static-final.json untuk hasil pemeriksaan {surface['stats']['total_web_files']} berkas situs, 13 skrip runtime dan 20 ZIP proyek. Tidak ditemukan masalah oleh aturan yang dijalankan. Tautan referensi yang ditujukan untuk dibuka pengguna tetap terpisah dari pengambilan data sewaktu halaman dimuat. Jangkauan pemeriksaan tidak meliputi infrastruktur eksternal atau ketersediaan situs pihak ketiga.

Uji penyimpanan pada Chromium, Firefox dan WebKit masing-masing menghasilkan 60 observasi yang sesuai. Bukti akhir berada di after.json, after-firefox.json dan after-webkit.json. Berkas sebelumnya di direktori yang sama adalah riwayat. Kebijakan CSP dipertahankan. Ketika pilot pemeriksaan status menolak evaluasi string, pengujian dipindah ke penantian elemen langsung. Bukti pilot ada di evidence/release8/access8-pilot.json.

Server situs menolak akar privat dan melayani alamat loopback. Sebanyak 11 jalur privat atau tidak ada mengembalikan 404. Semua 1.772 halaman tetap noindex. Server telaah memakai daftar berkas terbatas, identitas Host lokal dan larangan penyimpanan cache data telaah. Masukan JSON hanya dibaca di browser. Teks dirender tanpa injeksi markup. Enam permintaan jalur di luar lingkup, Host berbeda dan POST ditolak dalam qa/review_test.py.

Tidak ada kredensial, model atau API berbayar yang diperlukan untuk menjalankan situs. Pengujian ini tidak mencakup sertifikasi independen, keamanan penyedia host, koneksi TLS produksi atau kepatuhan hukum publikasi media.
""")
busy=current(J/'playback-first-run.json')
assert all(x['code']==1 for x in busy['attempts'])
first_field=current(J/'field-busy.json')['checks']
first_frames=current(J/'frames-busy.json')['isolated']
loaded=[(i['key'],i['result']['dropped'])for i in first_field if i['result']['dropped']]
loaded.extend((i['file'],i['dropped'])for i in first_frames if i['dropped'])
assert sorted(loaded)==sorted([('VID006',4),('VID020',1),('screen-en.mp4',1)])
end_field=current(F/'final-review/normal-playback.json')['checks']
assert [t['key']for t in first_field]==[t['key']for t in end_field]
assert len(end_field)==6 and all(t['result']['ended']and not t['result']['dropped']and t['result']['frames']==t['full_decode'] for t in end_field)
assert [t['file']for t in frames['isolated']]==[t['file']for t in first_frames]
assert all(t['ended'] and not t['dropped']and t['frames']==t['decoded']for t in frames['isolated'])
rcfirst=get(J/'rc4-normal-first.json')
assert rcfirst['website_sha256']==get(J/'first-archive-attempt.json')['website_sha256']!=site
rcdrops=[r['result']['src']for r in rcfirst['checks']if r['result']['dropped']]
rerun=current(F/'rc4/normal-playback.json')
assert len(rerun['checks'])==8 and not any(t['result']['dropped']for t in rerun['checks'])
assert len(current(F/'final-review/normal-playback.json')['checks'])==6
case=rows(U/'DEFECT_REGISTER.csv')
for item in case:
    if item['id']>='D17':
        item['scope']='Riwayat kandidat. Hasil uji yang diulang berada pada bukti revisi.'
extra=[
('Fokus bergerak di balik navigasi seluler','Tutup menu saat fokus keluar dan kembalikan fokus melalui Escape.','Tab dan Escape di tiga mesin','evidence/release8/access8.json'),
('Bahasa editor dan pratinjau mengikuti halaman saat versi berubah','Gunakan bahasa dari teks pilihan dan beri penanda bahasa pada draf.','Pilihan versi dan uji P098','evidence/release8/locale8.json | evidence/release8/access8.json'),
('Kata results untuk satu hasil dalam bahasa Inggris','Bedakan bentuk tunggal pada pencarian dan filter latihan.','P098, hasil kosong dan reset','evidence/release8/access8.json'),
('Relasi kolom wajib dan kesalahan belum tersedia','Hubungkan deskripsi saat invalid dan lepas setelah lengkap.','Kolom FILE diuji pada dua bahasa','evidence/release8/access8.json'),
('Urutan tingkat judul statis terputus','Tata ulang tingkat judul dengan ID tetap dan tambahkan judul kelompok.','1.772 halaman tanpa lompatan','evidence/release8/language-structure.csv'),
('Tautan meja telaah masih ada saat filter kosong','Pastikan atribut hidden dihormati CSS.','Dua ukuran layar dan pengujian ekspor','evidence/release8/desk-test.json'),
('Bingkai terlewat di bawah beban pada putaran pertama','Putar kembali sampel terkait pada kecepatan normal. Simpan hasil awal.','Rekonsiliasi penghitung browser dan FFprobe','evidence/release8/rc4-normal-first.json | evidence/final/rc4/normal-playback.json | evidence/release7/paired-retest.json | evidence/revision/frames.json | evidence/release8/field-busy.json | evidence/release8/frames-busy.json | evidence/final/final-review/normal-playback.json')]
extra.append(('VID004C gagal siap dalam 14 detik saat uji arsip pertama','Pasang pengendali saat klik tombol melewati panel sebelum peristiwa toggle. Konten tetap dimuat setelah diminta.','Uji cepat dua bahasa dari 9 kegagalan menjadi nol pada 48 aktivasi.','evidence/release8/first-archive-attempt.json | evidence/release8/race-diagnostic.json | evidence/release8/race-after.json'))
extra.append(('WebKit kadang berhenti jauh dari titik yang diminta setelah jeda','Periksa hasil seek dan ulangi paling banyak dua kali bila tidak ada tindakan pengguna.','48 pengujian pada tiga mesin dan empat pasangan perbandingan di WebKit','evidence/release8/before-seek-fix/panel8-timeout.json | evidence/release8/panel8.json | evidence/release8/seek8.json'))
for i,(issue,repair,how,links) in enumerate(extra,23):
    case.append(dict(id='D'+str(i),area='Pemutaran'if i in (29,30,31) else 'Aksesibilitas dan bahasa',finding=issue,action=repair,retest=how,scope='Revisi '+site,status='RETEST PASSED / MONITOR'if i==29 else 'RETEST PASSED',evidence=links))
table(R/'DEFECT_REGISTER.csv',case)
save(R/'QA_REPORT.md',summary+f"""
## Perbaikan setelah uji arsip pertama

Pada uji pertama, CRC dan kompilasi ulang cocok. Uji pemutaran VID004C di lebar 390 gagal karena video tidak siap dalam 14 detik. Arsip ditolak. Log urutan peristiwa dari pengujian lanjutan menunjukkan tombol dapat menerima perintah sebelum peristiwa toggle pada details. Pada sembilan dari 48 percobaan, video tidak terpasang. Skrip portfolio.js kini menyiapkan panel yang dituju saat klik diteruskan ke tombol. Panel lain dan berkas video tetap dimuat sesuai permintaan.

Uji setelah perbaikan mencatat 48 dari 48 aktivasi berhasil, termasuk {early_count} aktivasi yang mendahului toggle. Ambang 14 detik dan urutan uji asli dipertahankan. Perubahan dari build pertama terbatas pada skrip portfolio.js dan empat halaman yang merujuk ke versi barunya. Lihat evidence/release8/patch-scope.json, race-diagnostic.json dan race-after.json. Berkas di first-build serta percobaan awal pembaca layar menggunakan sidik sebelumnya. Percobaan tersebut tidak menjadi dasar kelulusan.

## Koreksi titik tengah video

Pada versi antara, WebKit di Windows menerima sasaran 1,94 detik untuk VID004C tetapi mengirim peristiwa seeked dekat 0,01 detik. Pada VID032, pengamatan lain menunjukkan posisi 1,208 detik untuk sasaran 1,00 detik. Bukti sebelum perbaikan terdapat pada evidence/release8/before-seek-fix/panel8-timeout.json dan webkit-first-timeout.json.

Tombol kini mengoreksi posisi yang meleset saat video dijeda, maksimal dua kali. Koreksi dibatalkan bila pengguna mulai memutar, mengoperasikan video dengan keyboard atau menyentuh kontrol. Uji panel8.py mengaktifkan panel dan tombol pada satu siklus eksekusi, menekan tombol putar lagi dan memilih titik tengah. Setiap kasus harus memasang satu video, satu editor dan tiga tombol pengamatan. Alamat currentSrc dicocokkan dengan catatan server lokal karena event jaringan WebKit pada pilot tidak memperlihatkan permintaan MP4. Kesiapan video dan penyelesaian seek diperiksa terpisah.

Semua 48 kasus pada tiga mesin dan dua bahasa lulus. Selisih maksimum adalah {biggest:.2f} ms. Empat pasangan pengamatan bergantian di WebKit juga membandingkan VID032 pada kandidat awal dan revisi setelah pemutaran selesai. Selisih maksimum revisi {seek_max:.2f} ms. Ambang pengujian 80 ms dan 14 detik tetap dipakai. Lihat evidence/release8/panel8.json dan seek8.json. Berkas panel8-pilot, panel8-preload, panel8-diagnostic, panel8-pre-seek, panel8-timeout, webkit-first-timeout dan before-seek-fix adalah pengamatan versi antara.

## Non-regresi hasil ekstraksi

- Sidik semua 3.180 berkas hasil build ulang identik dengan keluaran yang dikemas dalam uji instalasi. Semua 58 kunjungan dari paket uji berhasil. Berkas evidence/release/clean-install.json memuat tanda terima paket uji. SHA-256 di dalam tanda terima itu khusus paket uji. ZIP final diverifikasi kembali setelah penyegelan.
- Jalur web, tautan antarhalaman, urutan kontrol, 27.600 ID, isi materi sebelumnya, 443 berkas prompt unduhan, seluruh data dan 20 proyek dipertahankan. Perbandingan teks menyisihkan hanya judul bantu yang ditambahkan. Tidak ada berkas unduhan GM099. Seluruh 444 pengujian salin termasuk versi kelas dilaksanakan.
- Sebanyak 28 pasangan tangkapan layar dibandingkan. Jumlah dengan perbedaan di atas ambang empat per kanal adalah {len(diff)}. Batas area terlihat dan sampel ada di UI_UX_REPORT.md. Tidak ada klaim tentang seluruh kombinasi perangkat fisik.
- Enam arsip sumber mencakup {scope['raw_members']} anggota dan {scope['structural_spans']} rentang struktural. NEW-SRC02 mempertahankan antrean akhir {scope['member_queue_out']} dan NEW-SRC04 mempertahankan {scope['locale_queue_out']}. Rentang adalah indeks struktur. Cakupan semantik internal diperinci di SOURCE_REVIEW.md.
- Sebanyak 348 kunjungan lintas alur, 210 pengamatan keterbacaan, 80 sesi interaksi masterclass, 160 pemeriksaan pembelajaran dan 168 respons skenario diuji otomatis. Tidak ada peserta yang direkayasa. UAT manusia belum dilakukan.

## Media

Seluruh 902 aset identik dengan arsip awal. FFprobe dan FFmpeg memeriksa 90 MP4 serta tiga berkas audio, termasuk decode penuh. Sebanyak 88 MP4 tanpa jalur audio. Delapan VTT diperiksa untuk struktur dan waktu. Seluruh 180 permintaan rentang yang sah mengembalikan 206. Sebanyak 90 rentang di luar ukuran ditolak. Pengukuran ini tidak menilai persepsi sinkronisasi suara manusia.

Uji awal 74 klip berpasangan pada 2× menemukan {losses(fast)} klip dengan bingkai terlewat. Pada pemutaran 1× ada {losses(first)} klip dengan bingkai terlewat. Pada pemeriksaan akhir, jumlah klip dengan bingkai terlewat adalah {losses(last)}. Prosedur mengulang pasangan hanya jika ada temuan pada 1×. Lihat evidence/final/curated-browser/video.json, replay.json dan evidence/release7/paired-retest.json. Pada build pertama sebelum perbaikan tombol putar, uji 2× mencatat lima klip berpasangan dengan bingkai terlewat. Uji awal 1× pada build itu mencatat V11B dan pengujian terpisah video studi mencatat {', '.join(rcdrops)}. Pengujian ulang pada build pertama berhasil. Bukti awal disimpan untuk membedakan hasil kedua build. Bukti awal ada di evidence/release8/rc4-normal-first.json. Delapan klip diputar ulang melalui halaman dan penghitung akhir sesuai decode penuh tanpa bingkai terlewat. Enam video studi lain diuji terpisah. Hasil FFprobe dibandingkan dengan penghitung browser, termasuk dua rekaman layar. Bukti ada di evidence/revision/ffprobe.csv dan frames.json. Masalah pemutaran saat mesin sibuk tetap dicatat untuk dipantau.

### Pemeriksaan ulang pada build akhir

Dua perintah gagal pada percobaan awal saat beberapa rangkaian berjalan bersamaan. Pada kecepatan normal, VID006 melewatkan empat bingkai, VID020 satu, dan screen-en.mp4 satu. Jumlah bingkai yang dilaporkan tetap sama dengan hasil dekode. Hasil awal dan kode keluar ada di evidence/release8/field-busy.json, frames-busy.json dan playback-first-run.json. Seluruh enam studi serta {len(first_frames)} pemeriksaan terpisah diulang dengan batas kelulusan yang sama. Semua mencapai akhir dan jumlah bingkai cocok, tanpa bingkai terlewat pada pengujian ulang. Pada kelompok 74 klip, V36B melewatkan satu bingkai pada 2× dan V31B satu pada 1×. Pemutaran ulang pasangan V31 tidak mencatat bingkai terlewat. Mesin yang sibuk dapat memengaruhi kelancaran tampilan. Hasil lokal tidak menjamin kelancaran pada semua perangkat.

## Pembaca layar

Sesi aktual pada build akhir menghasilkan konfirmasi nama dua kontrol serta peran dan status expanded pada induk. Codex AI mendengarkan satu sampel bahasa Inggris dari Windows Narrator dengan Microsoft Edge. Ucapan terakhir terpotong sehingga status penutupan secara lisan tidak diberi nilai. UI_UX_REPORT.md memuat detail langkah. HUMAN_VALIDATION.md menyediakan skenario manusia lanjutan.

## Bukti rilis

Berkas evidence/release8/execution.json mengikat {len(checks['completed_artifacts'])} artefak uji pada hasil evaluasi. Perintah terpantau pada process-log.json. Riwayat di evidence/candidate-history dan prior-revision memakai build lama. Berkas bertanda pilot atau first mempertahankan hasil percobaan dan keterbatasannya. Register akhir memakai observasi build terkini. Seluruh rekomendasi penerbitan tetap HOLD. Tidak ada publikasi.
""")
save(E/'README.md',"""# Urutan membaca bukti

Mulai dari ../GO_HOLD.md dan ../ACCEPTANCE_GATES_REGISTER.csv. Versi saat ini adalah RELEASE_CANDIDATE_FINAL. Lihat release8/baseline.json, nonreg.json, changes.csv, resolution.csv, metrics.json dan attestation.csv. Daftar artefak terukur ada di release/verified-results.csv.

release8 memuat pengujian tambahan dan keputusan final. Untuk pembaca layar, buka accessibility-matrix.csv, reader-listening.json dan reader-live-events.json. Hasil pertama tanpa konfirmasi suara dibiarkan dalam reader-attempts.json. Sejumlah skrip lama menulis ke browser, final, revision, release atau release7. Cek digest dan versi situs di release8/execution.json. Dokumen pada candidate-history adalah riwayat masukan. prior-revision, prior-release, rc4 dan before menyimpan bukti versi lampau. Lampiran arsip mencakup sumber dan bukti privat yang tidak boleh disajikan dari root server.
""")
for n in ['ACCEPTANCE_GATES_REGISTER','QUALITY_GATES','REQUIREMENT_TRACEABILITY_MATRIX','PRODUCTION_READINESS_GATES_50','DEFECT_REGISTER']:
    for row in rows(R/(n+'.csv')):
        for key in ['record','proof','evidence']:
            if key in row:
                for ref in row[key].split(' | '):assert (R/ref).is_file(),(n,ref)
proofs={k for t in gates for k in t['evidence'].split(' | ')}
for t in rows(Y/'verified-results.csv'):
    assert digest(R/t['artifact'])==t['artifact_sha256']
    proofs.add(t['artifact'])
for p in [*R.glob('*.md'),*R.glob('*.csv'),*J.rglob('*'),*(R/'qa').glob('*.py'),*(R/'review').iterdir(),*F.glob('gate-results.*'),F/'RELEASE_STATUS.md',F/'blockers.csv',F/'build_identity.json',F/'website-hashes.json',Y/'decision.json',Y/'visual.json',Y/'performance-after.json',X/'fieldwork-language.csv']:
    if p.is_file() and p.name not in ('EVIDENCE_INDEX.csv','attestation.csv'):
        proofs.add(p.relative_to(R).as_posix())
table(J/'attestation.csv',[dict(path=k,sha256=digest(R/k),website_sha256=site,recorded_utc=utc)for k in sorted(proofs)])
print('Attestations',len(proofs),counts,'LCP CLS bytes',lcp,cls,maximum)
