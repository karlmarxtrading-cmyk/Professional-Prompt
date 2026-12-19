# Penilaian isi kelas

Codex meninjau PA01–PA40 pada 13 Desember 2026. Setiap baris module-review.csv menghubungkan tujuan dari ACADEMY_40_MODULES.csv, pelajaran dua bahasa, sumber, prasyarat, contoh, identitas percobaan, dua soal baru, kunci, umpan balik, kondisi gagal wajib dan catatan pengulas. Kolom student_grade harus tetap PENDING_REVIEW untuk pekerjaan terbuka. Tidak ada nilai peserta rekaan atau pengesahan pengajar independen.

## Kriteria penilaian

Untuk setiap pelajaran, periksa apakah peserta bisa mengenali tugas dan pembaca, meninjau arahan lemah dan revisinya, membaca dua jawaban model yang diarsipkan beserta keterbatasannya, mengerjakan latihan terpandu, menerapkan konsep pada tugas transfer berbeda, mendapatkan koreksi setelah mencoba, menyatakan bukti dan mengekspor hasil. Penilaian kelengkapan materi dipisahkan dari skor mutu model dan penilaian pekerjaan siswa.

Gunakan skala 0 sampai 4 untuk tiap dimensi rubrik. Nilai 0 berarti belum ada bukti sah, 1 berarti ada kegagalan utama, 2 berarti sebagian syarat terpenuhi, 3 berarti masalah tersisa kecil, dan 4 berarti seluruh syarat dimensi itu terbukti. Kondisi gagal wajib pada baris terkait mengalahkan skor total. Contohnya hasil PA35 tetap ditahan bila hak musik belum ada. Pada PA05 nilai kursi harus berupa angka. Pada PA09 pembilang dan penyebut harus berasal dari laporan yang sama. Jawaban pilihan singkat memberi umpan balik formatif. Respons terbuka memerlukan penilaian yang mempertimbangkan alasan dan konteks.

## Pemeriksaan kelas

- PA01–PA21 menilai keputusan dalam penulisan, bukti, hak tindakan dan penerimaan proyek. Dua respons lama yang mencapai batas token tetap ditampilkan sebagai objek kritik. Seluruh pasangan adalah respons arsip dengan log sumber dan pengulangan. Eksperimen tidak dijalankan ulang melalui model pada revisi ini.
- PA22–PA29 menggunakan hasil nyata studio, teks poster yang bisa disunting, diagram ruang dua pandangan, karakter orisinal tiga tampak dan grafik bertabel. Lembar karakter dan denah merupakan alat bantu yang dibuat dengan kode. Keduanya tidak menambah hitungan gambar generatif.
- PA30–PA35 menguji urutan bidikan, gerak relatif, kondisi awal, kesinambungan dan penilaian berbobot. Pada PA32, kondisi T diuji tanpa berkas. Kondisi I diuji dengan IMG001 yang berhasil didekode. Keduanya mengunci dua detik. Perbedaan hasil dua generasi teko belum diketahui. Pembaca hanya bisa menyimpulkan perbedaan masukan dan menilai dua respons teks pada arahan tersebut.
- PA36–PA39 mencakup pengarahan suara, percobaan musik terkendali, perbaikan VTT dan penyerahan versi. Suara dan piano adalah rekaman asli yang diizinkan. Kalimat pada naskah pengarahan PA36 merupakan tugas terpisah dari rekaman arsip. Perubahan level musik yang terukur 14 dB. Kenyamanan mendengar perlu diperiksa pendengar. PA40 meminta bukti rilis yang bisa diulang.
- Lampiran results.json mencatat dua bahasa, tema terang 1.280 piksel dan gelap 320 piksel per bahasa, 160 keadaan modul, 52 uji alat pada 13 modul, 34 pemeriksaan axe, dan 12 pemutaran sampai selesai. Empat keadaan tiap modul mencakup isian kosong, jawaban salah, pemulihan, jawaban cocok, dua tahap, serta unduhan. Log pilot terpisah. Angka ini tidak menyiratkan pengujian semua kombinasi tema dengan seluruh lebar pada semua halaman.

## Batas penilaian

Penilaian internal NEW-PED01 mencakup perangkat ajar, latihan, bukti pelaksanaan tugas pengarahan dan evaluasi. Ia tidak menyatakan setiap pesanan media telah dibuat, setiap jawaban model benar, atau peserta dapat lulus otomatis. Tetap gunakan production-queue.csv dan case-results.json untuk menerima pesanan tertentu. Persetujuan pendidik, hak publikasi dan studi pengguna berada di luar pengujian lokal ini.
