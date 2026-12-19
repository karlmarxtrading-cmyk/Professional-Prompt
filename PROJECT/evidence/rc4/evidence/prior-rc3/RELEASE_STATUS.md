# Jago Prompt Professional Academy · RC3

14 Desember 2026 · Paket lokal untuk evaluasi pemilik

**Belum memenuhi seluruh kontrak produksi.** Arsip kandidat telah diekstrak dan dibangun ulang. Arsip penyerahan juga harus lolos uji yang sama sebelum dipindahkan ke nama akhir.

| Keputusan | Status | Alasan |
|---|---|---|
| ENGINEERING GO | HOLD | Pemeriksaan pembaca layar langsung masih terbuka. |
| PRODUCT GO | HOLD | Bukti pesanan, pemeriksaan makna, peninjauan manusia dan izin publik belum lengkap. |
| ARTIFACT READY | READY | Manifest mencakup seluruh isi kecuali berkas manifest itu sendiri. |
| PUBLIC RELEASE GO | HOLD | Tidak ada izin, domain, penerbitan atau pengujian host publik. |

## Hasil 60 gerbang awal dan 40 tambahan

| Kelompok | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|
| Teknis | 49 | 0 | 1 |
| Produk | 36 | 3 | 5 |
| Publikasi | 0 | 0 | 6 |
| Total | 85 | 3 | 12 |

SHA-256 pohon website adalah `2a8f15395225c01de91aa03a5221a50818c0b69c05e7407c38377610d8b6ac05`. Rincian rumus terdapat dalam evidence/final/build_identity.json. SHA ZIP luar disampaikan setelah penutupan agar tidak terjadi ketergantungan hash melingkar.

Arsip RC2 tetap utuh dengan 85 PASS, 3 FAIL dan 12 BLOCKED. Tidak ada gerbang yang diturunkan setelah verifikasi arsip. Tidak ada rute yang dihapus. Tabel evidence/final/gate-changes.csv memuat setiap perbedaan. Register hasil, kriteria asli, perintah, lokasi bukti, waktu dan identitas situs ada di gate-results.csv dalam direktori yang sama.

## Pesanan yang dapat dibuktikan

| Pesanan | Sebelumnya | Cocok lokal | Sebagian | Tanpa bukti lengkap lain | Sisa termasuk sebagian |
|---|---:|---:|---:|---:|---:|
| IMG | 76 | 106/200 | 5 | 89 | 94 |
| VID | 4 | 10/50 | 1 | 39 | 40 |
| CMP | 13 | 16/50 | 1 | 33 | 34 |

Dari 207 pekerjaan yang belum selesai di RC2, peninjauan ini menerima 39 kecocokan tambahan dan menyisakan **168**. Jumlah ini mencakup tujuh contoh yang masih parsial. Tidak ada pekerjaan yang dihitung dua kali. Waktu pada data sumber hanya mencerminkan tingkat ketelitian yang tersedia. Beberapa model tidak menyertakan versi internal atau seed.

- Register aktif ada di evidence/final/final-review/work-orders.csv. Gunakan open-orders.csv untuk sisa, new-matches.csv untuk perubahan, lessons.csv untuk 38 latihan, dan sources.json untuk asal setiap hasil. Direktori closure menyimpan pemeriksaan ruang lingkup sebelumnya. Arsip keputusan RC2 ada di evidence/prior-rc2.
- RC3 menambah 32 latihan gambar dan enam video. Dua gambar revisi berfungsi sebagai sisi B dari perbandingan pesanan gambar yang sudah terpenuhi. Satu gambar A memakai kembali D14A. Tidak ada tambahan kuota untuk panel masukan, gambar A, poster atau rekaman layar.
- Koleksi belajar memuat 278 hasil gambar dan 80 video hasil generasi, termasuk contoh diagnostik. Hanya kecocokan per brief yang masuk tabel di atas. Dari 90 pasangan yang dapat dibandingkan, 16 cocok dengan pesanan dan 74 terdapat di koleksi tambahan.
- CMP21, CMP24 dan CMP25 memakai pasangan arsip dengan seed, ukuran, sampler, langkah, CFG dan hash kontributor yang sama. Penilaian dilakukan sesudah eksperimen dan tidak membuktikan maksud pengunggah. CMP18 tetap parsial karena dua instruksi berubah bersamaan. Lihat case-results.json dan final-review/case-reviews.json.
- production-queue.csv memuat rancangan sebelumnya. Blokir tambahan pada contoh PA32, PA36 dan laboratorium dijelaskan di blockers.csv.

## Sumber dan hak

Enam SHA arsip cocok. Empat ZIP diperoleh dari sumber publik. Dua kontainer dipulihkan dari materi yang tersedia dan hasilnya identik dengan hash kontrak. Seluruh 5.560 anggota diperiksa. Sebanyak 38 berkas yang terdaftar dalam manifest pengarahan cocok. Hash luar ZIP pengarahan berasal dari catatan terdahulu karena kontainer aslinya tidak ditemukan. Lihat closure/six.json dan closure/guidance.csv.

Pemetaan mencakup 97.140 rekaman struktural dan 58.367 hash rentang berbeda per korpus. Dari 11.757 bentuk lokal DAIR, 144 sudah diklasifikasikan pada tahap awal. Pemeriksaan ini mengenali 1.146 unit tambahan, termasuk 905 sitasi dengan judul serta URL yang cocok. Masih ada 10.467 unit terbuka. Lihat final-review/locale.json dan localized-open.csv. Persamaan sitasi tidak membuktikan kesamaan seluruh isi.

Ada 860 baris aset yang diperiksa untuk penggunaan belajar lokal. Tidak ada pengesahan publik atas merek, kemiripan sosok, rekaman suara atau kepentingan pihak ketiga. Izin dan atribusi diperinci di media-rights.csv dan recovery/release-rights.csv. Tidak ada pembelian, model unduhan, inferensi generatif lokal, API berbayar atau pembuatan ulang karya dalam revisi ini.

## Pengujian terhadap build yang sama

- 3.092 berkas situs dengan total 120,938,772 byte, maksimum 6.551.222 byte. Build bersih identik. Seluruh 1.730 halaman dan 76.928 rujukan lokal diperiksa terhadap bentuk URL bersih pada peladen uji. Permintaan Range dan MIME ada di recovery/limits.json serta closure/pages.json.
- Logo dan 11 berkas identitas, 25 bab, 444 rekaman, 97 istilah, 14 lab awal dan lima mode awal dipertahankan. Total mencakup 40 modul tambahan, 20 lab baru dan 20 proyek unduhan. Seluruh salinan lama diperiksa, dengan pengecualian adaptasi privasi yang dipertahankan.
- 252 kondisi editor dua bahasa, 22 pemutaran dalam editor dan 20 pemeriksaan aksesibilitas axe untuk kondisi terbuka. Isi yang dikirim ke fungsi clipboard diperiksa di konteks terisolasi. Pemeriksaan tidak menyatakan browser akan mengizinkan clipboard di setiap perangkat.
- Enam video tambahan diputar pada kecepatan normal melalui aplikasi. Peramban mencatat 797 bingkai yang cocok dengan dekode penuh, tanpa bingkai terbuang. Bukti tersedia di final-review/normal-playback.json.
- Semua 74 video arsip diputar sampai selesai. Pemutaran dipercepat menunjukkan 5 penghitung bingkai atau pembuangan bingkai yang perlu diperiksa. Sebanyak 6 video dari pasangan tersebut diuji kembali pada kecepatan normal. Semua hasil dan percobaan awal tetap tersedia di curated-browser/.
- Chromium, Firefox dan WebKit diuji pada Windows. Matriks uji berbeda per mesin. Bukti akhir mencakup 15.676 sasaran fokus, 282 tampilan, 18 pemeriksaan pohon aksesibilitas, 14 tampilan cetak dan 15,361 kunci bahasa. Pengujian ini belum membuktikan pengalaman pengguna pembaca layar atau tinjauan penutur manusia.
- Median LCP lokal 1996 ms dan CLS 0. Hasil ini berasal dari tiga pengukuran simulasi lokal. Tidak ada data lapangan.
- Lihat evidence/final/commands.md serta tests/command-log.json di dalam direktori itu. Pengikatan hasil pada build dicatat pula melalui evidence-index.json dan SHA256SUMS.txt.

## Gerbang terbuka

| ID | Status | Temuan audit |
|---|---|---|
| MED03 | BLOCKED | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | BLOCKED | 5,560 file records and 97,140 structural units. 536 exact file aliases. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | BLOCKED | 134 English topic decisions and 36 interactive atlas exercises. 264 exact file aliases. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms rehashed. 144 narrow initial dispositions plus 1,146 verified pointers, navigation, labels and availability notices. 10,467 unresolved. |
| NEW-PED03 | FAIL | 16 of 50 commissioned pairs verified. Three pilot, ten code and three matched archival trials with recorded controls. CMP18 has real results but two changed instructions. The 74 supplemental archive pairs do not replace specific missing experiments. |
| NEW-MED01 | FAIL | 106 of 200 individual briefs match locally. The 278 outputs in the broader study collection do not cover the other 94 assignments. No public release. |
| NEW-MED02 | FAIL | 10 of 50 individual briefs match locally. 80 actual silent videos play. 40 remaining briefs. Generation timestamps and model versions not always provided. No public release. |
| NEW-MED04 | BLOCKED | 860 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | BLOCKED | 865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks and 25 further classroom corrections, metadata revisions and a format correction to P098. Human semantic review pending. |
| NEW-A11Y01 | BLOCKED | 136 axe samples, 18 gallery samples, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. 18 Chromium accessibility tree states. No manual screen reader test. |
| NEW-PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |

## Keputusan pemilik dan langkah minimum

1. Lengkapi daftar pesanan terbuka dengan keluaran asli, hak atas masukan dan turunan, serta parameter dan bukti pembanding. Prioritaskan 24 pasangan gambar dan sepuluh pasangan video, sambil memakai kembali hasil revisi yang memenuhi brief individual. Jangan membeli kredit tanpa anggaran.
2. Selesaikan peninjauan semantik pada konteks sumber, pemeriksaan dua bahasa oleh peninjau manusia, dan uji pembaca layar sesuai lembar kerja. Catat setiap kekeliruan dan hasil uji ulang.
3. Pisahkan persetujuan merek, aset dan pengindeksan dari pemilihan host. Ikuti README_DEPLOY.md hanya setelah persetujuan eksplisit. Hingga saat itu pertahankan noindex dan akses lokal.
