// Offline non-generative conversion. No crop, retouch or synthetic outputs.
const fs=require("fs"),path=require("path"),crypto=require('crypto'),sharp=require("sharp")
const root='recovery/',dest=root+'src/static/archive/',original=root+'evidence/media/curated/',L='localmedia/'
const sha=d=>crypto.createHash('sha256').update(d).digest('hex')
const json=f=>JSON.parse(fs.readFileSync(L+f+'.json','utf8'))
const project='incoming/awesome-gpt4o-images-main/'
const picks=json('selected').filter(m=>m.key.startsWith('S')?![70,72,89,145,157,180,187,205,219,59].includes(+m.key.slice(1)):![3,9,12,22,23,25,37,43].includes(+m.key.slice(1,3)))
const cases=json('gpt').filter(x=>[30,35,47,52,63,64,65,66,71,84].includes(x.case))
const assets=picks.map(m=>({key:m.key,src:L+'files/'+m.image_name})).concat(cases.map(x=>({key:'G'+x.case,src:project+'cases/'+x.case+'/'+x.content.image})))
if(assets.length!==242)throw Error('selection')
fs.mkdirSync(original,{recursive:true});fs.mkdirSync(dest,{recursive:true});sharp.concurrency(2)
;(async()=>{
let records=[]
for(const {key,src} of assets) {
 const bytes=fs.readFileSync(src),im=sharp(bytes,{failOn:'error'}),data=await im.metadata(),sum=sha(bytes)
 const archive=original+key+path.extname(src)
 fs.writeFileSync(archive,bytes)
 const record={key,src,original:archive.slice(root.length),original_sha:sum,width:data.width,height:data.height,bytes:bytes.length,derivatives:[]}
 for(const [size,w,q] of [['full',1400,92],['card',360,81]]){
  const name=key+(size==='full'?'':'-s')+'.webp',fn=dest+name
  const result=await im.clone().resize({width:w,height:w,fit:'inside',withoutEnlargement:true}).webp({quality:q,effort:4}).toBuffer()
  const check=await sharp(result).metadata()
  if(check.exif||check.xmp||!check.width||!check.height)throw Error(name)
  fs.writeFileSync(fn,result)
  record.derivatives.push({role:size,width:check.width,height:check.height,bytes:result.length,path:'archive/'+name,sha256:sha(result)})
  if(size==='full'){
    const small=await sharp(result).resize(9,8,{fit:'fill'}).greyscale().raw().toBuffer()
    let hash=''
    for(let i=0;i<72;i++)if(i%9<8)hash+=Number(small[i]>small[i+1])
    record.dhash=hash
  }
 }
 records.push(record)
}
fs.writeFileSync(root+'evidence/final/acquisition/encoded.json',JSON.stringify(records,null,1))
console.log('Sharp',sharp.versions.sharp,records.length,new Set(records.map(t=>t.original_sha)).size)
})().catch(e=>{console.error(e);process.exitCode=1})
