const sharp=require('sharp'),fs=require('fs'),dir=__dirname+'/../evidence/final/project-review/';
(async()=>{
 const data=JSON.parse(fs.readFileSync(dir+'results.json','utf8'));
 if(data.errors.length||data.checks.length!==40)throw Error('Incomplete project probes');
 for(const locale of ['id','en']){
  for(let offset=0;offset<20;offset+=10){
   const set=data.checks.filter(r=>r.lang===locale).slice(offset,offset+10);
   const tiles=[];
   for(const [i,d] of set.entries()){
    const left=(i%5)*252,top=Math.floor(i/5)*535;
    tiles.push({input:Buffer.from('<svg width="240" height="23"><text x="8" y="18" font-size="16" fill="white">'+d.key+'</text></svg>'),top,left});
    tiles.push({input:await sharp(dir+d.image).resize(244,500,{fit:'inside'}).png().toBuffer(),left,top:top+26});
   }
   await sharp({create:{width:1260,height:1070,channels:3,background:'#433238'}}).composite(tiles).jpeg({quality:92}).toFile(dir+locale+offset+'.jpg');
  }
 }
})();
