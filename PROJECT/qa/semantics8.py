"""Attach the internal bilingual review to the rendered exercises. Human evidence stays separate."""
from common import *
from html import unescape
import re
J=E/'release8'
s=stamp()
data=get(D/'curriculum/fieldwork.json')
notes={
'A01':'Kode HOLD tetap harus ditolak. Definisi kode diberikan di luar bidang keluaran.',
'A02':'Kedua teks meminta pengujian pada proses baru untuk memisahkan ketergantungan pada impor modul dari kesalahan prompt.',
'A03':'Stok belum diketahui sampai izin baca dan bukti tersedia. Parameter lengkap tidak membuktikan hasil.',
'A04':'Label permintaan dan penilaian independen atas pesan pelanggan tetap terpisah.',
'A05':'Ada enam kombinasi latar dan akhir. Tiap pasangan perlu ringkasan yang bisa ditelusuri.',
'A06':'Jumlah kursi dipertahankan. Cek hasil antara untuk mencari langkah yang mengubah jumlah.',
'A07':'Kedua jawaban membatasi penggunaan bukti sesuai tujuan tim yang meminta.',
'A08':'B memenuhi kedua syarat pada tujuh butir. Untuk A, batas bawah empat dan atas enam tetap sama.',
'A09':'Pilih satu kasus yang diperdebatkan berdasarkan keputusan yang diwakili, sesuai batas penilaian.',
'A10':'Fakta wajib ditetapkan sebelum penilaian ulang agar kecocokan dengan bahan uji tidak mendominasi.',
'A11':'ID P71 tetap tidak diketahui jika ID dalam balasan berbeda.',
'A12':'Pilihan 41 dan pasangan 15 dengan 5 serta 13 dengan 7 konsisten. Kedua versi menyisihkan 32 dan 82.',
'A13':'Perbedaan tanda pemisah pada 6.000 dan 6,000 mengikuti kaidah lokal. Nilai dan satuan tetap harus diuji.',
'A14':'Zona waktu yang tidak dicantumkan harus diverifikasi sebelum dipakai.',
'A15':'Kedua jawaban meminta tepat tiga ID unik dari himpunan yang diizinkan.',
'A16':'Identitas dan nilai dikembalikan ke sumber. Keluaran yang mengubah masukan harus ditolak.',
'A17':'Label jawaban disimpan di kunci penilaian agar masukan tidak membocorkan hasil.',
'A18':'Periksa variabel yang dipakai saat mencetak tanda terima sebelum mengubah format tanggal.',
'B01':'Ukuran keberhasilan, periode dan jumlah hasil harus ditentukan sebelum menyusun peringkat.',
'B02':'Nol sah sebagai bilangan bulat dalam JSON. Batas nilai tetap aturan terpisah.',
'B03':'Empat belas hari hanya digunakan setelah cakupan syarat dan tanggal diperiksa.',
'B04':'Tiga salinan tidak menambah jumlah sumber independen. Telusuri sumber pertama dan waktu berlaku.',
'B05':'Pertanyaan membedakan Selasa dan Rabu. Perbedaan hari mempertahankan fungsi tes.',
'B06':'Pencocokan memakai ID permintaan dan cabang. Urutan kedatangan tidak cukup.',
'B07':'Pengiriman harus berhenti. Versi dan persetujuan asli diperiksa dahulu.',
'B08':'Kode R-17 dan parafrasa pelanggan membentuk dua kueri uji.',
'B09':'Tiga posisi informasi kunci tetap awal, tengah dan akhir.',
'B10':'Bandingkan panjang serta karakter terakhir sebelum menormalkan data.',
'B11':'Contoh berisiko tetap ditahan dan koleksi diperiksa secara privat.',
'B12':'Catatan versi, masukan, konfigurasi dan parameter diperlukan sebelum menyatakan hasil dapat diulang.',
'B13':'Substitusi a = 0 memenuhi persamaan dan menggugurkan a < 0 di kedua bahasa.',
'G01':'Perubahan nada perlu pemeriksaan makna. Isi yang berubah tidak otomatis diterima.',
'G02':'Pemetaan satu panel per berkas dan status tetap perlu. Panel kedua ditahan.',
'G03':'Empat salinan hasil pembacaan gagal dihitung sebagai nol keluaran terverifikasi.',
'G04':'Klip kedua dan gabungan yang memakainya sama-sama perlu diperbarui.',
'G05':'Kedua jawaban meminta dua respons uji tetap di batas klien.',
'G06':'Acuan depan, samping dan belakang menjaga letak emblem.',
'G07':'Penilaian warna judul dipisahkan dari nada suara. Atribut yang tidak tersedia tidak dapat dinilai.',
'G08':'Jatuh kain dan kesetiaan produk diperiksa sebagai dua kualitas berbeda.',
'G09':'Hubungan tampilan lama dengan denah aktif harus diputus sebelum pembaruan.',
'G10':'Tiga kali delapan berarti kapasitas 24 detik. Selisih dua detik tetap harus dilaporkan.',
'G11':'Potret memberi acuan identitas. Bingkai akhir dipakai untuk memeriksa kelanjutan gerak.',
'G12':'Pertahankan waktu kedipan dan telaah bingkai sebelum serta sesudahnya.',
'G13':'Kata pelan atau slowly yang ikut terbaca merupakan perubahan naskah. Catat kata yang terdengar dahulu.',
'G14':'Koreksi harus dihentikan sampai trek dan sinyal dipastikan.',
'G15':'Transkrip bertanda waktu dan pergantian pembicara tetap menjadi acuan.',
'G16':'Klip ditahan dari portofolio publik meskipun ada informasi tentang asalnya.'}
def clean(value):
    return ' '.join(unescape(re.sub('<[^>]*>',' ',value)).split())
ledger=[]
for t in data:
    key=t['key']
    link=routes[t['target']]
    report=dict(key=key,module=t['target'],credit=t['credit'])
    for lang in ['id','en']:
        file=link[lang]
        rendered=clean(read(W/file).split('id="'+key+'"',1)[1].split('</section>',1)[0])
        title,question,answer=t[lang]
        for text in (title,question,answer):
            assert ' '.join(text.split())in rendered,(key,lang,text[:25])
        report.update({lang+'_path':file+'#'+key,lang+'_title':title,lang+'_question':question,lang+'_answer':answer})
    report.update(ai_review=notes[key[-3:]],independent_human='NOT RUN',website_sha256=s)
    ledger.append(report)
assert len(notes)==len(ledger)==len(set(t['key']for t in ledger))==47
table(J/'semantic-notes.csv',ledger)
table(E/'release7/fieldwork-language.csv',ledger)
print('Internal comparison',len(ledger),s)
