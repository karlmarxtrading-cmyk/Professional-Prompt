# Pemeriksaan visual per proyek

Peninjau internal Codex, 13 Desember 2026. Papan id0, id10, en0 dan en10 menampilkan hasil Chromium pada lebar 390 piksel dalam tema terang Indonesia serta gelap Inggris. Posisi kontrol, nilai, pesan, dan batasan setiap proyek diperiksa dari tampilan dan log. Interaksi dijalankan lewat Playwright. Catatan ini adalah ulasan internal oleh AI. Belum ada uji oleh panel manusia. Tampilan data uji yang diketik tetap sama ketika bahasa antarmuka berganti.

| Proyek | Hasil pemeriksaan tampilan dan kondisi batas |
|---|---|
| VC01 | Escape berulang mempertahankan panel tertutup. Fokus berbingkai di tombol menu, silabus masih dapat dipilih. |
| VC02 | Setelah satu jawaban salah, skor tetap 0/4 dan pertanyaan berubah. Urutan soal berbeda antarsesi. |
| VC03 | Setelah data penyimpanan rusak, aplikasi kembali ke kartu pertama. Tombol lanjut mencapai PRD 2/3. |
| VC04 | Tanggal tanpa tugas yang bermakna memicu peringatan. Tidak ada baris tersimpan. Format tanggal mengikuti browser. |
| VC05 | Fragmen asing mengembalikan tiga pilihan portofolio. Nama fragmen asing tidak menjadi isi halaman. |
| VC06 | Menghapus kueri tanpa hasil memulihkan 4/4 produk, dari Rp35.000 sampai Rp250.000. |
| VC07 | Setelah 100 tambahan, teko berhenti pada 99 unit. Satu cangkir tetap ada. Jumlah 24.800.000 cocok dengan 99 × 250.000 ditambah 50.000. Label rupiah belum memakai semua pemisah ribuan. |
| VC08 | Angka 0.005 ditolak dengan pesan periksa masukan. Uji pembanding yang valid memakai dua angka desimal. |
| VC09 | Pilihan semua menampilkan 18, 32, 26, 14. Jumlah 90 sesuai dan keempat meter tetap terlihat. |
| VC10 | Sintaks SVG muncul sebagai teks pada pratinjau. Pemeriksaan DOM menemukan nol elemen SVG yang berasal dari masukan. |
| VC11 | Dua kolom Biru setelah pemangkasan spasi memunculkan pesan spesifik. Pratinjau kosong. |
| VC12 | Bidikan Laut berdurasi 61 detik ditolak. Dua bidikan awal tetap 2 dan 4 detik. |
| VC13 | Label Nama yang sama tidak membuat bidang ganda. Tanda wajib dan bidang pertama masih ada. |
| VC14 | Pemilihan ulang 11.00 menghasilkan pemberitahuan terisi serta keterangan simulasi. |
| VC15 | Setelah langkah dibatalkan, PRD kembali ke Antrean. Tombol kiri dan Urungkan dinonaktifkan. |
| VC16 | RAG dalam kategori Web memunculkan pesan tanpa hasil dan mempertahankan pilihan pengguna. |
| VC17 | Nilai 78,5 untuk halaman ditolak. Indikator tetap pada nilai awal. |
| VC18 | Penerima dan isi terisi namun penanggung jawab kosong. Pesan pemeriksaan tampil dan pratinjau kosong. |
| VC19 | Setelah dua siklus dialog, fokus kembali ke pembuka. Indikator gerak terbatas terlihat di kedua bahasa. |
| VC20 | Dua baris PASS dengan ID sama menghasilkan HOLD. JSON masih bisa diperbaiki. |

Log uji normal dan versi awal ada pada tests/project-qa.json, pengujian jalur Tab berada di tests/focus-projects.json. Keduanya relatif terhadap evidence/final/. Hasil uji tambahan ada di results.json. Perbandingan awal menggunakan asumsi teks peringatan dan urutan tombol yang salah pada VC11 serta VC15. Perubahan pemeriksa dicatat pada first-run.json.
