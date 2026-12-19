"""Bind the additional evidence to the release and check cross-file invariants. Verify all intermediate queues, then check authored dispositions."""
from common import *
from checkpoints import checkpoints
B=E/'revision'
v=stamp();logs=[]
def receipt(name,key='website_sha256'):
    data=get(B/(name+'.json'));assert data[key]==v,name
    assert not data.get('errors'),name
    return data
def checked(filename,count,what):
    assert count>0
    path=(B/filename).resolve()
    logs.append(dict(path=path.relative_to(R).as_posix(),sha256=digest(path),website_sha256=v,count=count,test=what))
X=E/'release7';J=E/'release8'
F=E/'final'
def fresh(p,key='website_sha256'):
    r=get(p)
    assert r[key]==v and not r.get('errors'),p
    return r
def main():
    assert not sys.flags.optimize
    old=fresh(J/'nonreg.json')
    assert old['files']==3180 and old['media_unchanged']==902 and old['media_mp4']==90
    assert old['public_originals']==443 and old['private_original']=='GM099'
    assert old['preserved_ids']==27600 and not old['other_language_anchors'] and old['retained_exercise_pages']==56
    assert old['validated_toggles']=={'id':886,'en':886}
    assert len(rows(F/'translation-review.csv'))==1772
    checked('../release8/nonreg.json',3180,'Original package, anchors, routes, text and controlled patches')
    atlas=fresh(J/'atlas.json')
    assert atlas['baseline']==old['before'] and len(atlas['samples'])==48
    assert all(t['metrics']['exercises']==21 and t['metrics']['choices']==36 for t in atlas['samples'])
    assert all(t['startup']==0 and t['after']==0 for t in atlas['probe'])
    checked('../release8/atlas.json',48,'Atlas cold plus repeat visits, alternating original ZIP build and current site')

    arch=receipt('archives')
    assert len(arch['archives'])==6 and sum(t['crc_and_hash'] for t in arch['archives'])==5560
    checked('archives.json',5560,'Original archive members, CRC and SHA-256')
    source=receipt('members');guide=receipt('dair')
    spans=receipt('spans','site')
    assert spans['files']==5560 and spans['units']==97140
    with (B/'spans-verified.csv').open(encoding='utf-8-sig',newline='')as f:
        data=csv.DictReader(f)
        count=0;counts=collections.Counter();seen={}
        for t in data:
            count+=1
            if t['first_equal_bytes']==t['unit']:seen[t['unit']]=t['span_sha256']
            assert seen[t['first_equal_bytes']]==t['span_sha256']
            counts[t['source']]+=1
        assert count==97140
    checked('spans-verified.csv',count,'All unit aliases resolve to the same digest')
    members=rows(B/'members.csv');records=rows(B/'dair-units.csv')
    archive={r['corpus']:r['sha256']for r in arch['archives']}
    assert all(m['site']==v and m['archive_sha256']==archive[m['corpus']] and m['reason'] and m['rule'] for m in members)
    assert len({(m['corpus'],m['path']) for m in members})==len(members)==5560
    assert len({m['digest']for m in records})==len(records)==11757
    assert sum(x['previous']=='OPEN'for x in members)==2225
    assert sum(x['previous']=='OPEN'for x in records)==9033
    left={(r['corpus'],r['path'])for r in members if r['status']=='OPEN'}
    pending={r['digest']for r in records if r['decision']=='OPEN'}
    assert left=={(r['corpus'],r['path'])for r in rows(B/'member-remaining.csv')}
    assert pending=={r['digest']for r in rows(B/'dair-remaining.csv')}
    assert len(left)==source['current_open'] and len(pending)==guide['unique_open']
    occ=rows(B/'dair-occurrences.csv')
    counter=collections.Counter(r['digest'] for r in occ)
    assert counter=={r['digest']:int(r['occurrences']) for r in records}
    opened=collections.defaultdict(set)
    for rec in occ:
        if rec['digest']in pending:opened[rec['file']].add(rec['digest'])
    assert sum(counter[h]for h in pending)==guide['open_occurrences']
    assert all(len(opened.get(r['file'],set()))==int(r['open_unique'])for r in rows(B/'dair-pages.csv'))
    checked('dair-occurrences.csv',len(occ),'Each digest occurrence, including repeated content within the same file')
    assert guide['open_pages']==source['page_dependencies']
    assert guide['en']==134 and guide['pages']==1099
    allfiles=tree(W);fragments={}
    for data,cols in [(records,['id_route','en_route']),(members,['ID','EN']),(rows(B/'guide-cells.csv'),['ID','EN'])]:
        for row in data:
            for col in cols:
                path,_,fragment=row[col].partition('#')
                assert path in allfiles,path
                if fragment:
                    if path not in fragments:fragments[path]=read(W/path)
                    assert 'id="'+fragment+'"' in fragments[path],(path,fragment)
    checked('members.csv',len(members),'File provenance, routing, exact queue reconciliation')
    checked('dair-units.csv',len(records),'Unique digests, routing, exact queue reconciliation')
    assert len(rows(B/'guide-cells.csv'))==source['notebook_cells']==429
    checked('guide-cells.csv',429,'Source-cell dispositions and paired routes')
    assert len(rows(B/'genmedia.csv'))==61
    checked('genmedia.csv',61,'Reviewed symbol references')
    assert len(rows(B/'lecture.csv'))==50
    checked('lecture.csv',50,'Lecture pages with text digest and review notes')
    a=receipt('checks')
    assert not a['axe'] and len(a['views'])==16
    assert set(map(tuple,a['states']))=={(*x,k)for x in a['views']for k in checkpoints()} and len(a['states'])==336
    checked('checks.json',336,'Title, question, activation, visible answer and layout on three engines')
    nav=receipt('navigation')
    assert len(nav['states'])==42 and all(r['closed']['expanded']==False and r['opened']['expanded']==True for r in nav['states'])
    checked('navigation.json',42,'Paired fragment navigation and accessible expansion states')
    frames=receipt('frames')
    assert frames['count']==90==len(rows(B/'ffprobe.csv'))
    assert set(frames['counter_difference'])|{'screen-en.mp4','screen-id.mp4'}=={t['file']for t in frames['isolated']}
    assert all(t['ended']and not t['dropped']and t['frames']==t['decoded']for t in frames['isolated'])
    replay=get(X/'paired-retest.json')
    assert replay['unchanged_original_sha256']==digest(E/'final/curated-browser/replay.json')
    checked('../release7/paired-retest.json',74,'All 74 original sessions retained, new paired sessions for reported drops')
    assert replay['website_sha256']==v and len(replay['playback'])==74
    assert all(t['ended']and not t['dropped']and not t['error'] and not t['initial_requests_mp4']for t in replay['playback'])
    checked('frames.json',90,'Full source frame counts and replay of flagged files')
    checked('ffprobe.csv',90,'Codec, dimensions, duration and SHA-256')
    coverage=fresh(F/'source-coverage.json')
    assert coverage['raw_members']==5560 and coverage['structural_spans']==97140
    assert coverage['member_queue_out']==coverage['locale_queue_out']==0 and not coverage['unmatched_targets']
    assert coverage['member_queue_in']==len(left)==1152 and coverage['locale_queue_in']==len(pending)==3926
    assert coverage['english_pages']==134 and coverage['localized_pages']==1099
    assert {(r['source'],r['path']) for r in rows(X/'member-closure.csv')}==left
    queue=rows(X/'daira/review.csv')+rows(X/'dairb/review.csv')
    assert len(queue)==3926 and {r['digest']for r in queue}==pending
    assert {r['digest'] for r in rows(F/'locale-review.csv')}=={r['digest']for r in records}
    full=rows(F/'source-member-ledger.csv')
    assert len(full)==5560 and all(r['website_sha256']==v and r['reason']and r['disposition']for r in full)
    assert sum(t['disposition']=='duplicate' for t in full)==532
    assert sum(int(t['units'])for t in full)==97140
    for p,count in [('source-member-ledger.csv',5560),('semantic-unit-ledger.csv',97140),('locale-review.csv',11757),('locale-positions.csv',14457),('translation-review.csv',1772)]:
        with (F/p).open(encoding='utf-8-sig',newline='')as file:
            assert sum(1 for _ in csv.DictReader(file))==count
        checked('../final/'+p,count,'Reconciled inventory and canonical relationships')
    checked('../final/source-coverage.json',1152,'Final review outcomes and scope')
    for path,n in [('daira/review.csv',1986),('daira/alignment.csv',1986),('dairb/review.csv',1940),('dairb/english.csv',134),('dairb/comparison.csv',1940),('gen/review.csv',640),('gen/anchors.csv',1351),('concept-application.csv',118),('member-closure.csv',1152)]:
        assert len(rows(X/path))==n,path
        checked('../release7/'+path,n,'Reviewed source references and curriculum mapping')
    a=fresh(X/'fieldwork.json')
    assert len(a['tests'])==752 and len(a['changes'])==94 and len(a['without_js'])==6
    assert len(a['checks'])>0 and not any(r[-1] for r in a['checks'])
    checked('../release7/fieldwork.json',len(a['tests']),'47 paired transfer cases, keyboard and activation in all tested contexts')
    operation=fresh(X/'operational.json')
    assert len(operation['decoded'])==93 and len(operation['valid_ranges'])==180 and len(operation['not_found'])==11
    assert len(operation['captions'])==8 and operation['rejected_private_root']
    checked('../release7/operational.json',93,'Actual decode, byte ranges, captions and private path isolation')
    observed=get(X/'gen/security/after.json')
    inspected=get(X/'gen/security/static-final.json')
    assert len(observed['results'])==60 and all(i['ok'] for i in observed['results'])
    assert not (observed['overlay']or observed['pageErrors']or observed['blockedRequestReasons']or inspected['findings'])
    for entry in [observed,inspected]:
        assert all(digest(W/k)==h for k,h in entry['runtime_js_sha256'].items())
    checked('../release7/gen/security/after.json',60,'Storage recovery, consent, valid input and corrupt state')
    checked('../release7/gen/security/static-final.json',3180,'Web root and downloadable projects')
    runs=fresh(J/'process-log.json')
    assert all(t['code']==0 and t['start']and t['end'] for t in runs['finished'])
    assert len(runs['finished'])>=60
    checked('../release8/process-log.json',len(runs['finished']),'Final commands with independent start, end and exit status')
    table(J/'cross-checks.csv',logs)
    print('Assertions',len(logs),'Closures',len(left),len(pending))
if __name__=='__main__':main()
