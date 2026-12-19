# Jago Prompt Professional Academy

**HOLD untuk produksi. Versi ini siap dicoba melalui server lokal.** Kandidat telah ditutup, dibaca, diekstrak dan dibangun ulang. Penilaian 13 Desember 2026, peninjau internal Codex. Tidak ada publikasi, pengindeksan, biaya tambahan, unduhan model, inferensi generatif atau penggunaan API berbayar pada revisi ini.

## Mulai belajar

Ekstrak ZIP secara utuh. Pada direktori yang memuat README_OWNER.md, jalankan perintah berikut.

    python -B -X utf8 tests/serve.py --port 8000

Buka [Jago Prompt](http://127.0.0.1:8000/) lalu pilih Prompt Academy. Pada PA05, coba objek JSON dengan angka yang diberi tanda kutip. Baca diagnosis dan ulangi menggunakan tipe angka. Pada PA37, dengar dua campuran sebelum membuka transkrip. Hentikan server dengan Ctrl+C. Jangan menyajikan seluruh direktori paket. Materi arsip dan bukti di luar website/ bersifat privat.

## Hasil 100 gerbang

| Lingkup | PASS | FAIL | BLOCKED | NOT_RUN | Keputusan |
|---|---:|---:|---:|---:|---|
| Teknis | 49 | 0 | 1 | 0 | HOLD |
| Produk | 39 | 0 | 5 | 0 | HOLD |
| Publikasi | 0 | 0 | 6 | 0 | HOLD |
| Total | 88 | 0 | 12 | 0 | HOLD |

ZIP revisi sebelumnya mencatat 84 PASS, 0 FAIL, dan 16 BLOCKED. Hasil saat ini memakai 60 gerbang warisan serta 40 gerbang tambahan. Angka PASS adalah hitungan gerbang dan tidak mengukur persentase kesiapan. Setiap pesanan khusus yang belum terpenuhi juga menahan penerimaan. Tabel gate-results.csv menyimpan ketentuan, hasil, perintah, waktu, SHA situs, dan pemeriksa.

| Gerbang berubah | Sebelumnya | Sekarang |
|---|---|---|
| SRC01 | BLOCKED | PASS |
| VIS06 | BLOCKED | PASS |
| LOC04 | BLOCKED | PASS |
| NEW-PERF02 | BLOCKED | PASS |

## Perubahan dari ZIP revisi

- [Atlas metode](http://127.0.0.1:8000/methods/) menyediakan 36 soal pemilihan metode dalam enam kelompok. Tiap soal memuat alasan, rujukan dan jalur praktik. Uji interaksi membuka 72 pembahasan di dua bahasa. Saat JavaScript mati, semua soal tetap dapat dibuka.
- SRC01 ditutup berdasarkan empat kecocokan SHA-256. Dua HTML dan satu ZIP dibaca langsung. ZIP GenMedia yang hilang direkonstruksi dari arsip komit hulu dengan mengembalikan nama direktori pembungkus. Seluruh byte hasil cocok dengan hash arsip historis. Sebanyak 1.410 anggota juga diperiksa terpisah.
- LOC04 ditinjau pada 14.330 kunci tampilan, 618 pemakaian label untuk 177 variabel, perilaku kesalahan, 404, pencetakan dan tampilan aksesibilitas. Terdapat 25 koreksi tambahan pada materi, termasuk alur Bab 19. Prompt acuan dipertahankan. VIS06 menggunakan rubrik visual yang ditinjau dan ditandatangani secara internal oleh Codex. Pengesahan ini tidak mewakili peninjau manusia atau pemilik.
- NEW-PERF02 diperiksa dengan inventaris setiap berkas situs, dua profil batas ukuran penerbitan statis yang terdokumentasi, 18 sesi baru serta respons penuh dan dua permintaan rentang per MP4. Tidak ada pengunggahan atau pengujian HTTPS luar. Lihat README_DEPLOY.md.
- Hasil peninjauan internal berada di evidence/final/recovery/. Verifikasi pembaca layar secara manual, persetujuan bahasa oleh manusia, hak publik dan keputusan peluncuran tetap terbuka.

## Pemeriksaan ulang materi yang dipertahankan

- NEW-PED01 dinilai atas kelengkapan 40 pelajaran. Setiap modul memiliki pembahasan contoh lemah dan revisi, bukti respons teks arsip, latihan terpandu, soal transfer berbeda, koreksi setelah percobaan, refleksi dan rubrik dengan syarat gagal wajib. Pengujian meliputi 160 keadaan modul, 52 uji alat dan 12 pemutaran audio. Pekerjaan terbuka berstatus PENDING_REVIEW. Penilaian internal per item ada dalam module-review.csv dan teaching/review.md.
- Tiga WAV dan empat berkas takarir lokal dari edisi terdahulu dipertahankan dan diuji lagi. Cuplikan suara Gibransyah memakai CC BY 3.0. Piano Kimiko Ishizaka dari Open Goldberg Variations menggunakan CC0 1.0. Tingkat musik di B turun 14 dB dengan ujaran yang sama. Bukti, atribusi, perubahan, hasil dekode dan ukuran gelombang ada di sound/. Tidak ada klaim penilaian pendengar independen.
- PA32 memeriksa masukan teks dan gambar acuan dengan kontrak gerak yang sama. Tidak tersedia hasil generasi video teko dari kedua mode tersebut. Naskah kelas PA36 berbeda dari bacaan berlisensi untuk latihan waktu. Diagram dan papan cerita dikerjakan dengan kode serta foto rujukan dan tidak diklaim sebagai media generatif.
- Pemetaan dua bahasa meliputi 2.088 blok buku beku, 94 tabel sumber, tiga rumus MathML, 444 rekaman dan 309 variabel. Pemeriksaan mencakup P094, P098, P105 dan 20 blok latihan Inggris yang diperbaiki pada edisi sebelumnya. Angka serta format diperiksa dalam parity/.
- Laporan parity/interface.md mendokumentasikan pengujian 28 kelompok tombol, 170 halaman dengan ekspor, 62 bentuk kendali, 15.526 sasaran Tab dan 12 alur papan ketik di dua bahasa. Uji keterbacaan dan kontrol tidak menggantikan pemeriksaan manusia dengan pembaca layar.

## Media hasil generasi dan pekerjaan yang masih terbuka

- Terdapat 200 gambar terhitung dari lima hasil pilot, 158 studi mandiri dan 37 hasil kedua pasangan terkendali. Versi awal, tambahan sepuluh referensi beratribusi, poster dan turunan gambar dikecualikan.
- Sebanyak 74 video hasil generasi tanpa suara dari 37 pasangan diputar sampai akhir. Pengujian dipercepat melaporkan hitungan di atas 41 pada empat klip. Seluruh delapan klip dari pasangan terkait diputar ulang pada kecepatan normal, masing-masing 41 bingkai tanpa bingkai terlewat. Rekaman layar pendidikan dikecualikan dari kuota.
- Sebanyak 87 perbandingan nyata mencakup 3 pasangan pilot, 10 perbandingan kode, 37 pasangan gambar dan 37 pasangan video. Jumlah ini memakai strategi akuisisi. Sisa pesanan khusus tetap **195 IMG, 50 VID dan 37 CMP**. Hanya kecocokan per ID yang memenuhi brief khusus. Lihat production-queue.csv, case-results.json dan acquisition/work-register.csv.
- Referensi sumber lama tersimpan dalam inputs.json dan revision.json. Laporan membedakan bukti historis delapan masukan dari pemeriksaan empat berkas warisan dan tiga arsip tambahan. Sebanyak 5.560 anggota sumber dan 97.140 unit struktural terdata, dengan 536 salinan berkas identik. Terdapat 134 keputusan topik DAIR, 965 halaman lokal dan 11.757 bentuk teks atau contoh yang belum diputuskan kesetaraan maknanya. Baca recovery/source-review.json dan localized-queue.csv.

## Bukti pengujian

Dibanding ZIP revisi sebelumnya, terdapat 1736 berkas situs berubah, 1 tambahan dan 0 hilang. Seluruh 1.040 jalur dan 15.356 ID historis tetap ada. Situs sekarang memuat 865 pasangan rute, 34 laboratorium dan 20 proyek. Hasil build bersih sama pada 2994 berkas situs dengan total 78391147 byte. Median LCP pada tiga pengukuran seluler lokal sebesar 1872 ms dengan median CLS 0. Hasil ini hanya berlaku untuk lingkungan pengujian.

SHA-256 situs `83f20ad2c6225811501e90265da959d1cef23c64b26901f30bfe98281dd2f5e4`

SHA-256 ZIP pendahulu `74b408137f769e6b9bd2a4af62468ee6aaa6d6c99bc63954382628817a528890`

- evidence/prior-revision/ menyimpan ringkasan kondisi ZIP sebelum revisi. evidence/final/ menyimpan laporan terbaru. Periksa gate-changes.csv untuk seluruh perbandingan.
- tests/command-log.json di bawah evidence/final memuat 55 kelompok eksekusi dengan kode keluar dan waktu nyata. Pengukuran asesmen dan inventaris dapat selesai dengan kode nol saat keputusan terkait masih BLOCKED. tests/retries.json dan recovery/pre-fix/ merekam temuan serta perbaikan. Fontconfig memberi peringatan cache yang tidak dapat ditulis saat penyiapan lembar kontak. Keempat JPEG tetap terbentuk dan diperiksa.
- Register media-rights.csv dan recovery/release-rights.csv mencakup 763 berkas termasuk turunan, takarir dan audio. Izin pemakaian lokal tidak menyatakan izin peluncuran publik. Pemeriksaan produksi memerlukan persetujuan manusia, merek, domain, penyedia hosting dan keputusan indeks.
- SHA256SUMS.txt mencakup seluruh berkas paket selain dirinya. tests/packaging.json di bawah evidence/final merekam ekstraksi kandidat. Setelah laporan diperbarui, tests/archive.py menutup, membaca dan mengekstrak versi final sekali lagi sebelum menyerahkan arsip. Nilai SHA-256 ZIP akhir diberikan terpisah untuk menghindari rujukan melingkar.

## Gerbang yang belum dapat ditutup

| ID | Hasil pemeriksaan atau bukti yang diperlukan |
|---|---|
| MED03 | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | Owner domain, host and deployment approval absent. |
| PUB02 | Public rights, brand and indexing decision absent. |
| PUB03 | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | 5,560 file records and 97,140 structural units. 536 exact file aliases. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | 134 English topic decisions and 36 interactive atlas exercises. 264 exact file aliases. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms beyond literal English matches need semantic review. |
| NEW-MED04 | 763 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | 865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks and 25 further classroom corrections, metadata revisions and a format correction to P098. Human semantic review pending. |
| NEW-A11Y01 | 136 axe samples, 18 gallery samples, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. 18 Chromium accessibility tree states. No manual screen reader test. |
| NEW-PUB01 | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
