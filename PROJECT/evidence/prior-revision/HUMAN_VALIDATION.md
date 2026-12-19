# Protokol validasi yang masih diperlukan

Status awal seluruh sesi dalam dokumen ini adalah BELUM DILAKUKAN. Bukti otomatis telah dipisahkan. Gunakan pencatat independen, input sintetis dan versi yang sama. Jangan mengirim berkas privat ke layanan luar. Tulis hasil pada salinan kerja.

### Sesi editorial bilingual

1. Editor membuka pasangan rute berdasarkan evidence/release/course.csv, module-integrity.csv dan website/data/routes.json. Bandingkan sumber utuh dengan teks yang terlihat pada kedua bahasa, termasuk bagian terbuka, alt, aria, notifikasi, contoh, tabel, angka dan jawaban.
2. Verifikasi khusus batasan negatif, syarat N/A, perbedaan simulasi dan eksperimen, istilah teknis serta pemisahan prompt asli dan terjemahan. Rekam satu baris per keputusan. Sertakan bukti ulang setelah koreksi.
3. Tuntaskan antrean pada member-remaining.csv dan dair-remaining.csv di evidence/revision. Gunakan dair-occurrences.csv untuk memeriksa pengulangan pada lebih dari satu halaman. Periksa teks lengkap dalam konteks yang sesuai dengan hash. Catat apakah dipakai, ditolak dengan alasan, atau sudah tercakup beserta lokator rute dan hasil evaluasinya. Jangan menganggap duplikat topik sebagai duplikat isi.

### UAT, aksesibilitas dan perangkat fisik

Libatkan peserta pemula dan pengajar atau praktisi. Minta peserta menemukan P098, menyunting prompt, membedakan contoh dan hasil asli, menonton serta menghentikan klip di tengah, kembali ke bab yang disimpan, menemukan G33, mengisi bukti, mengekspor register dan menjelaskan putusan HOLD. Nilai keberhasilan tugas, bantuan, waktu, titik buntu dan keluhan.

Ulangi skenario di Android dan iOS aktual pada orientasi tegak serta mendatar. Cek fokus setelah menu ditutup, target sentuh, perubahan tema, akses dengan keyboard eksternal, unduhan dan pemulihan setelah penyimpanan ditolak. Gunakan NVDA dengan Firefox atau Chromium serta VoiceOver dengan Safari. Uji Tab, Shift+Tab, Enter, Space, Escape, navigasi heading dan landmark. Dengarkan nama, state, perubahan jumlah hasil, jawaban, validasi kolom, tabel, deskripsi cuplikan dan perubahan bahasa. Periksa reflow pada 200% dan 400%.

Terima hanya jika setiap tugas wajib dapat dilaksanakan tanpa hambatan kritis dan peserta atau penerima yang berwenang mengonfirmasi kesesuaiannya. Simpan perbedaan, langkah reproduksi dan persetujuan visual terpisah dari laporan alat.

### Hak dan target

Penanggung jawab hak menelusuri 902 baris MEDIA_RIGHTS_REGISTER.csv hingga dokumen sumber dan ketentuan aset. Catat penanggung jawab, identitas aset, lisensi, kredit, perubahan, izin distribusi komersial, wilayah dan kedaluwarsa bila ada. Periksa juga merek, figur, suara dan musik. Izin yang tidak dapat dibuktikan tetap ditahan.

Keputusan terpisah diperlukan untuk domain, hosting, keamanan, indeks, staging dan live. Ikuti README_DEPLOY.md apabila wewenang tersedia. Tinjau kapasitas dan pemulihan pada target terisolasi sesuai izin. Hanya setelah ada persetujuan live boleh dilakukan verifikasi identitas build, akses, jalur kritis, HTTPS dan rollback.

### Rekam hasil

Gunakan kolom tanggal UTC, hash build, peran peninjau, perangkat dan versi, browser, teknologi bantu, rute, bahasa, tema, langkah, harapan, hasil aktual, bukti, cacat, hasil pengujian ulang dan keputusan. Simpan masalah yang belum diuji sebagai belum terverifikasi. Jangan mengisi tanda tangan atas nama peserta.

### Uji manusia untuk 21 pasangan latihan Atlas

Buka evidence/revision/human-review.csv. Kolom bahasa memuat pertanyaan dan jawaban yang benar-benar ditampilkan. Penanda NOT RUN dipertahankan sampai ada sesi manusia. Gunakan kolom ID dan EN sesudah alamat server lokal. Mulai dari PA02 dan periksa makna larangan menyebut harga. Angka lokal berbeda sesuai konteks mata uang, sementara aturan kelulusan tetap sama. Pada PA35, pastikan jawaban menahan penilaian klip yang belum tersedia.

Dari tautan langsung, dengarkan judul latihan, fokuskan kontrol jawaban dan dengarkan nama serta statusnya. Buka dengan Space, telusuri pembahasan, lalu tutup dengan Enter. Periksa bahwa fokus tetap di kontrol dan pergantian bahasa mengarah ke ID yang sama. Ulangi di kedua arah. Catat versi perangkat, pembaca layar, browser, bahasa, langkah, ucapan aktual, penilaian manusia dan hasil uji ulang jika ada perubahan. Bandingkan ucapan dengan makna yang semestinya, termasuk kelas negatif dan ketiadaan bukti. Kolom nama aksesibel adalah observasi browser saja.
