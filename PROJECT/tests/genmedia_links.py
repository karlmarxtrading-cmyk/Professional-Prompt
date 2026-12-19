"""Source-to-lesson audit. Consume plain text from the extracted snapshot. Never import source programs."""
from validate import *
import ast
G=P('raw/GEN');root='genmedia-creative-studio-main/'
route=get(W/'data/routes.json')
tests=get(E/'learners/results.json')['tests'];labs=get(E/'browser/labs.json')['checks']
checks=get(E/'curated-browser/pages.json')['checks']
assignments="""D28|Tandai apa yang masih tampak ketika sudut berubah.|Mark what survives a change of angle.
D31|Kunci identitas subjek sebelum merakit arahan kedua.|Lock subject identity before assembling a second direction.
VC20|Tetapkan pemilik keputusan dan bukti yang menahan rilis.|Identify who decides and which evidence holds a release.
V21|Bagi bidang piring dan cakrawala menjadi dua tujuan bidikan.|Separate plate and horizon into two shot objectives.
V18|Tulis titik ketukan yang harus terdengar. Rekaman ini tidak bisa membuktikannya.|Specify the beats the viewer should hear. This clip cannot prove them.
VC12|Periksa panjang susunan setelah urutan dua bidikan berubah.|Check total runtime after reordering two shots.
D01|Tandai kata yang memperjelas pantulan, lalu cek apa lagi yang berubah.|Find the reflection cue, then check for collateral changes.
D24|Tetapkan sasaran simetri sebelum mengevaluasi usulan revisi.|Set a symmetry target before evaluating the proposed revision.
D02|Bandingkan kelengkapan instruksi tentang air dengan bentuk yang tampak.|Compare the direction for water with its visible form.
D20|Catat syarat yang hilang ketika palet mendominasi subjek.|Record a lost requirement when palette overwhelms subject.
V07|Pisahkan perpindahan bingkai dan lintasan kipas.|Separate framing changes from the path of the fan.
D36|Pisahkan nama objek, jumlah dan hubungan dua buah.|Separate object labels, counts and relations between fruits.
D29|Ubah latar tetapi pertahankan ciri botol dalam naskah Anda.|Rewrite the setting while preserving bottle features.
D08|Tentukan apa yang perlu ditambah pengubah prompt agar kristal terbaca bercahaya.|Decide what an optimiser must add to convey light in the crystal.
D18|Bandingkan manfaat dua cara menyebut tebal sapuan pada skala sama.|Compare two stroke thickness directions at equal scale.
V01|Baca prompt tanpa menonton, lalu prediksi alat makan yang perlu terlihat.|Read first and predict which utensil should remain visible.
D10|Daftar ciri kendi yang masih diwajibkan oleh teks baru.|List jug traits that the revised wording still requires.
V04|Pisahkan kelengkapan naskah dari kualitas gambar instrumen.|Separate completeness of direction from instrument rendering.
D39|Gunakan gambar A sebagai rujukan penilaian cahaya di B. Catat batas simulasi.|Use A as a light reference to assess B. State the limits of this exercise.
D42|Cari bagian pabrik yang berubah selain warna target.|Look for factory changes beyond the intended colour.
V06|Periksa apakah instrumen yang diminta hadir dalam hasil.|Check whether the requested instrument appears.
V11|Bandingkan kontak tangan dan burger pada lima waktu yang sama.|Compare hand to burger contact at five matching times.
V13|Gunakan lingkar awal banjo untuk melacak perubahan bentuk.|Track shape drift against the initial banjo outline.
V28|Hitung objek di awal dan akhir untuk kedua hasil.|Count objects at the start and end of both clips.
D14|Jelaskan benda yang terlihat tanpa menambahkan sifat tokoh.|Describe visible objects without inferring personal traits.
D35|Pisahkan keterangan hewan dan latar ketika menyusun instruksi.|Separate animal and setting in your direction.
V32|Tulis satu kalimat tentang arah busur tanpa mengubah posisi alat.|Specify bow direction without changing instrument position.
V35|Bandingkan arah yang diminta dengan gerak alat gesek yang terlihat.|Compare intended direction with observed bow motion.
V17|Tentukan posisi awal klip berikut berdasarkan pijakan terakhir.|Use the last footfall to define the next clip’s starting pose.
D16|Bandingkan batas jendela sebelum dan sesudah perubahan pencahayaan.|Compare window edges before and after the light change.
V09|Susun tiga panel berdasarkan pose awal, pertengahan dan akhir.|Sketch three panels from beginning, middle and ending poses.
V25|Usulkan satu panel pengganti dan catat titik sambung dengan kedua tetangga.|Propose a replacement panel and record both adjacent continuity points.""".splitlines()
def verify(m,lab,case):
 assert all((W/route[q][lang]).is_file() for q in (m,lab,case) for lang in ('id','en'))
 for group,key in [(tests,m),(labs,lab)]:
  assert {(r['lang'],r['theme'])for r in group if r['key']==key and r['passed']}=={('id','light'),('id','dark'),('en','light'),('en','dark')}
 if case.startswith('VC'):assert get(F/'projects.json')[case]['passed']
 else:assert len([x for x in checks if x['key']==case])==2
priority=rows(E/'priority.csv');out=[];links={}
for r,a in zip(priority,assignments,strict=True):
 case,idn,en=a.split('|');m=r['module'];lab=r['labs'] or 'LABP17';key=r['symbol']
 p=G/r['path'];lines=p.read_text(encoding='utf8').splitlines(keepends=True)
 start,end=map(int,re.findall(r'\d+',r['locator']))
 block=''.join(lines[start-1:end]);assert sha(block.encode())==r['sha256'] and key in block,key
 for lang in ('id','en'):
  assert key in (W/route[m][lang]).read_text() and (key+' · '+r['locator']) in (W/route['methods'][lang]).read_text()
 verify(m,lab,case)
 links[key]=(m,lab,case)
 out.append(dict(**r,lab_test=lab,example=case,assignment_id=idn,assignment_en=en,case_id=route[case]['id'],case_en=route[case]['en'],scope='manual mapping by Codex. Module and lab checks in both themes and locales, output or project separately tested. No replication of provider calls.'))
table(E/'priority-outcomes.csv',out)
def assign(group,m,l,c):
 for key in group.split():links[key]=('PA%02d'%m,'LABP%02d'%l,c)
assign('IMAGEN_PROMPTS_JSON IMMUTABLE_TEMPLATE_FIELDS',13,8,'VC16')
assign('MAGAZINE_EDITOR_PROMPT REWRITER_PROMPT CANNED_CHECKLIST_MD',10,10,'D29')
assign('VTO_PLACEMENT_CRITIQUE_PROMPT DEFAULT_PROMPT',28,16,'D14')
assign('GEMINI_IMAGE_GEN_API_BASE_URL GENMEDIA_FIREBASE_DB ENGINEERED_PROMPTS_OUTPUT_DIR GENERATED_VIDEO_BASE_OUTPUT_DIR PROMPT_TEMPLATE',12,7,'VC20')
assign('VIDEO_PROMPT PROMPT_CREATIVE_BASE SCRIPTWRITER_INSTRUCTION STORYBOARDER_INSTRUCTION',30,17,'V21')
assign('MUSIC_PROMPT JUDGE_PROMPT',37,19,'V18')
assign('AUGMENTED_PROMPT_SCORE_WEIGHT BAS_RUBRIC_GENERATION_PROMPT DSG_RUBRIC_GENERATION_PROMPT RUBRIC_VALIDATOR_PROMPT',15,10,'D34')
assign('SANITIZATION_PROMPT',4,2,'VC10')
assign('VARIATION_PROMPT_TEMPLATE NUM_IMAGES_PROMPTS',15,10,'D31')
queue=rows(A/'GENMEDIA_REVIEW_QUEUE.csv');mapped=[]
assert len(queue)==559
for r in queue:
 p=G/root/r['relative_path'];assert digest(p)==r['sha256']
 if not r['candidate_symbols']:continue
 source=p.read_text(encoding='utf-8-sig');lines=source.splitlines(keepends=True)
 for k in r['candidate_symbols'].split('; '):
  matches=[j for j,line in enumerate(lines,1) if re.search(r'\b'+re.escape(k)+r'\b',line)]
  assert matches,(p,k)
  line=matches[0];end=line
  if p.suffix=='.py':
   for node in ast.walk(ast.parse(source)):
    if isinstance(node,(ast.Assign,ast.AnnAssign)) and node.lineno in matches:
     line=node.lineno;end=node.end_lineno;break
  m,l,c=links[k];verify(m,l,c)
  mapped.append(dict(path=r['relative_path'],symbol=k,locator=f'L{line}-{end}',span=sha(''.join(lines[line-1:end]).encode()),module=m,lab=l,case=c,scope='Locator and related concept. Technical config and output paths illustrate permission boundaries. No prompt reprint or implication of provider execution.'))
table(E/'genmedia-symbols.csv',mapped)
print(len(out),len(mapped),len(queue))
