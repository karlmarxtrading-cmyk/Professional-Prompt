"""Photography and motion lab. Every public example has local evidence."""
import __main__ as B
from __main__ import L,local,ref,link,btn,section,shell,start,esc,url,pair,copy_button,fav,NAV,data,ROOT
from academy import actions,box,label,page,go,fold
from itertools import zip_longest
def lines(n):return [s.split('|') for s in (ROOT/'data'/(n+'.txt')).read_text(encoding='utf8').splitlines()]
cards=data('curated')
cats=dict(zip(list(map(str,range(20)))+['food','music','dance','credit'],lines('field-practice'),strict=True))
indexes=dict(S='gallery',D='experiments',V='cinema',G='credits')
names=['Galeri gambar|Image gallery','Uji gambar A/B|Image trials','Ruang film|Screening room','Kredit dan gaya|Credits and style']
about=[
 'Buka satu dari 158 gambar. Telusuri prompt aslinya lalu uji satu keputusan visual.|Open one of 158 images. Trace the source prompt and test a visual decision.',
 '37 pasangan dari arsip dengan seed dan pengaturan yang sama. Cari bagian prompt yang berubah.|37 archive pairs with matching seeds and settings. Find the words that changed.',
 '37 uji gerak, 74 video tanpa suara. Bandingkan instruksi awal dengan versi yang diperinci.|37 motion studies, 74 silent clips. Compare the initial direction with its expanded version.',
 'Sepuluh karya berlisensi per gambar. Bedakan kontribusi perancang prompt dan pembuat gambar.|Ten individually credited works. Distinguish the input author from the image creator.']
keys=set(indexes.values())|set(cards)|{'shotguide'}
def setup(register):
 for t,n in zip(indexes.values(),names):register(t,n,'studio/'+t,'studio')
 register('shotguide','Teknik penyutradaraan|Directing techniques','studio/direction','studio')
 for k,c in cards.items():register(k,c['title'],'studio/'+indexes[k[0]]+'/'+k.lower(),'studio')
def cat(s,n=0):return L(*cats[s][n:n+2])
def terms(k):
 c=cards[k]
 return ' '.join([k,*cats[c['category']][:2],c['assets'][0]['model'],*(a.get('prompt','') for a in c['assets'])])
def nav(active=''):
 return '<div class="jf-nav">'+''.join((f'<span aria-current="page">{label(v)}</span>' if active==v else link(v,label(v))) for v in [*indexes.values(),'shotguide'])+'</div>'
def mode(k):
 return next(a for a,b in indexes.items() if b==k)
def order(m):
 keys=[k for k in cards if k.startswith(m)]
 if m!='S':return keys
 groups=[[k for k in keys if cards[k]['category']==str(g)] for g in (0,8,14,2,17,5,10,1,7,19,12,13,18,6,4,9,16,3,11,15)]
 return [k for row in zip_longest(*groups) for k in row if k]
def catalogue(k):
 m=mode(k);ks=order(m);options=''.join(f'<option value="{s}">{esc(cat(s))}</option>' for s in cats if any(cards[x]['category']==s for x in ks))
 body=nav(k)+f'''<div class="jf-tools js-only">
 <label>{L("Cari judul, kata prompt, ID, atau model","Search titles, prompt words, IDs or models")}<input type="search" id="jf-find"></label>
 <label>{L("Topik","Topic")}<select id="jf-cat"><option value="">{L("Semua topik","All topics")}</option>{options}</select></label>
 <label><input type="checkbox" id="jf-save"> {L("Tersimpan","Saved")}</label>
 <button class="btn btn-ghost btn-sm" id="jf-reset">{L("Atur ulang","Reset")}</button></div>
 <p class="jf-total" id="jf-total" role="status">{len(ks)}</p><div class="jf-grid">'''
 for idx,x in enumerate(ks):
  c=cards[x];isvideo=m=='V';tag=' · 2 × 5.125 s' if isvideo else ' · A/B' if m=='D' else ''
  pics=''.join(f'<img loading="{"eager" if idx<3 else "lazy"}" width="{v["width"]}" height="{v["height"]}" src="{ref(v["poster"])}" alt="" decoding="async">' for v in c['assets'])
  body+=f'''<a class="jf-card" data-study="{x}" data-topic="{c['category']}" data-query="{esc(terms(x))}" href="{url(x)}"><div class="jf-cover">{pics}</div><small>{x} · {esc(cat(c["category"]))}{tag}</small><strong>{esc(label(x))}</strong></a>'''
 body+='</div><div class="actions js-only"><button class="btn btn-ghost" id="jf-more">'+L('Tampilkan lebih banyak','Show more')+'</button></div>'
 if m=='V':body+=box(L('Lokasi dan latar budaya berasal dari prompt sumber. Tinjau tindakan yang terlihat. Identitas orang dan keaslian budaya tidak dapat ditentukan dari klip ini.','Places and cultural descriptions come from source prompts. Assess visible actions. These clips cannot establish identity or cultural authenticity.'))
 return page(k,local(pair(about['SDVG'.index(m)])),body,'studio',['field'],'Jago Prompt  /  '+str(len(ks))+' '+L('latihan','studies'))
def directions():
 counts=data('field-counts')
 body=nav('shotguide')+box(L('Latihan redaksi berdasarkan 478 contoh Ofox dalam tiga koleksi, Hailuo 3, Seedance 2.5, dan Wan 3. Angka menunjukkan jumlah contoh per kategori. Klip di Ruang film berasal dari eksperimen terpisah.','Our exercises draw on 478 Ofox examples across Hailuo 3, Seedance 2.5 and Wan 3. Counts indicate examples per category. The screening room uses a separate experiment.'))
 refs=['V01','V08','PA25','V04','V02','PA31','D29','PA34','PA36','D21','PA37','PA32','V07','PA28','VC02','PA26','VC12','PA30','D18']
 for (tag,id,en,a,b),target in zip(lines('direction'),refs,strict=True):
  body+=fold(L(id,en)+' · '+str(counts[tag]),box(L(a,b))+go(target))
 return page('shotguide',L('Pilih jenis adegan dan ubah satu arahan menjadi pemeriksaan yang bisa diulang.','Pick a scene type and turn a direction into a repeatable check.'),body,'studio')
def ext(u,t):return f'<a class="text-link" href="{esc(u)}" rel="noreferrer">{esc(t)}</a>'
def display(a,c,m):
 t=local(c['title']);x=a['key'];dim=f'width="{a["width"]}" height="{a["height"]}"';src=ref(a['path']);poster=ref(a['poster'])
 tag=x[-1]+' · ' if m in 'DV' else ''
 if m=='V':
  visual=f'<video controls playsinline preload="none" poster="{poster}" {dim} src="{src}" aria-label="{tag}{esc(t)}" aria-describedby="jf-description"></video>'
  tag+=a['pipeline'].upper()+' · 8 fps · '+L('Tanpa audio','Silent')
 else:
  visual=f'<a href="{src}"><img {dim} src="{src}" alt="{esc(tag+t)}" decoding="sync"></a>'
  tag+=a['model']+' · '+str(a['width'])+' × '+str(a['height'])
 return f'<figure><figcaption>{esc(tag)}</figcaption>{visual}</figure>'
def source(a,m):
 k=a['key'];g=m=='G';lab=L('Ringkasan prompt oleh redaksi','Editorial prompt summary') if g else L('Prompt asli','Original prompt')
 prompt=local(a['summary']) if g else a['prompt'];lang=B.lang if g else 'en'
 h=f'<div class="jf-in"><h3>{k} · {lab}</h3><pre id="raw-{k}" lang="{lang}">{esc(prompt)}</pre>'
 h+=copy_button('raw-'+k,L('Salin ringkasan','Copy summary') if g else L('Salin prompt','Copy prompt'))
 if 'settings' in a:
  s=a['settings'];h+=box('Seed {seed} · {step} steps · CFG {cfg} · Sampler ID {sampler}'.format(**s))
 if g:h+=box(a['title'])+box(L('Teks kutipan asli tersedia pada berkas kasus. Lisensi di sini berlaku untuk gambar.','The original quotation is in the case file. The licence here covers the image.'))
 h+=box(a['model']+' · '+a['credit'])+box(a['file'])
 h+=ext(a['ref'],L('Kasus sumber','Source case') if g else L('Dataset sumber','Source dataset'))+' · '+ext('https://creativecommons.org/'+('licenses/by/4.0/' if g else 'publicdomain/zero/1.0/'),a['license'])
 h+=box(L('Berkas asli. Poster diambil dari video.','Original file. Poster extracted from video.') if m=='V' else L('Konversi WebP dengan ukuran disesuaikan tanpa potong.','Fitted and converted to WebP without cropping.'))
 return h+fold(L('Sidik berkas','File checksums'),box('SHA-256 · '+a['original'])+box('Prompt · '+a['prompt_hash']))+'</div>'
def scoring(c,m):
 titles=L(['Tindakan','Kesinambungan','Bingkai','Petunjuk lokasi'],['Action','Continuity','Framing','Location cues']) if m=='V' else L(['Subjek utama','Kerapian bentuk','Keterbacaan','Kesesuaian fokus'],['Main subject','Shape integrity','Readability','Target fit'])
 a,b=c['scores']
 rows=''.join(f'<tr><th scope="row">{t}</th><td>{u}</td><td>{v}</td></tr>' for t,u,v in zip(titles,a,b))
 return '<table><caption>'+L('Tinjauan visual redaksi','Editorial visual review')+'</caption><thead><tr><th scope="col">'+L('Kriteria','Criterion')+'</th><th scope="col">A</th><th scope="col">B</th></tr></thead><tbody>'+rows+'</tbody></table>'+box(L('0 tidak tampak · 1 masalah besar · 2 sebagian · 3 kekurangan kecil · 4 jelas. Skor menggambarkan contoh ini saja.','0 absent · 1 major issue · 2 partial · 3 minor issue · 4 clear. Scores describe this example only.'))
def detail(k):
 m=k[0];c=cards[k];s=c['category'];ix=indexes[m];seq=order(m);pos=seq.index(k);two=m in 'DV'
 h='<div class="jf-view">'+''.join(display(a,c,m) for a in c['assets'])+'</div>'
 if m=='V':
  h+=f'''<div class="jf-sync js-only"><button class="btn btn-primary" id="jf-play">{L('Putar bersama','Play together')}</button>
  <button class="btn btn-ghost" id="jf-pause">{L('Jeda','Pause')}</button><label>{L('Bingkai','Frame')} <output id="jf-frame">1 / 41</output><input type="range" min="0" max="40" value="0" id="jf-scrub"></label></div>
  <p class="small">{L('Klip tanpa suara. Buka ulasan untuk deskripsi. Label budaya dalam prompt tidak membuktikan identitas atau keaslian tradisi.','Silent clips. Open the review for a description. Cultural labels in the prompts cannot establish identities or authenticity.')}</p>'''
 task=cat(s,2)
 h+=f'<div class="jf-ask"><div><h2>{L("Apa yang Anda lihat?","What do you see?")}</h2>'+box(task)+'</div>'+fav(k)+'</div>'
 if m=='D':
  x,y=c['change'];h+='<p class="jf-shift">'+L('Perubahan kata','Word change')+' · '+(f'<del>{esc(x)}</del> → ' if x else '+ ')+f'<strong>{esc(y)}</strong></p>'
 prompt=''.join(source(a,m) for a in c['assets'])
 h+=fold(L('Prompt dan jejak sumber','Prompts and provenance'),'<div class="jf-prompts">'+prompt+'</div>','id="jf-prompts" open')
 h+='<div class="jf-work"><div class="jf-input js-only"><h2>'+L('Catatan pengamatan','Observation notes')+'</h2>'
 if two:
  h+='<label>'+L('Contoh yang paling mendukung tujuan Anda','Which serves your goal best?')+'<select id="jf-choose"><option value="A">A</option><option value="B">B</option><option value="AB">'+L('Setara atau belum pasti','Tied or uncertain')+'</option></select></label>'
 h+=f'''<label>{L("Bukti yang terlihat","Visible evidence")}<textarea id="jf-evidence" rows="3"></textarea></label><label>{L("Satu perubahan untuk uji selanjutnya","One change to test next")}<textarea id="jf-test" rows="2"></textarea></label>
 <div class="actions"><button class="btn btn-primary" id="jf-export">{L("Unduh catatan","Download notes")} · JSON</button></div><p class="small" role="status" id="jf-feedback"></p></div>'''
 note='<div id="jf-description">'+box(local(c['note']))+'</div>'
 if two:
  note+=scoring(c,m)
  note+=box(L('Ulasan memakai lima cuplikan pada bingkai 1, 11, 21, 31, 41. Perincian prompt dapat mengubah beberapa hal sekaligus. Seed tidak tersedia per klip.','Review samples frames 1, 11, 21, 31 and 41. Expansion can change multiple factors. Per-clip seeds are unavailable.') if m=='V' else L('A dan B diurutkan untuk belajar. Seed, langkah, sampler, CFG dan ukuran cocok. Versi model dan urutan pengerjaan tidak terkonfirmasi. Perbedaan ini belum membuktikan sebab.','A and B are ordered for study. Seed, steps, sampler, CFG and size match. Checkpoint and creation order are unconfirmed. This difference cannot establish cause.'))
 else:note+=box(L('Bandingkan kata yang eksplisit dengan ciri yang muncul tanpa diminta. Pertahankan satu ciri dan ubah satu saja untuk percobaan berikutnya.','Separate explicit instructions from unrequested features. Keep one feature fixed and change just one in the next trial.'))
 h+=fold(L('Buka ulasan visual','Reveal visual review'),note,'id="jf-review"')+'</div>'
 h+=actions(link(seq[pos-1],'← '+label(seq[pos-1]),'text-link') if pos else '',btn(ix,label(ix)),link(seq[pos+1],label(seq[pos+1])+' →','text-link') if pos+1<len(seq) else '',go('PA30' if m=='V' else 'PA22'))
 return page(k,L('Bandingkan kedua hasil sebelum membuka ulasan.','Compare the two outputs before revealing the review.') if two else L('Amati hasil, lalu periksa kata yang mengarahkannya.','Observe the result, then inspect the words that guided it.'),h,ix,['field'],k+'   /   '+cat(s)+'   ·   '+str(pos+1)+' / '+str(len(seq)))
def render(k):
 if k in cards:return detail(k)
 if k=='shotguide':return directions()
 return catalogue(k)
