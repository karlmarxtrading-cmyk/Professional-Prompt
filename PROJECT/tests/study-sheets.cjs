// Raster QA index. No web assets are generated or modified here.
const path=require('node:path'),fs=require('node:fs'),sharp=require('sharp');
const r=path.resolve(__dirname,'..'),out=path.join(r,'evidence/final/closure/observations');
fs.mkdirSync(out,{recursive:true})
const cards=JSON.parse(fs.readFileSync(path.join(r,'src/data/curated.json'),'utf8'));
const work=Object.values(cards).flatMap(c=>c.assets).filter(a=>a.path.endsWith('webp')).sort((a,b)=>a.key.localeCompare(b.key)).map(a=>[a.key,path.join(r,'website',a.path)]);
for(const k of ['IMG001','IMG002','IMG003','IMG133','IMG134'])work.push([k,path.join(r,'website/assets/media/images/'+k+'.webp')]);
async function run(){
 for(let i=0;i<work.length;i+=42){
  const tiles=[]
  for(let [j,[k,p]]of work.slice(i,i+42).entries()){
    const left=j%7*165,top=Math.floor(j/7)*163;
    const input=await sharp(p).resize(163,140,{fit:'contain',background:'#eef1f2'}).toBuffer()
    tiles.push({input,left,top},{input:Buffer.from('<svg width="160" height="22" xmlns="http://www.w3.org/2000/svg"><text x="8" y="16" style="font: bold 16px sans-serif">'+k+'</text></svg>'),left,top:top+140})
  }
  await sharp({create:{width:1155,height:Math.ceil(Math.min(42,work.length-i)/7)*163,channels:3,background:'white'}}).composite(tiles).jpeg({quality:89}).toFile(path.join(out,'pictures-'+(1+i/42)+'.jpg'))
 }
 console.log(work.length)
} run().catch(e=>{console.error(e);process.exitCode=1})
