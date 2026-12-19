"""Additional original exercises for translation mistakes discovered in the later review."""
from audit import *
def item(idx,destination,k,selectors,id,en):
  return dict(key=f'fieldwork-A{idx}',source='DAIR',target=destination,credit='DAIR.AI · '+topics[k],refs=[maps[topics[k]][language][n]['digest'] for language,n in selectors],id=id,en=en)
extra=[item(17,'PA15',17,[('es',7),('fr',8),('fr',9)],
 ["Jawabannya sudah tertulis",
 "Dalam uji klasifikasi, baris terakhir berbunyi “Kotak penyok — RUSAK”. Model membalas RUSAK. Setelah diterjemahkan, model membalas DAMAGED. Dapatkah kita menilai kemampuan model dari dua hasil ini?",
 "Pisahkan label jawaban dari teks uji dan simpan di kunci penilaian. Tentukan apakah kode RUSAK harus tetap sama dalam kedua bahasa. Uji ulang pada pesan baru tanpa label. Nilai ketepatan kelas dan kecocokan kode secara terpisah."],
 ["The answer is already there",
 "The final line of a classification test reads “Dented box — RUSAK”. The model replies RUSAK. After translation it replies DAMAGED. Can these outputs establish how well the model classifies complaints?",
 "Remove the answer label from the input and keep it in a separate answer key. Decide whether both languages require the literal code RUSAK. Retest with fresh unlabeled messages. Score class meaning and exact code compliance separately."]),
 item(18,'PA20',20,[('de',4),('de',6),('fr',3)],
 ["Tanggal mana yang dicetak?",
 "Paket tiba sehari setelah dikirim pada 31 Desember 2025. Program menghitung tanggal tiba dengan benar, tetapi tanda terima menampilkan 31/12/2025. Bagian mana yang perlu diperiksa?",
 "Periksa variabel yang dibaca saat mencetak tanda terima. Pastikan program memformat tanggal tiba dan menggunakan teks hasil pemformatan. Untuk format hari/bulan/tahun, uji 01/01/2026. Tambahkan kasus pengiriman 12 Januari agar urutan hari dan bulan dapat dibedakan dari hasilnya."],
 ["Which date gets printed?",
 "A parcel arrives the day after it ships on 31 December 2025. The program computes the arrival date correctly, but the receipt displays 31/12/2025. What should you check?",
 "Check which variable the receipt reads. Format the arrival date and use the returned text. Expect 01/01/2026 for day/month/year. Add a parcel shipped on 12 January so the output can also reveal a day and month reversal."])]
dump(base/'extra.json',extra)
