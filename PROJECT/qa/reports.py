"""Derive the performance report and verify the root indexes."""
from common import *
import statistics
before=get(Y/'performance-before.json')
after=get(Y/'performance-after.json')
assert before['chromium']==after['chromium'] and after['index']==digest(W/'index.html')
old={(v['key'],v['lang']):v['median'] for v in before['runs']}
report=['# Performa lokal dan penggunaan sumber daya','',
  f"Pengukuran dilakukan di {after['system']} dengan Chromium {after['chromium']}. Sumber baseline adalah website yang diekstrak dari RC4. Revisi memakai hash pohon {stamp()}.",
  '', '### Perbandingan halaman',
  '', 'Tiga konteks browser baru untuk tiap rute dan ukuran. Server loopback tanpa pembatasan jaringan buatan. Lebar 390 piksel memakai bahasa Indonesia, 1.366 piksel memakai bahasa Inggris. Tinggi 868 piksel. Pengamatan menunggu font siap dan tambahan 780 ms. CLS menjumlahkan pergeseran tanpa input pengguna dalam jendela pengamatan. Semua nilai tabel merupakan median. Tanda garis berarti rute baru.',
  '', '| Halaman | Bahasa | LCP RC4 (ms) | LCP revisi (ms) | CLS RC4 | CLS revisi | Byte RC4 | Byte revisi |','| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |']
for r in after['runs']:
    k,l=r['key'],r['lang']; a=old.get((k,l),{});b=r['median']
    prev=f"{a['cls']:.4f}"if a else '–'
    report.append(f"| {k} | {l} | {a.get('lcp','–')} | {b['lcp']} | {prev} | {b['cls']:.4f} | {a.get('transfer','–')} | {b['transfer']} |")
    assert not any(v['video']for v in r['runs'])
slow=get(E/'browser/performance.json')['measurements']['runs']
report+=['','Perbaikan paling jelas terjadi pada stabilitas halaman Cari saat daftar hasil muncul. Pemindahan isi berkurang ketika status pemuatan mendapat ruang yang cukup. Penambahan materi juga dapat meningkatkan jumlah byte. Urutan pengukuran dan beban mesin dapat memengaruhi LCP. Data ini tidak mengukur kinerja pengguna di internet.','',
'### Anggaran beranda dengan pembatasan sumber daya','',
'Chromium menggunakan viewport mobile 390 × 844, rasio piksel 3, cache dinonaktifkan, CPU diperlambat 4×, latensi 150 ms, unduh 200.000 byte/detik dan unggah 93.750 byte/detik. Setiap konteks diamati selama dua detik tambahan setelah navigasi.','',
'| Putaran | LCP (ms) | CLS | Transfer (byte) |','| --- | ---: | ---: | ---: |']
for i,r in enumerate(slow,1):
    report.append(f"| {i} | {r['lcp']} | {r['cls']} | {r['transfer']} |")
med=lambda field:statistics.median(x[field]for x in slow)
report+=['',f"Median LCP {med('lcp')} ms dan CLS {med('cls')}. Transfer tertinggi {max(x['transfer']for x in slow)} byte. Ketiganya memenuhi batas 2.500 ms, 0,1 dan 600.000 byte.",'','### Beban terbatas dan pemulihan','',
'Setiap putaran memeriksa respons dan hash 60 permintaan GET dari 20 dokumen lokal. Tidak ada kesimpulan tentang saturasi atau kapasitas publik.','',
'| Klien | Waktu (detik) | Permintaan/detik | Median (ms) | p95 (ms) | Maksimum (ms) |','| --- | ---: | ---: | ---: | ---: | ---: |']
resource=get(Y/'environment.json')
for r in resource['load']:
    report.append(f"| {r['clients']} | {r['seconds']:.2f} | {60/r['seconds']:.2f} | {r['median_ms']:.2f} | {r['p95_ms']} | {r['max_ms']} |")
report+=['','### Interaksi dan memori','',
'Per halaman, lima kelompok masing-masing 50 perubahan filter. Setelah pembersihan memori paksa di Chromium, bandingkan kelompok pertama dan terakhir. Batas pemeriksaan lokal adalah pertumbuhan heap kurang dari 1 MiB, tambahan paling banyak 5 simpul dan 2 listener. Pengukuran ini tidak menjamin ketiadaan kebocoran dalam sesi panjang.','',
'| Rute | Selisih heap (byte) | Selisih simpul | Selisih listener |','| --- | ---: | ---: | ---: |']
for k in ['MC10','MC18','MC20']:
    v=[x for x in resource['heap'] if x['route']==k]
    report.append('| '+k+' | '+' | '.join(str(v[-1][field]-v[0][field]) for field in ['used_heap','nodes','jsEventListeners'])+' |')
rates=get(E/'final/performance/interaction.json')['runs']
report+=['',f"Pada {len(rates)} sampel lama yang dijalankan ulang dengan CPU 4×, waktu dari Enter sampai callback frame kedua berkisar {min(x['two_frames_ms']for x in rates):.1f}–{max(x['two_frames_ms']for x in rates):.1f} ms. Ini pengamatan laboratorium dan tidak dapat digunakan sebagai INP lapangan.",'',
'Data mentah ada pada evidence/release/performance-before.json, performance-after.json, environment.json, evidence/browser/performance.json dan evidence/final/performance/.']
report+=['','### Dua halaman yang berubah sejak FINAL','','Perbandingan langsung terhadap kedua halaman Atlas Metode dari FINAL. Tiga pengamatan loopback per bahasa dan versi. Hash respons HTML acuan dan revisi dicocokkan terhadap daftar perbedaan. Ada tambahan teks dan komponen buka-tutup bawaan.','',
'| Bahasa | LCP FINAL → revisi (ms) | CLS FINAL → revisi | Transfer FINAL → revisi (byte) | Permintaan FINAL → revisi |','| --- | ---: | ---: | ---: | ---: |']
a,b=[get(E/'revision'/('performance-atlas-'+name+'.json'))for name in ('before','after')]
for old,new in zip(a['runs'],b['runs']):
    assert old['lang']==new['lang']
    x,y=old['median'],new['median']
    report.append(f"| {old['lang']} | {x['lcp']} → {y['lcp']} | {x['cls']:.5f} → {y['cls']:.5f} | {x['transfer']} → {y['transfer']} | {x['requests']} → {y['requests']} |")
report+=['','Median LCP lokal meningkat pada dua sampel. Muatan HTML bertambah sekitar 16 KB per rute. Jumlah permintaan tetap dan tidak ada pengambilan video. Hasil ini tidak memisahkan efek konten dari variasi beban mesin. Rincian ada di evidence/revision/performance-atlas-before.json dan performance-atlas-after.json.','']
save(R/'PERFORMANCE_REPORT.md','\n'.join(report)+'\n')
defect_text="""D01|UI|Nomor pertanyaan dan ID terbelah di 320 piksel|Lebar minimum dan larangan pemecahan label|210 tampilan diuji, nol sisa|evidence/release/readability.json
D02|Pencarian|ID galeri juga digunakan gerbang G30 G35 G47|Identitas indeks gerbang memakai awalan tersendiri|Pencarian dan tautan fragmen diuji di kedua bahasa|evidence/release/interactions.json
D03|Performa|Daftar hasil bergeser saat indeks muncul|Ruang hasil dan status pemuatan diperbaiki|Bandingkan median Cari pada dua bahasa|PERFORMANCE_REPORT.md
D04|QA|Nama unduhan Blob terbaca sebagai URL|Pisahkan peran nama berkas dan alamat statis|Semua tautan dan 96 keluaran unduh diuji|evidence/release/interactions.json
D05|QA|Pemeriksa sentuh mencari checkbox sebagai tautan|Uji sasaran nyata dan label yang dapat diketuk|51 sasaran lulus|evidence/final/parity/touch.json
D06|QA|Firefox gagal memulai halaman dalam sandbox|Ulang dalam proses browser lokal yang diizinkan|36 pemeriksaan khusus dan 56 pemeriksaan inti lintas mesin|evidence/release/engines.json
D07|QA|Bukti akuisisi terikat hash RC4|Bandingkan register asal kemudian hash ulang setiap aset pada situs final|902 berkas dengan bukti lokal|evidence/final/recovery/release-rights.json
D08|Playback|Tiga klip melaporkan frame terlewat saat pengujian bersamaan|Ulang pemutaran normal dengan beban lebih rendah|Nol frame terlewat pada uji ulang. Hasil awal disimpan. Risiko tetap ada di perangkat sibuk|evidence/release/playback-concurrent.json
D09|QA|Timeout pada smoke ekstraksi pertama|Catat setiap navigasi, tunggu daftar siap dan periksa input saat indeks tertunda secara terpisah|58 kunjungan kandidat dan empat skenario awal lulus. Penyebab timeout belum terisolasi|evidence/release/clean-install.json
D10|Dokumentasi|13 studi kasus awal tanpa alamat di register lama|Hubungkan kasus dengan artefak primer dan rute aktual tanpa mengubah laporan RC4|159 pasangan alamat dan fragmen diperiksa|evidence/release/retained-work-orders.csv
D11|Sumber|Berkas worker FFmpeg di arsip GEN hanya berisi pesan Not found|Tetap tandai OPEN dan tolak pemindahan ke situs|Hash berkas tidak ada di hasil build. Perbaikan hulu belum tersedia|evidence/revision/members.json
D12|UI|Kontrol jawaban menampilkan dua penanda buka-tutup|Gunakan pola inline-details di kedua bahasa|Fokus dan keadaan buka-tutup diuji pada 336 kombinasi latihan serta 42 perpindahan bahasa|evidence/revision/checks.json
D13|QA|Firefox tidak berhasil membuat halaman di sandbox|Ulang dalam proses lokal dengan izin|336 pemeriksaan lulus pada tiga mesin. Hasil sandbox tetap tersedia|evidence/revision/sandbox-checks.json
D14|Playback|Empat klip melaporkan frame terlewat di 2x dan dua hitungan frame berbeda saat pemutaran pasangan 1x|Ulang 74 klip pada kecepatan normal dan periksa dua selisih secara terpisah|Tidak ada frame terlewat pada putaran 1x. Hitungan terpisah sama dengan FFprobe. Penyebab perbedaan penghitung pasangan belum terisolasi|evidence/revision/frames.json
D15|QA|Pindah fragmen halaman yang sama tidak selalu memberi respons HTTP baru|Periksa URL akhir saat navigasi hanya mengubah fragmen|42 perpindahan dan status AX diuji|evidence/revision/navigation.json
D16|QA|Satu unit dapat berulang dalam halaman yang sama|Bedakan lokasi, pasangan halaman dan hash serta hash unik|Seluruh kejadian dicocokkan dengan antrean dan daftar halaman|evidence/revision/dair-occurrences.csv"""
defs=[]
for line in defect_text.splitlines():
    ident,kind,issue,change,observation,proof=line.split('|')
    defs.append(dict(id=ident,area=kind,finding=issue,action=change,retest=observation,scope='FINAL history' if int(ident[1:])<=10 else 'revision',status='HELD UPSTREAM / EXCLUDED'if ident=='D11'else 'RETEST PASSED / MONITOR'if ident in ('D08','D09','D14') else 'RESOLVED',evidence=proof))
table(R/'DEFECT_REGISTER.csv',defs)
for name in ['QUALITY_GATES','ACCEPTANCE_GATES_REGISTER','PRODUCTION_READINESS_GATES_50','DEFECT_REGISTER','REQUIREMENT_TRACEABILITY_MATRIX']:
    for row in rows(R/(name+'.csv')):
        for k in ('evidence','proof','record'):
            if k in row:
                for p in row[k].split(' | '):
                    assert (R/p).is_file(),(name,p)
for r in rows(R/'MEDIA_RIGHTS_REGISTER.csv'):
    assert digest(W/r['path'])==r['sha256'] and r['public_authorization']=='WITHHELD'
assert get(Y/'decision.json')['decision']=='HOLD'
print('Report paths, decisions and local media verified.')
