# Jago Prompt Professional Academy

**HOLD untuk penerimaan produksi.** Versi lokal dapat digunakan. Pemilik menetapkan batas biaya nol dan meminta agar situs tidak dipublikasikan. Tidak ada pembelian layanan, publikasi, pengindeksan atau pengujian host luar. Untuk memulai, jalankan perintah berikut dari akar hasil ekstraksi dan buka [beranda kelas](http://127.0.0.1:8000/).

    python -B -X utf8 tests/serve.py --port 8000

Baca README_OWNER.md untuk mencoba kelas, README_DEPLOY.md untuk memeriksa arsip dan evidence/final/commands.md untuk mereproduksi pengujian. Seluruh jalur bukti di bawah mengacu pada evidence/final/ kecuali disebutkan lain. Hanya website/ yang merupakan akar web. Paket lengkap bersifat privat.

## Hasil penilaian 13 Desember 2026

| Kelompok | PASS | FAIL | BLOCKED | NOT_RUN | Keputusan |
|---|---:|---:|---:|---:|---|
| Teknis | 44 | 0 | 6 | 0 | HOLD |
| Produk | 27 | 4 | 13 | 0 | HOLD |
| Publikasi | 0 | 0 | 6 | 0 | HOLD |
| Total | 71 | 4 | 25 | 0 | HOLD |

Codex menilai ulang 60 kriteria lama dan 40 kriteria tambahan. FAIL berarti ada kekurangan terukur. BLOCKED berarti pengujian, bukti atau izin yang diperlukan belum lengkap. Nilai NOT_RUN nol pada tingkat keputusan tidak mewakili kelulusan pengujian manusia. Status lama dipakai untuk perbandingan saja. Periksa gate-results.csv dan gate-changes.csv untuk setiap ID, perintah dan lokasi bukti. Versi sebelumnya mencatat 67 PASS, 4 FAIL dan 29 BLOCKED.

Empat pemeriksaan sumber beralih dari BLOCKED ke PASS. SRC07 mencocokkan seluruh 1.410 berkas survei. NEW-SRC05 menilai semua sel notebook. NEW-SRC06 memeriksa definisi serta berkas pendukung skill. NEW-SRC07 menahan contoh pihak ketiga yang belum berizin dan memasangkan topiknya dengan latihan orisinal. Ruang lingkupnya dijelaskan di bagian sumber. Seluruh peninjauan tersebut bersifat internal.

## Empat kekurangan yang masih terukur

| Gerbang | Keluaran yang tersedia | Yang kurang |
|---|---|---|
| NEW-MED01 | 5 dari 200 pesanan gambar aktual, yaitu IMG001–003, IMG133 dan IMG134 | 195 pesanan, IMG004–132 dan IMG135–200 |
| NEW-MED02 | 0 dari 50 video generatif | VID001–050. Dua tutorial rekaman layar VC12 dikecualikan |
| NEW-PED03 | 13 dari 50 pasangan sebanding, yaitu CMP01–03 serta CMP41–50 | CMP04–40 memerlukan 27 pasangan gambar dan 10 pasangan video |
| NEW-PED01 | Semua 40 modul memiliki dua contoh respons teks model lokal, kritik, latihan terpandu dan tugas transfer | Artefak sesuai bidang, terutama gambar, video dan suara, serta penilaian rubrik per modul belum lengkap |

Paket mensyaratkan pilot tiga gambar dan dua video sebelum produksi massal. Tidak tersedia generator video lokal tanpa biaya yang dapat menuntaskan pilot. Produksi massal tetap ditahan. production-queue.csv merinci 245 arahan yang belum dijalankan, termasuk 37 rencana pembandingan dan dependensi acuan. Status seluruhnya NOT_GENERATED. Tidak ada kredit kuota untuk arahan, poster, referensi, tangkapan, turunan atau pengulangan.

Delapan PNG aktif meliputi lima pesanan dan tiga draf. Dua versi terdahulu tetap privat di evidence/media/previous/. IMG002 dan IMG003 kini sama besar dengan draf masing-masing, 1.536 × 1.024 piksel. Alat dan parameter yang dapat diamati dicatat. Seed serta versi internal tidak tersedia. Catatan inspeksi, masukan persis, hash dan keterbatasan terdapat di media-manifest.json, image-retries.json dan case-results.json. Sepuluh pasangan kode memakai implementasi pembelajaran dan uji perilaku identik yang gagal pada versi A serta lulus pada versi B. Hasilnya tidak membuktikan dua sesi pembuatan kode oleh model.

## Pembelajaran dan situs lokal

- Situs memuat 1.236 halaman HTML dalam 618 pasangan Indonesia dan Inggris. Seluruh 1.040 rute dan 15.356 ID HTML lama tetap tersedia. Tidak ada jalur berkas website versi sebelumnya yang hilang.
- Materi inti terdiri atas 25 bab, tujuh tahap, 444 catatan, 97 istilah dan 14 lab lama. Perluasan mencakup 40 modul, 20 lab tambahan sehingga total 34, tujuh mode perakit prompt dan 20 proyek dengan ZIP sumber. GM099 tetap berupa adaptasi untuk kelas. Materi asli disimpan privat.
- Terdapat 82 respons model untuk 40 pasangan modul dan satu pasangan tambahan di LABP04. LABP10 memakai pasangan PA02. Urutan token dan teks cocok dalam 82 pengulangan terkendali. Dua jawaban revisi mencapai batas 96 token, yaitu PA16 dan PA28. Kesalahan tetap terlihat beserta pembahasan. Sebagai contoh, PA20 membahas hasil 12,70 yang semestinya 12,80. Lihat response-review.csv, transcripts/, replay/, lab-review.csv dan module-review.csv.
- PA22–30 memuat 162 latihan arahan visual orisinal dalam dua bahasa. Soal ini melatih keputusan tentang komposisi, cahaya, sudut dan konsistensi. Latihan tidak dihitung sebagai hasil generasi.
- Sebanyak 99 koreksi berbahasa Inggris telah diperiksa pada 60 blok di 26 halaman sambil mempertahankan data buku dan prompt kanonik. Lihat english-corrections.csv dan translation-review.csv.

## Bukti pengujian

- Pemeriksaan 3.669 kombinasi tujuan dan fragmen lokal serta 252 rujukan srcset tidak menemukan target hilang atau ID ganda. Dua puluh proyek lulus uji dari paket terpisah. Lihat tests/projects.json dan tests/project-qa.json.
- Sebanyak 339 pemeriksaan browser dasar, 312 pemeriksaan tambahan dan 168 skenario pembelajaran lulus, total 819. Chromium, Firefox dan WebKit diuji pada sampel alur. Pengujian mendalam menggunakan Chromium. Kumpulan 168 skenario dihitung satu kali meski dijalankan ulang. Pemeriksaan ekspor mencakup 444 catatan lama dan skenario tambahan.
- Sebanyak 136 sampel axe dan 24 pemeriksaan tambahan saat perbandingan terbuka tidak melaporkan pelanggaran. Saat posisi gulir membuat sebagian teks tertutup bilah navigasi, axe menandai kontras di 24 sampel tambahan sebagai belum pasti. Setelah setiap teks digulir ke tengah layar, seluruh 30 sasaran lulus uji kontras terarah. Rasio terendah 10,235 banding 1. Lihat learners/contrast-followup.json. Audit pembaca layar dan pengujian manusia belum lengkap.
- LCP beranda pada tiga kunjungan seluler simulasi adalah 2.180, 1.860 dan 2.056 ms. Median 2,056 detik, CLS 0 dan transfer 270.062 byte. Hasil hanya berlaku pada laboratorium lokal. Tidak ada permintaan MP4 sebelum pemutaran pada jejak yang diperiksa.
- Dua rekaman tutorial H.264/AAC didekode dan diputar sampai akhir. Versi ID memiliki 209 bingkai dan versi EN 203. Keduanya memiliki tiga petunjuk takarir dan dua nada waktu. Tidak ada narasi. Lihat tests/streams dan browser/extras.json.

## Sumber, hak dan keterbatasan

Hash delapan lampiran cocok. Inventaris memuat 38 berkas pengarahan dan 5.560 anggota dari enam ZIP sumber. Untuk SRC01, tiga masukan historis yang terpisah tidak ada di lampiran kali ini, yaitu JAGO_PROMPT_PREMIUM_BILINGUAL_RELEASE.zip, LES AI -1(2).html dan PERPUS PROMPT(1).html. Lihat inputs.json dan revision.json.

- genmedia-recheck.csv mengaitkan 186 kandidat lama serta antrean baru berisi 559 kandidat. Sebanyak 32 penanda prioritas diperiksa. Penerapan semantik seluruh kandidat belum terbukti.
- notebook-evaluations.csv mencatat 1.078 sel dari 41 notebook dengan 316 hash sumber unik dan 762 alias identik. Perbedaan per varian dan rute pelajaran dinilai tanpa menjalankan notebook.
- skill-decisions.csv dan skill-reference-review.csv mencakup 20 definisi serta 444 berkas pendamping melalui telaah per prosedur, keluarga referensi dan analisis statis. Dua definisi tidak memiliki berkas lisensi lokal. Aset dan komponen pihak ketiga ditahan.
- nano-decisions.csv dan nano-assets.csv menelusuri 773 rentang materi dan 1.295 rujukan berkas. Semua aset sumber tersebut ditahan akibat konflik keterangan lisensi dan bukti hak individual yang tidak memadai. Sebanyak 141 topik bahasa Inggris dan 21 topik tambahan memiliki alternatif latihan.
- Inventaris 97.140 unit struktural bukan ukuran penguasaan konsep. Pemetaan makna semua sumber, termasuk 134 halaman DAIR berbahasa Inggris beserta varian lokal, belum lengkap. Lihat source-member-ledger.csv, semantic-unit-ledger.csv dan dair-locales.csv.

Pemeriksaan hak untuk 124 aset berlaku pada penggunaan lokal. Persetujuan hak publik, peninjauan manusia atas makna dua bahasa, pedagogi, desain, aksesibilitas, semua tindakan antarmuka dan batas paket hosting masih terbuka. Enam gerbang publikasi tetap BLOCKED sesuai keputusan lokal. Gerbang BLOCKED lain pada saat laporan ini dibuat adalah SRC01, SRC05, VIS06, LOC03, LOC04, LOC06, FUN15, A11Y02, A11Y05, MED03, NEW-SRC02, NEW-SRC03, NEW-SRC04, NEW-MED04, NEW-CODE02, NEW-I18N01, NEW-A11Y01, NEW-A11Y02, NEW-PERF02. Semua rincian tercatat di blockers.csv.

## Identitas dan integritas

Pohon website/ berisi 1.857 berkas berukuran total 16.509.023 byte. Pembangunan ulang di folder kosong menghasilkan digest yang sama. SHA-256 pohon website adalah **57460d8598ddbf004f7b5bc77a45158cc1e29c3ee4cf30b92f2cdd435b171c4b**. Baca build_identity.json untuk metode perhitungan. SHA256SUMS.txt memuat hash seluruh berkas arsip selain manifest itu sendiri. tests/packaging.json membedakan kandidat awal dari verifikasi ZIP akhir. Digest ZIP luar dilaporkan terpisah agar tidak melingkar.
