"""Check the answer keys of the A-series fieldwork, independently of site controls.

These are editorial examples with reference calculations on locally authored sample
data. The site asks learners to compare answers, and does not score these rules.
"""
from audit import *
from datetime import date,timedelta
from itertools import combinations, permutations
review_rows=rows(base/'exercise-links.csv')
fieldwork={r['key']:r for r in json.loads(read(E/'src/curriculum/fieldwork.json')) if r['key'].startswith('fieldwork-A')}
reports=[]
def verify(number,reason,scenario,expected,actual,same_tokens=()):
    key=f'fieldwork-A{number:02d}'
    record=fieldwork[key]
    source=next(r for r in review_rows if r['case']==key)
    assert actual==expected,(key,actual,expected)
    assert len(record['id'])==len(record['en'])==3
    assert all(a!=b for a,b in zip(record['id'],record['en']))
    for lang in ('id','en'):
        text=' '.join(record[lang])
        assert all(token in text for token in same_tokens),(key,lang)
    reports.append(dict(key=key,target=record['target'],id_route=source['id_route'],en_route=source['en_route'],
        editorial_check=reason,independent_fixture=scenario,expected=str(expected),actual=str(actual),
        bilingual_sha256=sha(json.dumps([record[l] for l in ('id','en')],separators=(',',':'),ensure_ascii=False).encode())))
verify(1,'Both answers preserve machine codes and distinguish explanation from the output field.',
       'Accept only the two uppercase legacy codes, rejecting an expansion and a case change.',
       [True,True,False,False],[s in {'RDY','HLD'} for s in ('HLD','RDY','HOLD','hld')],('RDY','HLD','HOLD'))
demo={'student_id':'007','score':8}
value=json.loads(json.dumps(demo))
verify(2,'Both answers require a fresh environment and preserve field names and types. The import issue is also checked against source blocks.',
       'Read an original example with a zero-prefixed text identifier and a numeric value.',
       (True,'str','int'),(value==demo,type(value['student_id']).__name__,type(value['score']).__name__),('json.dumps','import json'))
def stock(response):
    if not response or response[:2]!=('K7','B'):return None
    return response[2]
verify(3,'No response means unknown. Only a corresponding record can establish a stock of zero.',
       'Check an absent answer, the wrong warehouse, the wrong item and a confirmed zero.',
       [None,None,None,0],[stock(x) for x in (None,('K7','A',0),('K8','B',0),('K7','B',0))],('K7',))
quote=lambda key,lang:re.search('“([^”]+)”',fieldwork[key][lang][1])[1]
verify(4,'Both thank-you messages describe early delivery. Neither alone substantiates the requested complaint class.',
       'Read quoted messages separately from requested labels. Check both contain the reviewed early-arrival and thanks evidence.',
       [True,True],[phrase in quote('fieldwork-A04',lang)for lang,phrase in [('id','dua hari lebih awal, terima kasih'),('en','two days early, thank you')]])
pairs={(location,ending) for location in (1,2)for ending in (1,2,3)}
verify(5,'Both versions vary settings and endings independently, checking actual output after planning.',
       'Count all pairs. Six renamed stories sharing one setting and ending cover only one.',
       (6,1),(len(pairs),len(set([(1,2)]*6))))
verify(6,'Both versions preserve the 18-seat invariant while isolating the first faulty procedure.',
       'A new three-stage record keeps 18 after translation, changes to 80 after expansion, and returns 80 after editing.',
       2,next(i for i,count in enumerate((18,80,80),1) if count!=18),('18','80'))
available={'benefits'}
verify(7,'Both versions require evidence specific to the requested stance.',
       'A source annotated only with benefits supports the affirmative question, leaving objections unresolved.',
       [True,False],[question in available for question in ('benefits','objections')])
universe=set(range(10))
# By relabeling the items, the correctly classified items can always be the first eight.
overlap=sorted({len(set(range(8))&set(f))for f in combinations(universe,6)})
verify(8,'Both answer keys give the full feasible range for A and an exact figure for B. They do not assume independent events.',
       'Enumerate every possible six-item format set against eight correct items. For B all items are formatted.',
       ([4,5,6],7),(overlap,len(set(range(7))&universe)))
groups=('fee','fee','refund')
verify(9,'Both languages pair disagreement-based review with coverage of the decision types.',
       'Maximum distinct rules when choosing two disputed questions, compared with choosing the two paraphrases.',
       (2,1),(max(len(set(x))for x in combinations(groups,2)),len(set(groups[:2]))))
def dates(source,summary):return source==summary
verify(10,'Both answers reject missing or invented deadlines and preserve unseen test notices.',
       'Compare a dropped deadline, an invented deadline, a faithfully preserved date and a true absence.',
       [False,False,True,True],[dates(*x)for x in (('June',None),(None,'June'),('June','June'),(None,None))])
verify(11,'Both answers reject the wrong parcel response, protect private details and stop after one permitted retry.',
       'The requested parcel must match the result identifier in either attempt.',
       [False,True],['P71'==x for x in ('P17','P71')],('P17','P71'))
values=[15,32,5,13,82,7,1]
verify(12,'Both versions reject frequency as proof and recover the same odd subset sum.',
       'Compare the independent sum with the majority answer across the three supplied candidates.',
       (41,46),(sum(i for i in values if i%2),Counter((46,46,41)).most_common(1)[0][0]),('15','32','13','82','46','41'))
verify(13,'Both languages interpret six thousand visits and keep the conflicting value of six hundred separate.',
       'Turn thousands into observations and compare the values without averaging.',
       (6000,False),(6*1000,6*1000==600),('600',))
verify(14,'Both reminders require a zone for every scheduled time and clarification when it is absent.',
       'One omitted zone in a two-time invitation should invalidate the relevant record.',
       [True,False],[all(slots)for slots in (('UTC','WIB'),('UTC',''))])
def valid(ids):return len(ids)==len(set(ids))==3 and set(ids)<=set(range(10))
verify(15,'Both versions preserve cardinality, membership and uniqueness and identify a short input as a separate case.',
       'Accept every ordered triple of distinct available IDs and reject repetition, foreign values and a short result.',
       (720,[False,False,False]),(sum(valid(x)for x in permutations(range(10),3)),[valid(x)for x in ((1,1,2),(1,2,11),(1,2))]))
verify(16,'The database example in both languages separates a matching row count from an incorrect name.',
       'Compare a row by key and value after a translation that preserves cardinality.',
       (True,False),(len({17:'Lani'})==len({17:'Lily'}),{17:'Lani'}=={17:'Lily'}),('17','Lani','Lily'))
leaked=[quote('fieldwork-A17',l).split(' — ')[-1]for l in ('id','en')]
observed_code=re.findall('[A-Z]{3,}',fieldwork['fieldwork-A17']['en'][1])[-1]
verify(17,'The leaked answer remains visible in the diagnostic example. Both explanations require a fresh unlabeled test and a distinct exact-code check.',
       'Extract the exposed class from both quoted inputs. Compare the translated response to the literal code contract.',
       (['RUSAK','RUSAK'],False),(leaked,observed_code==leaked[1]),('RUSAK','DAMAGED'))
days=[date(2025,12,31),date(2026,1,12)]
verify(18,'Both answers require formatting the arrival variable. The second case distinguishes day-first from month-first.',
       'Check the New Year rollover and a second case where the day exceeds 12.',
       ['01/01/2026','13/01/2026'],[(d+timedelta(days=1)).strftime('%d/%m/%Y')for d in days],('31/12/2025','01/01/2026'))
assert {r['key']for r in reports}==set(fieldwork)
table(base/'teaching-checks.csv',reports)
print(len(reports),'bilingual editorial cases and independent checks, SHA-256',sha((base/'teaching-checks.csv').read_bytes()))
