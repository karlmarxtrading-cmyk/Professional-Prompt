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

 case 'VC17':{
  let v=get(0,v=>Number.isInteger(v)&&v>=0&&v<=80)
  const p=field(t('Halaman terakhir dari 80','Last page out of 80'),v,'number'),m=make('progress');m.max=80;m.setAttribute('aria-label',t('Progres','Progress'));m.value=v
  function update(){let i=+p.value;if(!p.value||!Number.isInteger(i)||i<0||i>80)return say(invalid);m.value=i;say(i*1.25+'%');save(i)}
  p.oninput=update;button(t('Atur ulang','Reset'),()=>{p.value=0;update()});update();break}
 }
}
