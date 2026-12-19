from pre import *
import re,collections
import markdown_it
master=next(P('..').glob('MASTER_K*'));raw=master.read_text(encoding='utf8')
lines=['']+raw.splitlines()
def partition():
 starts={1:'start',56:'systems',260:'canon',305:'instructions',349:'knowledge',390:'context',463:'milestones',543:'revisions',585:'cases',1815:'design',1887:'audit',1968:'quality',2023:'G',2109:'domains',2171:'examples',2226:'seminars',2256:'project',2270:'index',2366:'terms',2432:'sources'}
 for i,x in enumerate(lines):
  if re.match(r'#### M\d\d ',x):
   starts[i-4 if lines[i-4].startswith('### ') else i-2]=x[5:8]
 return dict(sorted(starts.items()))
starts=partition()
def lname(i):return starts[max(n for n in starts if n<=i)]
def path(k,lang):return ('en/' if lang=='en' else '')+'vibe-coding/systems/'+('' if k=='map' else k.lower()+'/')+'index.html'
def key(k):return 'SX' if k=='map' else 'SX-'+k
def rows(line):return [s.strip() for s in line.strip('|').split('|')]
def spans():
 data=markdown_it.MarkdownIt().enable('table').parse(raw)
 parents={};structure=[]
 for t in data:
  if t.map and t.type!='inline':
   a,b=t.map;structure.append([t.type,a+1,b])
   for n in range(a+1,b+1):parents.setdefault(n,[]).append(t.type)
 for i,line in enumerate(lines):
  if line.strip():assert i in parents,(i,line)
 return parents,structure
def inventory():
 parents,s=spans();write(D/'AST.json',s)
 a=[];u=[];blocks=[];heading={};markup={};anchors={};seen=set()
 for i,x in enumerate(lines):
  if not i or not x.strip() or 2179<i<=2194:continue
  k=lname(i);end=2194 if i==2179 else i
  typ='paragraph';content=x;symbol=''
  if x.startswith('#'):
   depth=len(x.split()[0]);heading={j:v for j,v in heading.items() if j<depth}
   heading[depth]=x[depth+1:];typ='h'+str(depth);content=heading[depth]
  elif x.startswith('<a id='):
   typ='anchor';symbol=x.split('"')[1];anchors[symbol]=[k,i]
  elif x.startswith('|'):
   typ='separator' if re.match(r'^\|[-|: ]+$',x) else 'header' if 'thead_open' in parents[i] else 'row'
   if typ=='row' and re.fullmatch('G[0-9]{2}',rows(x)[0]):symbol=rows(x)[0];anchors[symbol]=[k,i]
  elif i==2179:typ='python';content='\n'.join(lines[i+1:end])
  elif x.startswith('>'):typ='quote' if len(x)>1 else 'space';content=x[2:]
  elif re.match(r'^(?:\d+\.|-) ',x):typ='li';content=x.split(' ',1)[1]
  if typ=='row':assert 'tr_open'in parents[i],i
  if typ=='paragraph':assert 'paragraph_open'in parents[i],(i,x)
  pathtext=' / '.join(heading.values());bid=f'B{i:04}';tag=symbol or 's'+str(i)
  assert tag not in seen,tag
  seen.add(tag)
  obj=dict(i=i,end=end,b=bid,k=k,tag=tag,t=typ,id=content,context=pathtext);a.append(obj)
  non=typ in ['separator','space','anchor'] or i==3 or (typ.startswith('h') and content in ['Daftar isi','Cara menggunakan buku'])
  parts=[] if non else [content]
  if typ=='paragraph' and not non:
   parts=re.split(r'(?<=[.?!]) (?=[“A-Z0-9*])(?!\[[RJ])',content)
  if typ=='row' and tag.startswith('G'):parts=[' · '.join(rows(content)[:3]),rows(content)[0]+' · '+rows(content)[3]]
  if typ=='python':parts=[content.split('assert')[0],content[content.index('assert'):]]
  units=[]
  for j,z in enumerate(parts,1):
   uid=f'U{i:04}.{j:02}';units.append(uid);u.append([uid,bid,pathtext,str(i) if i==end else f'{i}-{end}',typ,z,k,tag])
  obj['units']=units
  blocks.append([bid,pathtext,i,end,typ,'NON_SUBSTANTIVE' if non else 'SUBSTANTIVE','Markah tata letak, navigasi atau identitas' if non else 'Pertahankan isi dan konteks','Layout, navigation or identity marker' if non else 'Preserve content and context',';'.join(units),'L'+str(i),'AST_OK','AST.json'])
 assert set(i for x in a for i in range(x['i'],x['end']+1) if lines[i].strip())==set(i for i,x in enumerate(lines) if x.strip())
 assert all(f in anchors for f in re.findall(r'\]\(#([^\)]+)\)',raw))
 assert len([v for v in a if v['t']=='row'])==sum(t=='tr_open' for t,*_ in s)-39
 assert len([v for v in a if v['t']=='h5'])==85
 assert all(lines[i].startswith(('#','<')) for i in starts),[(i,lines[i])for i in starts if not lines[i].startswith(('#','<'))]
 table(D,'SOURCE_BLOCK_INVENTORY',blocks);write(D/'frozen.json',u);write('blocks.json',a);write('links.json',anchors)
 print('Blocks',len(a),'substantive',sum(bool(x['units']) for x in a),'units',len(u),'routes',len(starts),starts)
 print('key',collections.Counter(x['t'] for x in a))
if __name__=='__main__':inventory()
