# Pemeriksaan sumber dan bahasa

Peninjau internal Codex · 13 Desember 2026. Baca bersama counts.json untuk sidik situs yang diuji. Catatan ini menilai pelacakan dan ketepatan struktur. Persetujuan menyeluruh oleh penutur asli masih terbuka.

## Dari dua buku ke halaman

Pemeriksaan menggunakan buku beku dari rilis pemilik. Dua HTML mentah telah ditemukan kembali bersama arsip premium. Pemeriksaan SHA lengkap termasuk rekonstruksi ZIP GenMedia tercatat dalam recovery/verified-legacy.json. SRC01 kini cocok seluruhnya. Kunci pemetaan berupa pasangan sumber dan indeks urutan. Hash blok pendek bisa berulang. Setiap tujuan harus ditemukan tepat satu kali di DOM yang dituju. Kolom URL memuat tujuan baca dan salin. Kolom anchor mempertahankan tujuan tautan lama. Gunakan blocks.csv untuk semua 2.088 baris dan changes.csv untuk seluruh bagian yang teks tampilnya berubah dari sumber bilingual beku.

- Periksa curriculum:01 dan curriculum:25. Judul bab dipromosikan ke H1. Nomor bab ada dalam navigasi. Periksa juga b-6863cba3-3 pada akhir bab 1 untuk membedakan pemisah dari isi.
- Periksa library:P001. Penanda b-f137112c mengarah ke area salinan. Teks asal peserta tetap di original dan teks terjemahan berada di translation. Judul berbahasa Inggris mengikuti judul katalog, termasuk judul P094 yang menjelaskan lingkungan staging.
- Periksa b-14f4ea60 dan b-345ff703, masing-masing berisi 10 soal pilihan dan 8 soal kedua. Jawaban berada setelah soal. Pada b-0693a726 titik 24,5 berada di lereng naik dan 27 di lereng turun. Angka 0,75 dan 5/6 benar. Pada b-704e704c, kuadrat galat 4, 9 dan 9 menghasilkan 22/3. Pada b-5377c592, recall 8/16 berbeda dari akurasi 90%. Pada b-5de15402, ReLU mempertahankan 0,5. Pada b-ec38f8e9, larangan bentrok mengalahkan peringkat. Bagian akhir juga memuat enam soal esai beserta jawaban contoh.
- Periksa b-2f89e042 di bab 11 dan b-af5ef737 di lampiran rumus. Tiga ekspresi MathML mempunyai urutan isi yang sama. Seluruh 94 tabel dipetakan. Tabel rumus Inggris memakai Formula, jurnal memakai Week. Bagian istilah, jurnal, keterampilan dan referensi memiliki tujuan sendiri. Pemetaan lampiran mencakup isi dan tautan, termasuk penutup b-aa54d3a6.
- Untuk 16 blok program, Python, JavaScript dan HTML dipertahankan verbatim. Empat perintah pada b-f9e3b0cc dipertahankan termasuk pesan commit. Komentar shell dilokalkan. Sebanyak 20 blok latihan akhir Inggris mendapat penyuntingan terpisah dari 99 koreksi terdahulu. Kunci dan nomor latihan dipertahankan.

## Cakupan lokalisasi

Tinjauan mencakup 286 prompt praktis, 152 GenMedia dan 6 perluasan. Metadata, petunjuk, kolom, tombol salin serta label bahasa ditelusuri. Koreksi petunjuk P094 dan P105 menerangkan kapan latihan digunakan. Ejaan teknis HTML, URL, CSV, penanda variabel dan singkatan sengaja dipertahankan. P001 masih meminta jawaban berbahasa Indonesia ketika prompt disalin dari halaman Inggris. Sumber Hindi dan Korea menyajikan salinan asli dengan pilihan terjemahan tersendiri. GM099 memakai adaptasi kelas agar isi privat tidak masuk situs.

Pada pemeriksaan pertama P098 kehilangan penunjuk HTML. Teks Inggris untuk salin kini menyebut hasil HTML di depan [FILE]. Versi rujukan disimpan dalam records.json. tests/locked_translation.py mengunci SHA-256 sebelum dan sesudah koreksi. Periksa intent.csv untuk keberadaan nama bahasa dan format penting, copies.csv untuk sidik teks dan metadata, extended.csv untuk 40 modul serta 316 aset pada kedua bahasa. PA05 mempertahankan contoh JSON dengan tipe numerik. PA11 memang meminta keluaran akhir “Kelas sudah penuh.” dalam bahasa Indonesia.

Semua 309 variabel terdaftar diperiksa jumlah kemunculannya. Pemeriksaan format meliputi bahasa Indonesia dan Inggris, JSON, HTML, CSV, Markdown dan Python. Ini tidak membuktikan kesepadanan makna setiap kalimat. Prompt arsip gambar dan video berlabel sumber disalin dalam bahasa aslinya. Keterangan, catatan belajar dan analisis tersedia dalam kedua bahasa. Sepuluh contoh beratribusi menyediakan ringkasan redaksi dwibahasa dan dikecualikan dari kuota. Penilaian terjemahan harus membedakan teks sumber yang sengaja dikunci dari teks antarmuka.

## Sumber lintas bahasa

dair.csv membandingkan 1.099 halaman terhadap 134 acuan bahasa Inggris. Cabang ar-pages memakai nama akar berbeda. Halaman course dalam 12 bahasa memuat promosi kursus pada edisi berbeda dari courses.en. Keduanya dikelompokkan menurut topik tanpa mengasumsikan kesetaraan. dair-units.csv menyimpan penunjuk lokasi dan sidik baris atau contoh kode yang tidak identik dengan unit bahasa Inggris. Empat pagar kode tidak tertutup juga dipertahankan untuk ditelaah. Pencocokan harfiah hanya membantu menemukan kandidat pemeriksaan. Keputusan semantik lengkap untuk NEW-SRC02 dan NEW-SRC04 masih ditahan.
