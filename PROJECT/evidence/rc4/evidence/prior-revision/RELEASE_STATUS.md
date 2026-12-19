# Jago Prompt Professional Academy

**HOLD untuk produksi. Versi ini siap dicoba melalui server lokal.** Kandidat telah ditutup, dibaca, diekstrak dan dibangun ulang. Penilaian 13 Desember 2026, peninjau internal Codex. Tidak ada publikasi, pengindeksan, biaya tambahan, unduhan model, inferensi generatif atau penggunaan API berbayar pada revisi ini.

## Mulai belajar

Ekstrak ZIP secara utuh. Pada direktori yang memuat README_OWNER.md, jalankan perintah berikut.

    python -B -X utf8 tests/serve.py --port 8000

Buka [Jago Prompt](http://127.0.0.1:8000/) lalu pilih Prompt Academy. Pada PA05, coba objek JSON dengan angka yang diberi tanda kutip. Baca diagnosis dan ulangi menggunakan tipe angka. Pada PA37, dengar dua campuran sebelum membuka transkrip. Hentikan server dengan Ctrl+C. Jangan menyajikan seluruh direktori paket. Materi arsip dan bukti di luar website/ bersifat privat.

## Hasil 100 gerbang

| Lingkup | PASS | FAIL | BLOCKED | NOT_RUN | Keputusan |
|---|---:|---:|---:|---:|---|
| Teknis | 48 | 0 | 2 | 0 | HOLD |
| Produk | 36 | 0 | 8 | 0 | HOLD |
| Publikasi | 0 | 0 | 6 | 0 | HOLD |
| Total | 84 | 0 | 16 | 0 | HOLD |

ZIP final sebelumnya mencatat 76 PASS, 1 FAIL, dan 23 BLOCKED. Hasil saat ini memakai 60 gerbang warisan serta 40 gerbang tambahan. Angka PASS adalah hitungan gerbang dan tidak mengukur persentase kesiapan. Setiap pesanan khusus yang belum terpenuhi juga menahan penerimaan. Tabel gate-results.csv menyimpan ketentuan, hasil, perintah, waktu, SHA situs, dan pemeriksa.

| Gerbang berubah | Sebelumnya | Sekarang |
|---|---|---|
| SRC05 | BLOCKED | PASS |
| LOC03 | BLOCKED | PASS |
| LOC06 | BLOCKED | PASS |
| FUN15 | BLOCKED | PASS |
| A11Y02 | BLOCKED | PASS |
| A11Y05 | BLOCKED | PASS |
| NEW-PED01 | FAIL | PASS |
| NEW-A11Y02 | BLOCKED | PASS |

## Hasil revisi

- NEW-PED01 dinilai atas kelengkapan 40 pelajaran. Setiap modul memiliki pembahasan contoh lemah dan revisi, bukti respons teks arsip, latihan terpandu, soal transfer berbeda, koreksi setelah percobaan, refleksi dan rubrik dengan syarat gagal wajib. Pengujian meliputi 160 keadaan modul, 52 uji alat dan 12 pemutaran audio. Pekerjaan terbuka berstatus PENDING_REVIEW. Penilaian internal per item ada dalam module-review.csv dan teaching/review.md.
- Tiga WAV dan empat berkas takarir lokal ditambahkan. Cuplikan suara Gibransyah memakai CC BY 3.0. Piano Kimiko Ishizaka dari Open Goldberg Variations menggunakan CC0 1.0. Tingkat musik di B turun 14 dB dengan ujaran yang sama. Bukti, atribusi, perubahan, hasil dekode dan ukuran gelombang ada di sound/. Tidak ada klaim penilaian pendengar independen.
- PA32 memeriksa masukan teks dan gambar acuan dengan kontrak gerak yang sama. Tidak tersedia hasil generasi video teko dari kedua mode tersebut. Naskah kelas PA36 berbeda dari bacaan berlisensi untuk latihan waktu. Diagram dan papan cerita dikerjakan dengan kode serta foto rujukan dan tidak diklaim sebagai media generatif.
- Pemetaan dua bahasa meliputi 2.088 blok buku beku, 94 tabel sumber, tiga rumus MathML, 444 rekaman dan 309 variabel. Terjemahan P098 kini mempertahankan HTML. Petunjuk P094, P105 dan 20 blok latihan akhir Inggris diperbaiki. Angka serta format diperiksa dalam parity/.
- Laporan parity/interface.md mendokumentasikan pengujian 28 kelompok tombol, 170 halaman dengan ekspor, 62 bentuk kendali, 15.498 sasaran Tab dan 12 alur papan ketik di dua bahasa. Uji keterbacaan dan kontrol tidak menggantikan pemeriksaan manusia dengan pembaca layar.

## Media hasil generasi dan pekerjaan yang masih terbuka

- Terdapat 200 gambar terhitung dari lima hasil pilot, 158 studi mandiri dan 37 hasil kedua pasangan terkendali. Versi awal, tambahan sepuluh referensi beratribusi, poster dan turunan gambar dikecualikan.
- Sebanyak 74 video hasil generasi tanpa suara dari 37 pasangan diputar sampai akhir. Pengujian dipercepat menemukan empat bingkai terlewat pada tiga klip dan beberapa hitungan di atas 41. Seluruh 16 klip dari pasangan terkait diputar ulang pada kecepatan normal, masing-masing 41 bingkai tanpa bingkai terlewat. Rekaman layar pendidikan dikecualikan dari kuota.
- Sebanyak 87 perbandingan nyata mencakup 3 pasangan pilot, 10 perbandingan kode, 37 pasangan gambar dan 37 pasangan video. Jumlah ini memakai strategi akuisisi. Sisa pesanan khusus tetap **195 IMG, 50 VID dan 37 CMP**. Hanya kecocokan per ID yang memenuhi brief khusus. Lihat production-queue.csv, case-results.json dan acquisition/work-register.csv.
- Sumber tambahan sebelumnya disertakan melalui bukti seleksi, SHA aset dan verifikasi ulang terhadap data sumber lokal. Delapan berkas masukan awal tidak tersedia lagi di Downloads saat pemeriksaan ini. Bukti sidik yang telah direkam ada di inputs.json dan revision.json. Seluruh 5.560 anggota sumber hasil ekstraksi dibandingkan ulang dengan ledger. Padanan ditemukan untuk 127 jalur DAIR yang sebelumnya belum berpasangan. Pemadanan struktur masih memerlukan tinjauan makna.

## Bukti pengujian

Dibanding ZIP final sebelumnya, terdapat 116 berkas situs berubah, 9 tambahan dan 0 hilang. Seluruh 1.040 jalur dan 15.356 ID historis tetap ada. Situs sekarang memuat 865 pasangan rute, 34 laboratorium dan 20 proyek. Hasil build bersih sama pada 2993 berkas situs dengan total 78292812 byte. Median LCP pada tiga pengukuran seluler lokal sebesar 1964 ms dengan median CLS 0. Hasil ini hanya berlaku untuk lingkungan pengujian.

SHA-256 situs `567aa4ea3e226440aebfe3ddfdf8b1f12314772868642110521cc43a5deaa467`

SHA-256 ZIP pendahulu `76a5e1109b31a551ccb275dc77d05f6698e9db1d66085bd49501d8a7e120bbb0`

- evidence/prior-final/ menyimpan ringkasan kondisi ZIP sebelum revisi. evidence/final/ menyimpan laporan terbaru. Periksa gate-changes.csv untuk seluruh perbandingan.
- tests/command-log.json di bawah evidence/final memuat 47 kelompok eksekusi dengan kode keluar dan waktu nyata. Pengukuran asesmen dan inventaris dapat selesai dengan kode nol saat keputusan terkait masih BLOCKED. retries.json, teaching/broken-first-run.json dan laporan sebelum indeks merekam temuan serta perbaikan. Fontconfig memberi peringatan cache yang tidak dapat ditulis saat penyiapan lembar kontak. Keempat JPEG tetap terbentuk dan diperiksa.
- Register media-rights.csv mencakup 763 berkas termasuk turunan, takarir dan audio. Izin pemakaian lokal tidak menyatakan izin peluncuran publik. Pemeriksaan produksi memerlukan persetujuan manusia, merek, domain, penyedia hosting dan keputusan indeks.
- SHA256SUMS.txt mencakup seluruh berkas paket selain dirinya. tests/packaging.json di bawah evidence/final merekam ekstraksi kandidat. Setelah laporan diperbarui, tests/archive.py menutup, membaca dan mengekstrak versi final sekali lagi sebelum menyerahkan arsip. Nilai SHA-256 ZIP akhir diberikan terpisah untuk menghindari rujukan melingkar.

## Gerbang yang belum dapat ditutup

| ID | Hasil pemeriksaan atau bukti yang diperlukan |
|---|---|
| SRC01 | 0/1 checks. All four input digests present and match the completed package verification. No separate premium archive or two original HTML volumes in this intake. See inputs.json and evidence/source/INPUT_SHA256.txt. |
| VIS06 | Internal visual review recorded. Independent human rubric signoff absent. |
| LOC04 | 1/1 checks. All pages have localised document language, title, description, and alt attributes. Full manual review of all UI, printed labels, errors and accessible text in both languages remains open. |
| MED03 | 1/1 checks. Every deployable image and font is covered by an approved or original-work ledger entry. Verified local provenance. Public rights approval outstanding. |
| PUB01 | Owner domain, host and deployment approval absent. |
| PUB02 | Public rights, brand and indexing decision absent. |
| PUB03 | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
| NEW-SRC02 | 5,560 file records and 97,140 structural units. Semantic coverage unresolved beyond selected mappings. |
| NEW-SRC04 | 134 English pages. Located counterparts for all 965 other files including 115 Arabic paths and 12 course announcements. 11,757 distinct forms beyond literal English matches need semantic review. |
| NEW-MED04 | 763 asset rows reviewed for local learning. Public brand, consent and licensing signoff missing. |
| NEW-I18N01 | 865 pairs with hreflang. 99 prior corrections plus 20 English exercise blocks, metadata revisions and a format correction to P098. Human semantic review pending. |
| NEW-A11Y01 | 136 axe samples, 18 gallery samples, 34 workshop states and 24 open comparison panels with no reported violations. Measured 34 initially obscured targets and 20 SVG text positions. Zoom, contrast and keyboard exercised. No human screen reader test. |
| NEW-PERF02 | 16 tour traces and 484 new bilingual page checks. No pre-play MP4. 78,292,812 bytes in 2,993 files. No authorized host plan to check limits. |
| NEW-PUB01 | Owner domain, host and deployment approval absent. |
| NEW-PUB02 | Public rights, brand and indexing decision absent. |
| NEW-PUB03 | Public HTTPS, 404 and Range checks cannot run without an authorized deployment. |
