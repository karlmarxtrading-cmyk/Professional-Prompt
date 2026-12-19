from pre import *
from collections import defaultdict,Counter
from statistics import median
snap=read(S)['candidate_snapshot']
b=read(E/'BASELINE/files.json')
base=hashlib.sha256(''.join(b[k][1]+'  '+k[8:]+'\n' for k in sorted(b) if k.startswith('website/')).encode()).hexdigest()
files=['BASELINE/perf','paired']
for name in ['additional','confirm','desktop']:
 if (E/(name+'.json')).exists():files.append(name)
raw=[];group=defaultdict(list);csvs=[]
for filename in files:
 d=read(E/(filename+'.json'));assert not d['errors']
 for i,r in enumerate(d['runs']):
  assert not r['overflow']
  phase=r['phase'];key=r['route'];w=r['w'];cache=r['cache']
  tag=filename+f'-{i+1:04}'
  if filename!='BASELINE/perf':
   group[phase,key,w,cache].append(r);raw.append(r)
  for metric,unit in [('lcp','ms'),('cls','score'),('ms','ms'),('transfer','B'),('payload','B'),('requests','count')]:
   csvs.append([tag+'-'+metric,phase,base if phase=='BASELINE'else snap,r['path'],key,r['lang'],f"{w}×{r['h']}",'Chrome '+r['browser'],'tests/serve.py loopback',cache,'native CPU · unthrottled · reduced motion',r['at'],'interaction_proxy'if metric=='ms'else metric,r[metric],unit,filename+'.json · runs['+str(i)+']','Latensi lab · '+r['action'],'Lab · '+r['action']])
table(E,'PERFORMANCE_RUNS',csvs)
summary={}
for (p,k,w,c),rows in group.items():
 o=dict(n=len(rows),action=rows[0]['action'])
 for metric in ['lcp','cls','ms','transfer','payload','requests']:
  a=[v[metric]for v in rows]
  o[metric]=round(median(a),5);o[metric+'_range']=[round(min(a),5),round(max(a),5)]
 summary.setdefault(f'{k} {w} {c}',{})[p]=o
write(E/'medians.json',summary)
def nice(f):return str(round(f,2))
def triplet(v):return ' / '.join(nice(v[x])for x in ('lcp','cls','ms')) if v else '—'
def amount(v):return str(round(v['payload']/1024,1))+' · '+str(int(v['requests'])) if v else '—'
doc="""# Performa lokal / Local performance

ID · Chrome lokal dengan server asli, dua port loopback pada komputer dan versi browser yang sama. Lebar 390 ID dengan sentuhan dan 1440 EN. CPU dan jaringan tanpa pembatasan tambahan. Gerak dikurangi. Buka konteks baru, kemudian navigasi ulang di konteks yang sama. Cache hangat di sini berarti pengulangan, tanpa jaminan setiap berkas masuk cache. Pengukuran awal BASELINE/perf beririsan dengan audit berkas. Untuk keputusan, ukur ulang kedua situs bergantian pada jalur yang sama. Tidak ada pembuangan pencilan. Lihat medians.json untuk jumlah ulangan dan rentang. Bandingkan SX dengan MC, M01 dengan bab biasa atau MC10 yang interaktif, dan register G dengan MC10. Halaman image adalah HTML lama terbesar. SX-systems adalah HTML baru terbesar.

EN · Original preview on the same host and Chrome version. Fresh context followed by repeat navigation. No artificial CPU or network limits. Reduced motion. Initial BASELINE/perf measurements overlapped with file audits and remain separate. The decision series uses alternating baseline and candidate visits for each matched path. Ranges and repeats are in medians.json. Compare SX to MC and use MC10 for the chapter and gate register. Image and SX-systems cover the largest old and new HTML pages.

LCP and CLS are local PerformanceObserver readings before the action, after load, font readiness and 300 ms settling. Body is the sum of encodedBodySize from Resource and Navigation Timing. It may include cached resources. Actual transferSize appears separately in the CSV. Interaction proxies measure a locale change through page load, G33 input through first matching frame, or a disclosure through the second animation frame. No field CWV or INP claim. / Ukuran badan respons bisa mencakup aset cache. Transfer aktual ada di CSV. Proksi interaksi mengukur pergantian bahasa hingga load, masukan G33 hingga hasil, atau pembukaan panel hingga bingkai kedua. Tidak ada pengukuran lapangan.

| Halaman · lebar · cache / Page · width · cache | n per site | Asal / Before LCP · CLS · action | Kandidat / After LCP · CLS · action | KiB · requests before | KiB · requests after |
|---|---:|---|---|---|---|
"""
for key,sites in summary.items():
 a=sites.get('BASELINE');b=sites.get('CANDIDATE')
 if not b:continue
 doc+=f"| {key} | {b['n']} | {triplet(a)} | {triplet(b)} | {amount(a)} | {amount(b)} |\n"
 if a and (b['lcp']>1.05*a['lcp'] or b['ms']>1.05*a['ms'] or b['cls']>a['cls']+.01 or b['requests']>a['requests']):print('inspect',key,triplet(a),triplet(b),amount(a),amount(b))
 if 'cold' in key:print(key,triplet(a),triplet(b),amount(a),amount(b))
(E/'PERFORMANCE.md').write_text(doc,encoding='utf8')
print('MEASUREMENTS',len(raw),len(csvs),len(summary))


