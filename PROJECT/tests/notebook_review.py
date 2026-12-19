"""Review mapping for the supplied 41 notebooks. Never execute a cell or import notebook helpers."""
from validate import *
import ast
root=P(sys.argv[1])/'ANTH'
book=rows(E/'notebooks.csv')
pages=get(W/'data/routes.json')
# Reviewed curriculum spans keyed to the first-party sequence. Index is zero based.
spans={
'00':[(0,5,'Provider setup, packages, key storage and notebook order. Exclude executable setup and credentials.'),
(6,7,'Model, temperature and client defaults. Replace live calls with transparent local capture metadata.'),
(8,10,'Minimal smoke example and persistent variables. Demonstrate a fresh context for each replay instead.')],
'01':[(0,1,'Chapter navigation and SDK helper. Exclude installation.'),
(2,6,'Message structure, task and simple question. Use invitation and minutes to test explicit output structure.'),
(7,11,'Malformed messages and role order are provider-specific historical failures. No universal current API requirement.'),
(12,14,'System-level constraints and their limits. Compare local fixed system text against the varying user message.'),
(15,19,'Counting exercise and grader. Replace with explicit observable constraints and delayed feedback.'),
(20,23,'Role or tone exercise with hint. Separate the instruction from the person supplying example content.'),
(24,31,'Navigation or playground repeats earlier examples and adds no distinct assessment.')],
'02':[(0,1,'Setup and navigation only.'),(2,6,'Remove an unwanted introduction. Check count and direct result on the invitation.'),
(7,11,'Selection criteria for a subjective superlative. Explicit choice does not establish factual certainty.'),
(12,16,'Language constraints and delayed hints. Preserve language independently of output formatting.'),
(17,20,'Single choice with strict shape. Test delimiter count and reject extra commentary.'),
(21,24,'Length-based exercise. Keep the measurable constraint and avoid awarding quality for length alone.'),
(25,30,'Playground duplicate or navigation.')],
'03':[(0,1,'Setup.'),(2,6,'Role changes tone. Compare an editor role with a purported decision maker.'),
(7,11,'Logic persona and priming. Check evidence independently before accepting the conclusion.'),
(12,16,'Correction exercise and hint. Use a verification question instead of granting authority.'),
(17,22,'Practice duplicate or navigation.')],
'04':[(0,1,'Setup.'),(2,5,'Separate fixed instructions from variable data. Test literal replacement.'),
(6,10,'Quoted email ambiguity. Compare raw and encoded boundaries without giving data operational authority.'),
(11,15,'Multiple sentences with ambiguous edges. Test a control-like sentence inside the data.'),
(16,20,'Variable template exercise. Insert literal material without executing it.'),
(21,28,'Noisy input with and without delimiters. Evaluate classification independently of prompt formatting.'),
(29,35,'Playground duplicates or navigation.')],
'05':[(0,1,'Setup.'),(2,6,'Constrained response, extraction and prefill. Treat prefill as historical provider behaviour.'),
(7,11,'JSON, multiple input tags and stop markers. Verify types after parsing instead of trusting visual shape.'),
(12,16,'Forced choice with constrained output. Confirm exact output separately from truth.'),
(17,24,'Multiple isolated outputs and inputs. Check key count and reject arrays when a scalar is required.'),
(25,30,'Playground repeats and navigation.')],
'06':[(0,1,'Setup.'),(2,8,'Ambiguity, polarity order and intermediate checks. Use inspectable evidence and reversed order.'),
(9,13,'Constraint decomposition. Use a public inverse calculation, never require private reasoning.'),
(14,20,'Multi-item classification and grader. Verify against fixed labelled examples.'),
(21,24,'Classification and formatting are distinct checks. Provide feedback on both.'),
(25,31,'Playground or navigation.')],
'07':[(0,1,'Setup.'),(2,6,'Demonstrate style through examples. Check transfer on a new input.'),
(7,9,'Few-shot format and prefill. Compare a new input under matched settings.'),
(10,16,'Classification by demonstration. LABP04 tests an ambiguous utterance both without and with examples.'),
(17,21,'Playground or navigation.')],
'08':[(0,1,'Setup.'),(2,6,'Unknown fact and abstention. Distinguish absence of evidence from a negative fact.'),
(7,11,'Distractor in a long record, extract supporting spans, separate sampling settings from accuracy. Do not republish embedded material.'),
(12,16,'Date-sensitive question. Reject unstated answers and mark missing data.'),
(17,20,'Missing time interval in a comparison. Require date and denominator before calculating.'),
(21,26,'Playground or navigation.')],
'09':[(0,2,'Combine role, evidence, input, task and verification. Remove irrelevant details.'),
(3,6,'Variable groups and role constraints for coaching. Use classroom writing task.'),
(7,11,'Domain-specific templates. Preserve structure without adopting sector advice.'),
(12,16,'High-stakes exercise and feedback. Avoid reusing unverified financial advice.'),
(17,20,'Coding assistant task with scoped substitution and a delayed solution. Use an isolated demo.'),
(21,25,'Conclusion or composite playground. Audit role, scope and deliverables.')],
'10.1':[(0,2,'Pass outputs between turns only if their contract is valid.'),
(3,10,'Repeated list critique can introduce new defects. Compare outputs and retest the original constraints.'),
(11,14,'Narrative revision needs a measurable criterion. Specify the change for the second pass.'),
(15,18,'Extract then transform a list. Use a state field with explicit intermediate validation.'),
(19,28,'Practice repeats and navigation.')],
'10.2':[(0,5,'Propose, authorize and evaluate tool requests. Exclude historical interface assumptions.'),
(6,9,'Tool definitions and structured parameters. Scope a local read-only exercise.'),
(10,15,'Calculator arguments and boundaries. Validate inputs instead of executing strings.'),
(16,19,'Result handoff to the next step. Require a verified result before proceeding.'),
(20,22,'No-tool control case. Do not perform unrelated operations.'),
(23,32,'Database fixture contrasts read and write capabilities. Replace side effects with a permission decision.'),
(33,44,'Solution, navigation and playground. Never run helper code.')],
'10.3':[(0,0,'Retrieval pointer only. Teach local ranking and verifiable coverage without a live service.')]
}
lessons={'00':('PA01','LABP01'),'01':('PA02','LABP01'),'02':('PA01','LABP01'),'03':('PA03','LABP01'),'04':('PA04','LABP02'),'05':('PA05','LABP03'),'06':('PA08','LABP05'),'07':('PA06','LABP04'),'08':('PA07','LABP05'),'09':('PA10','LABP10'),'10.1':('PA11','LABP06'),'10.2':('PA12','LABP07'),'10.3':('PA13','LABP08'),'10.4':('PA13','LABP08'),'emp':('PA15','LABP10')}
def chapter(p):
 p=P(p)
 if 'Empirical' in p.name:return 'emp'
 return p.name[:4].replace('_','.') if p.name.startswith('10') else p.name[:2]
def decision(p,i,c,raw):
 if c=='emp':
  if i==0:return 'Three evaluation modes. Keep evaluator, decision and measured artifact separate.'
  if i==1:return 'Sentiment test with known labels. Separate exact label success from explanatory quality.'
  if i==2 or i in [3,4] and '/anthropic/' in p:return 'Version-specific Bedrock setup. No import, region assumption or network request.'
  return 'Empirical benchmark. Preserve target labels, grade definition and error denominator. No live evaluator.' if i<=5 else 'Different evaluation roles. Check a human rubric separately from model preference. Do not infer truth from a self-rating.'
 if c=='10.4':return 'Retrieval pointer only. Teach local retrieval and evidence ranking.'
 if '/Anthropic 1P/' in p:
  return next(t for a,b,t in spans[c] if a<=i<=b)
 if 'hint' in raw.lower() and len(raw)<155:return 'Hint accessor variant. Use delayed first-party feedback. No imports.'
 if 'warning' in raw.lower() or 'incorrect formatting' in raw.lower() or 'alternation' in raw.lower():return 'Expected failure in a specific SDK message format. Do not present as current provider behaviour.'
 if c=='00':return 'Environment, packages, restart, region or SDK smoke variant. Exclude live dependencies and external state.'
 if 'response[0]' in raw:return 'Invalid request fixture for one transport. Keep as failure concept only.'
 if 'api' in raw.lower() and i==2:return 'Legacy API comparison. No dependency on live provider behaviour.'
 return 'SDK or request wrapper difference. General objective is unchanged. Do not run embedded code.'
cache={};canon={};review=[];entries=[];evaluation={};count=collections.Counter();codehash={}
for r in book:
 p=r['path'];d=cache.setdefault(p,get(root/p)) if p not in cache else cache[p]
 i=int(r['cell']);cell=d['cells'][i];raw=''.join(cell['source']);c=chapter(p)
 identifier=p+'#'+str(i);h=sha(raw.encode());assert h==r['sha256']
 first=canon.setdefault(h,identifier);assert (r['alias'] or identifier)==first
 if first==identifier:evaluation[h]=decision(p,i,c,raw)
 assert evaluation[h]
 # Keep a distinct contextual destination for identical helper or example text in a different chapter.
 dest,lab=lessons[c]
 if c=='08' and i>=12:dest='PA09'
 if c=='06' and 14<=i<=24:dest='PA06';lab='LABP04'
 if c=='09' and 17<=i<=20:dest='PA19';lab='LABP13'
 if c=='emp' and 'sentiment' in raw.lower():dest='PA06';lab='LABP04'
 if c=='emp' and 'fact-check' in raw.lower():dest='PA07';lab='LABP05'
 if c=='emp' and 'essay' in raw.lower():dest='PA15';lab='LABP10'
 if c=='emp' and 'tone' in raw.lower():dest='PA03';lab='LABP01'
 assert all((W/pages[t][lang]).is_file() for t in (dest,lab) for lang in ('id','en'))
 marker=' | '.join(dict.fromkeys(re.findall(r'(?i)\b(?:PREFILL|SYSTEM_PROMPT|PROMPT|grade_exercise|get_completion|hint|solution|API_KEY|AWS_REGION|MODEL_NAME|temperature|xml|json|tools?|boto3|anthropicbedrock|sentiment|essay|summary|fact.check|tone)\b',raw)))[:160]
 if c=='emp' and i>4:
  if 'essay' in raw.lower():detail='Open response. Human assessment needs anchors and inter-reviewer agreement.'
  elif 'fact' in raw.lower():detail='Fact grading. Demand source evidence outside the judging model.'
  elif 'tone' in raw.lower():detail='Tone grading. Compare human examples under a shared rubric.'
  elif 'summar' in raw.lower():detail='Summary grading. Check omission and unsupported additions against source.'
  else:detail=evaluation[h]
 else:detail=evaluation[h]
 count[p]+=1
 review.append(dict(locator=identifier,kind=cell['cell_type'],bytes=len(raw.encode()),sha256=h,canonical=first,exact_alias=int(first!=identifier),variant=p.split('/')[-2],markers=marker,decision=detail,target=dest,lab=lab,license=r['licence'],scope='Concept or assessment pattern only. No original cell, output or model claim published.',reviewed=now,reviewer='Codex, contextual review and static analysis'))
for p,v in cache.items():
 assert len(v['cells'])==count[p]
 subset=[r for r in review if r['locator'].startswith(p+'#')]
 entries.append(dict(path=p,sha256=digest(root/p),license_scope=subset[0]['license'],cells=count[p],exact_aliases=sum(r['exact_alias'] for r in subset),targets=' '.join(sorted({r['target'] for r in subset})),code_cells=sum(x['cell_type']=='code' for x in v['cells']),source_actions='None. Parsed JSON only.'))
assert len(canon)==316 and len(entries)==41 and len(review)==1078
table(E/'notebook-evaluations.csv',review);table(E/'notebook-review.csv',entries)
dump(E/'notebook-review.json',dict(notebooks=len(entries),cells=len(review),unique_source_hashes=len(canon),provider_paths=collections.Counter(r['variant'] for r in review),exact_aliases=len(review)-len(canon),method='Reviewed lesson spans, exercises, solutions, evaluation roles and SDK differences by source locator. Exact cell source SHA, not output or execution order, defines alias. Full text scanned programmatically. Editorial decisions made from chapter context, cell excerpts and static signals. No blanket license claim, verbatim migration or notebook execution.',date=now,bedrock_license_sha256=digest(next(root.rglob('AmazonBedrock/LICENSE')))))
print(len(review),len(canon),len(entries))
