const fs=require('fs'),sharp=require('sharp'),path=require('path'),root='localmedia/'
const get=f=>JSON.parse(fs.readFileSync(root+f+'.json','utf8'))
const mod=process.argv[2];const isVideo=mod==='movies'
const items=mod==='dd'?get('selected').map(r=>[r.key,root+'files/'+r.image_name]):mod==='gpt'?get('gpt').filter(x=>[17,19,25,30,32,34,35,36,41,43,46,47,51,52,53,55,57,58,59,60,63,64,65,66,69,71,72,77,82,83,84,87,88,89,94,97,98,100].includes(x.case)).map(x=>['G'+x.case,'incoming/awesome-gpt4o-images-main/cases/'+x.case+'/'+x.content.image]):get('video-picks').map(x=>[x.key,root+'strips/'+x.key+'.jpg'])
const sx=isVideo?645:158,sy=isVideo?90:154,nx=isVideo?2:8,ny=isVideo?12:6
;(async()=>{for(let i=0;i<items.length;i+=nx*ny){
 const block=items.slice(i,i+nx*ny);const comp=[]
 for(const [idx,[k,f]] of block.entries()){
 if(!fs.existsSync(f))continue
 const left=(idx%nx)*sx,top=Math.floor(idx/nx)*(sy+19)
 comp.push({input:await sharp(f).resize(sx-3,sy,{fit:"contain",background:"#242424"}).png().toBuffer(),left,top})
 comp.push({input:Buffer.from('<svg width="'+sx+'" height="18"><text x="3" y="15" font-family="Arial" font-size="15" fill="#ffffff">'+k+'</text></svg>'),left,top:top+sy})
 }
 if(comp.length)await sharp({create:{width:nx*sx,height:Math.ceil(block.length/nx)*(sy+19),channels:3,background:'#242424'}}).composite(comp).jpeg({quality:89}).toFile(root+mod+(1+i/(nx*ny))+'.jpg')
}})().catch(err=>{console.error(err);process.exitCode=1})
