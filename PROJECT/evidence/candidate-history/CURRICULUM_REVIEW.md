# Kurikulum dan kajian editorial

Berkas sumber pemilik di src/curriculum dipertahankan identik. English.md memuat naskah Inggris. practice.txt memasangkan tujuan, pilihan, jawaban dan rangkuman per bab. evidence/release/course.csv menunjukkan bahasa, rute, bagian, blok, hash sumber dan hash hasil setiap halaman. Setiap bab menyediakan tujuan, isi dan contoh, keputusan dua pilihan, umpan balik, rangkuman, tautan penerapan dan penanda penyelesaian. Peserta dapat membuka bagian yang diperlukan tanpa menampilkan satu dokumen panjang.

### Jalur belajar

| Tahap | Praktik yang ditekankan | Bukti pemahaman |
| --- | --- | --- |
| Dasar AI, disiplin prompt dan konteks | Lanjutkan dari 25 bab, 444 prompt, lab dan modul lama. Tentukan tugas, audiens, contoh dan batasan. | Bandingkan jawaban dengan kriteria sebelum mengubah prompt. |
| Bab 1–3 | Filosofi AI itu jenius, manusia itu ahli. Bedakan saran, pelaksanaan, audit dan tanggung jawab manusia. | Tentukan siapa yang mengizinkan tindakan dan kapan harus berhenti. |
| Bab 4–7 | Enam belas standar, SOLID, KISS, DRY, YAGNI, pemisahan tanggung jawab, biaya dan pemulihan. | Uji kapasitas dan hitung dampak pelanggan aktif. Pisahkan biaya tetap dan biaya per pelanggan. |
| Bab 8–9 | Hubungkan Kanon Mursofi dengan standar teknik. | Periksa apakah langkah pengarahan menjaga maksud pengguna hingga pengujian akhir. |
| Bab 10–12 | Tinjau 50 gerbang, kaitkan syarat dengan bukti dan catat perbaikan serta pengujian ulang. | Ekspor register latihan dan jelaskan alasan setiap pengecualian. |
| Bab 13–14 | Studi Dynanca dan simulasi audit. | Pisahkan visibilitas katalog dari akses isi. Bandingkan hasil HOLD dan GO pradeployment. |
| Bab 15–17 | Enam berkas kerja termasuk brainstorming, PRD, struktur pengarahan dan hasil, register gerbang dan cacat. Enam prompt profesional dan kebiasaan kerja. | Bandingkan hasil unduhan dengan kebutuhan yang telah disetujui. |
| Bab 18 | Katalog sintetis 12 bank dalam tiga koleksi. Proyek melatih filter, halaman dan ketepatan jumlah. | Verifikasi 80 + 75 + 65 = 220. Periksa keadaan kosong dan enam komponen rubrik dengan total 100. |
| Bab 19–20 | Dua puluh pertanyaan dengan jawaban yang dapat dibuka dan 31 entri glosarium serta referensi. | Jelaskan jawaban sebelum menandai penguasaan. Cari istilah dan kembali ke bab terkait. |
| Penerapan profesional | Gunakan ulang studio gambar, video, iklan, pendidikan, teks, audio dan proyek web. | Tentukan tindakan yang bisa diamati, biaya, batas klaim dan nilai hasil bagi pengguna. |

### Pemeriksaan substansi

Simulasi menggunakan data kelas. Angka GO pada contoh untuk 45 gerbang yang berlaku tidak mengubah keputusan situs. Pengendali peran Dynanca menunjukkan konsekuensi dua aturan yang berbeda. Ia tidak memberi hak akses nyata. Kalkulator biaya menunjukkan asumsi linear untuk latihan, tanpa harga penyedia aktual. Perbandingan antarmodel dalam studi lama tetap dibedakan dari revisi dengan kontrol yang sama.

Uji internal memeriksa urutan dan struktur bab, dimensi tabel, identitas dan nama 50 gerbang, blok kode, istilah, pertanyaan dan jawaban. Pemeriksaan RC4 meliputi 2.088 blok belajar, 444 rekaman, 309 variabel dan materi 40 modul. evidence/release/module-integrity.csv mengikat tujuan, pasangan prompt dan evaluasi setiap modul ke rute masing-masing. Catatan kajian lama disimpan tanpa perubahan. Bukti ini tidak memastikan semua terjemahan bebas nuansa keliru.

### Atlas Metode pada revisi FINAL

Terdapat 21 latihan tertulis baru, masing-masing satu situasi, satu keputusan yang perlu dibuat dan pembahasan yang bisa dibuka setelah mencoba. Mulai dengan PA02 untuk menguji negasi, PA06 untuk mengisolasi urutan contoh dan PA08 untuk menilai jawaban yang disepakati tetapi salah. Lanjutkan PA11 dan PA13 untuk menelusuri bukti yang hilang. PA27, PA28, PA30 dan PA33 menguji konsistensi visual. PA35 memisahkan penilaian naskah dari bukti video. PA39 meminta peserta menentukan siapa yang boleh mengubah klaim.

Sumber konsep dan jangkar rute dapat dilihat pada evidence/revision/checkpoints.csv. Soal ini ditulis khusus untuk latihan. Tidak ada klaim eksperimen baru. Lihat SOURCE_REVIEW.md dan human-review.csv untuk cakupan pemeriksaan bahasa dan antrean peninjauan lanjutan.

### Perubahan materi pada kandidat ini

Tambahan berisi 47 soal penerapan dengan satu keputusan dan alasan yang bisa diperiksa pada setiap kasus. Sebanyak 31 soal menggunakan rujukan DAIR.AI dan 16 soal memakai pelajaran dari GenMedia. Setiap soal menyediakan uraian, pertanyaan dan jawaban dalam dua bahasa. Tidak ada proses generatif atau hasil eksperimen yang direka.

- PA08 membahas klaim a + |a| = 0 mengharuskan a < 0. Substitusi nol menggugurkan klaim. Penyelesaian mencakup semua nilai a ≤ 0. Sumber L15 yang mengandung premis keliru dicatat di latihan B13.
- PA20 meminta peserta menguji hasil ekspor pada sesi bersih. Kasus lain membedakan identitas kode dan karakter spasi yang tampak serupa.
- PA35 meminta peserta mencari bukti kegagalan sementara pada video. Lima bingkai sampel yang bersih tidak membuktikan semua bingkai bersih.

Bandingkan src/curriculum/fieldwork.json dengan evidence/release7/concept-application.csv. Rujukan latihan mengikat topik, sumber, posisi dan dua lokasi tampilan. Tanda integrated merujuk pada kompetensi yang diajarkan. Tanda restricted tetap mempertahankan pembatasan penggunaan. Untuk A13, satu rujukan menjelaskan batas materi yang sengaja tidak dijadikan bukti pembelajaran. Lihat sumber lengkap keputusan di SOURCE_REVIEW.md.

Pengujian tampilan, tombol, pembukaan jawaban dan perpindahan bahasa tersimpan dalam evidence/release7/fieldwork.json. Penilaian editorial ini oleh Codex AI. Prosedur penerimaan manusia tetap tersedia di HUMAN_VALIDATION.md.
