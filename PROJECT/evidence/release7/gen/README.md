# Tinjauan anggota GEN untuk NEW-SRC02

Ruang lingkup tinjauan ini mencakup 640 anggota GEN yang berstatus terbuka dalam antrean revisi. Unit keputusan adalah satu berkas sumber. Jumlah fungsi, judul, atau potongan baris di dalamnya tidak ditambahkan sebagai keputusan baru. Materi kursus tetap dwibahasa. Catatan teknis per berkas menggunakan bahasa Inggris.

## Cara membaca hasil

- `pin.txt` mengurutkan 640 alamat asal beserta SHA-256 sesuai antrean GEN. Indeks internal dimulai dari nol.
- `review-*.txt` memuat keputusan per berkas yang ditulis berdasarkan isi, beserta topik, alasan, rentang bukti dan kriteria pemeriksaan. Singkatan L, E, T, R, N masing-masing menandai integrasi, kaitan dengan materi yang ada, ketergantungan teknis, batas pemanfaatan dan ketidakrelevanan. D dan O disediakan untuk duplikat dan tinjauan yang masih terbuka.
- `review.csv` menggunakan alamat lengkap. Kolom `verification` adalah kriteria yang dapat diperiksa pembaca atau penguji. Kolom ini tidak menyatakan setiap program sumber pernah dijalankan atau setiap eksperimen berhasil.
- `anchors.csv` menunjuk rentang baris inklusif, dimulai dari 1. SHA berkas dihitung atas bita asli. SHA rentang dihitung atas UTF-8 yang dibaca tanpa BOM, dipisahkan dengan `splitlines()`, lalu digabung dengan LF tanpa menambahkan terminator. Baris kosong di dalam rentang tetap berkontribusi.
- `lessons.json` menghubungkan 16 latihan baru ke 32 sumber yang berbeda melalui 34 pasangan latihan dan sumber. Dua sumber bersama mendukung PA11 dan PA30. `review.csv` memilih satu tujuan utama per berkas, sedangkan `anchors.csv` mencatat kedua tujuan untuk sumber bersama.
- `alias-evidence.csv` memuat 24 pasangan identik hingga tingkat bita. Seluruh alias telah berada di luar antrean dan menunjuk ke 16 berkas kanonik dalam antrean. Tidak ada keputusan tambahan untuk salinan itu.
- `review-qa.json` memuat hasil rekonsiliasi dan hash keluaran. Angka 1.410 menunjukkan jumlah anggota GEN yang bita aslinya diperiksa terhadap register arsip revisi. Keputusan substantif baru tetap berjumlah 640.

## Metode dan batas

Tinjauan internal Codex memakai salinan lokal. Isinya dibaca sebagai data. Indeks fungsi dan kelas, kontrak data, blok narasi, tabel opsi, penanganan kesalahan, referensi silang serta cuplikan konteks dipakai sesuai jenis berkas. Penetapan keputusan mempertimbangkan maksud, masukan, keluaran, kegagalan dan kegunaan dalam pembelajaran. Catatan lokator memudahkan pemeriksaan ulang atas dasar keputusan. Skrip hanya merekonsiliasi catatan yang sudah ditulis dan mengecek bukti struktural.

Tujuan PA untuk `existing` menunjukkan konsep yang sudah diajarkan, termasuk kasus penerapan yang disimpulkan dari implementasi. Nama layanan, versi, parameter khusus, batas contoh, klaim pemasaran serta hasil uji pihak ketiga tidak otomatis menjadi fakta terkini dalam kursus. Untuk baris lain, PA memberi konteks mengapa materi digunakan atau disisihkan. Status `restricted` dapat menunjukkan batas izin, privasi, biaya, infrastruktur eksternal, atau konten yang tidak layak dibawa ke situs. Tidak ada eksekusi kode GEN, autentikasi, pengambilan media atau pemberian izin publikasi dalam tinjauan ini. Tidak ada validasi pengguna atau penilaian legal yang disimpulkan dari hash.

## Pemeriksaan ulang

Gunakan Python dengan pemeriksaan standar aktif. Jalankan kedua perintah dari ruang kerja yang menyimpan folder `raw/GEN` dan salinan paket `emergency` dengan `evidence/revision` asli serta `website`. Sesuaikan lokasi skrip dan dua argumen folder bila paket dipindahkan. Skrip menulis hasil di samping skrip, jadi gunakan salinan kerja di luar arsip yang sudah memiliki manifes.

```text
python -B -X utf8 prep7/gen/make.py raw
python -B -X utf8 prep7/gen/test_review.py raw emergency
```

`test_review.py` membandingkan register awal, hash seluruh anggota GEN, alias, rentang, keterhubungan latihan serta keberadaan penanda modul pada halaman metode dalam dua bahasa. Audit keselamatan berkas aplikasi berada di folder terpisah `security` dan tidak memberikan skor tambahan pada NEW-SRC02.
