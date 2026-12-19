// Local conversion. No resize, crop, painting or inference. Verify by decoding.
const sharp=require('sharp'),fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto')
const r=path.resolve(__dirname,'..'),f=(...a)=>path.join(r,...a),h=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex')
const added=JSON.parse(fs.readFileSync(f('src/data/commission.json'))),all=Object.values(JSON.parse(fs.readFileSync(f('src/data/curated.json')))).flatMap(c=>c.assets),proof=[]
fs.mkdirSync(f('src/static/portfolio'),{recursive:true})
async function main(){
 for(const x of Object.values(added)){
  const src=f('evidence/media/commission',x.key+'.png'),p=f('src/static',x.path)
  if(h(src)!==x.original)throw Error(x.key)
  const a=await sharp(src).removeAlpha().raw().toBuffer()
  const m=await sharp(src).webp({quality:92}).toFile(p)
  const b=await sharp(p).removeAlpha().raw().toBuffer()
  if(a.length!==b.length || m.width!==x.width || m.height!==x.height)throw Error('dimension mismatch')
  let loss=0;for(let i=0;i<a.length;i++)loss+=(a[i]-b[i])**2
  const psnr=10*Math.log10(255**2*a.length/loss)
  if(psnr<24)throw Error(x.key+' PSNR '+psnr)
  proof.push({key:x.key,path:x.path,sha256:h(p),bytes:m.size,psnr_dB:+psnr.toFixed(3)})
 }
 fs.writeFileSync(f('evidence/final/closure/derivatives.json'),JSON.stringify(proof,null,1)+'\n')
 const work=fs.readFileSync(f('src/data/portfolio.txt'),'utf8').trim().split(/\r?\n/).map(line=>{let[k,n]=line.split('|');const item=added[n]||all.find(x=>x.key===n);return [k,f('src/static',item.path.endsWith('.mp4')?item.poster:item.path)]})
 for(let i=0;i<work.length;i+=30){
  const tiles=[]
  for(let [j,[k,p]]of work.slice(i,i+30).entries()){
   const left=j%6*185,top=Math.floor(j/6)*190
   const input=await sharp(p).resize(181,166,{fit:'contain',background:'#eef1f2'}).toBuffer()
   tiles.push({input,left,top},{input:Buffer.from('<svg width="178" height="22" xmlns="http://www.w3.org/2000/svg"><text x="8" y="16" style="font: bold 16px sans-serif">'+k+'</text></svg>'),left,top:top+166})
  }
  await sharp({create:{width:1110,height:Math.ceil(Math.min(30,work.length-i)/6)*190,channels:3,background:'white'}}).composite(tiles).jpeg({quality:90}).toFile(f('evidence/final/closure/observations','selected-'+(1+i/30)+'.jpg'))
 }
 console.log(proof.length,'verified full size conversions, minimum PSNR',Math.min(...proof.map(x=>x.psnr_dB)))
}main().catch(e=>{console.error(e);process.exitCode=1})
