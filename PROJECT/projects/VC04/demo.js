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

 case 'VC04':{
  const name=field(t('Target belajar','Study goal')),due=field(t('Tenggat','Due'),'','date')
  function validTask(row){
   if(!Array.isArray(row)||row.length!==2)return false
   const [label,date]=row
   if(typeof label!=='string'||!label.trim()||label.length>name.maxLength||typeof date!=='string'||!date)return false
   // Some WebKit builds use a text fallback for date inputs. Validate Gregorian dates on read and save.
   if(!/^\d{4,}-\d\d-\d\d$/.test(date))return false
   const [year,month,day]=date.split('-').map(Number)
   if(!Number.isSafeInteger(year)||year<1||month<1||month>12)return false
   const leap=year%4===0&&(year%100!==0||year%400===0)
   return day>=1&&day<=[31,leap?29:28,31,30,31,30,31,31,30,31,30,31][month-1]
  }
  let items=get([],x=>Array.isArray(x)&&x.every(validTask)),index=-1
  button(t('Simpan tugas','Save task'),()=>{if(!validTask([name.value,due.value])||!due.validity.valid)return say(invalid)
   items[index<0?items.length:index]=[name.value.trim(),due.value];name.value=due.value='';index=-1;render(true)})
  const box=div()
  function render(changed=false){if(changed&&!old)save(items);box.replaceChildren();say(t('Tugas ','Tasks ')+items.length);items.forEach(([n,d],j)=>{
   let row=line(n,d,box);if(!old)button(t('Ubah','Edit'),()=>{name.value=n;due.value=d;index=j;name.focus()},row)
   button(t('Hapus','Delete'),()=>{items.splice(j,1);index=-1;render(true)},row)
  })}render();break}
 }
}
