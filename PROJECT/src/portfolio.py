"""Commission-linked studio. Only the matching studio pages need the enhanced editor."""
from __main__ import L,local,ref,link,btn,esc,url,copy_button,data,ROOT,NAV
import csv
registered={x['key']:x for o in data('curated').values() for x in o['assets']}
registered.update(data('commission'))
orders={r['id']:r for file in ('IMAGE_200_WORK_ORDERS','VIDEO_50_WORK_ORDERS') for r in csv.DictReader((ROOT/'plan'/(file+'.csv')).open(encoding='utf-8-sig'))}
items=[]
for line in (ROOT/'data/portfolio.txt').read_text(encoding='utf8').splitlines():
 n,key,*pairs=line.split('|')
 k='VID'+n[1:] if n.startswith('V') else 'IMG'+n
 items.append((k,registered[key],orders[k]['module'],pairs))
field=data('fieldwork');contrasts=data('field-pairs')
previous={k for k,*_ in items}
for line in (ROOT/'data/fieldwork.txt').read_text(encoding='utf8').splitlines():
 n,selector,*pairs=line.split('|')
 code='VID'+n[1:] if n.startswith('V') else 'IMG'+n
 k=code+('B' if code in previous else '')
 items.append((k,field[code],orders[code]['module'],pairs))
recent=data('edition4')
current_cases=data('edition4-pairs')
contrasts.update(current_cases)
field.update({k:v for k,v in recent.items()if k.endswith('A')})
known={k for k,*_ in items}
for line in (ROOT/'data/edition4.txt').read_text(encoding='utf8').splitlines():
 n,selector,*text=line.split('|')
 code='VID'+n[1:] if n.startswith('V')else 'IMG'+n
 assert selector==recent[code]['selector'] and len(text)==6
 items.append((code+('C' if code in known else ''),recent[code],orders[code]['module'],text))
def first(m):
 keys=[k for k,a,v,p in items if m==v]
 if not keys:return ''
 fresh=[k for k in keys if k not in previous]
 more=(' · '+link('video' if fresh[0].startswith('V') else 'image',L('Studi baru','New study')+' · '+fresh[0],'text-link','proof-'+fresh[0])) if fresh and fresh[0]!=keys[0] else ''
 return '<div class="jp-work"><h2>'+L('Buktikan lewat karya','Check against real work')+'</h2><p>'+L('Uji satu keputusan visual pada hasil asli.','Test one visual decision against a real output.')+'</p>'+link('video' if keys[0].startswith('V') else 'image',L('Buka latihan','Open study')+' · '+keys[0]+' →','text-link','proof-'+keys[0])+more+'</div>'
def pair():
 a=registered['S017']
 return f'''<details class="fold pf-pair"><summary>{L('Bandingkan dua iklan limun','Compare two lemonade ads')} · CMP18</summary>
 <figure><img loading="lazy" width="512" height="512" src="{ref(a['path'])}" alt="{L('Limun biru dengan irisan di bibir gelas','Blue lemonade with a slice on the rim')}"><figcaption>A · S017</figcaption></figure>
 <pre id="pf-a" lang="en">{esc(a['prompt'])}</pre>{copy_button('pf-a',L('Salin A','Copy A'))}
 <p>{L('B adalah gambar utama di atas. Tiga menit kemudian, dua hal berubah sekaligus dalam prompt. Sedotan muncul, latar merah tidak. Hiasan di bibir gelas juga berpindah.','B is the main image above. Three minutes later two instructions changed together. A straw appears, a red backdrop does not. The garnish also moves off the rim.')}</p>
 <p>{L('Skala 0–2 untuk tiap gambar. Nol berarti tidak terlihat, satu terpenuhi sebagian, dua jelas. Kesesuaian iklan A 2 dan B 2. Keutuhan bentuk 2 dan 1 karena garis sedotan bertumpuk dengan tepi. Kejelasan subjek 2 dan 2. Sedotan serta latar merah 0 dan 1.','Each image is scored from 0 to 2. Zero means absent, one partial, two clear. Ad intent A 2 and B 2. Shape integrity 2 and 1 as the straw overlaps the rim. Subject clarity 2 and 2. Straw plus red backdrop 0 and 1.')}</p>
 <p>{L('Model dan pengaturan tercatat sama. Versi internal dan niat penguji tidak tercatat. Untuk memisahkan efeknya, ulang A dengan tambahan sedotan saja, lalu A dengan latar merah saja.','Recorded model and settings match. The internal version and experimenter’s intent are unknown. To isolate the effects, repeat A with just a straw, then A with just the red backdrop.')}</p>
 {link('S017',L('Sumber A','Source A'),'text-link')}</details>'''
def contrast(a):
 cid='CMP'+a['key'][-2:] if a['key'].startswith('IMG0') else ''
 if cid not in contrasts or (cid in current_cases and not a.get('selector')):return ''
 d=contrasts[cid];b=field[cid+'A']
 labels=L(['Tujuan','Keutuhan bentuk','Kejelasan','Kriteria khusus'],['Task fit','Form integrity','Clarity','Specific criterion'])
 lines=''.join(f'<li>{esc(label)} <strong>A {d["scores"][0][i]} · B {d["scores"][1][i]}</strong></li>' for i,label in enumerate(labels))
 target='base-'+cid
 return f'''<details class="fold pf-pair"><summary>{cid} · {L('Apa yang berubah dari A ke B?','What changed from A to B?')}</summary>
 <p>{L('Gambar utama adalah B. Cari satu frasa yang berubah dari A, lalu cocokkan dengan bukti di bawah.','The main image is B. Find the phrase changed from A, then check the evidence below.')}</p>
 <figure><img src="{ref(b['path'])}" loading="lazy" alt="{esc(L(*d['lesson']))}" width="{b['width']}" height="{b['height']}"><figcaption>A · {esc(b['credit'])} · {b['license']}</figcaption></figure>
 <pre id="{target}" lang="en">{esc(b['prompt'])}</pre>{copy_button(target,L('Salin A','Copy A'))}
 <p><code>{esc(b['file'])}</code></p><p>SHA-256 · A</p><code>{b['original']}</code>
 <p>{L("Data sama untuk A dan B","Shared by A and B")} · {esc(a['model'])} · {a['width']} × {a['height']} · {' · '.join(str(n)+' '+str(v)for n,v in a['settings'].items())}</p>
 <p>A · {b['date']}<br>B · {a['date']}</p>
 <p>{L("Penilaian internal setelah eksperimen. Niat penulis dan versi internal model tidak tercatat. Nol berarti tidak tampak, satu sebagian, dua jelas. Nilai keutuhan lebih tinggi jika gangguan bentuk lebih sedikit.","Internal retrospective review. Author intent and checkpoint are unrecorded. Zero means absent, one partial and two clear. Higher integrity means fewer visual defects.")}</p>
 <ul class="pf-scores">{lines}</ul><p>{esc(L(*d['lesson']))}</p></details>'''
def initial(k,a):
 if 'input' not in a:return ''
 return f'''<details class="fold pf-reference"><summary>{L("Bandingkan dengan panel awal","Compare with the starting panel")}</summary>
 <figure><img src="{ref(a['input'])}" width="1344" height="768" loading="lazy" alt="{L("Panel masukan untuk","Conditioning panel for")} {k}"><figcaption>{esc(a['input_model'])} · {esc(a['credit'])} · CC BY 4.0</figcaption></figure>
 <p>{L("Prompt panel","Panel prompt")}</p><div lang="en" class="pf-input-text">{esc(a['input_prompt'])}</div>
 <p>SHA-256 · {L("Masukan","Input")}</p><code>{a['input_sha256']}</code></details>'''
def source_note(a,v):
 name=a['license']
 if name not in {'Apache-2.0','MIT'}:return ''
 doc='Apache-2.0.txt' if name=='Apache-2.0' else 'GenAI-Bench-MIT.txt'
 if v:
  transform=L('Video H.264 tanpa audio. Poster dari bingkai pertama.','Silent H.264 video. Poster from the first frame.')
 else:transform=L('WebP dengan piksel RGB terverifikasi.','WebP with verified RGB pixels.')
 if v and name=='Apache-2.0':
  rating=L('Nilai sumber untuk visual, kesesuaian prompt, dan kewajaran fisik. Skala 1–5. Keluarga model mengikuti kode pada nama berkas. Varian persis tidak dipastikan.','Source ratings for visuals, prompt alignment and physical plausibility on a 1–5 scale. Model family inferred from file codes. Exact variant uncertain.')
 else:rating=L('Tiga nilai kesesuaian prompt dari sumber, skala 1–5.','Three source ratings for prompt alignment on a 1–5 scale.')
 vals=' / '.join(str(v) for v in a['ratings'])
 return f'<a class="text-link" href="{ref(doc)}">{name}</a> · {transform}</p><p>{rating} <strong>{vals}</strong></p><p>{L("Versi dataset","Dataset revision")} <code>{a["dataset_revision"]}</code>'
def example(row):
 k,a,m,p=row;v=k.startswith('V');title=L(*p[:2]);obs=L(*p[2:4]);task=L(*p[4:])
 src=ref(a['poster'] if v else a['path']);raw=ref(a['path']);target='pf-text-'+k
 oc=a['key'];back=(oc if oc[0]=='S' else oc[:-1])
 detail=link(back,L('Lihat di arsip','Open in archive')+' · '+oc,'text-link') if k in previous and oc[0] in 'SDV' else ''
 fresh=k not in previous
 latest=bool(a.get('selector'))
 cid=('CMP'+oc[-2:])if fresh and oc.startswith('IMG0')and 'CMP'+oc[-2:] in contrasts else ''
 if cid in current_cases and not latest:cid=''
 if fresh:
  settings=' · '.join(f'{n} {s}' for n,s in a['settings'].items())
  if v:
   settings=(L('Tanpa suara','Silent')+f" · {a['seconds']:g} s · {float(a['fps'].split('/')[0])/float(a['fps'].split('/')[1]):g} fps · "+settings).strip(' ·')
  if a.get('dataset_revision'):settings+=' · '+L('Revisi data','Data revision')
  settings=(settings.strip(' ·')+' · '+a['date']).strip(' ·')+' · '+L('Data yang tidak tercantum tidak dilaporkan sumber.','Unlisted settings were not reported.')
  terms='https://creativecommons.org/'+('licenses/by/4.0/' if a['license'].startswith('CC BY') else 'publicdomain/zero/1.0/')
  conv=L('Asli WebM disajikan sebagai MP4.','Original WebM presented as MP4.') if k=='VID003'else L('MP4 asli, poster dari bingkai pertama, panel WebP.','Original MP4, poster from the first frame, WebP panel.')if v else L('Salinan WebP tanpa perubahan piksel RGB.','WebP copy with unchanged RGB pixels.')
  detail=source_note(a,v) or f'<a class="text-link" href="{terms}" rel="noreferrer">{a["license"]}</a> · '+conv
 else:settings=L('Tanpa suara','Silent')+' · '+a['pipeline'].upper()+' · 8 fps' if v else ' · '.join(f'{n} {s}' for n,s in a['settings'].items()if n not in ('width','height'))
 media=(f'<button class="btn js-only pf-play" type="button" data-src="{raw}">{L("Putar video","Play film")} · {k}</button>' if v else '')+f'<a class="text-link" href="{raw}">{L("Buka berkas","Open file")} · {k}</a>'
 return f'''<details class="pf-piece" id="proof-{k}" data-example-id="{k}" data-case="{cid}" data-latest="{int(latest)}" data-edition="{int(fresh)}" data-module="{m}">
 <summary aria-labelledby="pf-name-{k}" aria-describedby="observe-{k}"><img loading="lazy" decoding="async" src="{src}" alt="{esc(obs)}" width="{a['width']}" height="{a['height']}"><span id="pf-name-{k}"><small>{k} · {m}{' · '+cid if cid else ''}</small><strong>{esc(title)}</strong></span></summary>
 <div class="pf-main"><div><div class="pf-screen"></div><div class="actions">{media}</div>
 <p class="pf-note" id="observe-{k}">{esc(obs)}</p>{initial(k,a)}
 <p>{link(m,m+' · '+local(NAV[m]),'text-link')}</p>
 <details class="fold pf-credit"><summary>{L("Asal dan pengaturan","Source and settings")}</summary><p>{esc(a['model'])} · {a['width']} × {a['height']}</p>
 <p>{esc(settings)}</p><p>{esc(a['credit'])} · {esc(a['license'])}</p><p><code>{esc(a['file'])}</code></p>
 <p><a class="text-link" rel="noreferrer" href="{esc(a['ref'])}">{L("Kumpulan data","Source dataset")}</a></p>
 <p>{detail}</p><p>{L("SHA-256 berkas asli","Original file SHA-256")}</p><code>{a['original']}</code></details></div>
 <div><h3>{L('Prompt asli','Original prompt')}{' · B' if k=='IMG018' or cid else ''}</h3><pre id="{target}" lang="en">{esc(a['prompt'])}</pre>
 {copy_button(target,L('Salin prompt asli','Copy original prompt'))}
 {pair() if k=='IMG018' else contrast(a) if fresh else ''}
 <h3>{L('Uji satu perubahan','Test one change')}</h3><p id="task-{k}" class="pf-task">{esc(task)}</p>
 <div class="pf-editor js-only"></div></div></div></details>'''
def show(mode):
 choices=[i for i in items if (i[0][0]=='V')==(mode=='video')]
 mods=sorted({i[2]for i in choices})
 options=''.join(f'<option value="{m}">{m} · {esc(local(NAV[m]))}</option>' for m in mods)
 title=L('Ruang sunting prompt','Prompt workbench')
 return f'''<section id="workbench" aria-labelledby="pf-title" class="pf">
 <div class="pf-heading"><div><p class="eyebrow">Creative Studio · {len(choices):02}</p><h2 id="pf-title">{title}</h2></div>
 <p>{L('Pilih karya. Periksa hasilnya, lalu ubah satu hal pada prompt. Latihan ini berjalan lokal tanpa membuat media baru.','Choose a work, inspect the result and change one detail in its prompt. This local exercise creates no new media.')}</p></div>
 <div class="pf-tools js-only">
 <label>{L('Cari karya, prompt, model, atau ID','Find a work, prompt, model or ID')}<input type="search" id="pf-search" autocomplete="off"></label>
 <label>{L('Modul','Module')}<select id="pf-filter"><option value="">{L('Semua modul','All modules')}</option>{options}</select></label>
 <button type="button" id="pf-clear" class="btn btn-ghost">{L('Atur ulang','Reset filters')}</button></div>
 <div class="pf-picks js-only"><button type="button" class="btn btn-ghost btn-sm" data-select-set="latest">{L('Edisi terbaru','Latest edition')} · {sum(1 for k,a,*_ in choices if a.get('selector'))}</button><button type="button" class="btn btn-ghost btn-sm" data-select-set="new">{L('Koleksi tambahan','More studies')} · {sum(1 for k,*_ in choices if k not in previous)}</button>{('<button class="btn btn-ghost btn-sm" type="button" data-select-set="pairs">'+L('Perbandingan A/B','A/B comparisons')+'</button>') if mode=='image'else ''}</div>
 <p role="status" id="pf-count"></p>
 <div class="pf-grid">{''.join(example(row) for row in choices)}</div>
 <div class="pf-more js-only"><button class="btn btn-ghost" id="pf-more" type="button">{L('Lihat karya lain','Show more works')}</button></div></section>'''
