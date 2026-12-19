"""Read-only source and rendered-output validation. No external requests or imports of project code.
Checks are independent of the site's browser tests and validate only the review subset.
"""
from audit import *
import html
from datetime import date,timedelta
from math import isclose
from itertools import combinations
def require(test,context):
    if not test:raise AssertionError(context)
def keyed(records):
    records=list(records)
    by={r['digest']:r for r in records}
    require(len(by)==len(records),'repeated digest')
    return by
queue=keyed(todo)
decided=keyed(rows(base/'review.csv'))
alignment=keyed(rows(base/'alignment.csv'))
require(set(queue)==set(decided)==set(alignment),'missing or extra digest')
require(sha((B/'dair-remaining.csv').read_bytes())=='9d11469597f8148767621ecb20b37c99699377bc54557d9d3ab24a0a0b0ee288','review queue changed')
require(sha((B/'members.csv').read_bytes())=='1372caf76d31867f042b779ab1e55e170b4ff3dacffe8162dc3b7a75e2017bcb','source inventory changed')
routes=json.loads(read(W/'data/routes.json'))
published={entry['key']:entry for entry in json.loads(read(E/'src/curriculum/fieldwork.json')) if entry['key'].startswith('fieldwork-A')}
assigned={d:case['key'] for case in published.values() for d in case['refs']}
require(set(assigned)<=set(queue),'unknown source for an A-series exercise')
require(len(assigned)==sum(len(c['refs'])for c in published.values()),'reference reused across exercises')
anchor_entries={}
for raw in read(base/'anchor_rules.txt').splitlines():
    chapter,choices=raw.split('|')
    for i,token in enumerate(choices.split()):
        anchor_entries[f'{chapter}.{i}']=token
require(set(anchor_entries)=={r['classification_id'] for r in alignment.values()},'incomplete anchor map')
@lru_cache(maxsize=None)
def page(relative):
    path=(W/relative).resolve()
    require(path.is_relative_to(W.resolve()),relative)
    return read(path)
@lru_cache(maxsize=None)
def rendered(token,locale):
    route=('en/'if locale=='en'else '')+'methods/index.html'
    expected=None
    if token.startswith('A'):
        key='fieldwork-'+token
        case=published[key]
        route=routes[case['target']][locale]
        expected=case[locale]
        mark=f'<details id="{key}"'
        end='</details></details>'
        kind='exercise'
    elif token.startswith('K'):
        key='check-PA'+token[1:]
        mark=f'<section class="fold" id="{key}"'
        end='</section>'
        kind='checkpoint'
    elif token.startswith('N'):
        key='PA'+token[1:]
        mark=f'<section id="{key}"'
        end='</section>'
        kind='module note'
    elif token.isdecimal():
        key='choice-'+token
        mark=f'<article class="jp-choice"'
        end='</article>'
        kind='method'
    else:
        raise AssertionError(token)
    body=page(route)
    require(body.count(f' id="{key}"')==1,(route,key,'anchor'))
    at=body.index(f' id="{key}"')
    start=body.rfind(mark,0,at+len(key)+70)
    require(start>=0,(route,key,'start'))
    stop=body.index(end,at)+len(end)
    segment=body[start:stop]
    if expected:
        quoted=[html.escape(s) for s in expected]
        require('<summary>'+quoted[0]+'</summary>'in segment,(route,key,'title'))
        require(all('<p>'+z+'</p>'in segment for z in quoted[1:]),(route,key,'question/answer'))
        require(f"<bdi>{html.escape(case['credit'])}</bdi>"in segment,(route,key,'attribution'))
        require(case['credit'].startswith('DAIR.AI'),(route,key,'credit'))
    else:
        require('<p>'in segment and len(segment)>100,(route,key,'content'))
    return (route+'#'+key,kind,sha(segment.encode()))
def locate(token):
    left,kind,idh=rendered(token,'id')
    right,kind_en,enh=rendered(token,'en')
    require(kind==kind_en and idh!=enh,(token,'unpaired or identical text'))
    return dict(anchor_kind=kind,id_route=left,en_route=right,id_excerpt_hash=idh,en_excerpt_hash=enh)
support=[]
bindings=[]
for dig,source in queue.items():
    row=decided[dig];certificate=alignment[dig]
    require(all(row[k]==source[k] for k in ('file','line','reference')),('locator',dig))
    require(all(str(v).strip() for v in row.values()),('field',dig))
    require(row['decision'] in ('existing','integrated','duplicate','technical','irrelevant','restricted'),('decision',dig))
    require(source['language']==certificate['language'] and source['topic']==certificate['topic'],('metadata',dig))
    require(certificate['source_sha256']==frozen[source['file']] and certificate['english_sha256']==frozen[source['reference']],('hash',dig))
    content=lines(source['reference'])
    numbers=[] if row['english_line']=='no-equivalent' else [int(n) for n in row['english_line'].split(',')]
    require(all(0<n<len(content) and content[n] for n in numbers),('missing English context',dig))
    require(certificate['english_span_hashes']==' '.join(sha(content[n].encode()) for n in numbers),('span hashes',dig))
    identical=source['s'] in content
    require((row['decision']=='duplicate')==identical,('exact overlap',dig))
    if identical:
        require(len(numbers)==1 and content[numbers[0]]==source['s'],('duplicate locator',dig))
    key=certificate['classification_id']
    token=anchor_entries[key]
    require((token!='-')==(row['decision'] in ('integrated','existing')),('inconsistent skill mapping',dig))
    if dig in assigned:
        case=published[assigned[dig]]
        require(certificate['related_exercise']==case['en'][0],('wrong exercise',dig))
        if row['decision']=='integrated':
            require(row['target']==case['target'],('wrong teaching page',dig))
            token=assigned[dig].split('-')[1]
        else:
            require(row['concept']=='ScienceQA comparison' and row['decision']=='irrelevant',('excluded score',dig))
        bindings.append(dict(digest=dig,disposition=row['decision'],case=assigned[dig],**locate(assigned[dig].split('-')[1])))
    else:
        require(row['decision']!='integrated' and certificate['related_exercise']=='',('unsupported integration',dig))
    for locale in ('id','en'):
        module=routes[row['target']][locale]
        require('<h1' in page(module),('target',module))
    if token!='-':
        support.append(dict(digest=dig,group=key,decision=row['decision'],module=row['target'],**locate(token)))
require(len(support)==sum(r['decision']in ('existing','integrated')for r in decided.values()),'support')
require(set(r['case']for r in bindings)==set(published),'missing case')
table(base/'support.csv',support)
table(base/'exercise-links.csv',bindings)
summary=dict(method='Private editorial audit of DAIR applications, introduction and techniques. Exact-line, reference, cross-language and static instructional links only.',
 reviewed_digests=len(decided),reviewed_files=len({r['file']for r in queue.values()}),
 source_languages=dict(Counter(r['language']for r in queue.values())),
 source_topics=len(topics),english_documents=len({r['reference']for r in queue.values()}),
 decisions=dict(Counter(r['decision']for r in decided.values())),
 groups=len(anchor_entries),existing_or_integrated_with_paired_skill=len(support),
 english_source_anchors=sum(r['english_line']!='no-equivalent' for r in decided.values()),
 localized_without_english_counterpart=sum(r['english_line']=='no-equivalent'for r in decided.values()),
 exercise_count=len(published),exercise_reference_count=len(bindings),
 rendered_case_language_pairs=len(published),rendered_field_checks=6*len(published),
 unique_skill_pairs=len({s['id_route']for s in support}),
 files={f:sha((base/f).read_bytes()) for f in ('review.csv','alignment.csv','support.csv','exercise-links.csv')},
 scope='Teaching links point to a transferable skill or the exact added exercise. They do not claim the full source text appears on that page. Browser behaviour, accessibility, rights, publication and human sign-off are outside this test.')
dump(base/'static-check.json',summary)
print(json.dumps(summary,indent=2))
