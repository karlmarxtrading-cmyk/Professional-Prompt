# Jago Prompt Professional Academy · RC2

13 Desember 2026 · Paket lokal untuk evaluasi pemilik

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

SHA-256 pohon website adalah `0fb9fd989b4ee3d187fbe753bd6a71506635e3480e34330a3680e2cb7bb787d8`. Rincian rumus terdapat dalam evidence/final/build_identity.json. SHA ZIP luar disampaikan setelah penutupan agar tidak terjadi ketergantungan hash melingkar.

Arsip sebelumnya tetap utuh dan berisi 88 PASS serta 12 BLOCKED. Uji ulang mengoreksi tiga status yang dulu memakai jumlah koleksi. Tidak ada rute yang dihapus. Tabel evidence/final/gate-changes.csv memuat setiap perbedaan. Register hasil, kriteria asli, perintah, lokasi bukti, waktu dan identitas situs ada di gate-results.csv dalam direktori yang sama.

## Pesanan yang dapat dibuktikan

| Pesanan | Sebelumnya | Cocok lokal | Sebagian | Tanpa bukti lengkap lain | Sisa termasuk sebagian |
|---|---:|---:|---:|---:|---:|
| IMG | 5 | 76/200 | 12 | 112 | 124 |
| VID | 0 | 4/50 | 1 | 45 | 46 |
| CMP | 13 | 13/50 | 1 | 36 | 37 |

Dari 282 pesanan awal yang terbuka, 75 kini mempunyai bukti yang cocok dalam peninjauan lokal. Sebanyak 207 tetap terbuka. Angka kecocokan menilai subjek, hasil, tujuan pelajaran dan bukti sumber yang tersedia. Angka tersebut tidak memberikan izin publik atau menjamin pengulangan hasil. Sebagian besar versi internal model tidak diekspos. Waktu pembuatan per video tidak tersedia. Jika bukti itu menjadi syarat wajib penerimaan akhir, keempat kecocokan video juga perlu dikonfirmasi atau diganti.

- Di evidence/final/closure, work-orders.csv mengikat 300 ID asli dan open-orders.csv mengisolasi 207 kekurangan. Semua butir parsial dikeluarkan dari jumlah yang cocok. study-rights.csv memuat 88 latihan dengan pengamatan dan tugas dwibahasa.
- Koleksi memuat 246 keluaran gambar yang memenuhi peran studi, termasuk 46 berkas tambahan. Selain itu ada 74 video asli tanpa suara. Hitungan ini melampaui jumlah kecocokan individual. Lima gambar pilot, 37 penetapan ulang gambar lama, 46 gambar tambahan dan lima pilihan video diperiksa terhadap brief. Sejumlah hasil sengaja ditampilkan untuk mengajarkan cara menemukan kesalahan.
- Ada 87 perbandingan yang memenuhi kriteria koleksi, terdiri dari 13 pesanan dan 74 studi arsip tambahan. CMP18 memiliki dua hasil, seed dan pengaturan sama, serta rubrik. Dua instruksi berubah sekaligus. Untuk menguji pengaruh masing-masing, masih diperlukan percobaan dengan satu perubahan per pasangan. Lihat case-results.json.
- production-queue.csv menyimpan 245 rancangan lama yang belum dijalankan. Rancangan ini tidak menentukan status pesanan terkini. Gunakan closure/work-orders.csv. Lihat juga blockers.csv untuk bukti pendukung PA32, PA36 dan contoh laboratorium.

## Sumber dan hak

Enam SHA arsip cocok. Empat ZIP diperoleh dari sumber publik. Dua kontainer dipulihkan dari materi yang tersedia dan hasilnya identik dengan hash kontrak. Seluruh 5.560 anggota diperiksa. Sebanyak 38 berkas yang terdaftar dalam manifest pengarahan cocok. Hash luar ZIP pengarahan berasal dari catatan terdahulu karena kontainer aslinya tidak ditemukan. Lihat closure/six.json dan closure/guidance.csv.

Pemetaan lanjutan memeriksa 97.140 rekaman struktural dan 58.367 hash rentang berbeda per korpus. Untuk DAIR, 11.757 bentuk berbeda dibandingkan dengan sumber yang dikunci. Terdapat 67 label terpetakan, 73 baris impor, empat pembatas tata letak, dan 11,613 unit yang masih perlu pemeriksaan makna. Petunjuk numerik hanya memprioritaskan pemeriksaan. Kesamaan berkas tidak menjamin kesamaan konteks. Gunakan closure/semantic.json, member-review.csv, span-crosswalk.csv dan localized-units.csv.

Ada 809 baris aset yang diperiksa untuk penggunaan belajar lokal. Tidak ada pengesahan publik atas merek, kemiripan sosok, rekaman suara atau kepentingan pihak ketiga. Izin dan atribusi diperinci di media-rights.csv dan recovery/release-rights.csv. Tidak ada pembelian, model unduhan, inferensi generatif lokal, API berbayar atau pembuatan ulang karya dalam revisi ini.

## Pengujian terhadap build yang sama

- 3.041 berkas situs dengan total 82,677,933 byte, maksimum 858.260 byte. Build bersih identik. Seluruh 1.730 halaman dan 76.660 rujukan lokal diperiksa terhadap bentuk URL bersih pada peladen uji. Permintaan Range dan MIME ada di recovery/limits.json serta closure/pages.json.
- Logo dan 11 berkas identitas, 25 bab, 444 rekaman, 97 istilah, 14 lab awal dan lima mode awal dipertahankan. Total mencakup 40 modul tambahan, 20 lab baru dan 20 proyek unduhan. Seluruh salinan lama diperiksa, dengan pengecualian adaptasi privasi yang dipertahankan.
- 176 kondisi editor baru, sepuluh pemutaran pada editor dan enam pemindaian axe tambahan. Isi yang dikirim ke fungsi clipboard diperiksa di konteks terisolasi. Pemeriksaan tidak menyatakan browser akan mengizinkan clipboard di setiap perangkat.
- Semua 74 video arsip diputar sampai selesai. Pemutaran dipercepat menunjukkan 13 penghitung bingkai atau pembuangan bingkai yang perlu diperiksa. Sebanyak 20 video dari pasangan tersebut diuji kembali pada kecepatan normal. Semua hasil dan percobaan awal tetap tersedia di curated-browser/.
- Chromium, Firefox dan WebKit diuji pada Windows. Matriks uji berbeda per mesin. Bukti akhir mencakup 15.636 sasaran fokus, 282 tampilan, 18 pemeriksaan pohon aksesibilitas, 14 tampilan cetak dan 15,057 kunci bahasa. Pengujian ini belum membuktikan pengalaman pengguna pembaca layar atau tinjauan penutur manusia.
- Median LCP lokal 2228 ms dan CLS 0. Hasil ini berasal dari tiga pengukuran simulasi lokal. Tidak ada data lapangan.
- Lihat evidence/final/commands.md serta tests/command-log.json di dalam direktori itu. Pengikatan hasil pada build dicatat pula melalui evidence-index.json dan SHA256SUMS.txt.

## Gerbang terbuka

| ID | Status | Temuan audit |
|---|---|---|
| MED03 | BLOCKED | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | BLOCKED | 5,560 file records and 97,140 structural units. 536 exact file aliases. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | BLOCKED | 134 English topic decisions and 36 interactive atlas exercises. 264 exact file aliases. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms rehashed. 144 narrow label, import and markup dispositions. 11,613 unresolved. |
| NEW-PED03 | FAIL | 13 of 50 commissioned controlled pairs verified, including 3 pilot and 10 code cases. CMP18 has real results but two changed instructions. The 74 supplemental archive pairs do not replace specific missing experiments. |
| NEW-MED01 | FAIL | 76 of 200 individual briefs match locally, including 5 pilots. The expanded shelf of 246 generated study images cannot satisfy the other 124 assignments. No public release. |
| NEW-MED02 | FAIL | 4 of 50 individual briefs match locally. 74 actual silent videos play. No suitable outputs for 46 commissioned briefs. Dataset does not provide per-video generation time. No public release. |
| NEW-MED04 | BLOCKED | 809 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | BLOCKED | 865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks and 25 further classroom corrections, metadata revisions and a format correction to P098. Human semantic review pending. |
| NEW-A11Y01 | BLOCKED | 136 axe samples, 18 gallery samples, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. 18 Chromium accessibility tree states. No manual screen reader test. |
| NEW-PUB01 | BLOCKED | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | BLOCKED | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | BLOCKED | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |

## Keputusan pemilik dan langkah minimum

1. Lengkapi daftar pesanan terbuka dengan keluaran asli, hak atas masukan dan turunan, serta parameter dan bukti pembanding. Prioritaskan 27 pasangan gambar dan sepuluh pasangan video, sambil memakai kembali hasil revisi yang memenuhi brief individual. Jangan membeli kredit tanpa anggaran.
2. Selesaikan peninjauan semantik pada konteks sumber, pemeriksaan dua bahasa oleh peninjau manusia, dan uji pembaca layar sesuai lembar kerja. Catat setiap kekeliruan dan hasil uji ulang.
3. Pisahkan persetujuan merek, aset dan pengindeksan dari pemilihan host. Ikuti README_DEPLOY.md hanya setelah persetujuan eksplisit. Hingga saat itu pertahankan noindex dan akses lokal.
