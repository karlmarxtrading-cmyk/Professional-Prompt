"""Original bilingual practice cards, rendered fully on the methods page."""
from __main__ import L,ROOT,esc,link
from collections import Counter
groups={
 'brief':('Merancang instruksi','Writing instructions'),
 'reason':('Menguji penalaran','Testing reasoning'),
 'tools':('Mengatur alur kerja','Managing workflows'),
 'source':('Memeriksa bukti','Checking evidence'),
 'media':('Menilai karya','Reviewing creative work'),
 'audit':('Mengenali risiko','Identifying risks')}
def decisions(mods):
 rows=[line.split('|') for line in (ROOT/'data/atlas-practice.txt').read_text(encoding='utf8').splitlines()]
 assert Counter(x[2]for x in rows)==Counter({k:6 for k in groups})and len({x[0]for x in rows})==36
 options=''.join(f'<option value="{k}">{L(*names)}</option>'for k,names in groups.items())
 body=f'''<section id="practice" class="jp-choices" aria-labelledby="practice-heading">
 <h2 id="practice-heading">{L('Latihan memilih metode','Choosing a method')}</h2>
 <p>{L('Pilih satu situasi. Putuskan apa yang akan Anda uji sebelum membuka pembahasan.','Choose a situation. Decide what you would test before revealing the discussion.')}</p>
 <div class="jp-filters js-only"><label class="field">{L('Tujuan belajar','Learning goal')}<select id="jp-topic">{options}<option value="all">{L('Semua tujuan','All goals')}</option></select></label>
 <label class="field">{L('Cari dalam tujuan ini','Search within this goal')}<input id="jp-find" type="search" autocomplete="off" maxlength="100" spellcheck="false"></label>
 </div><p class="jp-result js-only" role="status" aria-atomic="true" id="jp-count"></p>'''
 for i,(path,pa,grp,tid,ten,qid,aid,qen,aen) in enumerate(rows,1):
  assert pa in mods
  body+=f'''<article class="jp-choice" data-group="{grp}" aria-labelledby="choice-{i}">
  <h3 id="choice-{i}"><span aria-hidden="true">{i:02d}</span> {esc(L(tid,ten))}</h3>
  <p>{esc(L(qid,qen))}</p><details><summary>{L('Buka pembahasan','Show discussion')}<span class="sr-only"> · {esc(L(tid,ten))}</span></summary>
  <p>{esc(L(aid,aen))}</p>
  {link(pa,L('Berlatih di ','Practise in ')+pa+' · '+L(mods[pa]['title']['id'],mods[pa]['title']['en']),'text-link')}
  <small>{L('Rujukan konsep','Concept reference')} · DAIR.AI <code dir="ltr">pages/{path}.en.mdx</code></small>
  </details></article>'''
 return body+'</section><h2 class="jp-heading">'+L('Catatan per modul','Notes by module')+'</h2>'
