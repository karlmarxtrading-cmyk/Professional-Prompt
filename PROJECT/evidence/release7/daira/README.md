# Telaah DAIR untuk aplikasi, pengantar, dan teknik

Catatan privat ini membahas bagian NEW-SRC04 yang berasal dari tiga kelompok dalam antrean revisi. Jangan menempatkan direktori ini di situs publik. Telaah dilakukan oleh agen AI. Validasi terjemahan oleh penutur asli, izin publikasi, dan evaluasi pembaca layar berada di luar cakupan dokumen ini.

## Hasil yang dapat ditelusuri

| Objek | Jumlah |
|---|---:|
| Unit unik dalam lingkup ini | 1.986 |
| Berkas lokal terwakili | 237 |
| Kode bahasa atau edisi sumber | 13 |
| Dokumen acuan Inggris | 24 |
| Kelompok makna untuk penelusuran | 377 |
| Unit dengan acuan baris Inggris | 1.958 |
| Unit lokal tanpa padanan baris di dokumen acuan | 28 |
| Unit menunggu keputusan pada bagian ini | 0 |

| Keputusan | Unit | Arti |
|---|---:|---|
| existing | 1.657 | Kompetensi relevan sudah mempunyai lokasi belajar. Contoh bisa berbeda. |
| integrated | 55 | Unit dirujuk dalam latihan baru yang sudah ditemukan di hasil build. |
| duplicate | 18 | Teks baris sumber identik dengan baris acuan setelah normalisasi spasi yang sama dengan antrean. |
| technical | 90 | Elemen tampilan, penanda struktur, atau catatan penyiapan yang tidak memberi tujuan belajar terpisah. |
| irrelevant | 139 | Materi di luar tujuan pengajaran, termasuk promosi, status editorial, dan perbandingan lama yang tidak bisa dialihkan sebagai bukti. |
| restricted | 27 | Penggunaan ulang ditahan, misalnya untuk rujukan gambar tanpa izin salin yang terbukti. |

Jumlah unit adalah jumlah entri unik dalam antrean. Kelompok makna memudahkan penelusuran lintas bahasa dan tidak menghitung jumlah halaman, eksperimen, atau teknik baru. Hasil ini hanya berlaku untuk bagian yang diperiksa. Sisa antrean NEW-SRC04 di luar ketiga kelompok tersebut ditangani secara terpisah.

## Cara membaca bukti

1. Mulai dari `review.csv`. Gunakan `digest` untuk menelusuri entri asli di `evidence/revision/dair-remaining.csv`. Kolom `file` dan `line` mengacu ke lokasi yang sama dalam arsip asli. Satu baris dapat merujuk ke beberapa baris dalam acuan Inggris. Jika tidak ada padanan, alasan per unit menjelaskan perbedaannya.
2. Buka `alignment.csv` untuk melihat hash berkas lengkap, hash baris acuan, dan kelompok makna. Setiap hash baris acuan mengikuti urutan nomor pada kolom `english_line`. Dalam konteks seperti contoh kode dan tabel, baris yang berdekatan tetap diperlukan untuk menafsirkan entri.
3. Untuk `existing` dan `integrated`, buka `support.csv`. Ada 1.712 pasangan tautan menuju 66 sasaran unik dalam dua bahasa. Sasaran pendukung menunjukkan langkah belajar yang dapat dipindahkan ke contoh lain. Rute utama tetap tersedia melalui ID modul pada `website/data/routes.json`.
4. Periksa `exercise-links.csv` untuk melihat 56 rujukan silang pada 18 latihan A01–A18. Sebanyak 55 baris menghubungkan konsep yang digunakan langsung. Satu rujukan A13 menyangkut perbandingan ScienceQA yang sengaja dikeluarkan. Latihan A13 memakai prinsip pemisahan pengamatan visual dari simpulan tanpa menerbitkan skor riset.
5. Kolom `verification` di `review.csv` berisi pertanyaan atau langkah pemeriksaan yang sesuai bagi pembaca. Bukti pemeriksaan yang benar-benar dijalankan tersimpan secara terpisah di `fixture-checks.csv`, `teaching-checks.csv`, `static-check.json`, dan `verification-report.json`.

## Contoh temuan yang memengaruhi keputusan

- Pada `applications/coding.jp.mdx`, baris 58 sudah mengimpor modul yang menurut uraian baris 62 belum diimpor. Penjelasan tentang dependensi harus diperiksa terhadap blok kode di edisi yang sedang digunakan.
- Pada `applications/coding.es.mdx`, nilai penyaring di baris 112 tidak muncul dalam data departemen di baris 166. Nama pada hasil yang diharapkan di baris 172 juga berbeda dari data awal baris 169. Contoh Finlandia mempertahankan pasangan nama tetapi mengganti kapitalisasi nilai penyaring. Pemeriksaan data membedakan perbandingan harfiah dan perbandingan tanpa membedakan kapital.
- Pada `techniques/fewshot.es.mdx`, pertanyaan uji di baris 53 mengandung label jawaban dari baris 58. Contoh Prancis mengubah bentuk token keluaran. A17 memisahkan kebocoran jawaban dari kecocokan kode.
- Pada `techniques/pal.en.mdx`, tanggal berikutnya sudah dihitung tetapi baris 77 memilih tanggal semula untuk ditampilkan. Baris 76 pada edisi Jerman memakai variabel yang sesuai. A18 menguji tanggal yang dicetak sekaligus urutan hari dan bulan.
- Pada `techniques/reflexion.jp.mdx`, nama metode terbelah di baris 59 dan 61. Keduanya dipertahankan dalam jejak sumber. Bagian pertama hanya menyangkut struktur teks.
- Pada `techniques/rag.zh.mdx`, catatan tambahan mengarahkan pembaca ke jawaban yang memuat sumber. Acuan Inggris pada bagian serupa membicarakan penyusunan judul. Persyaratan bukti per klaim dipetakan ke PA13.

## Metode dan batas pengujian

Tahap editorial membandingkan isi pernyataan, langkah contoh, batas data, dan makna angka dengan konteks lokal serta acuan Inggris. Perbedaan khusus dicatat dalam aturan pemetaan. Kode pemetaan menyimpan urutan keputusan yang sudah dibuat untuk setiap edisi dan memeriksa keterikatannya pada daftar sumber yang dikunci dengan hash. Kode tersebut tidak mengambil keputusan berdasarkan kemiripan nama, ekstensi, atau nomor baris. Kesamaan harfiah diperiksa secara terpisah untuk semua pasangan.

Pemeriksaan teks dan hitungan menguji 173 kondisi pada 63 berkas sumber. Sebagian kondisi sengaja mengharapkan ditemukannya kesalahan pada contoh sumber. Pemeriksaan tersebut membaca teks, data tetap, dan pohon sintaks Python tanpa menjalankan program, SQL, atau instruksi yang disertakan sumber. Perbandingan huruf pada data contoh hanya menunjukkan dampak aturan kecocokan string. Perilaku mesin basis data tertentu tidak diuji.

Pemeriksaan statis membaca 42 halaman hasil build. Untuk 18 latihan baru, pemeriksaan mencocokkan judul, pertanyaan, dan pembahasan pada kedua bahasa sehingga terdapat 108 pemeriksaan bidang. Atribusi dan keberadaan jangkar diperiksa juga. Catatan pada `teaching-checks.csv` memisahkan tinjauan makna dari perhitungan acuan atau contoh negatif yang disusun untuk memeriksa kunci jawaban. Situs menggunakan latihan perbandingan jawaban mandiri. Hasil ini tidak menyatakan bahwa situs menilai jawaban bebas secara otomatis. Bukti interaksi browser dicatat di rangkaian pengujian utama.

## Reproduksi luring

Gunakan Python 3.10 atau lebih baru tanpa opsi optimasi. Siapkan salinan privat proyek yang berisi `website`, `src/curriculum`, dan `evidence/revision`. Struktur dan hash sumber asli harus tetap sama. Variabel lingkungan `JAGO_DAIR` menunjuk ke direktori hasil ekstraksi yang menaungi `Prompt-Engineering-Guide-main`. Skrip mencari proyek dari direktori induk. Tetapkan `JAGO_RELEASE` ke akar salinan proyek bila letaknya berbeda.

Dari direktori bukti ini pada salinan kerja, jalankan `python -B -X utf8 run.py`. Pemeriksaan membandingkan dua tabel keputusan dengan hasil reproduksi dan memperbarui bukti pengujian lokal, termasuk stempel waktu. Opsi tambahan `--refresh` menulis ulang dua tabel keputusan sebelum memeriksanya. Gunakan salinan kerja agar manifes paket asli tidak berubah. Tidak ada koneksi, model, atau akun yang diperlukan.

- `audit.py` memeriksa sumber dan digest antrean.
- `review.py` mereproduksi keputusan editorial, acuan baris, dan pengecualian per edisi.
- `contract.json` mengunci rujukan dan naskah yang dipakai pada latihan.
- `anchor_rules.txt` menyimpan lokasi latihan atau catatan pendukung setiap kelompok. Angka mengacu pada pilihan di Atlas. A menandai latihan baru, K menandai pemeriksaan keputusan, dan N menandai catatan modul. Tanda hubung menunjukkan unit yang tidak dialihkan ke materi belajar.
- `verify.py` memeriksa ulang identitas unit, padanan, duplikasi, tujuan, dan isi HTML.
- `fixtures.py` memeriksa data serta aritmetika yang mendasari temuan lintas bahasa.
- `transfers.py` memeriksa 18 kunci jawaban menggunakan contoh yang dibuat secara independen.
- `run.py` menjalankan rangkaian dan mencatat hash halaman yang diperiksa. Manifes rilis utama tetap menjadi acuan untuk seluruh build.
