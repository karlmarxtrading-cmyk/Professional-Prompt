"""Alternative original transfer cases after comparing the Method Atlas."""
from audit import *
original=json.loads(read(base/'lessons.json'))
replacement=[
(9,
"Dua pertanyaan tarif memicu banyak perbedaan pendapat. Keduanya menanyakan biaya yang sama dengan susunan kata berbeda. Satu pertanyaan tentang pengembalian dana juga memecah pendapat. Ahli bisa memeriksa dua contoh. Bagaimana memilihnya?",
"Two fee questions draw many conflicting answers. They ask about the same charge in different words. A refund question also divides reviewers. An expert can check two examples. Which should you pick?",
"Kelompokkan pertanyaan berdasarkan keputusan yang diperlukan. Pilih satu contoh tarif dan satu contoh pengembalian dana yang memicu perbedaan pendapat. Minta ahli menjelaskan batas tiap aturan. Uji contoh baru untuk kedua kelompok agar Anda tahu apakah perbaikan berlaku di luar contoh pilihan.",
"Group the questions by the decision they require. Choose one disputed fee question and the disputed refund question. Ask the expert where each rule applies. Test fresh cases in both groups to find out whether the correction transfers."),
(10,
"Model mengusulkan dua prompt untuk meringkas pengumuman sekolah. Penilai otomatis memilih A karena semua nama kegiatan muncul. A menghilangkan tenggat pendaftaran, sedangkan B mencantumkannya. Bagaimana memperbaiki proses pemilihan?",
"A model proposes two prompts for summarizing school notices. An automatic scorer chooses A because it mentions every event name. A drops the registration deadline while B includes it. How would you repair the selection process?",
"Tentukan informasi wajib sebelum menilai ulang. Gugurkan ringkasan yang kehilangan tenggat atau mengarang tanggal. Bandingkan kandidat yang tersisa pada pengumuman yang sama. Setelah memilih, uji dengan pengumuman baru, termasuk satu yang tidak menyebut tenggat.",
"Specify the required facts before rescoring. Reject a summary that omits a stated deadline or invents a date. Compare the remaining candidates on the same notices. After selecting a prompt, test it on new notices, including one with no deadline."),
(11,
"Contoh pemeriksaan paket memakai nomor P17 dan berakhir dengan status diterima. Pengguna menanyakan P71. Alat mengembalikan catatan lengkap untuk P17. Apa yang boleh dilaporkan?",
"A worked delivery check uses parcel P17 and ends with a delivered status. A user asks about P71. The tool returns a complete record for P17. What can you report?",
"Status P71 belum diketahui. Cocokkan nomor permintaan dengan nomor pada respons sebelum melanjutkan. Abaikan isi catatan yang salah dan jangan tampilkan data paket lain. Jika diizinkan, ulangi pencarian P71 sekali. Hentikan proses jika nomor tetap tidak cocok.",
"The status of P71 is unknown. Match the requested identifier against the returned one before continuing. Discard the unrelated record and keep its details private. If permitted, retry the P71 lookup once. Stop if the identifiers still differ.")
]
out=[]
for idx,iq,eq,ia,ea in replacement:
 o=original[idx-1]
 out.append(dict(o,key=f'fieldwork-A{idx:02d}',id=[o['id'][0],iq,ia],en=[o['en'][0],eq,ea]))
dump(base/'alternates.json',out)
