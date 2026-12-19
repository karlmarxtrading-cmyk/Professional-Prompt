"""Bind the additional evidence to the release and check cross-file invariants. Preserve pending work."""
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
    path=B/filename
    logs.append(dict(path=path.relative_to(R).as_posix(),sha256=digest(path),website_sha256=v,count=count,test=what))
def main():
    old=receipt('diff')
    assert old['same_files']==3178 and old['media_unchanged']==902 and len(old['changes'])==2
    assert all(r['before']==r['baseline_restored']and r['inserts']==21 for r in old['changes'])
    checked('diff.json',3180,'Reconstruct FINAL byte for byte without the inserted exercises')
    for name,field in [('before','before'),('after','after')]:
        p=get(B/f'performance-atlas-{name}.json')
        assert not p['errors'] and len(p['runs'])==2
        for item in p['runs']:
            assert p['paths']['methods.'+item['lang']]==next(x[field]for x in old['changes']if x['lang']==item['lang'])
            assert len(item['runs'])==3 and all(a['video']==0 and a['lcp']>0 for a in item['runs'])
        checked('performance-atlas-'+name+'.json',6,'Measure target pages and verify page hashes')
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
    replay=get(E/'final/curated-browser/replay.json')
    assert replay['website_sha256']==v and len(replay['playback'])==74
    assert all(t['ended']and not t['dropped']and not t['error'] and not t['initial_requests_mp4']for t in replay['playback'])
    checked('frames.json',90,'Full source frame counts and replay of flagged files')
    checked('ffprobe.csv',90,'Codec, dimensions, duration and SHA-256')
    table(B/'checksums.csv',logs)
    print('Additional evidence',len(logs),'open',len(left),len(pending))
if __name__=='__main__':main()
