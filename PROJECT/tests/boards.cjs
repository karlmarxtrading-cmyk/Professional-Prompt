const sharp=require('sharp'),p=require('path'),dir=p.resolve(__dirname,'../evidence/final')
;(async()=>{
for(const prefix of ['VC','LABP'])for(let n=0;n<2;n++){
 const frames=[]
 for(let j=0;j<10;j++){
 const k=prefix+String(n*10+j+1).padStart(2,'0')
 frames.push({input:await sharp(p.join(dir,'browser',k+'-id-dark.jpg')).resize(320).png().toBuffer(),left:j%5*324,top:Math.floor(j/5)*730})
 }
 await sharp({create:{width:1620,height:1460,channels:3,background:'#faeee0'}}).composite(frames).jpeg({quality:85}).toFile(p.join(dir,'design',prefix+'-'+(n+1)+'.jpg'))
}
})()
