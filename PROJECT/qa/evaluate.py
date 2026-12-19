"""Verify assertions in result payloads. An exit status alone never grants a gate."""
from common import *
import re,statistics
version=stamp()
f=E/'final'
tests=[];by_gate=collections.defaultdict(list)
def check(path,description,count):
    assert path.is_file() and count>0,(path,description,count)
    tests.append(dict(website_sha256=version,artifact=str(path.relative_to(R).as_posix()),check=description,measured=count,artifact_sha256=digest(path)))
def results(path):
    doc=get(path)
    if isinstance(doc,dict):
        assert not (doc.get('errors') or doc.get('external_requests') or doc.get('external') or doc.get('normal_console_errors')),(path,str(doc.get('errors'))[:300])
        assert doc.get('website_sha256',version)==version,path
    return doc
static=results(E/'static-results.json')
assert static['html_pages']==1772
for k,items in static['results'].items():
    assert all(x['pass']for x in items)
    by_gate[k].append('evidence/static-results.json')
check(E/'static-results.json','Complete local documents, IDs and fragments',static['html_pages'])
for stem in ('axe','contrast-zoom','engines','layout','copy-integrity','journeys','interaction','performance'):
    path=E/'browser'/(stem+'.json');obj=results(path)
    for c in obj['checks']:
        assert c['pass'],(stem,c['case'])
        by_gate[c['gate']].append(path.relative_to(R).as_posix())
    check(path,'Browser assertions',len(obj['checks']))
perf=results(E/'browser/performance.json')['measurements']['runs']
assert len(perf)==3 and all(r['transfer']<=600000 for r in perf) and statistics.median(r['lcp']for r in perf)<=2500 and statistics.median(r['cls']for r in perf)<=.1
for n in ['extras','journeys','labs','demos','copy']:
    path=f/'browser'/f'{n}.json';j=results(path)
    assert all(x['passed'] for x in j['checks']),n
    check(path,n,len(j['checks']))
for n,expected in [('legacy-models',13),('projects',20)]:
    path=f/'tests'/f'{n}.json';j=results(path)
    assert len(j)==expected and all(r['pass'] if n=='legacy-models'else r['passed'] for r in (j if isinstance(j,list)else j.values()))
    check(path,n,len(j))
for n,count in [('final-review',6),('rc4',8)]:
    path=f/n/'normal-playback.json';clips=results(path)['checks']
    assert len(clips)==count and all(x['result']['ended'] and x['result']['frames']==x['full_decode']and not x['result']['dropped']and not x['result']['error']and x['result']['rate']==1 for x in clips)
    check(path,'Full playback at normal speed, no reported dropped frames in retest',count)
for n,key,need in [('rc4/accessibility','checks',58),('curated-browser/video','playback',74),('curated-browser/pages','checks',484),('curated-browser/replay','playback',24),('closure/portfolio-qa','seen',310),('teaching/results','checks',160),('learners/results','tests',168),('parity/keyboard','states',324),('parity/touch','states',51),('recovery/accessible','checks',18),('recovery/decisions','opened',72),('parity/actions','checks',170)]:
    path=f/(n+'.json')
    j=results(path)
    assert len(j[key])>=need,(path,key,len(j[key]),need)
    check(path,key,len(j[key]))
states=results(f/'parity/keyboard.json')['states']
assert all(x['count']==x['reached'] and not x['unseen']and not x['unconfirmed']for x in states)
assert all(x['ok']for x in results(f/'parity/touch.json')['states'])
assert all(x['passed']and not any('.mp4'in url for url in x['initial'])for x in results(f/'performance/requests.json'))
assert len(results(f/'rc4/orders.json')['current'])==3
rights=results(f/'recovery/release-rights.json')
assert rights['items']==rights['resolved_local_evidence']==902
for name,key,need in [('readability','checks',210),('interactions','log',80),('journeys','visited',348),('visual','pairs',28),('environment','ax',16),('engines','checks',36)]:
    path=Y/(name+'.json');data=results(path)
    assert len(data[key])==need
    check(path,key,len(data[key]))
assert len(results(Y/'interactions.json')['clipboard_downloads'])==96
assert results(Y/'readability.json')['counts']['axe']==84
assert len(results(Y/'performance-after.json')['runs'])==18
assert sum(len(t['runs'])for t in results(Y/'performance-before.json')['runs'])==36
assert len(results(Y/'integrity.json')['scripts'])==13
assert len(rows(R/'MEDIA_RIGHTS_REGISTER.csv'))==902
assert len(rows(Y/'rc4-evidence.csv'))==1701
assert results(Y/'source-proof.json')['files']==5560
assert all(r['id'] for r in rows(Y/'course.csv')) and len(rows(Y/'course.csv'))==42
# Contract-based observations. A prompt pair and an ordinary example have different provenance.
matches=[]
for rec in rows(f/'rc4/work-orders.csv'):
    if rec['status']!='MATCH_LOCAL':continue
    if not rec['route_id']:
        reference=next(x for x in get(H/'case-results.json') if x['case_id']==rec['id'])
        key=rec['module_or_primary']
        assert rec['asset']=='case-results.json#'+rec['id'] and key==reference['primary_work_order']
        assert key.startswith(('IMG','VC')) and key in routes
        rec['route_id']=routes[key]['id'];rec['route_en']=routes[key]['en']
        rec['asset']='evidence/rc4/evidence/final/'+rec['asset']
    elif rec['id'].startswith('CMP'):
        rec['asset']='evidence/final/'+rec['asset']
    for loc in ['route_id','route_en']:
        href,_,fragment=rec[loc].partition('#')
        assert (W/href).is_file()
        if fragment:assert 'id="'+fragment+'"' in read(W/href)
    assert rec['reason']
    matches.append(rec)
assert len(matches)==159 and len(set(x['id'] for x in matches))==159
table(Y/'retained-work-orders.csv',matches)
table(Y/'verified-results.csv',tests)
dump(Y/'direct-checks.json',{k:sorted(set(v))for k,v in by_gate.items()})
print('Assertions and evidence checked',len(tests),'work orders',len(matches))
