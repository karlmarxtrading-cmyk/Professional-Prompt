from validate import *
import zlib
C=E/'closure';d={a['key']:a for a in get(D/'commission.json').values()};proof=get(C/'custody.json');web=get(C/'derivatives.json');basis='evidence/final/acquisition/proof/DB-card.md';answers=[]
assert len(d)==len(proof)==len(web)==46 and digest(R/basis)==get(C/'candidate-check.json')['dataset_card']
for m in web:
 k=m['key'];x=d[k];v=proof[k];p=E.parent/'media/commission'/(k+'.png');src=R/'src/static'/m['path']
 assert digest(p)==x['original']==v['sha256'] and v['entry']['crc']==zlib.crc32(p.read_bytes())
 assert x['prompt']==v['row']['prompt'] and x['prompt_hash']==sha(x['prompt'].encode())
 assert digest(src)==m['sha256'] and src.stat().st_size==m['bytes'] and m['psnr_dB']>24
 answers.append(dict(path=m['path'],role='brief_output',sha256=m['sha256'],bytes=m['bytes'],mime='image/webp',basis='DiffusionDB dataset CC0 1.0, original and derived study. Wang et al. and Stable Diffusion Discord contributors. No separate endorsement, publicity, trademark or owner approval. See closure/custody.json '+k,reference=basis,reviewer='Codex internal',date=now,status='cleared_local',method='Pinned member CRC and SHA-256, Sharp WebP q92 full size, decoded RGB PSNR, FFmpeg check in validate.py'))
table(C/'production-rights.csv',answers)
print(len(answers),'source and derivative chains verified')
