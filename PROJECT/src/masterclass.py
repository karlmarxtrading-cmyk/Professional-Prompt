"""Static, bilingual course. The text, examples and answer key remain readable without JS."""
import __main__ as B
import re
from mc_content import PROGRAM, EXERCISES, field, content, chapters, blocks, inline, table_items, verify
from __main__ import esc, link, L, ref, url, btn, shell

def key(i):
    return f'MC{i:02}' if i else 'MC'

def register(add):
    verify()
    for i in range(21):
        add(key(i), {l:chapters(l)[i]['title'] for l in ('id','en')},
            'vibe-coding'+(f'/{i:02}' if i else ''), 'academy')

def keywords(k):
    n=int(k[2:] or 0)
    extras={4:'engineering SOLID Clean Code Zero Known Bugs',5:'SOLID KISS DRY YAGNI',8:'Mursofi langkah Kanon steps',13:'Dynanca R-001',
            15:'brainstorming.md PRD.md csv gate defect',16:'prompt eksekusi agent audit',18:'rubric rubrik',19:'jawaban quiz answers'}
    return 'Professional Vibe Coding '+extras.get(n,'')+' '+' '.join(field(n,'goal',la) for la in ('id','en')) if n else 'masterclass kanon Mursofi'

def topics():
    for i in (10,20):
        for j,row in enumerate(table_items(i,B.lang)):
            if i==10 and j>=50:
                break
            name=row[0] if i==20 else row[1]
            ident=row[0] if i==10 else f'vc-term-{j+1}'
            yield dict(id='gate:'+ident if i==10 else ident,t=ident+' · '+name if i==10 else name,label='Vibe Coding',terms=keywords(key(i))+' '+' '.join(row),
                       url=B.pth(key(i))+'#'+ident)

def word(i,k='short'):
    return field(i,k,B.lang)

def intro(small=False):
    line=L('Dari satu ide hingga keputusan rilis.','From a single idea to a release decision.')
    action=L('Jelajahi program','Explore the program')
    return f'''<section class="mc-invite{' mc-small' if small else ''}" aria-labelledby="vc-invite">
      <div><p class="eyebrow">Jago Prompt &nbsp; / &nbsp; Masterclass</p>
      <h2 id="vc-invite">Professional Vibe Coding</h2><p>{line} {L('20 bab, satu proyek terpadu.','20 chapters, one integrated project.')}</p></div>
      <div class="actions">{link('MC',action+' →','btn btn-primary')}{link('SX',L('Rekayasa Sistem AI','AI Systems Engineering'),'btn btn-ghost')}</div></section>'''

def jump(path,label):
    return f'<a href="#{path}">{esc(label)}</a>'

def table(head, rows, name):
    header=''.join('<th scope="col">'+inline(t)+'</th>' for t in head)
    lines=[]
    for row in rows:
        lead='<th scope="row">'+inline(row[0])+'</th>'
        cells=''.join('<td>'+inline(t)+'</td>' for t in row[1:])
        lines.append('<tr>'+lead+cells+'</tr>')
    return f'''<div class="mc-scroll" tabindex="0" role="region" aria-label="{esc(name)}">
     <table><caption class="sr-only">{esc(name)}</caption><thead><tr>{header}</tr></thead>
     <tbody>{''.join(lines)}</tbody></table></div>'''

def snippet(ch,num,typ,body):
    names={15:['brainstorming.md','PRD.md','PAKET_PENGARAHAN.txt','HASIL.txt','GATE_REGISTER.csv','DEFECT_REGISTER.csv']}
    name=names[ch][num-1] if ch in names else f'Jago-Prompt-{ch:02}-{num:02}.'+{'markdown':'md','php':'php','gherkin':'feature'}.get(typ,'txt')
    label=name if ch==15 else ('Prompt' if ch==16 or (ch==8 and num==1) else L('Contoh','Example'))+f' {num:02}'
    return f'''<div class="mc-code" id="block-{num}"><div><b>{esc(label)}</b>
     <button class="js-only" type="button" data-mc-copy>{L('Salin','Copy')}</button>
     <button class="js-only" type="button" data-file="{name}">{L('Unduh','Download')}</button></div>
     <pre tabindex="0"><code>{esc(body)}</code></pre></div>'''

def gate_cells(group):
    out=[]
    for ident,name,rule,proof in group:
        if ident=='G01':
            out.append('<h2 class="sr-only">'+L('Daftar kriteria dan bukti','Criteria and evidence')+'</h2>')
        out.append(f'''<details class="mc-gate" id="{ident}" data-filterable>
        <summary><b>{ident}</b><span lang="en">{esc(name)}</span></summary><div>
        <h3>{L('Kriteria lulus','Passing criteria')}</h3><p>{inline(rule)}</p>
        <h3>{L('Bukti minimum','Minimum evidence')}</h3><p>{inline(proof)}</p>
        <label class="js-only">{L('Status latihan','Practice status')} · {ident}
        <select data-gate="{ident}">{''.join('<option>'+s+'</option>' for s in ('NOT TESTED','PASS','FAIL','BLOCKED','UNVERIFIED','N/A','DEFERRED'))}</select></label>
        <label class="js-only">{L('Bukti, alasan atau keterbatasan','Evidence, reason or limit')} · {ident}
        <input maxlength="500" type="text" data-proof="{ident}"></label></div></details>''')
    return ''.join(out)

def glossary(rows):
    return '<dl class="mc-dict">'+''.join(f'<div id="vc-term-{n}" data-filterable><dt>{inline(k)}</dt><dd>{inline(v)}</dd></div>' for n,(k,v) in enumerate(rows,1))+'</dl>'

def read_section(ch,lines,chapter,serial):
    seq=[]
    for tag,k,v in blocks(lines):
        if tag=='code':
            serial+=1
            seq.append(snippet(ch,serial,k,v))
        elif tag=='table':
            if ch==10 and len(k)==4 and re.fullmatch(r'G\d\d',v[0][0]):
                seq.append(gate_cells(v))
            elif ch==20:
                seq.append(glossary(v))
            else:
                seq.append(table(k,v,chapter))
        elif tag=='question':
            seq.append(f'''<details class="mc-qa"><summary><b>{k:02}</b><span>{inline(v[0])}</span></summary>
                <div><p>{inline(v[1])}</p><label class="js-only"><input type="checkbox" data-check="q{k}"> {L('Saya bisa menjelaskan jawaban ini','I can explain this answer')} · {k:02}</label></div></details>''')
        elif tag in ('ol','ul'):
            seq.append(f'<{tag}>'+''.join('<li>'+inline(x)+'</li>' for x in v)+f'</{tag}>')
        elif tag=='quote':
            seq.append('<blockquote>'+''.join('<p>'+inline(x)+'</p>' for x in v if x)+'</blockquote>')
        else:
            seq.append('<p>'+inline(v)+'</p>')
    return ''.join(seq),serial

def navigation(current):
    items=[]
    for i in range(1,21):
        active=' aria-current="page"' if i==current else ''
        items.append(f'<li><a href="{url(key(i))}"{active}><span>{i:02}</span>{esc(word(i))}<small data-mark="{key(i)}"></small></a></li>')
    return f'''<details class="mc-nav"><summary>{L('Daftar 20 bab','All 20 chapters')}</summary>
     <ol>{''.join(items)}</ol></details>'''

def storage():
    return f'''<p class="mc-note js-only" data-storage>{L('Progres tersimpan di peramban ini.','Progress stays in this browser.')}</p>'''

def calculator():
    return f'''<section class="mc-sim js-only" aria-labelledby="sim-title">
     <p class="mc-kicker">{L('Simulasi kelas','Class simulation')} · G01–G50</p>
     <h2 id="sim-title">{L('Layak dirilis?','Ready to release?')}</h2>
     <p>{L('Empat gerbang di luar lingkup. G49 menunggu izin live. Ubah jumlah PASS dari 45 gerbang wajib pradeployment.','Four gates are outside scope. G49 awaits live approval. Change the PASS count for 45 required pre-deployment gates.')}</p>
     <div class="mc-verdict"><strong data-decision>HOLD</strong><span data-rate>40 / 45</span></div>
     <label for="mc-pass">PASS</label>
     <input type="range" id="mc-pass" value="40" min="0" max="45" step="1" dir="ltr">
     <div class="mc-split"><span>0</span><span>45</span></div>
     <p role="status" data-reason></p>
     <button class="mc-restart" data-restart type="button">{L('Ulangi simulasi','Reset simulation')}</button>
    </section>'''

def find_rows(ch):
    gates=ch==10
    label=L('Cari ID, nama, atau bukti','Find an ID, name or evidence') if gates else L('Cari istilah atau arti','Find a term or definition')
    extra=''
    if gates:
        extra=f'''<p>{L('Register latihan pribadi. Status dan catatan tidak mengubah audit situs. Tuliskan alasan untuk N/A dan bukti untuk PASS. Hindari data sensitif.','Personal practice register. Your entries do not change the site audit. Explain N/A and support PASS with evidence. Keep sensitive data out.')}</p>
        <div class="actions"><button class="btn btn-ghost btn-sm" type="button" data-export-gates>{L('Unduh register latihan','Download practice register')} · CSV</button>
        <span data-gate-count></span></div>'''
    return f'''<section class="mc-filter js-only">
      <label for="mc-filter">{label}</label><div><input id="mc-filter" maxlength="120" type="search">
      <button type="button" class="btn btn-ghost" data-clear-mc>{L('Hapus','Clear')}</button></div>
      <p role="status" data-count></p>{extra}</section>'''

def practice(ch):
    other,correct=EXERCISES[ch-1][:2]
    name=B.NAV[other][B.lang]
    choices=''.join(f'<button type="button" data-answer="{i}" aria-pressed="false">{esc(word(ch,opt))}</button>' for i,opt in enumerate(('a','b')))
    return f'''<section class="mc-practice" id="practice" aria-labelledby="practice-title">
     <p class="eyebrow">{L('Uji keputusan','Decision check')} · {ch:02}</p>
     <h2 id="practice-title">{esc(word(ch,'question'))}</h2>
     <div class="js-only" data-correct="{correct}">{choices}</div>
     <p class="js-only" role="status" data-feedback></p>
     <details class="mc-tip"><summary>{L('Kesimpulan dan penerapan','Takeaway and application')}</summary>
     <p>{esc(word(ch,'why'))}</p><p>{L('Coba pada materi terkait','Try it in a related lesson')} · {link(other,name,'text-link')}</p></details>
    </section>'''

def extras(ch):
    if ch==7:
        return f'''<section class="mc-box js-only"><h2>{L('Hitung biaya bulanan','Estimate monthly cost')}</h2>
        <p>{L('Simulasi biaya tetap Rp300.000 dan Rp3.000 per pelanggan.','Example with Rp300,000 fixed and Rp3,000 per customer.')}</p>
        <label>{L('Pelanggan aktif','Active customers')}<input type="number" min="0" step="1" max="1000000" value="100" id="mc-users"></label>
        <output for="mc-users" id="mc-price"></output></section>'''
    if ch in (12,14):
        return calculator()
    if ch==18:
        items=table_items(18,B.lang)
        return project()+f'''<section class="mc-box js-only"><h2>{L('Nilai mandiri','Self-assessment')}</h2>
         <p>{L('Nilai belajar tidak menentukan izin rilis.','Your learning score does not authorize a release.')}</p>
         <div class="mc-score">'''+''.join(f'<label>{esc(name)} · {limit}<input type="number" step="1" min="0" max="{limit}" data-score="{n}" value="0"></label>' for n,(name,limit,_) in enumerate(items))+'''</div><output data-score-total></output></section>'''
    if ch==13:
        return f'''<section class="mc-box js-only"><h2>{L('Simulasi aturan katalog','Catalogue policy simulation')}</h2>
         <p>{L('Data sintetis untuk latihan logika. Pilihan peran ini tidak mengamankan data.','Synthetic logic exercise. This role selector provides no data security.')}</p>
         <label>{L('Peran','Role')}<select id="mc-role"><option value="guest">Guest</option><option value="free">Free</option><option value="premium">Premium</option></select></label>
         <label><input type="checkbox" id="mc-list" checked> {L('Metadata disetujui untuk publik','Metadata approved for public listing')}</label>
         <p role="status" data-policy></p></section>'''
    if ch==19:
        return f'''<div class="mc-box js-only"><p>{L('Jawab dahulu, buka kunci lalu tandai yang sudah bisa Anda jelaskan.','Recall each answer, reveal the key and mark what you can explain.')}</p><output data-recall></output></div>'''
    return ''
def breadcrumb(ch):
    links=[link('home',B.NAV['home'][B.lang]),link('academy','Prompt Academy')]
    if ch:
        links.append(link('MC','Vibe Coding'))
    return '<nav class="crumb" aria-label="'+L('Jejak navigasi','Breadcrumb')+'">'+' <span aria-hidden="true">/</span> '.join(links)+'</nav>'

def program():
    lines=chapters(B.lang)[0]['sections']
    focus,serial=read_section(0,lines[1][1],PROGRAM,0)
    origin,_=read_section(0,lines[2][1],PROGRAM,serial)
    desc=L('Arahkan agen AI, uji hasilnya, dan putuskan kapan sebuah produk layak dirilis. Praktikkan Kanon Mursofi pada satu proyek nyata di perangkat Anda.',
           'Direct an AI agent, test the outcome and decide when software is ready to ship. Apply the Mursofi Canon to a working project on your device.')
    rows=[]
    groups=[
        (1,3,L('Tujuan dan kendali','Purpose and ownership')),
        (4,7,L('Mutu software','Software quality')),
        (8,9,'Kanon Mursofi' if B.lang=='id' else 'Mursofi Canon'),
        (10,14,L('Bukti dan keputusan','Evidence and decisions')),
        (15,17,L('Perangkat kerja','Working tools')),
        (18,20,L('Proyek dan evaluasi','Project and assessment'))]
    for j,(a,b,name)in enumerate(groups,1):
        items=[]
        for i in range(a,b+1):
            items.append(f'''<li><a href="{url(key(i))}"><span>{i:02}</span><strong>{esc(chapters(B.lang)[i]['title'])}</strong>
              <small data-mark="{key(i)}"></small><span aria-hidden="true">→</span></a></li>''')
        rows.append(f'<section class="mc-part"><h3><span>{L("Bagian","Part")} {j:02}</span>{name}</h3><ol>{"".join(items)}</ol></section>')
    body=f'''<div class="mc wrap">{breadcrumb(0)}
     <div class="mc-hero"><div class="mc-main"><p class="eyebrow">Professional Academy &nbsp; / &nbsp; Masterclass</p>
     <h1>Professional Vibe Coding <span>— {L('Dari Ide ke Produksi','From Idea to Production')}</span></h1>
     <p class="mc-lead">{desc}</p>
     <div class="actions"><a class="btn btn-primary" href="{url('MC01')}" data-resume>{L('Mulai bab 1','Start chapter 1')} →</a>
     <a class="btn btn-ghost" href="#curriculum">{L('Daftar bab','Contents')}</a>{link('SX',L('Rekayasa Sistem AI','AI Systems Engineering'),'btn btn-ghost')}</div>
     <div class="mc-progress js-only"><progress max="20" value="0" aria-label="{L('Progres belajar','Learning progress')}"></progress><span data-total></span></div>
     {storage()}</div>{calculator()}</div>
     <div class="mc-links">{link('MC08',L('8 langkah','8 steps'))}{link('MC10',L('50 gerbang','50 gates'))}{link('MC15',L('Template','Templates'))}{link('MC16','Prompt' if B.lang=='id' else 'Prompts')}{link('MC20',L('Kamus','Glossary'))}</div>
     <section id="curriculum"><div class="mc-intro"><p class="eyebrow">{L('20 bab · Belajar mandiri','20 chapters · Self-paced')}</p><h2>{L('Jalur belajar','Your learning path')}</h2>
     <p>{L('AI itu jenius, manusia itu ahli.','AI is brilliant. Humans are the experts.')}</p></div>
     {''.join(rows)}</section>
     <details class="mc-section"><summary>{L('Peta belajar dan asal materi','Study guide and sources')}</summary>
      <div class="mc-prose">{focus}{origin}</div></details>
     <div class="mc-links">{link('PA01',L('Mulai dari dasar AI','Start with AI foundations'))}{link('web',L('20 proyek kode','20 code projects'))}{link('prolabs',L('Lab profesional','Professional Labs'))}</div>
     </div>'''
    return shell(PROGRAM,desc,body,('masterclass',))

def render(k):
    if k=='MC':
        return program()
    ch=int(k[2:])
    chapter=chapters(B.lang)[ch]
    panels=[]
    jump_list=[]
    serial=0
    title=chapter['title']
    for j,(heading,lines) in enumerate(chapter['sections']):
        html,serial=read_section(ch,lines,heading or title,serial)
        if not j:
            panels.append('<div class="mc-prose">'+html+'</div>' if html else '')
            if ch in (10,20):
                panels.append(find_rows(ch))
            if ch==19:
                panels.append(extras(ch))
            continue
        ident=f'part-{j}'
        jump_list.append('<li>'+jump(ident,heading)+'</li>')
        expanded=' open' if j==1 and ch not in (10,19) else ''
        panels.append(f'''<details class="mc-section" id="{ident}"{expanded}><summary>{inline(heading)}</summary>
         <div class="mc-prose">{html}</div></details>''')
    recommended={1:'M01',2:'systems',3:'M20',4:'quality',5:'design',6:'M12',7:'M21',8:'canon',9:'milestones',10:'G',11:'audit',12:'revisions',13:'M09',14:'M18',15:'knowledge',16:'instructions',17:'M19',18:'M29',19:'seminars',20:'terms'}
    related='SX-'+recommended[ch]
    panels.append('<div class="mc-links">'+link(related,L('Pendalaman','Further study')+' · '+B.local(B.NAV[related]))+'</div>')
    next_k=key(ch+1) if ch<20 else 'MC'
    after=L('Bab selanjutnya','Next chapter') if ch<20 else L('Kembali ke program','Back to the course')
    toc=''
    if jump_list:
        toc=f'''<nav aria-label="{L('Bagian di bab ini','Sections in this chapter')}" class="mc-local"><p>{L('Dalam bab ini','In this chapter')}</p>
        <ol>{''.join(jump_list)}<li>{jump('practice',L('Uji keputusan','Decision check'))}</li></ol></nav>'''
    body=f'''<div class="mc wrap" data-chapter="{k}">{breadcrumb(ch)}
     <div class="mc-grid"><aside>{navigation(ch)}{toc}</aside>
      <article><header class="mc-heading"><p class="eyebrow">{L('Bab','Chapter')} {ch:02} / 20 &nbsp; · &nbsp; Vibe Coding</p>
      <h1>{esc(title)}</h1><p class="mc-lead">{esc(word(ch,'goal'))}</p>
      <div class="mc-top-links">{jump("practice",L("Uji keputusan","Decision check"))} {link("MC10",L("Gerbang rilis","Release gates")) if ch!=10 else link("MC14","GO / HOLD")} {link("MC20",L("Kamus","Glossary")) if ch!=20 else link("glossary",L("Kamus AI","AI glossary"))}</div>
      </header>
      {''.join(panels)}
      {extras(ch) if ch!=19 else ''}
      {practice(ch)}
      <div class="mc-finish"><button class="btn btn-primary js-only" type="button" data-complete="{k}">{L('Tandai selesai','Mark complete')}</button>
      <a class="btn btn-ghost" href="{url(next_k)}">{after} →</a></div>
      <div class="mc-progress js-only"><progress max="20" value="0" aria-label="{L('Progres belajar','Learning progress')}"></progress><span data-total></span></div>{storage()}
      <div class="mc-links">{link(key(ch-1),'← '+(word(ch-1) if ch>1 else L('Program','Course')))}{link('MC',L('Semua bab','All chapters'),'','curriculum')}</div>
      </article>
     </div></div>'''
    return shell(title+' · Vibe Coding',word(ch,'goal'),body,('masterclass',))
def project():
    data=[
      ('Aljabar','Algebra',[('Persamaan','Equations',18),('Fungsi','Functions',24),('Barisan','Sequences',16),('Polinom','Polynomials',22)]),
      ('Geometri','Geometry',[('Sudut','Angles',12),('Segitiga','Triangles',20),('Lingkaran','Circles',15),('Volume','Volume',28)]),
      ('Statistika','Statistics',[('Rata-rata','Mean',12),('Median','Median',14),('Peluang','Probability',17),('Distribusi','Distributions',22)])]
    options='<option value="">'+L('Semua koleksi','All collections')+'</option>'
    entries=[]
    for i,(a,b,items)in enumerate(data):
        group=L(a,b)
        options+=f'<option value="{i}">{group}</option>'
        for left,right,count in items:
            entries.append(f'<li data-bank="{i}" data-size="{count}"><span>{group} · {L(left,right)}</span><b>{count}</b></li>')
    return f'''<section class="mc-box" id="catalogue">
      <h2>{L('Latihan rekonsiliasi katalog','Reconcile the catalogue')}</h2>
      <p>{L('Data sintetis. Jumlahkan setiap bank dalam koleksi Geometri. Cocokkan dengan total filter, lalu telusuri halaman berikutnya. Angka acuan dihitung terpisah.','Synthetic data. Add the banks in Geometry, check the filtered total and inspect the next page. The reference total was calculated separately.')}</p>
      <div class="js-only"><label>{L('Koleksi','Collection')}<select id="mc-group">{options}</select></label>
      <label>{L('Cari topik matematika','Search maths topics')}<input type="search" maxlength="80" id="mc-math"></label>
      <p role="status" id="mc-tally"></p></div>
      <ul class="mc-rows">{''.join(entries)}</ul>
      <div class="actions js-only"><button class="btn btn-ghost btn-sm" data-step="-1" type="button">{L('Sebelumnya','Previous')}</button>
      <button class="btn btn-ghost btn-sm" data-step="1" type="button">{L('Berikutnya','Next')}</button>
      <button class="btn btn-ghost btn-sm" id="mc-all" type="button">{L('Atur ulang','Reset')}</button></div>
      <details class="mc-tip"><summary>{L('Periksa perhitungan','Check the calculation')}</summary>
      <p>{L('Geometri','Geometry')} = 12 + 20 + 15 + 28 = 75. {L('Semua koleksi','All collections')} = 80 + 75 + 65 = 220.</p></details></section>'''
