# Keputusan rilis privat

**RELEASE_CANDIDATE · HOLD**  
14 Desember 2026. Evaluasi UTC 2026-12-13T23:56:44.381423+00:00. Build SHA-256 fa30417d4153f482fa63db3e1ee80915efd4e21e0cf0d205a607b5526009ac78.

| Bidang | Status | Bukti yang masih diperlukan |
|---|---|---|
| Engineering | HOLD | NEW-A11Y01 memerlukan sesi pembaca layar dengan ucapan nyata pada build ini. |
| Product | HOLD | NEW-I18N01 memerlukan pengesahan editor manusia. MED03 dan NEW-MED04 memerlukan keputusan hak publikasi media per aset. |
| Public release | HOLD | PUB01–03 serta NEW-PUB01–03 menunggu otorisasi host, domain, merek, indeks, penerapan dan pengujian publik. Pemilik membatasi pekerjaan ke lokal. |

| Inventaris 100 gerbang | FINAL_REVISI | Kandidat |
|---|---:|---:|
| PASS | 85 | 87 |
| FAIL | 0 | 0 |
| BLOCKED | 12 | 10 |
| NOT_RUN | 0 | 0 |
| Digantikan pemilik | 3 | 3 |

Sebanyak 87 dari 97 gerbang yang masih berlaku lulus. Sebanyak 85 dari 85 gerbang lulus sebelumnya terkonfirmasi pada cakupan yang dicatat. Gerbang baru yang ditutup adalah NEW-SRC02, NEW-SRC04. Sisa penghambat tercatat dalam evidence/final/blockers.csv. Lihat evidence/release7/resolution.csv untuk diagnosis awal, tindakan dan bukti 12 penghambat, serta changes.csv untuk semua perbedaan.

Klasifikasi BLOCKED berarti pemeriksaan setempat telah dilakukan semaksimal cakupan yang dicatat, dengan syarat lanjutan yang masih belum dipenuhi. Jumlah NOT_RUN pada inventaris tidak menyatakan pengujian manusia atau publik sudah dilakukan. Aktivitas tersebut belum terlaksana. Tidak ada pengeluaran, pendaftaran host, publikasi, penambahan media atau penggunaan layanan generatif.

Tiga kuota lama tetap berstatus SUPERSEDED BY PRODUCT OWNER DECISION. Keputusan tertulis dan hash sumber ada di evidence/release7/owner-decisions.csv. Jumlah pencocokan kontrak yang dipertahankan adalah 122 gambar, 16 video dan 21 studi kasus. Penghitungan ini terpisah dari jumlah berkas, pasangan bahasa dan latihan. Matriks 50 butir kesiapan dan 8 pemeriksaan kualitas memiliki lingkup sendiri. Lihat PRODUCTION_READINESS_GATES_50.csv dan QUALITY_GATES.csv.
\nGerbang di luar sepuluh pembatasan eksternal yang belum lulus pada penutupan pengujian lokal adalah tidak ada.\n
## Identitas dan pelaksanaan

Mulai dari FINAL_REVISI dengan SHA-256 2bbb917315c9edfd059bf3c21cb4d3eb15d6c86be3320ce4812a8c92c383e702 dan 8.122 hash manifes. Hash pohon web sebelumnya 92686d65d007bcbeb48d03a599076fac67a7c42e9913f5a4652d4665f62945a0. Nama berkas tepat sama untuk 3180 keluaran. Terdapat 1401 berkas identik secara byte. Penambahan versi aset pada URL berpengaruh pada HTML secara luas. Perubahan substansi di luar latihan menyangkut informasi penyimpanan dan sidik unduhan demo. Daftar lengkap ada di tree-differences.csv.

- Tercatat 54 laporan pemeriksaan akhir di evidence/release7/execution.json. Pemrosesan hasil aktual menggunakan qa/evaluate.py, qa/records7.py, qa/release_checks.py, qa/registers.py dan qa/reports7.py. Hanya jalur bukti yang ditautkan register terbaru yang dipakai untuk keputusan terkini. Pilot dan bukti historis dipertahankan sebagai pembanding.
- Perbaikan data rusak telah diuji dari build akhir dalam 3 mesin, masing-masing 60 observasi. Pemeriksaan URL, skrip, ZIP demo dan isolasi didokumentasikan dalam SECURITY_AUDIT.md. Lihat DEFECT_REGISTER.csv untuk atribusi status uji ulang.
- 1.772 dokumen, 886 pasangan rute dan 27450 ID lama diperiksa. Tidak ada kegagalan tautan internal pada pengujian statis. Tidak ada navigasi antarbahasa tak diharapkan pada pemeriksaan tautan. Tidak ada galat JavaScript yang belum ditangani pada cakupan lulus. Komponen yang belum divalidasi manusia tetap diberi batas.
- 40 modul profesional, 20 proyek demo, 34 lab dan 20 bab masterclass. 80 kunjungan bab interaktif dan 96 pemeriksaan salin atau unduh. Lihat REQUIREMENT_TRACEABILITY_MATRIX.csv untuk 21 latihan Atlas dan 47 latihan penerapan tambahan.
- Ke-902 aset beserta hash tetap sama. Seluruh 90 MP4 diperiksa dengan FFprobe dan aliran audio maupun video didekode dengan FFmpeg. Dari 90 MP4 terdapat 74 klip generatif arsip, 14 klip studi dan dua rekaman layar. Sebanyak 88 tidak memiliki aliran audio. Ada 8 berkas VTT dan 180 hasil 206 yang diperiksa per byte. Pemeriksaan struktur dan waktu tidak menggantikan pendengaran manusia.
- Perbedaan jumlah bingkai pemutar pasangan pada uji 1× terhadap pembacaan aliran tercatat untuk 5 klip. Uji terpisah mencakup 7 berkas termasuk dua rekaman layar. Jalur bukti ada pada evidence/revision/ffprobe.csv dan frames.json. Angka kodek dan durasi mengikuti hasil ukur.
- Median beranda 2160 ms untuk LCP dan 0.00000 untuk CLS. Transfer maksimum 295,811 byte. Baca PERFORMANCE_REPORT.md untuk pengukuran per halaman, variasi dan batas mesin.
- Telaah sumber atas 5.560 anggota dan 97.140 rentang mengacu ke SOURCE_REVIEW.md. Antrean yang diselesaikan berjumlah 1.152 anggota dan 3.926 identitas bahasa. Kedua hitungan memiliki satuan yang berbeda.

## Verifikasi pengemasan

Uji pendahuluan dari ekstraksi arsip implementasi menghasilkan 3180 hasil build identik dan 58 kunjungan tanpa galat. Identitas implementasi 605dde4192928bc7054f6652c14dedbcac872b01289bd53af8da246ede22fe42. Berkas bukti uji pendahuluan berada pada evidence/release/clean-install.json. Arsip akhir harus lulus verifikasi terpisah. Skrip qa/stage7.py seal melalui qa/package.py memeriksa CRC semua entri, seluruh baris SHA256SUMS, isi EVIDENCE_INDEX, kecocokan sidik sumber, build ulang dalam direktori baru serta kunjungan browser dari hasil ekstraksi sebelum memindahkan berkas ke tujuan. Ringkasan hash ZIP akhir berada di luar ZIP agar tidak bersifat melingkar. Gunakan mode verify sesuai README_DEPLOY.md.
