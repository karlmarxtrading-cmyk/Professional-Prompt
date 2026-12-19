"""The handbook extends the existing bilingual route registry and static lesson shell."""
import __main__ as B
import json, re
from urllib.parse import urlsplit
from __main__ import esc, L, url, link, btn, shell, local, NAV, pth

book=json.loads((B.ROOT/'curriculum'/'systems.json').read_text(encoding='utf-8'))
order=list(book)
course={'id':'Rekayasa Sistem AI','en':'AI Systems Engineering'}
chapters=[(0,2,'Mulai di sini','Start here'),(2,8,'Disiplin kerja','Working practices'),(8,14,'Keputusan manusia','Human decisions'),(14,20,'Literasi teknis','Technical literacy'),(20,23,'Agen dan pengawasan','Agents and oversight'),(23,28,'Arsitektur dan data','Architecture and data'),(28,32,'Pengujian dan audit','Testing and audit'),(32,35,'Kesiapan produksi','Production readiness'),(35,38,'Penerapan dan nilai','Applications and value'),(38,42,'Desain dan bukti','Design and evidence'),(42,46,'Praktikum','Practicum'),(46,49,'Rujukan','Reference')]
stages={'Foundation':'Fondasi','Applied':'Terapan','Beginner':'Pemula','Intermediate':'Menengah','Advanced':'Lanjutan','Professional':'Profesional','Production':'Produksi','Specialization':'Spesialisasi','Reference':'Rujukan'}
marks={}
for k,m in book.items():
    for x in m['blocks']:
        if x['t']=='anchor' or x['tag'].startswith('G'):marks[x['tag']]=(k,x['tag'])
        if x['t'] in ('h3','h4') and (match:=re.match(r'([FDE]\d\d) ',x['id'])):marks[match[1]]=(k,x['tag'])
        if 2465<=x['i']<=2493:marks['R%02d'%(x['i']-2464)]=(k,x['tag'])

def key(k):return 'SX-'+k
def pick(pair):return L(*pair)
def val(x):return x[B.lang]
def title(k):return pick(book[k]['title'])
def stage(m):return L(stages[m['level']],m['level'])
def register(add):
    add('SX',course,'vibe-coding/systems','academy')
    for k,m in book.items():
        assert all(order.index(a)<order.index(k) for a in m['needs'])
        assert all(x['id'] and x['en'] for x in m['blocks'] if x['t']!='space')
        add(key(k),dict(zip(('id','en'),m['title'])),'vibe-coding/systems/'+k.lower(),'academy')
def topics():
    for k,m in book.items():
        for x in m['blocks']:
            if x['t']=='h5':
                code=val(x)[:3]
                yield dict(id=code,t=val(x),terms=title(k),url=pth(key(k))+'#'+code.lower(),label=local(course))
def searchdata():
    return {k:' '.join(dict.fromkeys(re.findall(r'[\w-]+',' '.join(val(x) for x in m['blocks'] if x['t'] not in ('anchor','separator')).lower()))) for k,m in book.items()}
def safe(href):
    u=urlsplit(href)
    if u.scheme!='https' or not u.hostname or u.username or any(q in href for q in '<>"\\\r\n\t '):raise ValueError('Unsafe external reference')
    return esc(href)
def code_link(s):
    if s.startswith('J') and 1<=int(s[1:])<=20:return link('MC'+s[1:],s)
    entry=marks.get(s) or marks.get(s.lower())
    if entry:return link(key(entry[0]),s,'',entry[1])
    return esc(s)
tokens=re.compile(r'\[([^\]\n]+)\]\(([^)\n]+)\)|\x60([^\x60]+)\x60|\*\*(.+?)\*\*|\*([^*\n]+)\*|\b([MVAJRFDEG]\d\d)\b')
def fmt(z):
    parts=[];last=0
    for h in tokens.finditer(z):
        parts.append(esc(z[last:h.start()]));last=h.end()
        label,target,literal,strong,em,name=h.groups()
        if label:
            if target.startswith('#'):
                k,tag=marks[target[1:]];s=link(key(k),label,'',tag)
            elif re.match(r'J\d\d ·',label):
                safe(target);s=link('MC'+label[1:3],label)
            else:s=f'<a href="{safe(target)}" rel="noreferrer">{esc(label)}</a>'
        elif literal:s='<code>'+esc(literal)+'</code>'
        elif strong:s='<strong>'+esc(strong)+'</strong>'
        elif em:s='<em>'+fmt(em)+'</em>'
        else:s=code_link(name)
        parts.append(s)
    return ''.join(parts)+esc(z[last:])
def crumbs(k=None):
    labels=[link('home',local(NAV['home'])),link('MC','Vibe Coding')]
    if k:labels.append(link('SX',local(course)))
    return '<nav class="crumb" aria-label="'+L('Jejak navigasi','Breadcrumb')+'">'+' <span aria-hidden="true">/</span> '.join(labels)+'</nav>'
def summary(s):return '<summary>'+esc(s)+'<span aria-hidden="true"></span></summary>'
def simulate():
    return f'''<section class="mc-sim sx-lab"><p class="mc-kicker">{L('Coba satu keputusan','Try a decision')}</p>
    <h2>{L('Satu soal dibatalkan','One question cancelled')}</h2>
    <p>{L('Tiga dari lima jawaban benar. Keluarkan satu soal dari penilaian. Mana yang dibatalkan?', 'Three of five answers are right. Remove one question from grading. Which did you cancel?')}</p>
    <div class="actions js-only"><button type="button" class="mc-restart" data-score="wrong" aria-pressed="false">{L('Jawaban salah','A wrong answer')}</button>
    <button type="button" class="mc-restart" data-score="right" aria-pressed="false">{L('Jawaban benar','A correct answer')}</button></div>
    <div role="status" aria-live="polite" aria-atomic="true"><div class="mc-verdict"><strong id="sx-score">60%</strong><span id="sx-fraction">3 / 5</span></div>
    <p id="sx-reason">{L('Prediksi dulu. Apakah pembilang juga berubah?','Predict first. Will the numerator change too?')}</p></div>
    <noscript><p>{L('Jika salah, 3/4 = 75%. Jika benar, 2/4 = 50%.','If wrong, 3/4 = 75%. If correct, 2/4 = 50%.')}</p></noscript></section>'''
def landing():
    desc=L('Mulai dari satu nilai kuis. Telusuri keputusan manusia, cara kerja agen, dan bukti yang diperlukan sebelum merilis produk.','Start with a quiz score. Trace human decisions, agent behaviour and the evidence needed before releasing a product.')
    groups=[]
    for j,(lo,hi,a,b) in enumerate(chapters,1):
        cards=[]
        for n in range(lo,hi):
            k=order[n];m=book[k]
            text=title(k).split(' · ',1)[-1]
            codes=' · '.join(val(x)[:3] for x in m['blocks'] if x['t']=='h5')
            codes=(codes+' · ' if codes else '')+stage(m)+' · ±'+str(m['minutes'])+L(' menit',' min')
            cards.append(f'''<li data-lesson="{k}"><a href="{url(key(k))}"><span>{k if k.startswith('M') else f'{n+1:02}'}</span>
            <strong>{esc(text)} <small>{esc(codes)}</small></strong><small data-done-for="{key(k)}"></small><span aria-hidden="true">→</span></a></li>''')
        groups.append(f'<section class="mc-part"><h3><span>{L("Bagian","Part")} {j:02}</span>{L(a,b)}</h3><ol>{"".join(cards)}</ol></section>')
    body=f'''<div class="mc wrap sx">{crumbs()}<div class="mc-hero"><div class="mc-main">
    <p class="eyebrow">{L('Jalur pendalaman','Advanced pathway')} · Professional Vibe Coding</p><h1>{local(course)}</h1>
    <p class="mc-lead">{desc}</p><div class="actions">{btn(key('start'),L('Mulai belajar','Start learning')+' →',True)}<a class="btn btn-ghost" href="#map">{L('Peta belajar','Learning map')}</a></div>
    <p class="mc-note">{L('29 kasus · 85 kompetensi · 50 gerbang','29 cases · 85 skills · 50 gates')}</p><div id="sx-resume" class="mc-top-links"></div></div>{simulate()}</div>
    <div class="mc-links">{link(key("cases"),L("Pilih kasus","Browse cases"))}{link(key("index"),L("Indeks kompetensi","Skills index"))}{link(key("G"),L("Register gerbang","Gate register"))}{link(key("terms"),L("Glosarium","Glossary"))}{link(key("sources"),L("Rujukan","References"))}</div>
    <section id="map"><div class="mc-intro"><h2>{L('Peta belajar','Learning map')}</h2>
    <p>{L('Ikuti urutan prasyarat atau langsung pilih topik. Waktu belajar hanya perkiraan.','Follow prerequisites or jump straight to a topic. Times are estimates.')}</p></div>
    <div class="sx-search js-only"><label for="sx-q">{L('Cari topik, isi atau kode','Search topics, content or codes')}</label><div class="sx-row"><input type="search" maxlength="120" id="sx-q" placeholder="{L('Contoh: A25, idempotensi, OEE','Try A25, idempotency, OEE')}"><button class="btn btn-ghost" id="sx-clear">{L('Hapus','Clear')}</button></div>
    <p role="status" id="sx-status"></p></div>{''.join(groups)}</section></div>'''
    return shell(local(course),desc,body,('systems',))
# Order follows the glossary in the source, with the same destinations in both languages.
term_path='''M09 M05 M10 M13 M18 M19 M17 M20 M12 M29 M22 M20 M19 context M17 M05 M19 M15 M16 M12 M08 M16 M28 M25 M16 M19 M25 M13 M02 M21 systems M17 M11 M16 M03 M16 M21 M19 M09 M15 M08 M19 M08 design M16 M20 M20 M11 M14 revisions M15 M20 M04 design M21 M12 M18 M16 milestones'''.split()
assert len(term_path)==59 and set(term_path)<=set(book)
def cells(z):return [s.strip() for s in z.strip('|').split('|')]
def table(blocks,caption):
    rows=[]
    for x in blocks:
        if x['t']=='separator':continue
        head=x['t']=='header';tag=x['tag']
        row=[]
        for n,z in enumerate(cells(val(x))):
            tagname='th' if head or n==0 else 'td'
            scope=(' scope="col"' if head else ' scope="row"' if n==0 else '')
            if tag.startswith('G') and n==0:cell=link('MC10',z,'',z)
            elif n==0 and 2370<=x['i']<=2428:
                target=term_path[x['i']-2370]
                cell=link(key(target),z) if target else fmt(z)
            else:cell=fmt(z)
            row.append(f'<{tagname}{scope}>{cell}</{tagname}>')
        rows.append('<tr id="'+tag+'">'+''.join(row)+'</tr>')
    return f'<div class="mc-scroll" role="region" aria-label="{esc(caption)}" tabindex="0"><table><caption class="sr-only">{esc(caption)}</caption><thead>{rows[0]}</thead><tbody>{"".join(rows[1:])}</tbody></table></div>'
def lesson(k):
    m=book[k];n=order.index(k);blocks=m['blocks'];body=[];toc=[];subs=[];solutions=[]
    root=next(x for x in blocks if x['id']==m['title'][0])
    label=title(k);goal=pick(m['obj']);caption=label;pos=0
    while pos<len(blocks):
        x=blocks[pos];pos+=1
        i,t,z,tag=x['i'],x['t'],val(x),x['tag']
        if x==root:continue
        if t=='anchor':
            body.append(f'<span class="sx-marker" id="{tag}"></span>');continue
        if t=='space':continue
        if x['id'].startswith('**Tujuan belajar'):continue
        if x['id']=='**Pembahasan kasus**':
            solutions.append(f'<strong id="{tag}">{fmt(z.strip("*"))}</strong>')
            nxt=blocks[pos];pos+=1
            solutions.append('<p id="'+nxt['tag']+'">'+fmt(val(nxt))+'</p>')
            continue
        if t in ['h1','h2','h3','h4','h5']:
            toc.append((tag,z));caption=z
            body.append(f'<h2 id="{tag}">{esc(z)}</h2>')
        elif t=='header':
            end=pos
            while end<len(blocks) and blocks[end]['t'] in ('separator','row'):end+=1
            body.append(table(blocks[pos-1:end],caption));pos=end
        elif t=='li':
            ol=i in (37,311,423,512,568,1961)
            li='ol' if ol else 'ul';end=pos
            while end<len(blocks) and blocks[end]['t']=='li':end+=1
            body.append('<'+li+'>'+''.join('<li id="'+v['tag']+'">'+fmt(val(v))+'</li>' for v in blocks[pos-1:end])+'</'+li+'>');pos=end
        elif t=='quote':body.append(f'<blockquote id="{tag}">{fmt(z)}</blockquote>')
        elif t=='python':
            body.append(f'''<div class="sx-code"><div class="mc-finish"><strong>{L('Python · contoh teruji lokal','Python · locally tested example')}</strong>{B.copy_button('sample',L('Salin kode','Copy code'))}</div>
            <pre id="{tag}" tabindex="0"><code id="sample">{esc(z)}</code></pre><p>{L('Jika semua pemeriksaan lulus, tidak ada keluaran. Panjang berbeda harus memicu ValueError.','Successful assertions print nothing. The Indonesian messages mean “answer count differs from key” and “invalid lengths must be rejected”. Expect ValueError on length mismatch.')}</p></div>''')
        else:
            cl='sx-question' if x['id'].startswith('**Pertanyaan**') else 'sx-meta' if 'rasyarat' in x['id'] and i<1815 and i>600 else ''
            body.append(f'<p id="{tag}" class="{cl}">{fmt(z)}</p>')
        if i==743:body.append('<p class="sx-note">'+L('Catatan privasi · Kode masih mungkin ditautkan ke identitas. Periksa risiko identifikasi ulang.','Privacy note · Codes may still be linked to identities. Assess re-identification risk.')+' '+code_link('R29')+'</p>')
        if i==2025:body.append('<p class="sx-note">'+L('Pilih kode G untuk mengisi register latihan pada bab 10.','Select a G code to complete the practice register in chapter 10.')+'</p>')
    practice=''
    if 'task' in m:
        task=pick(m['task']);feedback=pick(m['feedback'])
        practice=f'''<section id="practice" class="mc-practice"><p class="eyebrow">{L('Latihan mandiri','Independent practice')}</p>
        <h2>{esc(task)}</h2><p>{L('Tulis keputusan, bukti pendukung, dan satu kondisi yang akan mengubah jawaban Anda.','Write your decision, supporting evidence and one condition that would change your answer.')}</p>
        <details id="feedback" class="mc-section">{summary(L("Bandingkan jawaban","Compare your answer"))}<div class="mc-prose">{''.join(solutions)}<p class="sx-note">{esc(feedback)}</p>
        <p>{L('Coba lagi dengan mengubah satu asumsi. Jelaskan bagian mana yang tetap berlaku.','Change one assumption and try again. Explain which part still holds.')}</p></div></details></section>'''
    else:
        practice='<div class="mc-links">'+link(key('M01'),L('Terapkan pada kasus kuis','Apply this to the quiz case'),'','practice')+'</div>'
    aside='<details class="mc-nav">'+summary(L('Dalam pelajaran ini','In this lesson'))+'<ol>'+''.join(f'<li><a href="#{tag}">{esc(s)}</a></li>' for tag,s in toc)+f'<li><a href="#{"practice" if "task" in m else "finish"}">{L("Latihan dan lanjut","Practice and continue")}</a></li></ol></details>'
    prereq=' · '.join(link(key(j),j if j.startswith('M') else title(j)) for j in m['needs']) or L('Tanpa prasyarat','No prerequisites')
    sidebar=f'''{aside}<nav class="mc-local" aria-label="{L('Jalur belajar','Study path')}">{link("SX",L("Peta belajar","Learning map"),"","map")}{link(key("index"),L("Indeks kompetensi","Skills index"))}{link(key("terms"),L("Glosarium","Glossary"))}{link(key("sources"),L("Rujukan","References"))}</nav>'''
    obj=next((x for x in blocks if x['id'].startswith('**Tujuan belajar')),None)
    ob=(f'<p id="{obj["tag"]}" class="mc-lead">{fmt(val(obj))}</p>' if obj else '<p class="mc-lead">'+esc(goal)+'</p>')
    fast=('<a href="#practice">'+L('Ke latihan','Try the exercise')+'</a>') if 'task'in m else ''
    prev=key(order[n-1]) if n else 'SX'
    nxt=key(order[n+1]) if n+1<len(order) else 'SX'
    foot=f'''<section id="finish"><p class="eyebrow">{L('Sebelum lanjut','Before moving on')}</p><h2>{L('Periksa pemahaman','Check your understanding')}</h2>
    <p>{L('Bisakah Anda mencapai tujuan ini tanpa melihat catatan?','Can you meet this objective without notes?')} {esc(goal)}</p>
    <div class="mc-links">{link(m['old'],L('Bab terkait','Related chapter')+' · '+local(NAV[m['old']]))}{link(key('terms'),L('Glosarium','Glossary'))}</div>
    <div class="mc-finish"><button class="btn btn-ghost js-only" data-complete="{key(k)}" aria-pressed="false">{L("Tandai selesai","Mark complete")}</button>{btn(prev,'← '+L('Kembali','Previous'))}{btn(nxt,L('Lanjut','Next')+' →',True)}</div>
    <p class="mc-note">{L('Berikutnya','Up next')} · {esc(local(NAV[nxt]))}</p></section>'''
    doc=f'''<div class="wrap mc sx">{crumbs(k)}<div class="mc-grid"><aside>{sidebar}</aside><article>
    <header class="mc-heading"><p class="eyebrow">{n+1:02} / {len(order)} · {stage(m)} · ±{m['minutes']} {L('menit','min')}</p>
    <h1 id="{root['tag']}">{esc(label)}</h1>{ob}<p class="sx-pre">{L('Bekal','Prerequisites')} · {prereq}</p>
    <div class="mc-top-links">{fast}{link('SX',L('Peta belajar','Learning map'),'','map')}{link(key('terms'),L('Istilah','Terms'))}</div></header>
    <div class="mc-prose" id="reading">{''.join(body)}</div>{practice}{foot}</article></div></div>'''
    return shell(label,goal,doc,('systems',))
def render(k):return landing() if k=='SX' else lesson(k[3:])
