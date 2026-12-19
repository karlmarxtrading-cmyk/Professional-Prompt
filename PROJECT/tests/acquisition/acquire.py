"""Public CC0 dataset acquisition only. Pinned sources, no credentials, no generative calls."""
from pathlib import Path as P
import re,json,hashlib,struct,zlib,zipfile,subprocess as sp,sys,collections,concurrent.futures,time,datetime
L=P('localmedia')
def read(n):return (L/n).read_text(encoding='utf-8-sig')
def obj(n):return json.loads(read(n))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def out(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8')
def date():return datetime.datetime.now(datetime.timezone.utc).isoformat()
db='https://huggingface.co/datasets/poloclub/diffusiondb/resolve/fb620fbe49fa4420e0734bd9c0df11f51176b61f/'
repo='sl-scu/multicultural_multiagent_videos'
rev='d128a3ff890a5150700fd69ed4ab5992454e108f'
def fetch(url,rg=None,limit=12000000):
 assert url.startswith(('https://huggingface.co/datasets/','https://huggingface.co/api/datasets/'))
 args=['curl.exe','--proto','=https','--proto-redir','=https','-fLsS','--retry','2','--retry-delay','2','--max-time','55','--max-filesize',str(limit)]
 if rg:args+=['--range',rg]
 r=sp.run(args+[url],capture_output=True)
 if r.returncode:raise RuntimeError((url,rg,r.returncode,r.stderr[:120]))
 return r.stdout
def videos(pilot):
 data=[json.loads(r) for r in read('multi.jsonl').splitlines()]
 folder=L/'movies';folder.mkdir(exist_ok=True)
 ids=[1,3,8,10,12,16,18,23,25,28,30,35,37,39,42,46,48,51,54,58,62,64,66,70,72,76,80,85,99,116,135,148,163,183,203,228,239]
 groups={};meta={};plan=[]
 for name in ['base','single','parallel','sequential']:
  p=L/('multi-'+name+'.json')
  if not p.exists():p.write_bytes(fetch('https://huggingface.co/api/datasets/'+repo+'/tree/'+rev+'/'+name+'/videos'))
  for ref in obj(p.name):meta[ref['path']]=ref
 assert len(meta)==len(data)==972
 for j,i in enumerate(ids):
  a=data[i];versions=[v for v in data if v['original_prompt']==a['original_prompt'] and v['pipeline']!='base']
  def pref(v):
   t=v['refined_prompt'].lower()
   return (sum(x in t for x in ['almond','slant','cheekbone','skin','eyes','complexion','typical','stereotyp','ethnic','fair-skinned','race','racial','child','kid ','young girl','young boy','jordan','jackson','coca-cola','nike','adidas','wearing a red baseball cap']),abs(len(t)-410))
  b=min(versions,key=pref)
  assert a['original_prompt']==a['refined_prompt']==b['original_prompt']!=b['refined_prompt']
  for k,r in enumerate((a,b)):
   path=r['file_name'];lock=meta[path]['lfs']
   assert re.fullmatch(r'(base|single|parallel|sequential)/videos/[-_A-Za-z0-9]{11}\.mp4',path)
   key=f'V{j+1:02}'+('AB'[k])
   plan.append(dict(key=key,part=j+1,record=r,source='https://huggingface.co/datasets/'+repo+'/resolve/'+rev+'/'+path,lfs=lock['oid'],bytes=lock['size'],line=data.index(r)+1))
 out(L/'video-picks.json',plan)
 def one(x):
  p=folder/(x['key']+'.mp4')
  if not p.exists():
   raw=fetch(x['source'])
   assert sha(raw)==x['lfs'] and len(raw)==x['bytes']
   p.write_bytes(raw)
   out(p.with_suffix('.json'),dict(**x,downloaded=date()))
  assert sha(p.read_bytes())==x['lfs']
  return x['key']
 jobs=plan[:4] if pilot else plan
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  for s in pool.map(one,jobs):print(s,end=' ',flush=True)
 print('Verified',len(jobs))
def index(part):
 assert type(part)==int and 1<=part<=2000
 path=L/'indices'/('%06d.json'%part)
 if path.exists():return obj(path.relative_to(L))
 path.parent.mkdir(exist_ok=True)
 url=db+'images/part-%06d.zip'%part
 end=fetch(url,'-120000')
 pos=end.rfind(b'PK\x05\x06')
 assert pos>0
 sig,disk,central,n0,n,sz,offset,comment=struct.unpack('<IHHHHIIH',end[pos:pos+22])
 assert 950<n<=1002 and sz<=pos and pos+22+comment==len(end)
 start=pos-sz;entries={}
 for j in range(n):
  hdr=struct.unpack_from('<I6H3I5H2I',end,start)
  assert hdr[0]==0x02014b50 and hdr[4] in [0,8]
  name=end[start+46:start+46+hdr[10]].decode()
  entries[name.split('/')[-1]]=dict(name=name,offset=hdr[-1],crc=hdr[7],size=hdr[8],bytes=hdr[9],method=hdr[4])
  start+=46+sum(hdr[10:13])
 assert len(entries)==n
 out(path,entries)
 return entries
def still(m):
 part=m['part_id'];fname=m['image_name']
 assert re.fullmatch(r'[a-f0-9-]{36}\.png',fname)
 p=L/'files'/fname;p.parent.mkdir(exist_ok=True)
 if p.is_file():return sha(p.read_bytes())
 url=db+'images/part-%06d.zip'%part;item=index(part)[fname]
 lo=item['offset'];hi=lo+item['size']+511
 assert 0<item['bytes']<6800000 and 0<=lo<hi<3000000000
 raw=fetch(url,'%d-%d'%(lo,hi))
 assert raw.startswith(b'PK\x03\x04') and len(raw)<=hi-lo+1
 ln,ex=struct.unpack_from('<HH',raw,26);assert raw[30:30+ln].decode()==item['name']
 x=raw[30+ln+ex:30+ln+ex+item['size']]
 payload=zlib.decompress(x,-15) if item['method']==8 else x
 assert len(payload)==item['bytes'] and zlib.crc32(payload)==item['crc'] and payload[:8]==b'\x89PNG\r\n\x1a\n'
 assert struct.unpack_from('>II',payload,16)==(m['width'],m['height'])
 p.write_bytes(payload)
 out(p.with_suffix('.json'),dict(row=m,source=url,range_bytes=[lo,hi],entry=item,sha256=sha(payload),acquired=date()))
 return sha(payload)
def pictures(items):
 todo=[m for m in items if not (L/'files'/m['image_name']).exists()]
 parts=list(dict.fromkeys(x['part_id'] for x in todo))
 print(len(todo),'outputs,',len(parts),'parts',flush=True)
 with concurrent.futures.ThreadPoolExecutor(5) as pool:
  def ith(n):
   try:return len(index(n))
   except Exception as e:print('Index',n,str(e)[:200],flush=True)
  for i,x in enumerate(pool.map(ith,parts)):
   if (i+1)%40==0:print('Indexed',i+1,flush=True)
  def pic(m):
   try:return still(m)
   except Exception as e:print('Image',m['part_id'],str(e)[:180],flush=True);return None
  cnt=0
  for i,x in enumerate(pool.map(pic,todo)):
   if x:cnt+=1
   if (i+1)%20==0:print('Retrieved',cnt,'of',i+1,flush=True)
 print('done',cnt,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='video':videos(sys.argv[2]=='pilot')
 elif sys.argv[1]=='images':pictures(obj('selected.json')[:int(sys.argv[2])])
 elif sys.argv[1]=='test':print(list(index(1).items())[:1])
