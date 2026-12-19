# Keamanan dan privasi dalam pengujian lokal

Situs 89164589931f063e904125affa85404188d356f2150708d9436497c8790466d9. Periksa evidence/release7/gen/security/static-final.json untuk hasil pemeriksaan 3180 berkas situs, 13 skrip runtime dan 20 ZIP proyek. Tidak ditemukan masalah oleh aturan yang dijalankan. Tautan referensi yang ditujukan untuk dibuka pengguna tetap terpisah dari pengambilan data sewaktu halaman dimuat. Jangkauan pemeriksaan tidak meliputi infrastruktur eksternal atau ketersediaan situs pihak ketiga.

Uji penyimpanan pada Chromium, Firefox dan WebKit masing-masing menghasilkan 60 observasi yang sesuai. Bukti akhir berada di after.json, after-firefox.json dan after-webkit.json. Berkas sebelumnya di direktori yang sama adalah riwayat. Kebijakan CSP dipertahankan. Ketika pilot pemeriksaan status menolak evaluasi string, pengujian dipindah ke penantian elemen langsung. Bukti pilot ada di evidence/release8/access8-pilot.json.

Server situs menolak akar privat dan melayani alamat loopback. Sebanyak 11 jalur privat atau tidak ada mengembalikan 404. Semua 1.772 halaman tetap noindex. Server telaah memakai daftar berkas terbatas, identitas Host lokal dan larangan penyimpanan cache data telaah. Masukan JSON hanya dibaca di browser. Teks dirender tanpa injeksi markup. Enam permintaan jalur di luar lingkup, Host berbeda dan POST ditolak dalam qa/review_test.py.

Tidak ada kredensial, model atau API berbayar yang diperlukan untuk menjalankan situs. Pengujian ini tidak mencakup sertifikasi independen, keamanan penyedia host, koneksi TLS produksi atau kepatuhan hukum publikasi media.
