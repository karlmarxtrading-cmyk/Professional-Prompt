"""Reconcile editorial decisions, normalized localized lines, raw spans and HTML.
The semantic input is the authored review, never the matching algorithm itself.
Run following spans.py, archive_check.py, symbols.py, dair_review.py and members.py.
"""
from common import *
from collections import Counter,defaultdict
from functools import lru_cache
from html import escape
import re
X=E/'release7'
B=E/'revision'
F=E/'final'
raw=Path(sys.argv[1]).resolve()
authority=get(X/'intake.json')
site=stamp()
utc=now()
review='Codex AI, internal editorial and source review'
def keyed(p,k):
    data=rows(p)
    index={r[k]:r for r in data}
    assert len(index)==len(data) and '' not in index,p
    return index

@lru_cache(maxsize=256)
def lines(source,path):
    p=(raw/source/path).resolve()
    assert p.is_relative_to(raw/source)
    return read(p).replace('\r','').split('\n')

@lru_cache(maxsize=256)
def page(path):
    return read(W/path)

def path_for(key,lang,code=''):
    route=routes[key][lang]
    assert (W/route).is_file()
    if code:
        assert page(route).count(f'id="{code}"')==1,(route,code)
        route+='#'+code
    return route

def pair(key,code=''):
    return tuple(path_for(key,l,code) for l in ['id','en'])

def normalized(path,n):
    from dair_review import content
    return sha(content(path)[int(n)].encode())

def load_review():
    en=keyed(X/'dairb/english.csv','file')
    assert len(en)==134
    for p,t in en.items():
        assert digest(raw/'DAIR'/p)==t['sha256']
        assert pair(t['target'])==(t['id_route'],t['en_route'])
        assert all(t[k].strip() for k in ('concept','review','verification','locator'))
    gen=keyed(X/'gen/review.csv','path')
    changes={}
    for part,expected in [('daira',1986),('dairb',1940)]:
        entries=keyed(X/part/'review.csv','digest')
        assert len(entries)==expected and not entries.keys()&changes.keys()
        for key,t in entries.items():
            assert normalized(t['file'],t['line'])==key,(key,t)
            assert t['reference']in en
            assert all(t[k].strip()for k in ('concept','reason','verification','english_line'))
            t.update(proof=f'release7/{part}/review.csv')
        changes.update(entries)
    assert changes.keys()==keyed(B/'dair-remaining.csv','digest').keys()
    assert len(gen)==640 and len(changes)==3926
    anchors=rows(X/'gen/anchors.csv')
    for t in anchors:
        p=t['path']
        assert t['sha256']==gen[p]['sha256']
        src=read(raw/'GEN'/p).splitlines()
        sel=src[int(t['start'])-1:int(t['end'])]
        assert sel and sha('\n'.join(sel).encode())==t['span_sha256']
    assert len(anchors)==1351 and {r['path']for r in anchors}==gen.keys()
    for t in list(gen.values())+list(changes.values()):
        assert t['decision']in ['integrated','existing','technical','duplicate','irrelevant','restricted']
        assert all(t[k].strip() for k in ('concept','reason','verification','target'))
        pair(t['target'])
    return en,gen,changes

def verify_concepts(en,gen,changes):
    cards=get(D/'curriculum/fieldwork.json')
    assert len({c['key']for c in cards})==len(cards)==47
    used=defaultdict(list)
    links=[]
    for c in cards:
        key=c['key']
        idp,enp=pair(c['target'],key)
        for lang,route in [('id',idp),('en',enp)]:
            text=page(route.split('#')[0]).split(f'id="{key}"',1)[1]
            for value in c[lang]+[c['credit']]:
                assert escape(value)in text,(key,lang,value)
        for ref in c['refs']:
            used[ref].append(c)
            if c['source']=='GEN':
                t=gen[ref]
                path=ref
                loc=t['locator']
            elif key=='fieldwork-B13':
                path=next(p for p in en if p.endswith('indirect-reasoning.en.mdx'))
                assert changes[ref]['reference']==path and '15' in changes[ref]['english_line']
                t=en[path]
                loc='L15'
                assert lines('DAIR',path)[14]=='If a+|a|=0, try to prove that a<0.'
                assert 'B13' in t['credited_fieldwork']
            else:
                t=changes[ref]
                path=t['file']
                loc='L'+t['line']
            links.append(dict(exercise=key,source=c['source'],member=path,locator=loc,reference=ref,concept=t['concept'],choice=t.get('decision','source correction'),credit=c['credit'],route_id=idp,route_en=enp,website_sha256=site))
    for key,v in list(changes.items())+list(gen.items()):
        if v['decision']=='integrated':
            assert key in used,(key,v)
    table(X/'concept-application.csv',links)
    return used,links
def locales(en,changes,used):
    units=keyed(B/'dair-units.csv','digest')
    assert len(units)==11757
    decisions={}
    for key,t in units.items():
        a=changes.get(key)
        assert bool(a)==(t['decision']=='OPEN')
        if a:
            assert all(t[k]==a[k]for k in ('file','line','reference'))
        label=(a or t)['decision']
        assert label and label!='OPEN'
        cards=used.get(key,[])
        tag=cards[0]['key'] if cards else ''
        module=cards[0]['target'] if cards else (a or t)['target']
        idp,enp=pair(module,tag)
        decisions[key]=dict(digest=key,file=t['file'],line=t['line'],kind=t['kind'],locale=t['language'],topic=t['topic'],decision=label,concept=a['concept'] if a else t['topic_note'],reason=(a or t)['reason'],reference=t['reference'],english_line=(a['english_line'] if a else 'see topic and evidence rule'),verification=a['verification'] if a else 'See matched decision in revision/dair-units.csv and reference review',evidence=a['proof']if a else 'revision/dair-units.csv',target=module,ID=idp,EN=enp,exercise=tag,reviewer=review,site=site)
    table(F/'locale-review.csv',list(decisions.values()))
    pages=keyed(B/'dair-pages.csv','file')
    positions=defaultdict(list)
    allpos=[]
    for t in rows(B/'dair-occurrences.csv'):
        f=t['file']
        key=t['digest']
        assert f in pages and normalized(f,t['line'])==key
        rec=decisions[key]
        positions[f].append((int(t['line']),key))
        first=rec['file']+'#L'+rec['line']
        allpos.append(dict(file=f,line=t['line'],digest=key,reviewed_at=first,role='primary' if f+'#L'+t['line']==first else 'repeat, same normalized text',decision=rec['decision'],reference=pages[f]['reference'],target=rec['target']))
    table(F/'locale-positions.csv',allpos)
    assert {r['digest']for r in allpos}==decisions.keys()
    assert len(pages)==1099 and len(allpos)==14457
    for p,v in pages.items():
        ref=v['reference']
        assert digest(raw/'DAIR'/p)==v['sha256'] and en[ref]['sha256']==v['en_sha256']
        assert len(set(h for _,h in positions[p] if h in changes))==int(v['open_unique'])
    return pages,positions,decisions

def consolidate(en,gen,changes,pages,pos,decisions,used):
    initial=rows(B/'members.csv')
    old={(v['source'],v['path']):v for v in rows(H/'source-member-ledger.csv')}
    by_path={p:s for s,p in old}
    assert len(by_path)==len(old)
    archived={r['source_id']:r['sha256']for r in authority['archives']}
    assert len(archived)==6 and len(initial)==len(old)==5560
    assert {r['path']for r in initial if r['corpus']=='GEN'and r['status']=='OPEN'}==gen.keys()
    mapping=dict(technical_only='technical',context_reference='existing',rights_hold='restricted',safety_hold='restricted',not_instructional='irrelevant',duplicate_alias='duplicate',canonical_preserved='existing',mapped_existing='existing')
    completed={}
    reopened=[]
    for v in initial:
        s,p=v['corpus'],v['path']
        source=raw/s/p
        o=old[s,p]
        assert archived[s]==v['archive_sha256']==o['archive_sha256']
        assert digest(source)==v['sha256']==o['sha256']
        why=v['reason']
        key=v['topic']
        concept=v['rule']
        loc='file'
        decision=mapping.get(v['decision'])
        trace='revision/members.csv'
        target=v['ID'],v['EN']
        label=v['link_role']
        if v['alias']:
            source_id=by_path[v['alias']]
            ref=raw/source_id/v['alias']
            assert v['alias']!=p and ref.read_bytes()==source.read_bytes()
            assert old[source_id,v['alias']]['sha256']==v['sha256']
        if decision=='duplicate':
            assert v['alias']
            why='Exact byte duplicate of '+v['alias']+'. Follow canonical decision and preserve path-specific attribution.'
            label='alias'
        elif s=='GEN' and p in gen:
            t=gen[p]
            assert t['sha256']==v['sha256']
            why,concept,loc,decision,key=[t[k]for k in ('reason','concept','locator','decision','target')]
            trace='release7/gen/review.csv | release7/gen/anchors.csv'
            cards=used.get(p,[])
            main=next((a for a in cards if a['target']==key),None)
            target=pair(key,main['key']if main else '')
            label='exercise' if main else 'related competency' if decision=='existing' else 'scope only'
        elif s=='DAIR'and p in en:
            t=en[p]
            why,concept,loc,key=[t[k]for k in ('review','concept','locator','target')]
            decision='integrated'if t['credited_fieldwork'] else 'existing'
            trace='release7/dairb/english.csv'
            target=pair(key)
            label='reference review and exercise crosswalk'
        elif s=='DAIR'and p in pages:
            desc=pages[p]
            main=en[desc['reference']]
            picked=sorted({h for _,h in pos[p] if h in changes})
            examples=[decisions[h] for h in picked]
            evidence=next((a for a in examples if a['exercise'] and a['decision']!='irrelevant'),None)
            relevant=next((a for a in examples if a['decision']=='existing'),None)
            sample=evidence or relevant or next(iter(examples),None)
            # L1..end includes shared prose even when the only new unit is a credit.
            key=(evidence or relevant or main)['target']
            decision='integrated' if evidence else 'existing'
            concept=main['concept']
            why=main['review']+' Localized scope: '+str(len(pos[p]))+' indexed positions. '
            if picked:
                why+=str(len(picked))+' additional review decisions, including '+sample['concept']+'. '+sample['reason']
            else:
                why+=desc['topic']
            loc='L1-'+str(len(lines('DAIR',p)))
            trace='final/locale-positions.csv | final/locale-review.csv | release7/dairb/english.csv'
            target=pair(key,evidence['exercise']if evidence else '')
            label='reference topic with item-level decisions'
        if v['status']=='OPEN':
            assert s=='GEN' and p in gen or s=='DAIR' and p in pages
            reopened.append((s,p))
        assert decision in ['existing','integrated','technical','irrelevant','restricted','duplicate'],(s,p)
        assert all([why,concept,key,target[0],target[1],v['licence']]),(s,p)
        for url in target:
            f,_,fragment=url.partition('#')
            assert (W/f).is_file()and(not fragment or f'id="{fragment}"' in page(f)),url
        completed[s,p]=dict(source=s,archive_sha256=archived[s],path=p,sha256=v['sha256'],method=v['parse'],units=v['units'],from_queue=v['status']=='OPEN',disposition=decision,reason=why,locator=loc,concept=concept,target=key,ID=target[0],EN=target[1],link_role=label,licence=v['licence'],alias=v['alias'],alias_source=by_path.get(v['alias'],''),proof=trace,reviewed_by=review,date=utc,website_sha256=site)
    for t in completed.values():
        if t['disposition']=='duplicate':
            canonical=completed[t['alias_source'],t['alias']]
            assert not canonical['alias']
            for k in ('concept','target','ID','EN'):
                t[k]=canonical[k]
    assert len(reopened)==1152
    table(F/'source-member-ledger.csv',list(completed.values()))
    table(X/'member-closure.csv',[completed[k]for k in reopened])
    return completed
def reconcile(members,positions,decisions):
    count=Counter()
    spans=rows(H/'semantic-unit-ledger.csv')
    verified=rows(B/'spans-verified.csv')
    assert len(spans)==len(verified)==97140
    result=[]
    for i,(t,b)in enumerate(zip(spans,verified),1):
        s,p=t['source'],t['path']
        key=(s,p)
        counted=members[key]
        count[key]+=1
        assert int(b['unit'])==i and b['source']==s
        assert counted['sha256']==t['file_hash']==b['member_sha256']
        assert t['locator']==b['locator'] and t['method']==b['method']
        assert t['span_sha256']==b['span_sha256']
        assert spans[int(b['first_equal_bytes'])-1]['span_sha256']==t['span_sha256']
        match=re.fullmatch(r'L(\d+)-(\d+)',t['locator'])
        links=[]
        if s=='DAIR' and match and p in positions:
            links=[h for n,h in positions[p] if int(match[1])<=n<=int(match[2])]
        targets=' '.join(sorted({decisions[h]['target'] for h in links}))
        concept=' | '.join(dict.fromkeys(decisions[h]['concept'] for h in links))[:350]
        # An equal span in a different function need not have the same semantic use.
        result.append(dict(unit=i,source=s,path=p,file_hash=t['file_hash'],locator=t['locator'],symbol=t['symbol'],span_sha256=t['span_sha256'],method=t['method'],first_equal_bytes=b['first_equal_bytes'],canonical_id=t['canonical_id'],prior_target=t['target'],related_labs=t['related_labs'],scope='linked localized positions' if links else 'parent decision, structural span',disposition=counted['disposition'],concept=concept or counted['concept'],target=targets or counted['target'],local_decisions=' '.join(links),proof='final/locale-review.csv' if links else 'final/source-member-ledger.csv'))
    for k,v in members.items():
        assert count[k]==int(v['units'])
    table(F/'semantic-unit-ledger.csv',result)
    return len(result),sum(bool(t['local_decisions'])for t in result),sum(bool(t['canonical_id'])for t in spans)

def main():
    for k,f in [('site','spans'),('website_sha256','archives'),('website_sha256','members'),('website_sha256','dair')]:
        assert get(B/(f+'.json'))[k]==site,f
    en,gen,changes=load_review()
    used,links=verify_concepts(en,gen,changes)
    pages,pos,decisions=locales(en,changes,used)
    complete=consolidate(en,gen,changes,pages,pos,decisions,used)
    spans,linked,aliases=reconcile(complete,pos,decisions)
    summary=dict(website_sha256=site,reviewer=review,started=utc,completed=now(),
        source_archives=len(authority['archives']),raw_members=len(complete),
        by_corpus=Counter(k[0] for k in complete),dispositions=Counter(v['disposition']for v in complete.values()),
        member_queue_in=1152,member_queue_out=sum(not v['disposition']for v in complete.values()),
        member_reviews=Counter(v['source']for v in complete.values()if v['from_queue']),
        structural_spans=spans,spans_with_local_positions=linked,canonical_links=aliases,
        english_pages=len(en),localized_pages=len(pages),localized_units=len(decisions),
        normalized_occurrences=sum(map(len,pos.values())),locale_queue_in=len(changes),
        locale_queue_out=sum(v['decision']in ('OPEN','')for v in decisions.values()),
        new_locale_decisions=Counter(v['decision']for v in changes.values()),
        gen_decisions=Counter(v['decision']for v in gen.values()),gen_spans=len(rows(X/'gen/anchors.csv')),
        exercises=len(set(r['exercise']for r in links)),citations=len(links),
        unmatched_targets=[k for k,v in complete.items() if not v['target']],
        limits='Internal editorial scope. Source spans index structure, not 97,140 independent pedagogical claims. The normalized DAIR inventory and its exact positions are distinct from the span ledger. Related concepts map to skills, not permission to redistribute text or media. No human translation certification or provider execution.')
    assert summary['member_queue_out']==summary['locale_queue_out']==0 and not summary['unmatched_targets']
    dump(F/'source-coverage.json',summary)
    print(summary)
if __name__=='__main__':
    main()
