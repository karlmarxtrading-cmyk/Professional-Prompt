"""Read-only site review. Candidate and sealed outputs use the same gate ledger."""
from validate import *
def release(stats):
 g=rows(E/'gate-results.csv');build=get(E/'build_identity.json');rev=get(E/'revision.json')
 shifts=rows(E/'gate-changes.csv');previous=get(E.parent/'prior-rc3/gate-results.json')
 prior={r['id']:r['status']for r in previous};stamp=build['website_sha256']
 assert prior==rev['previous_status'] and collections.Counter(prior.values())=={'PASS':85,'FAIL':3,'BLOCKED':12}
 assert not rev['removed'] and rev['website_sha256']==stamp and treeID(tree(W))==stamp
 assert len(g)==len(shifts)==100 and set(prior)=={x['id']for x in g}
 done=all(r['status']=='PASS'for r in g if r['id'] in ('NEW-TECH04','ENG11'))
 changes={v['id']for v in shifts if v['previous']!=v['current']}
 assert changes==(set()if done else {'NEW-TECH04','ENG11'}),changes
 assert {v['id']for v in shifts if v['current']=='FAIL'}=={'NEW-MED01','NEW-MED02','NEW-PED03'}
 totals=get(E/'acquisition/totals.json');assert totals['website_sha256']==stamp
 missing=rows(E/'blockers.csv');C=E/'rc4';orders=rows(C/'work-orders.csv')
 assert totals['images']['counted']==299 and totals['video']['generated']==88
 for label,n in [('IMG',78),('VID',34),('CMP',29)]:
  lhs={x['id']for x in missing if x['id'].startswith(label)}
  assert len(lhs)==n and lhs=={x['id']for x in orders if x['id'].startswith(label) and x['status']!='MATCH_LOCAL'}
 cases=get(E/'case-results.json')
 assert sum(r['comparable']for r in cases)==95 and sum(r['comparable']for r in cases[:50])==21
 assert len(rows(E/'module-review.csv'))==40 and len(rows(E/'media-rights.csv'))==902
 assert all(x['website_sha256']==stamp for x in g)
 for name in ['id0','id10','en0','en10']:
  photo=(E/'project-review'/(name+'.jpg')).read_bytes()
  assert photo[:2]==b'\xff\xd8' and photo[-2:]==b'\xff\xd9' and len(photo)>10000
 def line(label,k):
  return '| '+label+' | '+' | '.join(str(stats[k].get(status,0))for status in ['PASS','FAIL','BLOCKED'])+' |'
 report='\n'.join(line(s,k) for s,k in [('Teknis','technical'),('Produk','product'),('Publikasi','publication'),('Total','all')])
 p=get(E.parent/'browser/performance.json')['measurements'];s=get(C/'locale.json')
 film=get(E/'curated-browser/video.json')['playback'];replay=get(E/'curated-browser/replay.json')['playback']
 anomalies=sum(bool(r['dropped'] or r['frames']!=41)for r in film)
 loc=get(E/'recovery/locale-stats.json')
 openlist='\n'.join('| '+r['id']+' | '+r['status']+' | '+r['actual'].replace('|','/')+' |'for r in g if r['status']!='PASS')
 status='CANDIDATE_VERIFIED' if done else 'PENDING'
 checkpoint='Arsip kandidat telah diekstrak dan dibangun ulang. Arsip penyerahan juga harus lolos uji yang sama sebelum dipindahkan ke nama akhir.' if done else 'Pemeriksaan arsip masih berjalan.'
 assert sum(r['status']=='PASS' for r in g)==(85 if done else 83)
 assert len(rows(C/'new-matches.csv'))==27 and len(rows(C/'open-orders.csv'))==141 and s['after']==9414
 assert set(x['id']for x in rows(C/'new-matches.csv'))|set(x['id']for x in rows(C/'open-orders.csv'))==set(x['id']for x in rows(E.parent/'prior-rc3/final-review/open-orders.csv'))
 assert len(rev['changed'])==5 and len(rev['added'])==44
 txt=f"""# Jago Prompt Professional Academy · RC4

**HOLD untuk produksi dan publikasi.** Paket lokal ini berisi 1.730 halaman dalam bahasa Indonesia dan Inggris. Situs dapat dipakai untuk belajar dan diuji dari komputer sendiri. Belum ada deployment, uji domain, persetujuan penggunaan merek atau izin pengindeksan.

## Hasil pemeriksaan per 14 Desember 2026

| Kelompok | PASS | FAIL | BLOCKED |
| --- | ---: | ---: | ---: |
{report}

{checkpoint} Status berkas arsip saat laporan dibuat ialah **{status}**. Status ini terpisah dari keputusan produksi di atas. Lihat [hasil setiap gerbang](evidence/final/gate-results.csv), [perubahan dari RC3](evidence/final/gate-changes.csv) dan [bukti setiap hambatan](evidence/final/blockers.csv).

## Hasil pemulihan media

| Brief asli | Target | RC3 | Tambahan RC4 | RC4 | Terbuka |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gambar | 200 | 106 | 16 | 122 | 78 |
| Video | 50 | 10 | 6 | 16 | 34 |
| Studi kasus | 50 | 16 | 5 | 21 | 29 |
| **Jumlah** | **300** | **132** | **27** | **159** | **141** |

Daftar ID, brief dan rute ada di [27 pekerjaan selesai](evidence/final/rc4/new-matches.csv), [141 pekerjaan terbuka](evidence/final/rc4/open-orders.csv) dan [rekonsiliasi seluruh pekerjaan](evidence/final/rc4/work-orders.csv). Empat gambar dan dua video parsial tetap dihitung terbuka. Status MATCH_LOCAL berlaku untuk kecocokan lokal dengan brief dalam CSV. Arsip menyertakan prompt yang dipakai sumber. Aset ini tidak dipesan langsung dari model dengan prompt rancangan tim.

Koleksi belajar yang lebih luas memiliki 299 keluaran gambar dan 88 video generatif tanpa suara. Delapan video baru dapat diputar. VID014 dan VID024 hanya memenuhi sebagian kriteria. Lima kasus baru menggunakan dua hasil masing-masing dan satu perubahan prompt. Keluaran awal, poster, rekaman layar dan bahan referensi tidak menambah kuota. Lima hasil revisi berfungsi sebagai bagian eksperimen pada ID gambar yang sudah terpenuhi di RC3. Tidak ada perbandingan antarmodel yang diklaim sebagai bukti revisi prompt.

## Memeriksa paket

1. Ikuti [panduan lokal](README_DEPLOY.md) dan [latihan pemilik](README_OWNER.md). Untuk memperoleh bukti per media, baca [catatan kurasi](evidence/final/rc4/README.md), [registrasi hak](evidence/final/media-rights.csv) dan [audit hak tambahan](evidence/final/rc4/rights-review.csv).
2. Bandingkan [ringkasan RC3 dan RC4](evidence/final/rc4/rc3-vs-rc4.md) dengan [catatan uji](evidence/final/tests/command-log.json) serta [pemeriksaan ulang](evidence/final/rc4/retests.json). Lampiran arsip historis tetap memakai angka edisinya masing-masing. Dokumen status ini berlaku untuk RC4.
3. Pada akar ekstraksi, periksa SHA256SUMS.txt atau jalankan pemeriksa ZIP dalam README_DEPLOY.md. Hash pohon website/ dengan {build['files']} berkas dan {build['bytes']:,} byte ialah `{stamp}`. Hash ZIP disampaikan terpisah untuk menghindari ketergantungan hash pada dirinya sendiri.

Uji 90 berkas MP4 mencakup dua rekaman layar. Pemutaran dipercepat pada koleksi lama menimbulkan {anomalies} perbedaan hitungan bingkai atau bingkai terlewat. Pemeriksaan ulang pada kecepatan normal untuk {len(replay)} klip pasangan dicatat terpisah. Delapan video baru diperiksa pada kecepatan normal sampai selesai. Median LCP lokal beranda {p['median_lcp_ms']} ms dan median CLS {p['median_cls']}. Ini pengukuran lokal dalam lingkungan uji.

## Gerbang yang belum lolos

| Gerbang | Status | Bukti atau hambatan |
| --- | --- | --- |
{openlist}

Pengujian internal dilakukan oleh Codex. Belum ada pengesahan editorial independen terhadap kedua bahasa maupun uji dengan pembaca layar manusia. Izin dataset dan bukti sumber per aset tidak memastikan izin seluruh pihak ketiga atau kelayakan merek untuk publikasi komersial. Simpan arsip lengkap secara privat.
"""
 for f in [R/'RELEASE_STATUS.md',E/'RELEASE_STATUS.md']:f.write_text(txt,encoding='utf8',newline='\n')
 print('Artifact',status,'SHA',stamp)
