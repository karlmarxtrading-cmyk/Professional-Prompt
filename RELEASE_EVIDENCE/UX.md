# Pengalaman belajar / Learning experience

17 Desember 2026 · tinjauan internal Codex / internal Codex review  
Windows · Chrome · Edge · Python Playwright · HTTP loopback

## Sebelum dan sesudah / Before and after

| Tugas / Task | Sebelum / Before | Sesudah / After | Bukti / Evidence |
|---|---|---|---|
| Pilih jalur dari beranda / Choose from home | Ajakan hanya ke 20 bab / Invitation only to 20 chapters | Pilihan lama tetap, ada akses satu klik ke peta / Original entry plus a single click to the map | BASELINE/home-id.png, CANDIDATE/home-id.png, home-en.png |
| Ketik A25 / Search A25 | Hanya PA25 identitas merek / PA25 brand identity only | A25 di M23 pada urutan pertama, PA25 tetap ada / A25 in M23 ranks first, PA25 remains available | BASELINE/find-id.png, CANDIDATE/find-id.png, find-en.png |
| Ganti bahasa di kelas / Switch course language | Subjudul hero berbahasa Inggris / English hero subtitle in both editions | Dari Ide ke Produksi · From Idea to Production, simulator lama tetap ada / legacy simulator retained | BASELINE/MC-id.png, CANDIDATE/MC-id.png |
| Telusuri bukti G33 / Trace evidence for G33 | Register praktis di bab 10 / Interactive chapter 10 | Baris rujukan dan tautan ke register lama / Reference row and direct access to original register | CANDIDATE/kb-320-SX-G.png, CANDIDATE/learn-chrome.json |
| Teks 200%, viewport 320 / Double text at 320 | Kontrol navigasi melewati tepi / Navigation exceeded viewport | Semua tombol muat pada halaman yang diukur / Controls fit on measured pages | CANDIDATE/review1/zoom-SX.png, CANDIDATE/zoom-SX.png, CANDIDATE/keyboard.json |

Tinjauan visual membandingkan lembar kontak ID 390 × 844 dan EN 1440 × 900, ditambah sampel tema gelap di 320 dan 1024. Warna kertas dan anggur, logo, font, hierarki, tema dan header tetap dikenali. Pada ponsel, tombol mengambil baris sendiri, pertanyaan ditonjolkan, kode dan tabel lebar digulir dalam wadah. Ringkasan latihan mempunyai garis fokus 3 piksel dan tetap tampak di bawah navigasi. Peta menampilkan satu hasil untuk kode tepat seperti A25, sedangkan pencarian global juga mempertahankan hasil parsial. Tidak ada perbandingan waktu pengguna nyata.

The visual comparison used paired contact sheets at ID 390 × 844 and EN 1440 × 900 plus selected dark-theme views at 320 and 1024. Cream and burgundy, local typography, the logo, header and theme controls retain the original identity. Mobile actions wrap, questions stand apart, tables and code scroll locally. The practice disclosure showed a visible three-pixel focus outline below the header. The map isolates exact skill codes. Global search keeps partial matches. These were task checks, with no real-user timing study.

## Alur yang diperiksa / Walkthroughs

1. **Pemula / Beginner** · home → SX → SX-start → #practice → #feedback → SX-systems. Uji jawaban benar dan salah, periksa 2/4 dan 3/4, tinjau prasyarat, buka alasan, ganti bahasa, muat ulang, tandai selesai, lanjut dan kembali. / Verify 50% and 75%, read prerequisite and example, disclose rationale, switch languages, reload, mark complete, follow next and use history.
2. **Mahir / Experienced** · find → A25 → SX-M23#a25 → SX-terms → SX-sources. Periksa peringkat, jangkar, bahasa, 59 istilah dan referensi. G33 membuka bab 10. / Verify rank, fragment, language, 59 terms and references. G33 opens chapter 10.
3. **Pemulihan / Recovery** · Kosongkan hasil, periksa data indeks gagal, blok penyimpanan, matikan JavaScript, uji penyalinan dengan penampung uji. / Check zero results, unavailable index, denied storage, JavaScript disabled and clipboard capture in a test sink.
4. **Keyboard** · Escape menutup menu dan pembesar gambar. Tab dan Enter membuka daftar, menuju latihan dan membuka jawaban. Dokumentasikan fokus, pergeseran halaman dan ukuran kontrol. / Escape closes menu and lightbox. Tab and Enter reach contents, practice and answer. Log focus, document width and target dimensions.

Semua alur belajar utama berhasil di ID dan EN. Skenario tepi tambahan diuji di Chrome. Simulasi viewport tidak mewakili semua perangkat fisik atau teknologi bantu. / Core learning journeys passed in both languages. Additional failure modes ran in Chrome. Viewports do not establish compatibility with all physical devices or assistive technologies.

