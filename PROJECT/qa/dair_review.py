"""Re-read DAIR. Rules describe a limited editorial decision, never permission or language equivalence."""
from common import *
from functools import lru_cache
import re,unicodedata,itertools
from checkpoints import checkpoints
raw=Path(sys.argv[1]).resolve()/'DAIR'
B=E/'revision'
stamp_id=stamp()
when=now()
members={r['path']:r['sha256']for r in rows(H/'source-member-ledger.csv')if r['source']=='DAIR'}
def read_checked(p):
    path=(raw/p).resolve()
    assert path.is_relative_to(raw) and digest(path)==members[p],p
    return read(path)
@lru_cache(maxsize=None)
def content(p):
    output={};start=0
    for n,s in enumerate(read_checked(p).replace('\r','').split('\n'),1):
        if s.strip().startswith(('~~~',chr(96)*3)):
            if start:
                output[start]='\n'.join(group).strip()
                start=0
            else:
                start=n;group=[]
        elif start:group.append(s)
        elif s.strip():output[n]=' '.join(s.split())
    if start:output[start]='\n'.join(group)
    return output
def clean(s):
    return unicodedata.normalize('NFC',s).casefold().strip(' #*._：:！!？?。')
def search(p,t):
    return re.search(p,t,flags=re.I)
def links(t):
    return set(re.findall(r'https?://[^\s)\]>]+',t))
def numbers(t):
    return re.findall(r'\b[0-9]+(?:[.,][0-9]+)?',re.sub(r'https?://\S+','',t))
def signals(t):
    return {k for k,pat in keys if search(pat,t)}
keys=[
 ('few',r'few.shot|fewshot|小样本|少样本|少数ショット'),('zero',r'zero.shot|零样本|ゼロショット'),
 ('prompt',r'prompt|提示|프롬프트|промпт|プロンプト|istem|指令'),('retrieval',r'\bRAG\b|retriev|检索|検索|검색'),
 ('reasoning',r'chain.of.thought|\bCoT\b|思维链|사고의 사슬'),('agent',r'agent|智能体|エージェント|에이전트'),
 ('tool',r'\btools?\b|function.call|herramient|werkzeug|strument|outils?|工具|ツール|도구|инструмент'),
 ('verification',r'fact.check|verif|validat|überprüf|核实|验证|검증|検証|провер'),
 ('model',r'GPT[-– ]?[34]|LLaMA|Gemini|\bLLMs?\b|模型|모델|モデル'),('chain',r'chaining|verkettung|链式|체이닝'),
 ('labels',r'sentiment|label|classifi|分类|분류|分類|etiquet|klassifi|классиф'),
 ('schema',r'\bjson\b|\bsql\b|\bxml\b|schema|格式|形式'),
 ('negation',r'\b(no|not|never|non|nie|nicht|sin|sans|ne|nunca|senza|нет|не|não|ei)\b|[无不未]|ない|없|않')]
topics={r['en']:r for r in rows(H/'recovery/topic-review.csv')}
assert len(topics)==134
guide=rows(H/'parity/dair.csv')
assert len(guide)==1099
reference={r['path']:r['en'] for r in guide}
current=rows(Y/'locale-reconciliation.csv')
ids={r['digest']:r for r in current}
assert len(ids)==9414 and len(current)==9414
prior={r['digest']:r for r in rows(H/'rc4/localized.csv')}
pool=rows(H/'parity/dair-units.csv')
assert len(pool)==11757
applicable={k for k in checkpoints()}
def destinations(k):
    if not k:return ('','')
    if k in applicable:
        return tuple(routes['methods'][l]+'#check-'+k for l in ['id','en'])
    return (routes[k]['id'],routes[k]['en'])
def exact_source():
    by_en=collections.defaultdict(list);at=collections.defaultdict(list)
    for p in topics:
        assert members[p]==topics[p]['sha']
        for n,t in content(p).items():
            by_en[sha(t.encode())].append((p,n))
            at[clean(t)].append((p,n))
    return by_en,at
english,normalized=exact_source()
page_summary=[];sources=collections.Counter();diff=collections.Counter()
for r in guide:
    f,ref=r['path'],r['en']
    assert members[f]==r['sha256'] and members[ref]==r['en_sha256'] and ref in topics
    parts=content(f)
    for n,t in parts.items():
        d=sha(t.encode())
        if d in english:sources['exact_en']+=1
        elif t:
            diff[d]+=1
    page_summary.append(dict(file=f,sha256=members[f],reference=ref,en_sha256=members[ref],topic=topics[ref]['topic'],target=topics[ref]['editorial_target'],source_units=len(parts),identical_en=sum(sha(t.encode())in english for t in parts.values()),file_alias='exact English file'if f!=ref and members[f]==members[ref]else ''))
# One named review for each malformed fenced span. Do not treat the text as runnable code.
fences={
 'generating.ru.mdx':('PA15','Closing remark points to reuse of a generated example in another test. Keep a separate evaluation split. The remark contains no independent result.'),
 'examples.ca.mdx':('PA15','The afterword describes variation between attempts. Preserve the need to repeat a trial and record failures. Do not turn the qualitative observation into a measured rate.'),
 'tips.ca.mdx':('PA09','A recommendation reply lacks user preferences. Transfer the missing-evidence decision. Never infer personal interests from missing data.'),
 'tips.zh.mdx':('PA07','Closing attribution refers to another guide. Retain attribution in the source ledger. Do not infer current tool behaviour.')}
# Closed sets of reviewed labels. A label alone gives no answer key for an adjacent example.
labels={
'polarity':('positiu positiu. negatiu neutre positive negative neutral negativo negativo. positivo neutro neutrale negativa neutraler positiv negativ neutraali negatiivinen positiivinen neutraal negativ. neutrální neutraal neutre négatif positif нейтральный отрицательный положительный olumlu olumsuz nötr 중립 긍정 부정 중립적 ポジティブ ネガティブ 中立 ニュートラル 积极 消极 正面 负面 中性 中立'.split()),
'io':('prompt input output answer question instruction anweisung antwort frage eingabe ausgabe incitar saída entrada sara respuesta pregunta respuesta consigna entrada istruzione ingresso uscita domanda risposta tulos kysymys vastaus ohje syöte réponse résultat sortie entrée pregunta resposta sortida entrada задачу ответ вопрос ввод вывод çıktı yanıt cevap istem 질문 응답 예시 답변 출력 입력 프롬프트 提示 回答 问题 指令 输入 输出 示例 例子 提示词 プロンプト 出力 入力 質問'.split()),
'yesno':('yes no ja ja. nein sí si oui non kyllä ei sim não evet hayır да нет はい いいえ 예 아니요 是 否'.split())}
def classify(r,t):
    name=r['topic'];n=r['line'];s=clean(t);z=r['type']
    v=topics[r['reference']]['editorial_target']or 'PA07'
    vals=numbers(t)
    def decide(rule,key,why):return (rule,key,why)
    if z=='open fence':
        k,why=fences[Path(r['file']).name]
        return decide('fence-note',k,why)
    if z=='line' and s and len(s)>8 and s in normalized:
        canon=next(((p,j)for p,j in normalized[s]if p==r['reference']),None)
        if canon and not any(x in t for x in '{}<>[]=+-*/'):
            return decide('same-prose',v,'Same NFC text on the reference page after case and boundary punctuation normalization, line '+str(canon[1])+'. Exclude redundant prose only.')
    if name in ('about','services','courses'):
        return decide('resource-context','PA07',{'about':'Contributor, provenance and project background. Keep a source credit, not institutional endorsement.','services':'Provider service offering outside the local academy. No commercial call to action carried over.','courses':'Course availability, syllabus or offer. No automatic enrolment or external availability claim. Map subject matter through the dedicated technique pages.'}[name])
    if name in ('papers','datasets','readings','notebooks','tools') and z=='line' and (links(t)or search(r'\]\([./]|^\s*[•*+-] ',t)):
        return decide('catalogue-entry','PA07','Bibliography, tool or notebook listing. Only a discovery pointer. Linked material, rights and live availability are not established by the entry.')
    if z=='line' and re.fullmatch(r'[*+-]?\s*\[[^]]{1,90}\]\(#[^)]+\)[.]?',t):
        return decide('section-link',v,'Local table-of-contents link. Keep the corresponding topic and use academy routes.')
    if z=='line' and re.fullmatch(r'[\s|:_-]{5,}',t):
        return decide('table-separator','PA05','Table alignment markup only. The data rows remain separate decisions.')
    if z=='line' and len(s)<90 and search(r'coming soon|very soon|próximamente|próximament|近日公開|即将|即將|很快就来|开发当中|yakında geliyor|곧 공개|준비 중|em breve|bientôt|demnächst|kommt bald|prossimamente|tulossa pian|скоро|скором времени',s):
        return decide('missing-example','PA09','Historical availability notice. No demonstration, performance claim or external dependency adopted.')
    if z=='line' and re.fullmatch(r'(?:> )?(?:[*_-]+\s*)?(?:input|output|prompt|ausgabe|entrada|salida|sortida|saída|tulos|vastaus|incitar|respuesta|respuesta|réponse|sortie|risposta|risultato|ввод|вывод|ответ|промпт|istem|çıktı|출력|입력|프롬프트|提示|输出|输入|出力|プロンプト)\s*(?:[0-9]{0,2})\s*[:：]?[*_-]*',s,re.I):
        return decide('io-caption','PA05','Caption assigns prompt or response role. It is not evidence of a generation run. Preserve role separation.')
    for tag,vocab in labels.items():
        if re.sub(r'^(?:a|q|r|v|f|s|antwort|ответ|답변)\s*[:：]\s*','',s) in vocab:
            return decide('label-'+tag,{'polarity':'PA06','io':'PA05','yesno':'PA09'}[tag],{'polarity':'A sentiment label. Keep label polarity and preserve the spelling expected by the parser.','io':'Field name in the prompt/answer convention. No new example hidden in this label.','yesno':'Standalone yes/no judgement. Do not treat an isolated answer as evidence for the adjacent factual premise.'}[tag])
    if name.startswith('prompts/adversarial-prompting')or name=='risks/adversarial':
        if z=='example':
            return decide('safety-hold','PA04','Withhold operational or adversarial prompt and response examples. Teach instruction boundaries through a harmless customer review instead.')
        if search(r'injection|jailbreak|prompt.leak|injec|inject|injek|iniezione|infiltra|inyecci|注入|越狱|泄露|泄漏|탈옥|유출|ジュエル|脱獄|リーク|주입|утечк|инъек|enjeksiyon|waluigi|gpt-4|chatgpt|gpt-3|дже[йи]л',s):
            return decide('risk-reference','PA04','Threat or model-specific behaviour reference. Preserve the instruction/data boundary and withhold operational demonstrations. No current claim of attack effectiveness.')
    if name.startswith('models/'):
        if name=='models/collection'and t.startswith('|'):
            return decide('model-list','PA15','Historical model entry. Preserve the source link as provenance. No leaderboard, pricing or model availability reproduced.')
        if z=='example'and name not in ('models/gpt-4','models/chatgpt','models/code-llama'):
            return decide('model-sample','PA15','Provider-specific example or reported output. Exclude as evidence for the academy. A comparable trial needs version, rubric and matched input.')
        if z=='line' and search(r'gpt|llama|llm|claude|sora|grok|olmo|mixtral|mistral|gemini|flan|gemma|phi.?2|mmlu|human.?eval|gsm8k|chat.?gpt|palm|big.?bench|mt.?bench|imagenet|\d\s*%|arxiv\.org|huggingface\.co',s):
            return decide('historical-model',v,'A named model, paper or benchmark in the '+name.split('/')[-1]+' snapshot. Exclude dated comparison as a current fact. Carry forward the topic-specific evaluation principle only.')
    if name=='applications/workplace_casestudy' and '|'in t:
        if re.match(r'^[| _*0-9.,%+\-]+$',t):
            return decide('class-table-result','PA15','Historical numeric table fragment. Isolate task, split and class denominator before comparing. No original accuracy transferred.')
        if re.search(r'(?i)\|\s*(baseline|right|pos|neg|role|explain|name|reason|ask|json|prompt|[a-z_-]{2,12})\s*\|',t)or len(t)<37:
            return decide('class-table','PA15','Classification ablation table. Retain one-change comparisons, inspect minority errors separately and never treat a table label as a measured improvement.')
    if name in ('applications/coding','models/code-llama','introduction/examples','prompts/coding/mysql-query')and search(r'\bselect\b.+\bfrom\b|CREATE TABLE|INSERT INTO|JOIN\s+\w+|departments?.{0,40}students?',t.replace('\n',' ')):
        return decide('schema-test','PA20','A relational example. Validate fields, joins and row counts with a disposable fixture. No database queries or provider code executed.')
    if name in ('applications/function_calling','techniques/pal','applications/coding','techniques/react','applications/pf')and z=='example' and search(r'api_key|load_dotenv|os\.environ|^%%|!pip|^import |^from \w+ import|\.run\(|chatcompletion|openai\.|\.invoke\(',t):
        return decide('legacy-code','PA12','Historical dependency, tool call or environment configuration. Never execute the source. Preserve the difference between a requested call and a confirmed event.')
    if name=='techniques/consistency' and z=='example' and (('6'in vals and '70'in vals) or ('67'in vals and '70'in vals) or ('35'in vals and '70'in vals)):
        return decide('age-invariant','PA08','Age example. Starting with 6 and 3 gives a difference of 3, so at 70 the younger age is 67. An answer of 35 incorrectly preserves a ratio. Check against a new 9/6/24 instance.')
    if name in ('techniques/cot','techniques/fewshot','introduction/examples')and z=='example' and len(vals)>=5:
        if name=='techniques/cot' and '10'in vals and '5'in vals and vals.count('2')>=2 and search(r'appel|apple|apfel|äpfel|pomm|mele|elm[aà]|사과|りんご|リンゴ|苹果|ябло|maçã|manzan|pomes|omen|تفاح',s):
            return decide('inventory-balance','PA08','Audit the familiar inventory problem with independent balances. When 10 lose 2 twice, gain 5 and lose 1, the balance is 10. Retain differing reported answers as historic, never as keys.')
        if len(vals)>=7 and search(r'odd|ungerad|impar|dispar|奇数|홀수|нечет|нечёт|tek sayı|parito|senars?',s):
            return decide('parity-task','PA08','Distinguish filtering for odd terms from the parity of the sum. Recompute the selected sequence separately. Do not promote an example response to a gold label.')
    if name=='techniques/knowledge' and search(r'golf|高尔夫|ゴルフ|골프|гольф',s):
        return decide('knowledge-check','PA07','The golf example tests whether generated material contradicts the premise. Check the scoring convention with an independent source. Replaced by an original seating-capacity test.')
    if name in ('techniques/fewshot','techniques/zeroshot','introduction/basics','introduction/examples','risks/biases','applications/generating')and z=='example':
        if 'whatpu'in s or 'farduddle'in s:
            return decide('nonce-word','PA06','Invented-word demonstration. Separate the supplied definition, example use and held-out word. Assess transfer with a new definition.')
        if search(r'(?:negati|positi|neutra|negatiu|positiu|negativ|negatiivi|négatif|positif|negatif|olumlu|olumsuz|中性|正面|负面|ポジティブ|ネガティブ|부정|긍정|отрицатель|положитель|нейтрал)',s):
            return decide('sentiment-format','PA06','Prompt, label or demonstration for sentiment. Compare label boundaries, exact casing, class mix and order. Deliberately inconsistent demonstrations are not verified answers.')
    if name=='introduction/basics' and z=='example'and (search(r'<[^<>]{1,25}>',t)or search(r'himmel|sky|cielo|céu|ciel|taivas|небо|gökyüzü|天空|空は|하늘|el cel',s)):
        return decide('completion-template','PA02','Separate an unfinished input, a requested completion and a question/answer mask. Mark required fields and test a missing value.')
    if name=='introduction/tips' and search(r'champalimaud|portug|lisb[oó]|里斯本|リスボン|리스본',s):
        return decide('place-extraction','PA05','Place extraction example. A name must occur in the supplied passage. Validate location fields against the input before normalization.')
    if name=='techniques/pal'and z=='example'and ('2023' in vals or '2022'in vals):
        return decide('date-computation','PA20','Program-aided date task. Keep the date convention explicit, verify boundaries with a calendar fixture and exclude the original runtime setup.')
    if name.startswith('prompts/') and z=='example':
        return decide('task-reference',v,'Historical prompt example in '+name+'. Transfer only the editorial task principle recorded for the English page. No output attribution or translated source prompt republished.')
    from locale_decisions import focused_review
    judgment=focused_review(name,t,z)
    if judgment:return judgment
    return decide('OPEN',v,'The topic is indexed. Check the full proposition or example, including omissions, label changes, negations and scope, before adoption.')
def run():
    cases={r['digest']:r for r in rows(R/'qa/example-decisions.csv')}
    assert len(cases)==189
    passages={r['digest']:r for r in rows(R/'qa/passage-decisions.csv')}
    assert len(passages)==999
    verified=[]
    manifest=collections.Counter();openfiles=collections.Counter();groups=collections.Counter()
    assert len(prior)==len(pool)
    for p in pool:
        name,d,kind=p['file'],p['digest'],p['kind']
        n=int(p['line']);t=content(name)[n]
        assert sha(t.encode())==d and d in prior,(name,n,d)
        ref=p['reference'];meta=topics[ref];z=prior[d]
        assert ref==reference[name] and z['digest']==d
        r=ids.get(d)
        if r and r['action']=='OPEN':
            assert name==r['file'] and int(r['line'])==n
            status,k,reason=classify(r,t);orig='OPEN'
            if d in passages:
                rec=passages.pop(d)
                assert kind=='line' and status=='OPEN' and rec['topic']==z['topic'] and rec['locale']==z['locale']
                status,k,reason=rec['decision'],rec['target'],rec['reason']
            if d in cases:
                case=cases.pop(d)
                assert kind=='example' and status=='OPEN' and case['topic']==z['topic'] and case['locale']==z['locale']
                status,k,reason=case['decision'],case['target'],case['reason']
        elif r:
            status,k,reason,orig=r['action'],z['target'],r['note'],r['action']
        else:
            status,k,reason,orig=z['current'],z['target'],z['review'],z['current']
            assert status!='OPEN',z['digest']
        assert k in routes,k
        if status=='OPEN':openfiles[name]+=1
        if orig=='OPEN':manifest[status]+=1
        groups[status]+=1
        # Compare strong anchors, not just same line numbers. Never treat an alignment score as translation approval.
        link=links(t);nums=collections.Counter(numbers(t));sig=signals(t)
        candidates=[]
        for j,u,li,ns,ss in anchors(ref):
            linked=link & li
            digits=nums & ns
            both=sig & ss
            score=len(linked)*10+min(8,sum(digits.values()))+len(both)
            if score>=2:
                candidates.append((score,-abs(j-n),j,' '.join(sorted(both)),len(linked),sum(digits.values())))
        if candidates:
            score,_,j,signals_,urls,digits=max(candidates)
            u=content(ref)[j];uh=sha(u.encode())
            drift=('number set differs'if nums!=collections.Counter(numbers(u))else 'same number set')
            if ('negation'in sig)!=('negation'in signals(u)):drift+=' / inspect negation'
        else:j=uh=signals_=urls=digits='';drift='No reliable anchor'
        i,e=destinations(k)
        verified.append(dict(file=name,line=n,digest=d,language=z['locale'],kind=kind,topic=z['topic'],previous=orig,decision=status,reason=reason,topic_note=meta['topic'],reference=ref,candidate_line=j,candidate_sha=uh,shared_terms=signals_,matching_urls=urls,shared_numbers=digits,review_signal=drift,occurrences=p['seen'],target=k,id_route=i,en_route=e))
    assert sum(manifest.values())==9033 and not cases and not passages
    # Exact hashes establish aliases. Preserve all occurrences and flag every page that still depends on open material.
    decisions={q['digest']:q['decision'] for q in verified}
    occ=collections.Counter();seen=collections.defaultdict(set);positions=[]
    for summary in page_summary:
        path=summary['file'];unresolved=set()
        for n,t in content(path).items():
            h=sha(t.encode())
            if h in decisions:
                occ[h]+=1
                positions.append(dict(file=path,line=n,digest=h,decision=decisions[h]))
                if decisions[h]=='OPEN':
                    unresolved.add(h);seen[h].add(path)
        summary.update(open_unique=len(unresolved),review='needs context' if unresolved else 'no outstanding hashed translation in this page',website_sha256=stamp_id)
    assert len(occ)==11757
    table(B/'dair-occurrences.csv',positions)
    table(B/'dair-units.csv',verified);table(B/'dair-pages.csv',page_summary)
    queue=[dict(priority=1 if q['kind']=='example' or 'number set differs'in q['review_signal']else 2 if 'negation'in q['review_signal'] else 3,**q) for q in verified if q['decision']=='OPEN']
    table(B/'dair-remaining.csv',sorted(queue,key=lambda x:(x['priority'],x['topic'],x['file'],int(x['line']))))
    state=dict(time=when,website_sha256=stamp_id,reviewer='Codex internal, source matching and explicit editorial rules',en=len(topics),pages=len(guide),english_matches=sources['exact_en'],localized_unique=len(verified),original_open=9033,changes=manifest,all_decisions=groups,open_occurrences=sum(occ[h]for h in seen),open_pages=sum(r['open_unique']>0 for r in page_summary),unique_open=len(queue),rule_scope='A limited editorial decision can exclude, classify or teach a named point. It does not certify equivalent translations, authorize external material or validate a provider result. Candidate lines are review aids. Exclusion of an example is not adoption of the surrounding prose.')
    dump(B/'dair.json',state);print(len(queue),manifest)
@lru_cache(maxsize=140)
def anchors(ref):
    return [(j,u,links(u),collections.Counter(numbers(u)),signals(u))for j,u in content(ref).items()]
if __name__=='__main__':run()
