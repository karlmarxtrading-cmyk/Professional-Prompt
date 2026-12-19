const sharp=require('sharp'),fs=require('fs'),p=require('path')
process.chdir(p.resolve(__dirname,'..'))
const dir='src/static/assets/media/images/'
fs.mkdirSync(dir,{recursive:true})
;(async()=>{for(const {key} of require('../src/data/pilot.json')){
 for(const width of [480,960,2000])await sharp('evidence/media/originals/'+key+'.png').resize({width,withoutEnlargement:true}).webp({quality:width===2000?92:80}).toFile(dir+key+(width===2000?'':'-'+width)+'.webp')
}})()
