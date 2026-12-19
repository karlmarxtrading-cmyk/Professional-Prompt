# Kurasi RC4 dan hak media

## Cara melacak sebuah contoh

Mulai dari [rekap pekerjaan](work-orders.csv), pilih ID dan buka kolom route_id atau route_en melalui server lokal. [Daftar latihan](lessons.csv) menghubungkan ID asal dengan ID sesi, ringkasan pengamatan dua bahasa, latihan dan hash. Sufiks B dan C membedakan sesi. IMG018 dan IMG018C mengarah ke eksperimen berbeda.

Telusuri [register per hasil](rights-review.csv) untuk nama berkas atau lokasi baris, model yang tercatat, pembuat dataset, tautan sumber, hash prompt, dasar izin, keterbatasan dan perubahan. [Rekam sumber](sources.json) mengikat 34 hasil dengan jalur berkas asli di evidence/media/rc4/. Prompt persis tersedia di src/data/edition4.json. [Daftar hasil konversi](derivatives.json) dan [register berkas](rights.csv) mencakup 26 gambar, delapan video dan delapan poster. [Register gabungan](../media-rights.csv) mencatat 902 berkas. Tanggal pengambilan dan revisi dataset tidak digunakan sebagai waktu generasi. Kolom model tidak memastikan versi checkpoint.

## Urutan pemilihan

1. Verifikasi [ZIP RC3](intake.json), baca daftar yang belum selesai dan susun [pemetaan awal](routing.csv) menurut kebutuhan media setiap brief. [Peta hasil](reviewed-routing.csv) mempertahankan 168 ID dan jalur sumber. Ketiga CSV acuan ada di src/plan/. Kecocokan mengikuti brief asli dan kebutuhan perbandingannya. Contoh prompt pada arahan produksi tidak dipalsukan sebagai prompt yang menghasilkan sebuah aset.
2. Gunakan indeks, daftar berkas, metadata baris dan permintaan rentang byte untuk memilih entri. [Catatan pengambilan](acquisition.json) merinci cakupan tiap sumber. [Register kandidat](trial-ledger.csv) mencatat 227 kandidat yang diperiksa, termasuk berkas yang telah tersedia. Empat sama persis dengan hasil lama. Tidak ada pengunduhan model atau seluruh kumpulan video. Tidak ada inferensi generatif, penerbitan, biaya API maupun eksekusi program dari repositori referensi.
3. Bandingkan hash asli dan hasil konversi. Periksa seluruh 860 berkas terdaftar RC3. Untuk kemiripan visual, bandingkan gambar dan video baru dengan 762 gambar serta 82 MP4 lama dan antarhasil baru pada jenis yang sama. Poster baru tidak dihitung sebagai karya. [20.821 perbandingan](offline-check.json) menandai delapan kandidat jarak dekat. [Penilaian visual](flag-review.json) dan [lembar kontak](similarity.jpg) membedakan pola intensitas serupa dan dua pasangan revisi. dHash bersifat indikatif. Pemeriksaan tidak menjamin semua kemungkinan kemiripan terdeteksi.
4. Pertahankan komposisi, ukuran gambar dan seluruh bingkai asli. Piksel warna WebP telah dicocokkan setelah dekode. Video disimpan dalam MP4 H.264 tanpa suara. Tes FFmpeg membandingkan jumlah bingkai dan kesamaan struktur. Pengukuran ini menguji dampak konversi. Kesesuaian prompt diperiksa tersendiri. [Pemutaran normal](normal-playback.json) menunjukkan jumlah bingkai yang tercatat pada browser. [Uji aksesibilitas](accessibility.json) memeriksa nama, deskripsi dan fokus di Chromium.
5. Hanya 27 brief yang mendapat status baru. [Lima eksperimen](case-reviews.json) memakai keluaran berurutan dari pengenal kontributor tersamarkan yang sama, dengan seed, sampler, langkah, CFG dan dimensi yang tercatat sama. Hanya ada satu frasa tambahan pada masing-masing pasangan setelah normalisasi kata. Setiap nilai 0–2 merupakan penilaian visual internal. Maksud eksperimen kontributor, versi model yang tepat dan seluruh parameter tersembunyi tidak diketahui. Korelasi satu pasang tidak membuktikan sebab akibat. Nilai sumber pada dataset lain bukan hasil pengujian tim ini.

## Dasar hak dan batas pemakaian

[Catatan revisi](proof/datasets.json) memuat URL beku, hash kartu dataset dan dasar pilihan. [Referensi tambahan](proof/linked.json) serta [pencatatan GitHub](proof/github.json) membedakan metode, kode dan hak atas hasil. Keputusan berlaku untuk paket privat. Setiap baris tambahan memiliki public_authorization bernilai WITHHELD. Tidak ada persetujuan baru dari pemilik merek atau orang yang mungkin menyerupai subjek.

| Asal | Keputusan dan bukti |
| --- | --- |
| [DiffusionDB](https://huggingface.co/datasets/poloclub/diffusiondb) | Empat belas hasil untuk latihan dan lima hasil awal untuk eksperimen. [Kartu dataset](../acquisition/proof/DB-card.md) menyatakan CC0. Atribusi dan nama asli disimpan. Cakupan hak pihak ketiga tetap perlu dinilai. |
| [BaiqiL/GenAI-Bench](https://huggingface.co/datasets/BaiqiL/GenAI-Bench) | Tujuh gambar. [Kartu](proof/card0.md) menyebut Apache-2.0. Prompt berasal dari baris yang sama dengan kolom model terkait. Peringkat dari model lain tidak digunakan sebagai bukti revisi. |
| [TIGER-Lab/GenAI-Bench](https://huggingface.co/datasets/TIGER-Lab/GenAI-Bench) | [Kartu CC BY 4.0](proof/card1.md). Tautan ke repositori MP4 lain tidak memastikan izin setiap berkas. Tidak ada aset dari jalur ini yang dimasukkan. |
| [MagicBrush](https://huggingface.co/datasets/osunlp/MagicBrush) | [Kartu CC BY 4.0](proof/card2.md). Instruksi perubahan dan foto COCO memerlukan penelusuran atribusi per masukan. Dikeluarkan dari hitungan. |
| [VideoFeedback2](https://huggingface.co/datasets/TIGER-Lab/VideoFeedback2) | Tiga klip. [Kartu Apache-2.0](proof/card3.md). Model mengikuti pemetaan pengenal klip. Varian StepVideo tidak pasti dan kedua kemungkinan dicatat. |
| [VideoFeedback](https://huggingface.co/datasets/TIGER-Lab/VideoFeedback) | [Kartu Apache-2.0](proof/card4.md). Tidak memasukkan hasil dari jalur ini karena ketidakpastian izin prompt hulu. |
| [GenAI-Bench-800](https://huggingface.co/datasets/zhiqiulin/GenAI-Bench-800) | Lima klip dari rujukan video di GenAI-Bench. Dasar MIT pada [kartu dataset video](proof/card8.md). Informasi sumber dan pemberitahuan izin disertakan. |
| [Prompt-to-Prompt](https://github.com/google/prompt-to-prompt), [VPO](https://github.com/thu-coai/VPO), [Prompt-A-Video](https://github.com/jiyt17/Prompt-A-Video) | Acuan untuk memisahkan kondisi tetap, perubahan instruksi, hasil yang diamati, dan usulan berikutnya. Tidak ada materi visual yang disalin atas dasar izin kode. |

Menurut metadata yang disertakan, CC0, MIT dan Apache-2.0 mengizinkan penggunaan komersial sebatas hak yang diberikan dan kewajiban masing-masing. Pemberitahuan [Apache-2.0](proof/Apache-2.0.txt) dan [MIT](proof/GenAI-Bench-MIT.txt) juga tersedia di website/. Hal ini tidak menjamin asal seluruh materi pelatihan, izin rupa, merek, foto masukan, hak kontributor atau kewenangan pemberi lisensi. Bukti lokal ini tidak memberikan persetujuan penerbitan.

### Pemeriksaan prompt video

[Makalah VideoFeedback2](https://arxiv.org/html/2509.22799v1) dan [kartu VidProM](proof/VidProM.md) menjadi dasar pemeriksaan tambahan atas jalur prompt. [Ketentuan VidProM](https://huggingface.co/datasets/WenhaoWang/VidProM#license) memuat pembatasan nonkomersial. [Hasil penyaringan](prompt-screen.json) mencatat pemeriksaan kolom prompt saja dari 1.672.243 baris terhadap 2.867 prompt unik. Metode menggunakan jendela lima kata dan telaah kecocokan. Kandidat VID008 dan VID009 dengan kemiripan tinggi disisihkan. Kecocokan rendah tidak membuktikan asal independen. Tidak ada berkas media VidProM dalam paket ini.

## Batas reproduksi

Server, sumber situs dan berkas kelas siap dipakai tanpa internet. SHA-256 dapat diverifikasi tanpa menghubungi penyedia. Uji akuisisi asli memerlukan cache terpilih dan snapshot sumber yang tidak disertakan untuk menjaga ukuran dan hak penggunaan. Gunakan [panduan pengujian](../commands.md) pada salinan. Periksa [laporan komparatif](rc3-vs-rc4.md) sebelum menggunakan angka dari arsip historis.
