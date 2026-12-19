# Catatan audit DAIR.AI bagian B

Bagian ini memeriksa 1.940 dari 3.926 identitas teks terlokalisasi yang masih terbuka. Tim A menangani bagian teknik, aplikasi, dan pengantar. Tinjauan kedua atas 134 halaman Inggris di sini meliputi semua topik. Angka halaman, kemunculan, identitas teks, latihan, dan pemeriksaan dihitung terpisah.

## Menelusuri satu keputusan

1. Temukan *digest* di **review.csv** dan **comparison.csv**. Buka berkas sumber pada nomor baris *line*, dihitung mulai dari 1. Identitas teks mengikuti antrean awal. Spasi antarkata dinormalkan sebelum SHA-256 dihitung. SHA-256 dokumen utuh tetap memakai byte asli.
2. Periksa *reference* dan *english_line* di dokumen Inggris. Nilai *no-equivalent* menunjukkan tambahan lokal. Kolom *nearby_en_lines* hanya memberikan konteks di sekitar tambahan itu. Sidik jari kutipan dihitung dari baris yang terpilih tanpa perubahan teks, disambung dengan satu LF.
3. Baca *concept*, *reason*, *variant*, *target*, dan *verification*. Keputusan mempertimbangkan makna pernyataan, tugas, contoh dan batas bukti yang tersedia. Posisi editorial di **alignments.txt** dimulai dari nol setelah antrean bagian ini diurutkan berdasarkan topik, jalur dan nomor baris. Beberapa posisi dapat berbagi satu keputusan saat menyampaikan konsep yang sama dalam konteks yang sama. Catatan per posisi menyimpan perbedaan yang memengaruhi interpretasi.
4. Gunakan **repetitions.csv** untuk menemukan konteks lain dari teks identik. Setiap baris mencantumkan posisi primer, posisi yang berulang, rujukan Inggris setempat, serta alasan khusus. Kolom *target* pada entri teknis, terbatas atau tidak relevan menunjuk bagian kurikulum yang ditinjau untuk menentukan batas penggunaan. Materi yang dikecualikan tidak dimasukkan ke pelajaran.
5. Hubungkan *digest* yang benar-benar diadaptasi dengan *refs* di **lessons.json**. Urutan entri B01 sampai B12 mengikuti berkas ini. B13 memiliki rujukan langsung ke baris 15 halaman Inggris tentang pembuktian tak langsung. Keterkaitan dengan B13 tercantum di **english.csv**.

## Hasil bagian B

| Ukuran | Jumlah |
| --- | ---: |
| Berkas dengan posisi primer | 223 |
| Bahasa sumber lokal | 13 |
| Halaman rujukan Inggris untuk posisi primer | 76 |
| Kelompok keputusan berdasar isi | 657 |
| Identitas dengan padanan Inggris | 1.913 |
| Identitas dengan tambahan lokal | 27 |
| Dipetakan ke materi yang tersedia | 1.028 |
| Diadaptasi langsung ke 12 latihan bilingual | 27 |
| Komponen teknis | 433 |
| Tidak relevan bagi pelajaran | 250 |
| Penggunaan dibatasi | 202 |
| Kemunculan berulang dari 29 identitas | 162 |
| Total posisi primer dan berulang | 2.102 |

## Halaman Inggris dan verifikasi

**english-notes.txt** memuat tinjauan editorial seluruh 134 halaman Inggris. Indeks berawal dari nol dan terikat pada daftar jalur serta hash dalam **topic-review.csv**. **english.csv** menautkan 1.010 lokasi baris pilihan dan 21 dokumen pembanding lokal. Di antaranya terdapat perubahan nama pada contoh kueri, kesalahan satuan parameter, kebocoran label target, dan perbaikan contoh perhitungan tanggal di versi Jerman.

Kolom *credited_fieldwork* menghubungkan 31 latihan A dan B dengan 24 halaman sumber yang benar-benar tercantum dalam atribusi. Kolom *related_exercises* juga memuat latihan yang membantu memeriksa konsep serupa. Kode M merujuk ke Atlas. Kode G di sini menunjukkan enam analogi dari GenMedia. Semua 134 halaman memiliki tujuan modul. Ada 194 tautan latihan terkait per bahasa pada 124 halaman. Sepuluh halaman lainnya hanya menunjuk modul yang relevan. Pemeriksaan HTML statis memastikan kesesuaian halaman, identitas, dan atribusi dalam kedua bahasa untuk 40 modul, 47 kasus serta 36 pilihan Atlas.

Kolom *verification* menjelaskan kriteria yang dapat diamati dalam pembelajaran. Hasil pemeriksaan yang benar-benar dijalankan tersedia terpisah di **checks.csv**. Di sana ada 36 pemeriksaan lokal teks atau aritmetika pada 30 dokumen. Kolom *expected* menyatakan hasil pemeriksaan independen. Nilai *observed* yang sesuai dapat membuktikan adanya kesalahan di sumber. Contohnya, untuk masukan satu, aturan rekursif awal pada contoh Fibonacci memberi hasil negatif satu sementara narasinya menyebut nol.

Kajian ini dilakukan dengan bantuan AI. Tidak ada sertifikasi penutur asli, izin pemakaian media, konfirmasi terkini layanan pihak ketiga, pengukuran browser, atau pengulangan eksperimen model yang disimpulkan dari kajian ini. Contoh berisiko ditangani sebagai teks pasif. Tidak ada kode dari repositori, permintaan API, maupun instruksi di dalam contoh yang dijalankan.

## Reproduksi lokal

Gunakan Python 3.10 atau lebih baru dari direktori yang memuat skrip di bagian ini. Contoh PowerShell mengasumsikan variabel $bundle menunjuk akar paket terverifikasi, $dair menunjuk direktori hasil ekstraksi yang memuat folder Prompt-Engineering-Guide-main, dan $out menunjuk direktori keluaran audit baru. Arsip sumber harus diperoleh dari bahan asli pemilik dan disimpan di luar situs.

~~~powershell
$queue = Join-Path $bundle 'evidence/revision/dair-remaining.csv'
$occurrences = Join-Path $bundle 'evidence/revision/dair-occurrences.csv'
$inventory = Join-Path $bundle 'evidence/rc4/evidence/final/recovery/topic-review.csv'
$website = Join-Path $bundle 'website'
python -B -X utf8 align.py $queue $dair $out
python -B -X utf8 repetitions.py $queue $occurrences $dair $out
python -B -X utf8 english.py $inventory $dair $website $out
python -B -X utf8 checks.py $inventory $dair $out
~~~

Bandingkan SHA-256 lima CSV hasil reproduksi dengan berkas di paket. Perubahan daftar sumber, posisi, konten, rujukan, atau identitas latihan perlu ditinjau sebelum menjalankan ulang pemeriksaan.
