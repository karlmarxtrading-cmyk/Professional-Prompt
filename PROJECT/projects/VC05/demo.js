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

 case 'VC05':{
  const list=[['Sora',1,t('Identitas visual untuk kedai teh.','Visual identity for a tea room.')],['Arus',2,t('Situs peta sungai dengan tiga lapisan.','River map website with three layers.')],['Loka',1,t('Kemasan kertas untuk kebun lokal.','Paper packaging for a local farm.')]]
  const s=select(t('Bidang','Discipline'),[t('Semua','All'),t('Desain','Design'),'Web'],()=>{history.replaceState(null,'',location.pathname+location.search);view()})
  let box=div();function view(){box.replaceChildren();say('');let entry=list.find(x=>location.hash==='#work-'+x[0])
   if(entry&&!old){make('h3',entry[0],box);make('p',entry[2],box);make('a',t('Kembali','Back'),box).href='#works';return}
   for(let [n,k] of list)if(!+s.value||k===+s.value)make('a',n,box,'btn btn-ghost').href=old?'#works':'#work-'+n
  }window.addEventListener('hashchange',view);view();break}
 }
}
