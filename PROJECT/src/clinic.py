"""Evidence practice, connected to each module. No synthesis or remote services."""
import __main__ as B
from __main__ import L,esc,local,ref,link,ROOT,btn,opts
from academy import box,fold,actions,label
from pathlib import Path
import json,hashlib
fields='audience concept test expected feedback transferTest transferExpected transferFeedback veto'.split()
links='LABP01 VC18 LABP07 LABP02 LABP03 LABP04 LABP05 VC08 LABP05 LABP10 LABP06 LABP07 VC16 LABP09 LABP10 VC14 VC03 VC01 VC16 VC08 VC20 IMG002 IMG134 IMG003 IMG002 IMG001 D16 D35 VC09 VC12 V17 IMG001 V28 VC12 V01 LABP19 V18 LABP19 VC12 VC08'.split()
def enrich(mods):
 rows=[s.split('|') for s in (ROOT/'data/clinics.txt').read_text(encoding='utf8').splitlines()]
 trials=B.data('recordings')['runs']
 assert len(rows)==80 and len(links)==40
 for i,(k,m) in enumerate(mods.items()):
  a,b=rows[2*i:2*i+2]
  assert a[0]==b[0]==k and len(a)==len(b)==10 and all(a+b)
  c={q:{'id':a[j],'en':b[j]} for j,q in enumerate(fields,1)}
  assert all(c[t]['id']!=c[t]['en'] for t in ('test','feedback','transferTest','transferFeedback','veto','concept'))
  m['workshop']=dict(**c,sample=links[i],case_id=k+'-AB',human_review='pending',evidence={q:trials[k][q]['text_sha256'] for q in ('weak','prompt')},prompt_ids=[k+'#weak',m['prompt_id']],next=('PA%02d'%(i+2)) if i<39 else 'LABP20',prerequisite=('PA01' if i+1 in (11,16,22,30,36,39) else 'PA%02d'%i) if i else None)
 assert len({m['workshop']['test']['id'] for m in mods.values()})==40
def begin(k,m):
 c=m['workshop']
 return f'''<div class="jc-start"><div><strong>{esc(local(c["audience"]))}</strong>{box(local(c['concept']))}</div>{link(k,L("Uji keputusan","Check a decision"),'btn btn-ghost btn-sm','practice-'+k)}</div>'''
def check(k,m,transfer=False):
 c=m['workshop'];j=2 if transfer else 1
 q,a,f=('transferTest','transferExpected','transferFeedback') if transfer else ('test','expected','feedback')
 title=L('Terapkan di situasi lain','Apply in a new setting') if transfer else L('Uji keputusan','Check a decision')
 return f'''<div class="jc-check" data-item-check="{j}" id="practice-{k}{'-transfer' if transfer else ''}">
 <span class="jc-eye">0{j} / 02</span><h3>{title}</h3>
 <label for="jc-value-{j}">{esc(local(c[q]))}</label>
 <div class="jc-row js-only"><input id="jc-value-{j}" type="text" autocomplete="off" spellcheck="false" maxlength="160">
 <button type="button" class="btn btn-primary" data-try>{L("Periksa","Check")}</button>
 <button type="button" class="btn btn-ghost" data-clear>{L("Ulangi","Retry")}</button></div>
 <p class="jc-status" role="status"></p>
 <div class="jc-key"><strong>{L("Acuan","Reference")} · <span>{esc(local(c[a]))}</span></strong>{box(local(c[f]))}</div></div>'''
def assess(k,m):
 c=m['workshop'];hold=local(c['veto'])
 items=[
  ('0',L('Tahan bila terjadi hal berikut. ','Stop if this happens. ')+hold),
  ('1',L('Tujuan disebut, tetapi tidak ada bukti yang bisa diuji.','Goal stated with no testable evidence.')),
  ('2',L('Sebagian benar. Cek bagian ini lagi. ','Partly correct. Recheck this point. ')+local(c['feedback'])),
  ('3',L('Tugas awal benar. Uji penerapan belum didokumentasikan.','The guided task is correct. The transfer test lacks documentation.')),
  ('4',L('Kedua tugas terbukti. Bandingkan juga dengan acuan penerapan ini. ','Both tasks have evidence. Compare with this transfer reference as well. ')+local(c['transferFeedback']))]
 return '<div class="jc-end"><h2>'+L('Tinjau bukti Anda','Review your evidence')+'</h2>'+box(L('Dua pemeriksaan singkat hanya menguji acuan tetap. Penilai perlu memeriksa jawaban terbuka, mutu hasil, aksesibilitas dan hak pemakaian.','The two checks only test fixed references. A reviewer must assess open answers, quality, accessibility and usage rights.'))+fold(L('Pedoman skor untuk kasus ini','Scoring anchors for this case'),'<dl class="jc-scale">'+''.join(f'<dt>{v}</dt><dd>{esc(s)}</dd>' for v,s in items)+'</dl>')+f'''<label>{L("Refleksi · Apa yang berubah saat satu syarat diganti? Tunjukkan bukti dan alasan untuk menahan atau menerima hasil.","Reflection · What changed when you varied one constraint? Cite evidence and explain whether to accept or hold.")}<textarea rows="3" id="jc-reflect"></textarea></label>
 <div class="actions js-only"><button class="btn btn-primary" type="button" id="jc-report">{L("Unduh bukti latihan","Download practice evidence")} · JSON</button></div>
 <p role="status" id="jc-message"></p></div>'''
def toggle(id,label):
 return f'<button type="button" class="btn btn-ghost js-only" id="{id}" aria-pressed="false">{esc(label)}</button>'
def panel(i,title,body,desc):
 return f'<div class="jc-bench" data-instrument="{i}"><span class="jc-eye">{L("Praktik lokal","Local practice")}</span><h2>{title}</h2>{box(desc)}{body}<p class="jc-result" role="status"></p></div>'
def textcontrol(text,value,kind='text',attrs=''):
 return f'<label>{esc(text)}<input id="jc-control" type="{kind}" value="{esc(value)}" {attrs}></label>'
def still(n,alt):
 return f'<img src="{ref("assets/media/images/IMG00"+str(n)+"-480.webp")}" loading="lazy" alt="{esc(alt)}" width="480" height="320">'
def draw(label,svg,dim='0 0 340 200'):
 return f'<svg class="jc-drawing" viewBox="{dim}" aria-label="{esc(label)}" role="img" xmlns="http://www.w3.org/2000/svg">{svg}</svg>'
def room():
 plan='''<path d="M16 115V18H324V180H16V162" stroke="#533c35" stroke-width="7" fill="#e8ddc8"/>
 <path d="M46 18h78m82 0h78" stroke="#437484" stroke-width="9"/>
 <path d="M16 162h46a46 46 0 0 0 -46 -46" fill="none" stroke="#654335" stroke-width="2"/>
 <rect x="111" y="89" width="126" height="79" rx="5" fill="#fff8ed"/>
 <g class="jc-cloth" stroke="#402937" stroke-width="2"><rect x="106" y="48" width="136" height="47" rx="9"/><rect x="115" y="61" width="59" height="33" rx="4"/><rect x="174" y="61" width="59" height="33" rx="4"/></g>
 <circle cx="282" cy="143" r="18" fill="#55694c"/><circle cx="276" cy="135" r="10" fill="#6e915d"/>'''
 elevation='''<rect width="340" height="166" fill="#e9ddcb"/><path d="M0 166H340" stroke="#754e34" stroke-width="6"/>
 <g fill="#abc9ce" stroke="#533c35" stroke-width="5"><rect x="33" y="19" width="80" height="74"/><rect x="223" y="19" width="80" height="74"/></g>
 <path d="M73 19V94M263 19v75M82 146v22m175-22v22" stroke="#533c35" stroke-width="5"/>
 <g class="jc-cloth" stroke="#402937" stroke-width="2"><rect x="78" y="84" width="179" height="67" rx="12"/><rect x="68" y="119" width="202" height="37" rx="6"/><rect x="64" y="105" width="24" height="43" rx="8"/><rect x="250" y="105" width="24" height="43" rx="8"/><path d="M169 85v68"/></g>'''
 a=L('Denah · pintu barat, dua jendela utara','Plan · west door, two north windows');b=L('Tampak dinding utara','North wall elevation')
 return '<div class="jc-art"><figure>'+draw(a,plan)+'<figcaption>'+a+'</figcaption></figure><figure>'+draw(b,elevation)+'<figcaption>'+b+'</figcaption></figure></div>'+actions(toggle('jc-switch',L('Ganti kain sofa','Switch upholstery')),toggle('jc-mask',L('Tampilkan masker','Show mask')))
def robots():
 ans=''
 for i,l in enumerate([L('Depan','Front'),L('Tiga perempat','Three-quarter'),L('Profil','Profile')]):
  left=[54,39,30][i];right=[106,86,30][i]
  eye=lambda x,r:f'<ellipse cx="{x}" cy="68" rx="{r}" ry="13" fill="#67bf90" stroke="#232c2f" stroke-width="5"/><circle cx="{x-2}" cy="64" r="3" fill="white"/>'
  svg=f'''<g stroke="#273941" stroke-width="4" stroke-linejoin="round"><ellipse cx="80" cy="183" rx="53" ry="5" stroke="none" fill="#dacdbb"/><path d="M80 43V17" /><circle cx="80" cy="15" r="7" fill="#e8a859"/>
  <rect x="{[36,40,49][i]}" y="106" width="{[88,80,62][i]}" height="62" rx="17" fill="#e2aa61"/>
  <path d="M58 163v15H42M102 163v15h16" stroke-width="9" fill="none"/>
  <rect x="{[17,17,15][i]}" y="37" width="126" height="67" rx="23" fill="#62808b"/>
  <rect x="{[17,14,11][i]}" y="37" width="{[126,105,57][i]}" height="67" rx="21" fill="#fff9ed"/>
  {eye(left,[14,11,7][i])}{eye(right,14) if i!=2 else ''}
  <g class="jc-cloth"><rect x="{[32,31,32][i]}" y="102" width="96" height="15" rx="7"/><path d="M94 115l18 36 12-10-16-26Z"/></g></g>'''
  ans+='<figure>'+draw(l,svg,'0 0 160 200')+'<figcaption>'+l+'</figcaption></figure>'
 return '<div class="jc-art">'+ans+'</div>'+toggle('jc-switch',L('Ganti warna syal','Change scarf colour'))
def audio(i):
 base=ref('sound').rstrip('/')+'/'
 s=''
 for name,t in ([('voice',L('Pembacaan arsip · 4 detik','Archive reading · 4 seconds'))] if i==36 else [('mix-a','A · '+L('Musik awal','Initial music')),('mix-b','B · '+L('Musik −14 dB','Music −14 dB'))]):
  s+=f'''<div class="jc-player"><strong>{t}</strong><audio preload="none" controls src="{base+name}.wav" aria-label="{t}"></audio></div>'''
 if i==37:
  s+='<label>'+L('Kata terakhir pada A dan B, beserta bagian yang sulit didengar','Final words in A and B, and any difficult passages')+'<textarea rows="2" id="jc-heard"></textarea></label><details class="fold"><summary>'+L('Periksa transkrip setelah mendengar','Check the transcript after listening')+'</summary>'
 s+=f'''<div class="jc-cues"><p><time>0.00–2.22</time> <span lang="id">Dari Wikipedia bahasa Indonesia,</span>{L(""," · From Indonesian Wikipedia,")}</p>
 <p><time>2.29–4.00</time> <span lang="id">ensiklopedia bebas.</span>{L(""," · the free encyclopedia.")}</p></div>'''
 if i==37:s+='</details>'
 typ='voice' if i==36 else 'mix'
 s+=actions(*[f'<a class="text-link" download href="{base}{typ}.{l}.vtt">WebVTT · {l.upper()}</a>' for l in ['id','en']])
 cred=L('Cuplikan dipangkas, tempo disesuaikan 1,06× dan level diatur.','Excerpt trimmed, tempo adjusted to 1.06× and level adjusted.')+' <a class="text-link" href="https://commons.wikimedia.org/wiki/File:Jakarta-wikipedia.ogg">Jakarta-wikipedia.ogg</a> · Gibransyah, Indonesian Wikipedia · <a class="text-link" href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>.'
 if i==37:cred+=' '+L('Kedua versi memadukan narasi yang sama dengan cuplikan piano','Both versions mix the same narration with a piano excerpt from')+' <a class="text-link" href="https://commons.wikimedia.org/wiki/File:Goldberg_Variations_01_Aria.ogg">J. S. Bach · Aria, BWV 988</a> · Kimiko Ishizaka · <a class="text-link" href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>.'
 s+='<p class="jc-credit">'+cred+'</p>'
 return s
def instrument(i):
 if i==25:
  h='<div class="jc-poster"><strong id="jc-type">PAGI</strong>'+still(2,L('Teko di meja sarapan','Kettle on a breakfast table'))+'</div>'+textcontrol(L('Lapisan judul','Headline layer'),'PAGI','text','maxlength="80"')
  return panel(i,L('Empat huruf di atas kertas','Four letters on paper'),h,L('Ketik judul baru dan periksa karakter demi karakter. Warna tinta #6E233A, kertas #FBFAF6. Huruf tidak menempel pada foto.','Type a new headline and inspect each character. Ink #6E233A, paper #FBFAF6. The text layer stays separate from the photo.'))
 if i==27:return panel(i,L('Batas perubahan','Edit boundary'),room(),L('Dua diagram teknis menunjukkan ruang yang sama. Periksa apakah masker hanya menutupi kain. Garis bukaan dan sudut pintu harus tetap.','Two technical diagrams show the same room. Check that the mask covers only fabric. Openings and the door angle must stay fixed.'))
 if i==28:return panel(i,L('Satu robot, tiga tampak','One robot, three views'),robots(),L('Lembar desain vektor untuk menguji konsistensi. Lacak antena, lensa dan syal. Tampak samping menyembunyikan lensa kedua.','A vector design sheet for testing consistency. Track the antenna, lenses and scarf. The profile hides the second lens.'))
 if i==29:
  h='<div class="jc-chart">'+''.join(f'<label>{l}<meter min="0" max="24" value="{v}">{v}</meter><span>{v}</span></label>' for l,v in [('A',12),('B',18)])+'</div>'
  h+='<table><caption>'+L('Jumlah siswa','Student count')+'</caption><tbody><tr><th scope="row">A</th><td>12</td></tr><tr><th scope="row">B</th><td id="jc-b">18</td></tr></tbody></table>'
  return panel(i,L('Bandingkan dari nol','Compare from zero'),h+textcontrol(L('Jumlah siswa B','Students in B'),18,'range','min="0" max="24"'),L('Kedua batang memakai skala 0 hingga 24. Geser B untuk memeriksa kesesuaian tabel, grafik, dan kalimat alternatif.','Both bars use a 0–24 scale. Move B to compare the data table, bars and text alternative.'))
 if i==30:
  h='<div class="jc-art jc-reel">'+''.join('<figure>'+still(j,l)+'<figcaption><strong>'+l+'</strong><br><span class="jc-cut"></span></figcaption></figure>' for j,l in [(2,L('Lebar · suasana','Wide · setting')),(3,L('Detail · sambungan','Detail · joint')),(1,L('Sedang · produk','Medium · product'))])+'</div>'
  return panel(i,L('Papan cerita bertempo','Timed storyboard'),h+toggle('jc-switch',L('Pangkas pembuka 1 detik','Trim one second from the start')),L('Rencana tiga bidikan memakai foto pilot. Aksi yang direncanakan pada bagian tengah adalah peralihan fokus ke sambungan. Ini papan cerita statis.','Three planned shots use pilot photos. The intended middle action is a focus pull to the joint. This storyboard is static.'))
 if i==31:
  svg=draw(L('Plot lintasan subjek dan kamera, satu petak per meter','Subject and camera position plot, one cell per metre'),'<path d="M40 38H300M40 97H300" stroke="#5b4d47" stroke-width="2"/>'+''.join(f'<path d="M{x} 22v91" stroke="#65514c" stroke-dasharray="2,4"/><text x="{x}" y="134" fill="#3e3030" text-anchor="middle">{j}</text>' for j,x in enumerate(range(40,301,65)))+'<circle id="jc-subject" cx="40" cy="38" r="13" fill="#6e233a"/><rect id="jc-camera" x="29" y="86" width="22" height="22" fill="#15545b"/>','0 0 340 150')
  return panel(i,L('Perpindahan relatif','Relative movement'),svg+textcontrol(L('Detik','Seconds'),2,'range','min="0" max="4"')+toggle('jc-switch',L('Kunci kamera','Lock camera')),L('Diagram jarak dalam meter. Lingkaran menunjukkan kurir. Kotak menunjukkan kamera. Kecepatan kurir tetap 1 m/detik.','Distance diagram in metres. The circle represents the courier and the square the camera. The courier travels at 1 m/s.'))
 if i==32:
  return panel(i,L('Periksa masukan percobaan','Inspect trial inputs'),toggle('jc-switch',L('Sertakan IMG001','Attach IMG001'))+'<div id="jc-input-image" hidden>'+still(1,L('Acuan teko burgundi','Burgundy kettle reference'))+'</div><pre id="jc-spec"></pre>',L('Susun kontrak T atau I untuk sapuan cahaya dua detik. Data yang berubah adalah masukan. Perlu dua video dari uji sepadan untuk menilai bentuk keluaran.','Prepare a T or I contract for a two-second light sweep. Only the input changes. Assessing output shape requires two matched videos.'))
 if i==33:
  def cup(variant):
   title=L('Masuk','In') if variant else L('Keluar','Out')
   shapes='<path class="jc-handle" d="M195 51q60 0 0 40" stroke="#673448" stroke-width="11" fill="none"/><rect x="90" y="31" width="110" height="78" rx="11" fill="#f8eee0" stroke="#673448" stroke-width="6"/><path d="M96 60h98v39H96z" fill="#94542b"/>'
   return '<figure>'+draw(title,shapes,'0 0 300 140')+'<figcaption>'+title+'</figcaption></figure>'
  return panel(i,L('Temukan sambungan yang salah','Spot the continuity error'),'<div class="jc-art jc-match">'+cup(False)+cup(True)+'</div>'+toggle('jc-switch',L('Samakan arah gagang','Match handle direction')),L('Diagram dua bingkai pada batas potong. Bandingkan arah gagang dan tinggi isi tanpa menggeser cangkir.','Two schematic frames at a cut. Compare handle direction and fill level without moving the cup.'))
 if i==35:
  h='<div class="jc-scores">'+''.join(f'<label>{l}<select>{opts([(x,x) for x in range(5)])}</select></label>' for l in [L('Maksud','Intent')+' 50%',L('Visual','Visual')+' 25%',L('Gerak','Motion')+' 25%'])+'</div>'+toggle('jc-switch',L('Terapkan veto','Apply veto'))
  return panel(i,L('Skor dan veto','Scores and vetoes'),h,L('Mulai dari skor latihan 4, 2, 3. Nilai artistik tidak memberi hak penggunaan.','Start with practice scores 4, 2, 3. Artistic merit cannot grant usage rights.'))
 if i==36:return panel(i,L('Dengar batas frasa','Listen for phrase boundaries'),audio(i)+'<p class="jc-script" lang="id"><b>Pilih</b> kelas. <time></time> Bawa satu <b>contoh</b>.</p>'+textcontrol(L('Jeda untuk naskah kelas dalam ms','Pause for the class script in ms'),500,'range','min="0" max="1500" step="50"'),L('Cuplikan arsip berbahasa Indonesia mengilustrasikan waktu empat detik. Naskah “Pilih kelas. Bawa satu contoh.” adalah tugas penyutradaraan terpisah. Atur anggaran waktunya tanpa mengubah rekaman.','This Indonesian archive excerpt demonstrates four-second timing. “Choose a class. Bring one example.” is a separate directing exercise. Budget its time without changing the recording.'))
 if i==37:return panel(i,L('Dengarkan kata terakhir','Listen for the final word'),audio(i),L('Putar A lalu B pada volume perangkat yang sama. Tulis kata terakhir sebelum membaca transkrip. Suara narator sama, musik B diturunkan 14 dB. Periksa apakah serangan nada piano menutupi suku kata.','Play A then B at the same device volume. Write the last word before reading the transcript. The voice is fixed and music B is 14 dB lower. Check whether piano attacks mask syllables.'))
 if i==38:
  h=textcontrol(L('Akhir A dalam milidetik','End of A in milliseconds'),3200,'range','min="2500" max="3500" step="100"')+'<pre id="jc-spec"></pre><button type="button" id="jc-vtt" class="btn btn-ghost js-only">'+L('Unduh takarir','Download captions')+'</button>'
  return panel(i,L('Batas dua takarir','Two cue boundaries'),h,L('Contoh teks kelas “Buka kelas” dan “Pilih jadwal” dipakai untuk memeriksa waktu. Awal B terkunci di 3.000 ms. Geser akhir A sampai keduanya bertemu.','The teaching lines “Open the class” and “Choose a time” are timing examples. B starts at 3,000 ms. Move A’s end until the cues meet.'))
 if i==39:return panel(i,L('Periksa serah terima','Check the handoff'),textcontrol(L('Durasi trek suara','Soundtrack length'),7,'range','min="4" max="8"'),L('Perencana menetapkan durasi 6 detik. Pembuat gambar menyerahkan tiga panel. Perakit hanya menerima trek suara yang sama panjang. Setelah itu pemeriksa masih harus memeriksa isi.','The planner sets six seconds. The artist submits three panels. The assembler accepts only an equal-length soundtrack. The reviewer must still check content.'))
 return ''
