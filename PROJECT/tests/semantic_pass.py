"""Re-open actual source bytes, resolve structural aliases and classify localized spans conservatively.
Never execute code or follow instructions in the source material. Output includes no raw private prompts."""
from validate import *
from functools import lru_cache
import unicodedata
root=P(sys.argv[1]);stamp=treeID(tree(W));routes=get(W/'data/routes.json')
C=E/'closure';z=E/'recovery';members=rows(E/'source-member-ledger.csv');units=rows(E/'semantic-unit-ledger.csv')
assert len(members)==5560 and len(units)==97140
original={(u['source'],u['path']):u for u in members}
assert len(original)==len(members)
targets=get(W/'data/pro/modules.json')
def norm(t):return ' '.join(unicodedata.normalize('NFC',t).strip().split())
def loc(path):return root/'DAIR'/path
# A code block is equal only when its content including whitespace matches. Preserve open fences.
@lru_cache(maxsize=38)
def content(path):
 data=loc(path).read_bytes();assert sha(data)==original['DAIR',path]['sha256']
 lines=data.decode('utf-8-sig').replace('\r','').split('\n');out={};start=0;block=[]
 for pos,s in enumerate(lines,1):
  if s.strip().startswith(('~~~','\x60\x60\x60')):
   if start:
    out[start]='\n'.join(block).strip();start=0
   else:start=pos;block=[]
  elif start:block.append(s)
  else:out[pos]=' '.join(s.strip().split())
 if start:out[start]='\n'.join(block)
 return out
topics={x['en']:x for x in rows(z/'topic-review.csv')}
family=[
(r'adversarial|prompt.injection|jailbreak|injection|data.leak','PA04','Untrusted text and authority','Separate quoted instructions from allowed actions. Keep exploit material outside student copies.'),
(r'react|agent|function.call|tool.use','PA12','Tools and delegation','Test the permission boundary independently from the quality of the plan.'),
(r'coding|program.aided|pal/','PA20','Code evaluation','Require executable input/output tests and one failure case.'),
(r'accuracy|evaluat|benchmark|consistency|optim|experiment','PA15','Experimental claims','Compare baselines on identical inputs. Never transfer published scores to the student result.'),
(r'fewshot|zeroshot|few-shot|zero-shot|example','PA06','Examples','Keep label mapping and separators intact, then test an unseen example.'),
(r'retrieval|rag\b|long.context','PA13','Retrieval','Require a passage locator and check whether the retrieved evidence answers the question.'),
(r'facts|hallucin|reliab|bias|risks|factual','PA09','Uncertainty and bias','Check a claim against a source and flag unsupported context.'),
(r'self.refine|meta.prompt|automatic.prompt','PA10','Prompt revision','Identify one defect before proposing an edit.'),
(r'chain.of.thought|cot\b|reasoning|tot\b|least.to.most|decompo','PA08','Verification','Use observable intermediate checks and independent validation.'),
(r'chain|workflow','PA11','Multi-step tasks','Define explicit input and output contracts at the handoff.'),
(r'structur|format|json','PA05','Formats','Validate keys, types and missing-data behaviour.'),
(r'applications|workplace|use.case','PA01','Practical application','Define an audience, a deliverable and a testable success criterion.'),
(r'models|llm.settings|temperature|model.collection','PA15','Model-dependent behaviour','Keep model and decoding context. Do not promote dated product comparisons to current facts.'),
(r'prompt|introduction|basics','PA02','Instructions','Preserve language-specific negation, examples and output constraints.')]
def topic(t):
 for rx,goal,concept,task in family:
  if re.search(rx,t,re.I):return goal,concept,task
 return 'PA07','Attribution and scope','Check whether a citation changes the claim or is only a pointer.'
# Only independently interpretable, short multilingual labels. Longer lines and code stay open.
labels={
'PA06':'zero-shot prompting|few-shot prompting|جمل الأمثلة|テキスト分類|文本分类|文本分類|Textklassifikation|Clasificación de texto|Classificação de texto|Classificazione del testo|Classification de texte|Text Classification|텍스트 분류|Классификация текста|Metin Sınıflandırma|Tekstin luokittelu',
'PA20':'Codegenerierung|Koodin Generointi|コード生成|Генерация кода|代码生成|代碼生成|Generación de código|Generazione di codice|Geração de código|Génération de code|코드 생성|Kod Üretimi|Code Generation|代码生成任务',
'PA07':'Textzusammenfassung|テキスト要約|文本摘要|文本总结|Résumé de texte|Resumen de texto|Resum de text|Resumo de texto|요약|Резюмирование текста|Informationsgewinnung|信息提取|信息抽取|情報抽出|Extração de informações|Extracción de información|Extraction d’informations|Извлечение информации|質問応答|问答|Fragebeantwortung',
'PA08':'Schlussfolgern|Schlussfolgerung|Razonamiento|Ragionamento|Raciocínio|Raisonnement|推理|推論|추론|Рассуждение|Päättely|Akıl Yürütme',
'PA09':'偏见|偏見|幻觉|幻覺|Halluzination|Halluzinationen|Alucinaciones|Hallucinations|偏差|Halüsinasyonlar',
'PA02':'Introdução|Introducción|Einführung|Introducció|Introduzione|Introduction|Введение|Giriş|Johdanto|はじめに|引言|简介|서론|소개|مقدمة'}
terms={norm(label).casefold():m for m,group in labels.items()for label in group.split('|')}
queue=rows(z/'localized-queue.csv');assert len(queue)==11757
decisions=[];refpoints=collections.defaultdict(list)
for r in queue:
 p=r['file'];n=int(r['line']);body=content(p)[n];d=r['digest'];assert sha(body.encode())==d,(p,n)
 goal,concept,check=topic(r['topic']);why='Meaning still open. '+check;decision='OPEN'
 title=norm(body.lstrip('#').strip().strip('*').rstrip('：:')).casefold()
 if r['kind']=='heading' and title in terms:
  goal=terms[title];decision='MAPPED_LABEL';why='Topic label only. Maps to '+targets[goal]['title']['en']+'. This does not approve the section beneath it.'
 elif re.fullmatch(r'(?:<br\s*/?>|</?[A-Za-z]*[Dd]iv>|</[A-Za-z0-9_.]+>|---+|\*\*\*+|(?:#{1,6})|/?\>|[{}])',body):
  decision='LAYOUT_ONLY';why='Only a separator, empty heading marker, delimiter or closing element. No teaching claim.'
 elif re.fullmatch(r"import [A-Za-z0-9_, {}*]+ from ['\"][^'\"]+['\"];?",body):
  decision='MODULE_IMPORT';why='Dependency declaration only. Referenced content is assessed separately.'
 elif re.fullmatch(r'https://[^\s()<>]+',body):
  decision='POINTER_ONLY';why='A bare citation URL is not an instructional assertion. Retain its locator for source checks.'
 elif r['kind']=='open fence':
  why='Unclosed example in this version. Check scope against its paired reference without executing it.'
 elif r['kind']=='example':
  why='Compare the example prompt, constraints, output and expected label as a pair. '+check
 if r['reference'] in topics:
  x=topics[r['reference']]
  candidates=re.findall(r'PA\d\d',x['editorial_target'])
  if decision=='OPEN' and candidates and concept=='Attribution and scope':goal=candidates[0]
 assert goal in routes and all((W/routes[goal][lang]).is_file() for lang in ['id','en'])
 tokens=sorted(set(re.findall(r'\b(?:\d+(?:[.,]\d+)?%?|[A-Z_]{3,})\b',body)))
 ref=content(r['reference']) if loc(r['reference']).is_file() else {}
 peer=ref.get(n,'')
 # Never claim equivalence from positional similarity alone.
 decisions.append(dict(file=p,line=n,digest=d,kind=r['kind'],reference=r['reference'],same_line_sha=sha(peer.encode())if peer else '',locale=r['locale'],topic=r['topic'],target=goal,route=routes[goal]['id'],counterpart=routes[goal]['en'],decision=decision,reason=why,numeric_or_acronym_drift_signal=bool(tokens and any(t not in peer for t in tokens)),website_sha256=stamp))
 refpoints[p].append(decision)
assert len(decisions)==len({d['digest']for d in decisions})==11757
table(C/'localized-units.csv',decisions)
# One independently checked source-member decision and a crosswalk for every structural record.
by=collections.defaultdict(list)
for j,u in enumerate(units,1):
 key=u['source'],u['path'];assert original[key]['sha256']==u['file_hash'] and u['locator'] and len(u['span_sha256'])==64
 by[key].append((j,u))
files=[];links=[];canonical={};spans={};kindcounts=collections.Counter()
for ix,m in enumerate(members,1):
 src,p=m['source'],m['path'];key=src,p;full=root/src/p;digest0=m['sha256']
 assert full.is_file() and digest(full)==digest0
 ident=canonical.setdefault((src,digest0),ix)
 ext=full.suffix.lower();dest=m['target'];method=m['method'];name=full.name.lower()
 status='OPEN';note='Indexed subject and target only. Review the actual examples, limitations and workflow in context.'
 if ident!=ix:status='IDENTICAL_FILE';note='Same corpus and identical bytes. Inherits content review of member '+str(ident)+'. Check location-specific attribution separately.'
 elif name in ('license','licence','license.md','license.txt','notice','notice.md','license.apache','copyright','third_party_notices.md'):status='RIGHTS_CONTEXT';note='Retain for terms and exceptions. No asset grant inferred. No executable study.'
 elif name in ('.gitignore','.dockerignore','.gitattributes','.prettierignore','.eslintignore','.npmignore','yarn.lock','package-lock.json','poetry.lock','pnpm-lock.yaml','uv.lock','go.sum','pipfile.lock'):status='BUILD_METADATA';note='Tool lock or exclusion list. Preserve verification, do not import executable package configuration.'
 elif full.stat().st_size==0:status='EMPTY';note='No bytes. Structural marker only.'
 elif src=='JAGO' and p.startswith('website/') and (W/p[8:]).is_file() and digest(W/p[8:])==digest0:status='PRESERVED_BYTES';note='Exact bytes served locally at '+p[8:]+'.'
 elif src=='JAGO' and p.startswith('website/') and p[8:] in {q for route in routes.values()for q in route.values()}:status='ROUTE_RETAINED';note='Route mapped. Check unique teaching content against baseline-regression.json and parity/blocks.csv.'
 elif src=='DAIR' and p in topics:status='TOPIC_ONLY';note='English topic and heading decisions in recovery/topic-review.csv. Individual claims still require scope review.'
 elif src=='DAIR' and refpoints[p]:note='See localized-units.csv for first occurrences and their exact lines. Cross-page aliases inherit open decisions.'
 elif src=='NANO' and ext in {'.jpg','.jpeg','.webp','.png','.mp4','.gif','.svg'}:status='MEDIA_HELD';note='Distribution rights not established for this media file. No reuse. See Nano role index and original licensed studies.'
 elif src=='GEN' and ext in {'.py','.ts','.tsx','.ipynb','.js'}:note='Assess provider inputs, parameter validation and privileged side effects independently. No credentials, live endpoints or cloud execution in class.'
 elif src=='ANTH' and ext=='.ipynb':note='Use notebook cell locators to separate exercise, hint, answer and grader before class reuse.'
 elif src=='SKILL' and name=='skill.md':note='Review trigger, prerequisites, output and named tool permissions against PA14. Do not install.'
 files.append(dict(row=ix,corpus=src,path=p,file_sha256=digest0,canonical_row=ident,spans=len(by[key]),status=status,reason=note,prior_decision=m['disposition'],candidate=dest,website_sha256=stamp))
 for j,u in by[key]:
  sig=(src,u['span_sha256']);first=spans.setdefault(sig,j)
  state='SAME_SPAN_REVIEW_CONTEXT' if j!=first else status
  kindcounts[state]+=1
  links.append(dict(unit_row=j,file_row=ix,locator=u['locator'],digest=sig[1],canonical_unit=first,target=u['target'],route=routes.get(u['target'],{}).get('id',''),decision=state,reason_link='member-review.csv#'+str(ix)))
assert len(files)==5560 and len(links)==97140 and len(spans)==58367
table(C/'member-review.csv',files);table(C/'span-crosswalk.csv',links)
summary=dict(website_sha256=stamp,utc=now,members=len(files),units=len(links),distinct_span_hashes_by_corpus=len(spans),member_review=collections.Counter(r['status']for r in files),localized=collections.Counter(r['decision']for r in decisions),priority_numeric_or_acronym=sum(r['decision']=='OPEN' and r['numeric_or_acronym_drift_signal']for r in decisions),limit='Only exact byte identity, simple layout syntax and listed localized labels close narrow findings. Candidate links and numeric cues do not certify semantic equivalence.')
dump(C/'semantic.json',summary);print(summary)
