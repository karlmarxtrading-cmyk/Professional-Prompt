"""Rejoin file-specific reviews to verified members. Never infer meaning from the existence of a route."""
from common import *
import re,functools
source=Path(sys.argv[1]).resolve()
current=stamp()
review=rows(H/'closure/member-review.csv')
assert len(review)==5560
maps={
 'ANTH':{r['path']:(r,'notebook-review.csv') for r in rows(H/'notebook-review.csv')},
 'SKILL':{r['path']:(r,'skill-reference-review.csv')for r in rows(H/'skill-reference-review.csv')},
}
maps['SKILL'].update({r['definition']:(r,'skill-decisions.csv')for r in rows(H/'skill-decisions.csv')})
cells=collections.defaultdict(list)
for item in rows(H/'notebook-evaluations.csv'):
    cells[item['locator'].split('#')[0]].append(item)
assert sum(map(len,cells.values()))==1078
topics={r['en']:r for r in rows(H/'recovery/topic-review.csv')}
assert len(topics)==134
census=[];hashes={}
rights=rows(E/'final/media-rights.csv')
files=set(r['sha256']for r in rights)
assets={r['sha256']:r['path'] for r in rights}
for rec in review:
    path,corpus=rec['path'],rec['corpus']
    p=(source/corpus/path).resolve()
    assert p.is_relative_to(source) and digest(p)==rec['file_sha256'],path
    h=rec['file_sha256']
    hashes[corpus,path]=h
    decision=rec['status'];why=rec['reason'];proof='closure/member-review.csv#'+rec['row']
    if decision=='OPEN':
        if path in maps.get(corpus,{}):
            r,proof=maps[corpus][path]
            assert h==r['sha256']
            targets=re.findall(r'PA\d\d',r['targets'])
            for key in targets:
                assert all((W/routes[key][l]).is_file()for l in ['id','en'])
            if corpus=='ANTH':
                statements=cells[path]
                raw=get(p)['cells']
                assert len(raw)==len(statements)==int(r['cells'])
                for i,cell in enumerate(raw):
                    entry=next(x for x in statements if x['locator']==path+'#'+str(i))
                    assert entry['sha256']==sha(''.join(cell['source']).encode()) and entry['decision']
                decision='CELL_REVIEW_LINKED'
                why=f"{len(raw)} exact source cells with existing per-cell decisions. Targets {r['targets']}. No execution."
                proof+=' + notebook-evaluations.csv'
            else:
                assert r['decision']
                decision='DEFINITION_REVIEW_LINKED'if 'definition'in r else 'REFERENCE_REVIEW_LINKED'
                why=r['decision']+' / '+r['targets']
        elif corpus=='DAIR' and path in topics:
            topic=topics[path]
            assert topic['sha']==h and topic['topic']
            decision='ENGLISH_TOPIC_REVIEW_LINKED';proof='recovery/topic-review.csv';why=topic['topic']
        elif p.suffix.lower() in ('.woff2','.ttf','.otf','.png','.jpg','.jpeg','.webp','.ico','.gif','.mp3','.mp4','.wav'):
            if h in files:
                decision='REGISTER_LINKED';proof=assets[h]
                why='Exact deployed file reconciled with local rights register. Public release remains withheld.'
            else:
                decision='EXCLUDED_ASSET'
                why='Opaque visual, sound or type asset outside the final register. No new media under the owner freeze. No claim to have assessed embedded teaching material.'
                proof='PRODUCT_OWNER_SCOPE_CHANGE.md'
        elif corpus=='JAGO'and path.startswith('evidence/')and p.suffix.lower() in ('.json','.csv','.pdf','.txt','.md'):
            decision='ARCHIVE_ONLY'
            why='Earlier test or editorial evidence. Keep as historical audit evidence only. Current decisions require site-specific checks.'
            proof='release/baseline.json'
    census.append(dict(corpus=corpus,path=path,sha256=h,previous=rec['status'],disposition=decision,reason=why,proof=proof,website_sha256=current))
table(Y/'source-members.csv',census)
# Each family below was reviewed on the 283 remaining headings, in RC4 ledger order.
families=[
 (3,'Textbook generation and diversity. Evaluate coverage of examples separately.'),
 (8,'Workplace classification and prompt modification trials. Do not infer results from the title.'),
 (11,'Dataset sorting metadata. Exclude from learner copy.'),
 (22,'Positive directions versus prohibitions. Preserve the intended action.'),
 (55,'Historical model and update headings. Retain as dated pointers only, including ambiguous translation in GPT-4 navigation.'),
 (62,'Trust boundaries and disclosure risks. Keep the references out of executable samples.'),
 (70,'Classification and sentiment templates. Compare label sets separately.'),
 (74,'Code generation and diagrams. Test generated programs before use.'),
 (80,'Creative and interdisciplinary writing, originality and evaluation.'),
 (82,'Image prompt categories. No new media.'),
 (84,'Entity extraction. Validate against supplied text.'),
 (87,'Arithmetic task headings. Recompute results separately.'),
 (91,'Open, closed and scientific question answering. Preserve the evidence boundary.'),
 (94,'Reasoning methods. Verify the conclusion independently.'),
 (96,'Explanation and summary. Preserve source facts.'),
 (98,'Hallucination detection and truthfulness. Require traceable sources.'),
 (99,'Reading order metadata.'),
 (104,'Research navigation covering hardware, context length and tools. Do not promote benchmark claims.'),
 (110,'Reasoning, planning and context recall. Separate prompt changes from result claims.'),
 (115,'Retrieval and factual fidelity. Compare evidence spans before adopting a claim.'),
 (116,'Synthetic data practices. Keep generated examples labelled.'),
 (264,'Adversarial prompting taxonomy, risks, simulation and defensive principles. Teach separation of instructions and data. No executable adversarial content transferred.'),
 (269,'Reasoning, tool selection and document chains. Check intermediate outputs.'),
 (271,'Retrieval and headline examples. Keep input evidence attached.'),
 (279,'ReAct focus and long chains. Scope tool permissions independently.'),
 (282,'Reflection. Confirm the result of a revision with a fresh test.'),
 (283,'Zero-shot instructions. Preserve the absence of demonstrations.')]
@functools.lru_cache(maxsize=90)
def lines(name):
 data=(source/'DAIR'/name).read_bytes()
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
diffs=rows(H/'rc4/localized-open.csv')
assert len(diffs)==9414
headings=0; result=[]
for r in diffs:
    n=int(r['line'])
    line=lines(r['file'])[n]
    assert sha(line.encode())==r['digest'] and ('DAIR',r['file']) in hashes
    for lang in ('route','counterpart'):
        assert (W/r[lang].split('#')[0]).is_file()
    reason=r['reason'];status='OPEN'
    if r['kind']=='heading':
        headings+=1
        status='HEADING_REVIEWED'
        reason=next(v for stop,v in families if headings<=stop)
    elif r['kind']=='markup':
        if line.startswith(('![','<Screenshot')):
            status='HELD_MEDIA_POINTER';reason='Illustration reference excluded by the owner freeze. No screen, claim or statistics imported. Underlying evidence not validated.'
        elif line in ('<Bleed>', 'import {','<ContentFileNames','<PromptFiles lang="de" />'):
            status='STRUCTURE_ONLY';reason='MDX layout, import or file-list markup. Omit component syntax.'
        elif '개발 중' in line:
            status='EDITORIAL_NOTICE';reason='Korean page under development notice. Exclude upstream publication status.'
    result.append(dict(file=r['file'],line=n,digest=r['digest'],locale=r['locale'],topic=r['topic'],type=r['kind'],action=status,note=reason,reference=r['reference'],id_route=r['route'],en_route=r['counterpart'],website_sha256=current))
assert headings==283 and len(census)==5560
table(Y/'locale-reconciliation.csv',result)
report=dict(utc=now(),website_sha256=current,files=len(census),previous_open=3170,current_file_decisions=collections.Counter(r['disposition']for r in census),localized=collections.Counter(r['action']for r in result),limits='Reconciliation is scoped to file roles and explicit review records. Exclusions and headings do not certify body text, legal permission or translation parity. Continue with open rows and untranslated examples.')
dump(Y/'source-proof.json',report);print(report)
