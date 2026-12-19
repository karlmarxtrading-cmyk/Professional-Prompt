const assert=require('node:assert/strict')
function list(v,data,page,k){
 const published=data.filter(x=>x.live).sort((a,b)=>a.id-b.id)
 const all=v==='A'?published.slice(0,2):published
 const rows=all.slice((page-1)*k,page*k).map(r=>v==='B'?r:{id:r.id,topic:r.topic})
 return {total:all.length,rows}
}
const small=[6,2,1,3,7,4].map(id=>({id,live:id!==3,topic:'T'+id,key:'synthetic'}))
const large=Array.from({length:27040},(_,i)=>({id:i+1,live:true,topic:'T'+i,key:'synthetic'}))
for(const v of ['A','B','C']){
 const pages=[1,2,3,4].map(p=>list(v,small,p,2))
 const check=[pages.every(x=>x.total===5),JSON.stringify(pages.map(x=>x.rows.map(r=>r.id)))==='[[1,2],[4,6],[7],[]]',pages.flatMap(x=>x.rows).every(r=>Object.keys(r).sort().join()==='id,topic')]
 console.log(v,...check.map((b,i)=>'R'+(i+1)+' '+(b?'PASS':'FAIL')))
 assert.deepEqual(check,{A:[false,false,true],B:[true,true,false],C:[true,true,true]}[v])
}
assert.deepEqual(list('C',[],1,2),{total:0,rows:[]})
const pages=Array.from({length:272},(_,i)=>list('C',large,i+1,100))
assert.deepEqual(pages.flatMap(p=>p.rows.map(x=>x.id)),large.map(x=>x.id))
assert.ok(pages.every(p=>p.total===27040))
assert.equal(pages[270].rows.length,40)
assert.equal(pages[271].rows.length,0)
console.log('C empty PASS | 27040 synthetic IDs PASS | page 271 = 40 | page 272 = 0')
