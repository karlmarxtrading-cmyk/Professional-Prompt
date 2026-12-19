"""Independent editorial checks on selected archived demonstrations.

This script parses fixed fragments as text/data only. It never evaluates supplied Python
or SQL. A successful check of a source defect means the defect was found as documented,
not that the source was correct or that the model output was replicated.
"""
from audit import *
import ast
import itertools
from datetime import date,timedelta
from math import isclose
from decimal import Decimal
checks=[]
def emit(ref,loc,purpose,expected,observed):
    assert expected==observed,(loc,purpose,expected,observed)
    checks.append(dict(digest=ref['digest'],source=ref['file'],line=ref['line'],
        inspected=loc,question=purpose,expected=str(expected),observed=str(observed)))
def pick(k,lang,index):return maps[topics[k]][lang][index]
def find_first(ss,predicate):
    return next(i for i,v in enumerate(ss)if predicate(v))
def sample(k,lang,index):
    ref=pick(k,lang,index)
    return ref,lines(ref['file'])
# Compare the literal filter, the inserted data, and the narrative independently.
# The two comparators are string-equality models, not assumptions about MySQL collation.
for lang,pos in dict(ca=16,de=16,es=15,fi=16,jp=15,kr=15,ru=17,tr=16,zh=15).items():
    ref,ss=sample(1,lang,pos)
    assert int(ref['line'])>=160
    q=find_first(ss,lambda t:t.startswith('WHERE '))
    filter_name=re.search("= '([^']+)'",ss[q])[1]
    dept=find_first(ss,lambda t:'INSERT INTO departments' in t)
    pupils=find_first(ss,lambda t:'INSERT INTO students' in t)
    last=int(ref['line'])
    scope=f'{q},{dept}-{last}'
    departments={int(i):name for i,name in re.findall(r"\((\d+), '([^']*)'\)",' '.join(ss[dept:pupils]))}
    records=[(int(i),int(j),name) for i,j,name in re.findall(r"\((\d+), (\d+), '([^']*)'\)",' '.join(ss[pupils:last]))]
    assert len(departments)==len(records)==4 and len({r[1]for r in records})==4
    implied=[name for i,j,name in records if i==1]
    literal=[j for i,j,name in records if departments[i]==filter_name]
    folded=[j for i,j,name in records if departments[i].casefold()==filter_name.casefold()]
    emit(ref,scope,'Student IDs matched by literal department text',[]if lang in ('es','fi')else[101,102],literal)
    emit(ref,scope,'Student IDs matched by case folding',[]if lang=='es'else[1001,1003]if lang=='fi'else[101,102],folded)
    emit(ref,scope,'Department 1 names repeated exactly in the expected result',{'es':0,'jp':1}.get(lang,2),sum(name in ss[last]for name in implied))
    # Python source is inspected via an abstract syntax tree, without execution.
    note=pick(1,lang,6 if lang in ('es','jp','kr','zh')else 7)
    source=read(R/note['file'])
    blocks=re.findall(r'^\x60\x60\x60[^\n]*\n(.*?)^\x60\x60\x60',source,flags=re.S|re.M)
    text=next(t for t in blocks if 'json.dumps' in t)
    assert len(text)<5000
    tree=ast.parse(text)
    sizes=[len(node.value.elts)for node in ast.walk(tree)if isinstance(node,ast.Assign)and isinstance(node.value,ast.List)]
    imports=[n.name for node in ast.walk(tree) if isinstance(node,ast.Import)for n in node.names]
    emit(note,'movie code before '+note['line'],'Sizes of the two example lists',[10,10],sizes[:2])
    emit(note,'movie code before '+note['line'],'Source includes explicit json import despite a missing-import warning',lang=='jp','json' in imports)
# Read the schema and the proposed data. No action, credential or service is involved.
for lang,idx in dict(de=18,ru=18,kr=17,zh=18).items():
    ref,ss=sample(2,lang,idx)
    first=find_first(ss,lambda t:t.startswith('"enum"'))
    second=find_first(ss,lambda t:"arguments='" in t)
    accepted=json.loads(re.search(r'\[.*\]',ss[first])[0])
    args=json.loads(re.search(r"arguments='([^']*)'",ss[second])[1])
    emit(ref,f'{first},{second}','Proposed unit belongs to the local enumeration',True,args['unit'] in accepted)
    emit(ref,f'{first},{second}','Proposed unit belongs to the English enumeration',lang!='kr',args['unit'] in ['celsius','fahrenheit'])
    emit(ref,str(second),'Location in the model proposal','서울' if lang=='kr' else 'London',args['location'])
    emit(ref,str(second),'Returned weather value present',False,'temperature' in args)
kr=pick(2,'kr',4)
emit(kr,kr['line'],'Hidden control code point in Korean prose',[8],[ord(c)for c in kr['s']if ord(c)<32])
# Check report arithmetic separately from any model or experiment.
for lang,pos in dict(ca=3,de=3,es=3,fi=3,fr=3,it=3,jp=3,kr=3,pt=3,ru=3,tr=3,zh=5).items():
    ref,ss=sample(7,lang,pos)
    table_rows=[(i,v.split('|')[1:6])for i,v in enumerate(ss)if v.startswith('|')and '%'in v]
    emit(ref,f'{table_rows[0][0]}-{table_rows[-1][0]}','Final comparison present in the translated table',lang!='ca',any('91.7' in row[3].replace(',','.')for i,row in table_rows))
    clean=lambda text:Decimal(re.sub(r'[^\d,.]','',text).replace(',','.'))
    strict=next((i,row)for i,row in table_rows if '98%'in row[-1])
    _,before=next(item for item in table_rows if item[0]==strict[0]-1)
    emit(ref,f'{strict[0]-1},{strict[0]}','Strict row changes F1 and adherence in opposite directions',(Decimal('-3.0'),Decimal('23')),(clean(strict[1][3])-clean(before[3]),clean(strict[1][-1])-clean(before[-1])))
    if lang=='zh':
        final=next((i,row)for i,row in table_rows if row[0].strip().endswith('+name'))
        _,prev=next(item for item in table_rows if item[0]==final[0]-1)
        emit(pick(7,'zh',7),f'{final[0]-1},{final[0]}','Adjacent name condition, F1 points',Decimal('0.6'),clean(final[1][3])-clean(prev[3]))
# Reject incorrect parity baselines while retaining the correct ground truth.
target=[15,32,5,13,82,7,1]
selected=[x for x in target if x%2]
amount=sum(selected)
assert selected==[15,5,13,7,1] and amount==41
for lang,rr in maps[topics[9]].items():
    ref=next(r for r in rr if r['line']==('240'if lang=='ca' else {'de':'281','es':'304','fi':'302','fr':'268','it':'267','jp':'266','kr':'272','pt':'270','ru':'270','tr':'270','zh':'307'}[lang]))
    ss=lines(ref['file'])
    where=[i for i,v in enumerate(ss) if '15, 32, 5, 13, 82, 7, 1' in v]
    assert len(where)==2
    baseline=' '.join(ss[where[0]:where[1]])
    revised=' '.join(ss[where[1]:])
    emit(ref,f'{where[0]}-{where[1]-1}','Reported faulty total before correction',154 if lang=='fi'else 119,int(re.search(r'\b(119|154)\b',baseline)[1]))
    emit(ref,f'{where[1]} onward','Revised odd subset and subtotal both present',True,', '.join(str(x)for x in selected) in revised and str(amount) in revised)
for lang,rr in maps[topics[14]].items():
    ref=rr[-1];ss=lines(ref['file'])
    attempts=[i for i,t in enumerate(ss)if i>46 and '70'in t and ('67'in t or '35'in t)]
    totals=[int(re.findall(r'(?:67|35)',ss[i])[-1])for i in attempts]
    emit(ref,','.join(str(i)for i in attempts),'Age estimates in source order',[67,67,35],totals)
    emit(ref,','.join(str(i)for i in attempts),'Age difference remains constant',70-(6-3),Counter(totals).most_common(1)[0][0])
# Calendar formatting and lexical traps.
for lang,rr in maps[topics[20]].items():
    ref=rr[-1];ss=lines(ref['file'])
    pattern='%d/%m/%Y'if lang=='fr'else'%m/%d/%Y'
    birth=date(2023-25,2,27).strftime(pattern)
    emit(ref,ref['line'],'Stated date agrees with requested locale, without inferring execution',True,birth in ref['s'])
    if lang=='ca':
        emit(ref,'45-54','Question field supplied in the Catalan template',False,any('{question}' in v for v in ss))
        continue
    first=find_first(ss,lambda t:'datetime(1969, 4, 19)' in t)
    fmt=next(i for i in range(first,first+7)if '.strftime('in ss[i])
    token=ss[fmt].split('.')[0]
    emit(ref,f'{first}-{fmt}','Variable selected by the 24-hour example','later' if lang=='de'else'today',token)
    emit(ref,f'{first}-{fmt}','Selected day agrees with a 24-hour shift',lang=='de',date(1969,4,19)+(timedelta(hours=24) if token=='later' else timedelta())==date(1969,4,20))
ref,ss=sample(17,'es',7)
emit(ref,'53,58','The expected sentiment already appears in the held-out input',True,ss[53].endswith(ss[58]) and ss[58]=='Negativo')
ref,ss=sample(17,'fr',8)
token=ss[35].split('//')[-1].strip()
assert token=='Négatif' and ss[43]=='Negative'
emit(ref,'35,43','French first answer exactly matches the required token',False,ss[43]==token)
ref,ss=sample(17,'fr',9)
assert ss[51].endswith(token) and ss[59]=='Negatif'
emit(ref,'51,59','French second answer exactly matches the required token',False,ss[59]==token)
table(base/'fixture-checks.csv',checks)
print(len(checks),'source checks,',len({r['source']for r in checks}),'localized files, SHA-256',sha((base/'fixture-checks.csv').read_bytes()))
