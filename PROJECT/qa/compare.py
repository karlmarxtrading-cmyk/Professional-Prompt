"""Compare release evidence against FINAL, never synthesize human approvals."""
from common import *
from checkpoints import checkpoints
B=E/'revision';F=E/'prior-release'
version=stamp()
assert version==get(Y/'decision.json')['website_sha256']
assert get(B/'diff.json')['archive']==get(B/'baseline.json')
changed=[]
for name in ('ACCEPTANCE_GATES_REGISTER','QUALITY_GATES','PRODUCTION_READINESS_GATES_50'):
    prior={r['id']:r for r in rows(F/(name+'.csv'))}
    issued={r['id']:r for r in rows(R/(name+'.csv'))}
    assert issued.keys()==prior.keys()
    for k,r in issued.items():
        assert r['website_sha256']==version and prior[k]['status']==r['status']
        assert r.get('requirement',r.get('requirement_id'))==prior[k].get('requirement',prior[k].get('requirement_id'))
        changed.append(dict(register=name,id=k,previous=prior[k]['status'],current=r['status'],before_hash=prior[k]['website_sha256'],site=version,proof=r.get('evidence',r.get('record'))))
table(B/'gates.csv',changed)
old={r['path']:r for r in rows(F/'MEDIA_RIGHTS_REGISTER.csv')}
clips=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
assert len(old)==len(clips)==902
for row in clips:
    peer=old[row['path']]
    for col in ('sha256','bytes','mime','role','reference_sha256','public_authorization','basis'):
        assert peer[col]==row[col],(row['path'],col)
    assert row['public_authorization']=='WITHHELD'and row['website_sha256']==version
summary=[]
for axis in ['role','mime','publication_review','voice_check','music_check','likeness_check']:
    counts=collections.Counter(q[axis] for q in clips)
    for name,count in sorted(counts.items()):
        summary.append(dict(group=axis,condition=name,items=count,authorization='WITHHELD',scope='Separate cross-section of 902 files, do not add across groups',website_sha256=version))
table(B/'rights.csv',summary)
views=get(B/'navigation.json')['states']
review=[]
for key,(source,path,title,question,answer)in checkpoints().items():
    state=next(m for m in views if m['anchor']=='#check-'+key and m['source']=='id')
    rev=next(m for m in views if m['anchor']=='#check-'+key and m['source']=='en')
    review.append(dict(id=key,ID=routes['methods']['id']+'#check-'+key,EN=routes['methods']['en']+'#check-'+key,id_title=title[0],en_title=title[1],id_question=question[0],en_question=question[1],id_solution=answer[0],en_solution=answer[1],id_accessible_open=rev['opened']['name'],en_accessible_open=state['opened']['name'],automated='Both locale directions and expanded states verified',semantic_human='NOT RUN',screen_reader_human='NOT RUN',site=version))
table(B/'human-review.csv',review)
a,b=[{r['id']:(r['route_id'],r['route_en'])for r in rows(base/'retained-work-orders.csv')}for base in (F/'evidence/release',Y)]
assert a==b and len(a)==159
clean=get(Y/'clean-install.json')
assert clean['rebuild_hash']==version
dump(Y/'smoke.json',dict(**clean['smoke'],context='Candidate extraction, same receipt as clean-install.json'))
print(len(changed),'gate records /',len(a),'contracts /',len(clips),'rights /',len(review),'paired exercises')
