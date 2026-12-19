'use strict';
for(const root of document.querySelectorAll('[data-demo]')){
 const id=root.dataset.demo,old=root.dataset.version==='a',t=(i,e)=>document.documentElement.lang==='id'?i:e
 const make=(tag,text='',parent=root,cl='')=>{const el=document.createElement(tag);el.className=cl;el.textContent=text;parent.append(el);return el}
 const div=(cl='',p=root)=>make('div','',p,cl)
 const button=(text,action,p=root)=>{const b=make('button',text,p,'btn btn-ghost');b.type='button';b.onclick=action;return b}
 const field=(title,val='',type='text',p=root)=>{let l=make('label',title,p),x=make(type==='area'?'textarea':'input','',l);if(type!=='area')x.type=type;x.value=val;x.maxLength=3000;return x}
 const select=(title,list,fn,p=root)=>{let l=make('label',title,p),s=make('select','',l);list.forEach((x,i)=>{let o=make('option',x,s);o.value=i});s.onchange=fn;return s}
 const note=make('p','',root,'d-note');note.setAttribute('role','status')
 const say=x=>{note.textContent=x};const invalid=t('Periksa masukan.','Check your input.')
 let key='jp.'+id+(old?'.draft':'')
 function get(fallback,ok){try{let s=localStorage.getItem('jp.store')==='off'?null:JSON.parse(localStorage.getItem(key));return ok(s)?s:fallback}catch{say(t('Mode sementara','Session mode'));return fallback}}
 function save(x){try{if(localStorage.getItem('jp.store')==='off')throw Error();localStorage.setItem(key,JSON.stringify(x))}catch{say(t('Mode sementara','Session mode'))}}
 function download(value,ext='md'){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([value],{type:'text/plain;charset=utf-8'}));a.download=id+'.'+ext;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
 function copy(x){if(window.Jago)return Jago.copy(x);if(!navigator.clipboard)return say(t('Pilih teks dari pratinjau.','Select preview text.'));navigator.clipboard.writeText(x).then(()=>say(t('Disalin','Copied'))).catch(()=>say(t('Salin teks dari pratinjau','Copy from preview')))}
 const line=(label,amount,p)=>{let row=div('d-row',p);make('span',label,row);make('strong',amount,row);return row}
 const names=[t('Teko','Kettle'),t('Cangkir','Cup'),t('Kopi','Coffee'),t('Teh','Tea')],cost=[250,50,80,35]
 switch(id){

 case 'VC20':{
  make('p',t('Tempel larik hasil uji. Setiap entri harus memiliki id unik dan status PASS, FAIL, BLOCKED atau NOT_RUN. Keputusan hanya untuk data ini.','Paste a test array. Each row needs a unique id and status PASS, FAIL, BLOCKED or NOT_RUN. Decision covers only these data.'))
  let a=field('JSON','[]','area')
  button(t('Periksa','Check'),()=>{try{let rows=JSON.parse(a.value);if(!Array.isArray(rows)||!rows.length||!rows.every(x=>x&&typeof x.id==='string'&&x.id.trim()&&['PASS','FAIL','BLOCKED','NOT_RUN'].includes(x.status))||new Set(rows.map(x=>x.id.trim())).size!==rows.length)throw Error()
   let failed=rows.filter(x=>x.status!=='PASS');say((failed.length?'HOLD':'GO')+' · '+(rows.length-failed.length)+' / '+rows.length+' '+failed.map(x=>x.id).join(', '))}catch{say('HOLD · '+invalid)}});break}
 }
}
