# Ulasan desain dan pengalaman belajar

Tinjauan internal oleh Codex pada 14 Desember 2026. Rubrik VIS06 dipakai dengan lingkup peninjau internal yang sama seperti RC4. Persetujuan pemilik dan uji pengguna tetap terpisah.

| Aspek | Perubahan atau pengamatan | Bukti |
| --- | --- | --- |
| Identitas | Warna anggur, bidang netral, logo dan Plus Jakarta Sans dipertahankan. Pada mode gelap penanda aktif dan tombol tetap kontras terhadap latarnya. | MEDIA_RIGHTS_REGISTER.csv, evidence/release/views |
| Hierarki | Halaman program menampilkan tujuan, aksi mulai atau lanjut dan daftar isi sebelum rincian. Kartu di Academy menghubungkan program dengan modul lama. | MC-390-en-dark-new.png dan academy-390-en-dark-final.png |
| Navigasi | Bab dapat dibuka melalui daftar isi, pencarian, tautan per bagian, tautan gerbang dan istilah. Pindah bahasa mempertahankan fragmen yang relevan. | interactions.json, journeys.json |
| Kepadatan | Pengantar singkat diikuti bagian yang dapat dibuka, contoh, keputusan, alasan dan progres. Tabel panjang memakai wadah responsif. | readability.json dan course.csv |
| Umpan balik | Batal simpan, catatan yang belum lengkap, nilai tidak valid, hasil kosong, pemulihan indeks dan langkah lanjut memiliki keadaan yang dapat diuji. | early-search.json, interactions.json |
| Tipografi kecil | ID G33 dan nomor pertanyaan kini tetap satu baris pada 320 piksel. Teks pertanyaan dapat membungkus tanpa menggeser nomor. | before-3.jpg, before-5.jpg, MC10-320-id-dark-new.png dan MC19-320-en-light-new.png |
| Ketersediaan | Materi inti tetap HTML. Kontrol tambahan hanya ditampilkan saat dapat ditangani. Navigasi dan seleksi teks manual diuji saat JavaScript mati. | browser/journeys.json dan release/interactions.json |

## Perbandingan visual

Direktori evidence/release/views berisi 28 pasang tangkapan sebelum dan sesudah serta enam layar masterclass. Daftar hash dan hitungan piksel tersedia di evidence/release/visual.json. Setiap perbandingan memakai viewport, bahasa, tema dan pengaturan gerak yang sama. Perbedaan dicatat jika salah satu kanal RGB berubah lebih dari empat tingkat. Pengukuran hanya mencakup bidang layar yang ditangkap.

Enam belas pasangan tidak berubah menurut ambang tersebut. Beranda di bagian atas, studio gambar, bab awal lama dan proyek VC08 tetap konsisten. Dua belas pasangan berubah pada Academy, Pustaka dan Cari. Perubahan yang diperiksa berasal dari penambahan jalur program, penataan ulang tombol dan ruang hasil pencarian. Sampel layar ponsel memperlihatkan kolom pencarian tetap dapat dicapai setelah tautan program. Dua layar paling sempit yang sebelumnya menampilkan nomor terpotong diperiksa ulang secara visual.

## Pemeriksaan manusia

Cek apakah peserta pemula menemukan program tanpa bantuan, memahami label latihan, bisa membatalkan kekeliruan dan dapat kembali ke bahan semula. Catat langkah yang membingungkan dan waktu tugas. Tinjauan otomatis tidak mengukur kepuasan atau kelelahan membaca.
