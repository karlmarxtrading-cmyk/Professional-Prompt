const fs=require('fs'),sharp=require('sharp'),path=require('path')
const E=path.resolve(__dirname,'../evidence')
const old=process.argv[2]||path.join(E,'final/design/reference')
const run=async()=>{
 fs.mkdirSync(path.join(E,'final/design/reference'),{recursive:true})
 for(const l of ['id','en'])for(const w of [320,390,768,1024,1440]){
  const ref='baseline-'+l+'-'+w+'.jpg'
  if(process.argv[2])fs.copyFileSync(path.join(old,ref),path.join(E,'final/design/reference',ref))
  const files=[path.join(old,ref),path.join(E,'browser/screenshots/home-'+l+'-light-'+w+'.jpg')]
  const size=Math.min(w,720)
  const images=await Promise.all(files.map(f=>sharp(f).resize({width:size}).png().toBuffer({resolveWithObject:true})))
  await sharp({create:{width:2*size+10,height:Math.max(...images.map(x=>x.info.height)),channels:3,background:'#e2d9d0'}}).composite(images.map(({data},i)=>({input:data,top:0,left:i*(size+10)}))).jpeg({quality:80}).toFile(path.join(E,'final/design/'+l+'-'+w+'.jpg'))
 }
}
run()
