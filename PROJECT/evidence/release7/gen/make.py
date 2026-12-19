"""Validate hand-authored GEN dispositions. No source module is imported or executed.
Usage: python -B make.py PATH_TO_RAW (containing GEN/) [--partial]
"""
from pathlib import Path
from hashlib import sha256
import csv,json,sys,collections,datetime,re

folder=Path(__file__).resolve().parent
root=Path(sys.argv[1]).resolve()/'GEN'
def read(path):
    return path.read_text(encoding='utf-8-sig')
def digest(content):
    return sha256(content).hexdigest()
def table(name,rows):
    with (folder/name).open('w',encoding='utf-8-sig',newline='')as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
pairs=[r.split('  ',1)for r in read(folder/'pin.txt').splitlines()]
assert len(pairs)==640
roles=dict(E='existing',L='integrated',D='duplicate',N='irrelevant',T='technical',R='restricted',O='OPEN')
lessons=json.loads(read(folder/'lessons.json'))
references=collections.defaultdict(list)
for x in lessons:
    assert len(x['en'])==len(x['id'])==3
    for path in x['refs']:references[path].append(x['target'])
assert set(references)<={r[1]for r in pairs}
authored={}
for path in sorted(folder.glob('review-*.txt')):
    for row in read(path).splitlines():
        if not row.strip()or row.startswith('#'):continue
        raw,spec,loc,subject,reason,check=row.split('|')
        i=int(raw);k='PA'+spec[1:]
        assert 0<=i<640 and i not in authored and k in {'PA%02d'%n for n in range(1,41)},(i,k)
        assert len(reason)>22 and len(subject)>3 and len(check)>10,(i,row)
        authored[i]=(roles[spec[0]],k,loc,subject,reason,check)
out=[];anchors=[]
for i,(h,name) in enumerate(pairs):
    path=(root/name).resolve()
    assert path.is_relative_to(root)
    b=path.read_bytes()
    assert digest(b)==h
    lines=b.decode('utf-8-sig').splitlines()
    if i not in authored:continue
    status,target,loc,subject,reason,check=authored[i]
    if status=='integrated':assert target in references[name],(i,target,references[name])
    locator=[]
    if loc=='*':loc='1-'+str(len(lines))
    for segment in loc.split(','):
        nn=segment.split('-')
        lo,hi=int(nn[0]),int(nn[-1])
        assert 1<=lo<=hi<=len(lines),(i,lo,hi,len(lines))
        locator.append('L'+segment)
        text='\n'.join(lines[lo-1:hi])
        assert text.strip(),(i,segment)
        anchors.append(dict(id=i,path=name,sha256=h,start=lo,end=hi,span_sha256=digest(text.encode()),file_lines=len(lines),lesson=' '.join(references.get(name,[]))))
    assert (status=='integrated')==(name in references),(i,name)
    out.append(dict(path=name,sha256=h,decision=status,concept=subject,reason=reason,locator=', '.join(locator),target=target,verification=check))
assert len(set(x['reason']for x in out))==len(out)
assert len(set(x['verification']for x in out))==len(out)
print('Reviewed',len(out),'Remaining',640-len(out),dict(collections.Counter(q['decision'] for q in out)))
if '--partial'not in sys.argv:assert len(out)==640
table('review.csv',out)
table('anchors.csv',anchors)
