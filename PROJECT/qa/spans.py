"""Recompute source locators using read-only decoders. Never import, evaluate or execute repository content."""
from common import *
import ast,re,itertools
from functools import lru_cache
root=Path(sys.argv[1]).resolve()
B=E/'revision'
ledger=rows(H/'semantic-unit-ledger.csv')
members={(r['source'],r['path']):r for r in rows(H/'source-member-ledger.csv')}
assert len(members)==5560 and len(ledger)==97140
version=stamp();time=now()
signals=[
('input-boundary',r'\b(prompt.injection|forbidden|untrusted|guardrails?|unauthorized|out.of.scope)\b'),
('evaluation',r'\b(rubric|scores?|evaluate|evaluation|metrics?|pairwise|judge|baseline|precision|recall|accuracy|criterion|criteria|expected)\b'),
('testing',r'\b(assert|asserts|testing|testcases?|pytest|fixture|mock|assertions?|testify|expected|should.fail)\b'),
('constraint',r'\b(must|only|negative.prompt|constraints?|avoid|except|required)\b'),
('prompt',r'\b(prompts?|instructions?|metaprompt|directives?|few.shot|example.output|system.message|prompting)\b'),
('review',r'\b(critic|revision|rewrite|iteration|feedback|reviewer|improve|critique|suggestion)\b'),
('retrieval',r'\b(rag|passage|evidence|retrieval|citations?|grounding|search.result|semantic.search)\b'),
('state',r'\b(session|caching|cache|restore|persistence|progress|state|recovery|bookmark|localstorage)\b'),
('workflow',r'\b(step|chain|planning|agents?|workflow|handoff|pipeline|tasks?)\b'),
('schema',r'\b(validation|json.schema|fields?|properties|parameters?|template|output.format|parse)\b'),
('identity',r'\b(character|identity|consistent|consistency|reference.image|style.guide|logo|brand)\b'),
('composition',r'\b(camera|zoom|pan|angle|lighting|subject|material|background|lens|framing|shot)\b'),
('sequence',r'\b(storyboard|scene|sequence|keyframe|continuity|timeline|duration|movement|motion|transitions?)\b'),
('sound',r'\b(voice|narration|voiceover|speech|bpm|music|audio|loudness|dialogue|subtitles?|captions?)\b'),
('accessibility',r'\b(accessibility|aria|screen.reader|keyboard|contrast|focus|alt.text)\b'),
('remote',r'\b(upload|deployment|deploy|credential|project.id|bucket|cloud.run|access.token|api.key|billing|terraform|iam)\b'),
('rights',r'\b(licen[cs]e|copyright|attribution|consent|provenance|watermark|c2pa|usage.rights)\b')]
patterns=[(label,re.compile(p,re.I))for label,p in signals]
def inspect_text(text):
    candidate=text.replace('_',' ').replace('-',' ')
    return [k for k,regex in patterns if regex.search(candidate)]
def json_span(obj,loc):
    for step in loc.split('/')[1:]:
        key=step.replace('~1','/').replace('~0','~')
        obj=obj[int(key)]if isinstance(obj,list)else obj[key]
    return obj.encode()
details=[];extra=[];signs={};py=[]
for seq,(src,path) in enumerate(members,1):
    row=members[src,path];p=(root/src/path).resolve()
    assert p.is_relative_to(root) and p.is_file()
    data=p.read_bytes()
    assert sha(data)==row['sha256']
    lines=data.splitlines(keepends=True)
    obj=None
    if row['method']in ('pointer','notebook'):obj=json.loads(data)
    text=''if row['method']=='binary digest'else data.decode('utf-8-sig',errors='strict')
    if row['method']=='AST':
        unit=ast.parse(text)
        funcs=[n for n in ast.walk(unit)if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))]
        py.append(dict(corpus=src,path=path,sha256=row['sha256'],definitions=len(funcs),assertions=sum(isinstance(n,ast.Assert)for n in ast.walk(unit)),test_functions=sum(n.name.startswith('test_')for n in funcs)))
    if p.suffix in ('.go','.tf','.tfvars','.yml','.yaml','.toml','.sh','.css') and text:
        if p.suffix=='.go':reg=r'^(?:func|type|var|const)\b'
        elif p.suffix in ('.tf','.tfvars'):reg=r'^(?:terraform|provider|data|resource|module|variable|output|locals)\b'
        elif p.suffix in ('.yml','.yaml','.toml'):reg=r'^(?:[a-zA-Z_][\w.\-]*\s*[:=]|\[.+?\]|\s*- name:)'
        elif p.suffix=='.css':reg=r'^[^ /].*?\{'
        else:reg=r'^(?:function\s+)?[\w.-]+\s*\(\s*\)'
        marks=[i for i,t in enumerate(lines) if re.search(reg,t.decode())]
        if not marks or marks[0]!=0:marks.insert(0,0)
        for left,right in zip(marks,marks[1:]+[len(lines)]):
            block=b''.join(lines[left:right])
            extra.append(dict(corpus=src,path=path,locator=f'L{left+1}-{right}',sha256=sha(block),categories=' '.join(inspect_text(block.decode())),scope='lexical declaration boundary'))
    signs[src,path]=dict(corpus=src,path=path,sha256=row['sha256'],bytes=len(data),parse=row['method'],categories=' '.join(inspect_text(text))if src in ('DAIR','GEN','ANTH','SKILL')and text else '',units=0,teaching_signals=0)
    if seq%800==0:print('members',seq,flush=True)
table(B/'python-static.csv',py)
table(B/'declarations.csv',extra)
@lru_cache(maxsize=5)
def raw(corpus,path):
    data=(root/corpus/path).read_bytes()
    return data,data.splitlines(keepends=True),json.loads(data)if members[corpus,path]['method']in ('notebook','pointer')else None
seen={}
for i,item in enumerate(ledger,1):
    corpus,path,loc,kind=[item[x]for x in ('source','path','locator','method')]
    r=signs[corpus,path]
    assert item['file_hash']==r['sha256']
    data,lines,obj=raw(corpus,path)
    if loc=='file':span=data
    elif kind=='cell':span=''.join(obj['cells'][int(loc[5:])]['source']).encode()
    elif kind=='json-text':span=json_span(obj,loc)
    else:
        m=re.fullmatch(r'L(\d+)-(\d+)',loc);assert m,(i,loc,kind)
        span=b''.join(lines[int(m[1])-1:int(m[2])])
    d=sha(span)
    assert d==item['span_sha256'],(i,loc,kind)
    first=seen.setdefault((corpus,d),i)
    is_alias=bool(item['canonical_id'])
    if is_alias:
        parent=ledger[first-1]
        assert parent['path']+'@'+parent['locator']==item['canonical_id']
    inspect=kind!='binary digest'and corpus in ('GEN','DAIR','SKILL','ANTH') and loc!='file'
    labels=inspect_text(span.decode())if inspect else []
    r['units']+=1
    if labels:r['teaching_signals']+=1
    details.append(dict(unit=i,source=corpus,member_sha256=r['sha256'],locator=loc,span_sha256=d,method=kind,first_equal_bytes=first,recorded_alias=is_alias,signals=' '.join(labels)))
table(B/'members-hashed.csv',list(signs.values()));table(B/'spans-verified.csv',details)
result=dict(utc=time,site=version,files=len(signs),units=len(details),aliases=sum(r['recorded_alias'] for r in details),supplemental=len(extra),python_files=len(py),python_definitions=sum(x['definitions'] for x in py),limitations='Structural units and signal extraction only. Equal span bytes do not equate purpose or applicability across contexts. Some assets have only file-level review.')
dump(B/'spans.json',result)
print(result)
