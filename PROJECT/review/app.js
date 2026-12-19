'use strict';
const $=id=>document.getElementById(id);
const words={
 title:['Meja telaah lokal','Local review desk'],
 lead:['Buka kedua tautan untuk memeriksa halaman asli dan keadaan interaktifnya. Kolom di bawah hanya memuat teks statis, termasuk bagian tertutup, label dan deskripsi.','Open both links to check the live pages and interactions. The columns show static text only, including closed sections, labels and descriptions.'],
 identity:['Sidik SHA-256 situs','Website SHA-256'],
 find:['Cari ID atau judul','Find an ID or title'],page:['Pasangan halaman','Page pair'],next:['Berikutnya','Next pair'],
 record:['Catat pengamatan','Record an observation'],reviewer:['Nama atau kode peninjau dan peran','Reviewer name or code and role'],kind:['Jenis telaah','Review type'],
 semantic:['Kesetaraan makna','Semantic equivalence'],reader:['Pembaca layar','Screen reader'],
 env:['Perangkat, browser, versi, tema dan teknologi bantu','Device, browser, versions, theme and assistive technology'],
 step:['Bahasa, bagian, langkah dan hasil yang diharapkan','Language, section, steps and expected result'],
 notes:['Kutipan kedua bahasa dan alasan penilaian','Excerpts from both languages and reasoning'],
 heard:['Ucapan yang benar-benar terdengar dan dampaknya','What was actually spoken and its effect'],
 outcome:['Penilaian per pengamatan','Observation outcome'],choose:['Pilih setelah memeriksa','Choose after inspection'],ok:['Sesuai','As expected'],issue:['Ada masalah','Issue found'],unclear:['Belum dapat dipastikan','Inconclusive'],
 attest:['Saya sendiri telah melakukan pemeriksaan ini dan mencatat hasil yang saya amati.','I performed this check myself and recorded what I observed.'],
 save:['Catat di sesi ini','Add to this session'],log:['Catatan sesi','Session notes'],
 privacy:['Catatan hanya ada di memori tab. Ekspor sebelum menutup. Jangan sertakan data pribadi yang tidak diperlukan. Catatan ini tidak mengubah status rilis.','Notes stay in this tab’s memory. Export before closing. Avoid unnecessary personal information. Notes do not change release status.'],
 download:['Ekspor JSON','Export JSON'],restore:['Gabungkan catatan dari versi situs ini','Merge notes from this website build'],
 semantics:['Periksa negasi, angka, contoh, syarat, jawaban dan istilah. Cocokkan prompt eksekusi apa adanya. Catat perbedaan yang disengaja dan kekurangan secara terpisah.','Check negation, numbers, examples, conditions, answers and terminology. Match execution prompts verbatim. Distinguish intentional adaptations from errors.'],
 listening:['Uji dengan pembaca layar aktif. Gunakan Tab, Shift+Tab, Enter, Spasi dan Escape. Periksa pengumuman nama, peran, perubahan status, galat dan fokus ketika berpindah bahasa.','Use a running screen reader. Try Tab, Shift+Tab, Enter, Space and Escape. Check announcements of names, roles, state changes, errors and focus on language change.'],
 counts:['Pasangan yang cocok','Matching pairs'],empty:['Tidak ada pasangan yang cocok.','No matching pair.'],fail:['Teks tidak tersedia. Coba lagi.','Text unavailable. Retry.'],
 err:['Berkas tidak sesuai format atau versi situs. Catatan sesi tidak berubah.','File format or website build mismatch. Session notes unchanged.'],
 count:['Catatan dalam memori','Notes in memory'],dirty:['Selesaikan catatan atau kosongkan isinya sebelum pindah halaman.','Complete the note or clear it before changing pages.'],
 missing:['Isi bidang yang wajib.','Complete required fields.']
};
let english=false,info,rows=[],current=-1,sequence=0,notes=[],unsaved=false;
const t=key=>words[key][Number(english)];
const values=['reviewer','kind','env','step','actual','outcome'];
const dirty=()=>$('actual').value||$('step').value||$('human').checked||$('outcome').value;
function instructions(){
 const listening=$('kind').value==='reader';
 $('guide').textContent=t(listening?'listening':'semantics');
 $('observed').textContent=t(listening?'heard':'notes');
}
function translate(){
 document.documentElement.lang=english?'en':'id';
 document.title=t('title')+' · Jago Prompt';
 $('locale').textContent=english?'Bahasa Indonesia':'English';
 $('locale').lang=english?'id':'en';
 for(const node of document.querySelectorAll('[data-t]'))node.textContent=t(node.dataset.t);
 instructions();renderNotes();
}
function renderNotes(){
 $('log').replaceChildren();
 for(const n of notes.slice(-30).reverse()){
  const li=document.createElement('li');
  li.textContent=[n.key,t(n.kind),t(n.outcome),n.reviewer,n.time,n.step,n.actual].join(' · ');
  $('log').append(li);
 }
 $('download').disabled=!notes.length;
 $('feedback').textContent=t('count')+' · '+notes.length;
}
function select(){
 const q=$('find').value.trim().toLowerCase();
 rows=info.records.map((r,i)=>({r,i})).filter(({r})=>[r.key,...Object.values(r.titles)].some(v=>v.toLowerCase().includes(q)));
 const options=rows.map(({r,i})=>new Option(r.key+' · '+r.titles[english?'en':'id'],i));
 $('page').replaceChildren(...options);
 if(rows.some(x=>x.i===current))$('page').value=String(current);
 openPair();
}
async function openPair(){
 const i=$('page').value===''?-1:Number($('page').value);
 if(i!==current&&dirty()){
  $('find').value='';$('status').textContent=t('dirty');
  $('page').replaceChildren();$('page').append(new Option(info.records[current].key,current));
  $('next').disabled=true;
  return;
 }
 current=i;
 const token=++sequence;
 const r=info.records[i];
 $('next').disabled=!r||$('page').selectedIndex>=rows.length-1;
 document.querySelector('form button').disabled=true;
 for(const lang of ['id','en']){
  $(lang).hidden=!r;$('text-'+lang).textContent='';
  if(r){$(lang).textContent=r.titles[lang]+' ↗';$(lang).href='/'+r.paths[lang];}
 }
 $('status').textContent=r?t('counts')+' · '+rows.length+' / '+info.records.length+' · '+r.key:t('empty');
 if(!r)return;
 try{
  const response=await fetch('pair?'+i);
  if(!response.ok)throw Error();
  const text=await response.json();
  if(token!==sequence)return;
  for(const lang of ['id','en']){$('text-'+lang).textContent=text[lang];$('text-'+lang).scrollTop=0;}
  document.querySelector('form button').disabled=false;
 }catch{if(token===sequence)$('status').textContent=t('fail');}
}
function valid(n){
 const keys=['key','time','human',...values];
 return n&&Object.keys(n).length===keys.length&&keys.every(k=>Object.hasOwn(n,k))&&
  n.human===true&&info.records.some(r=>r.key===n.key)&&['semantic','reader'].includes(n.kind)&&
  ['ok','issue','unclear'].includes(n.outcome)&&typeof n.time==='string'&&new Date(n.time).toISOString()===n.time&&
  values.every(k=>typeof n[k]==='string'&&n[k].trim()&&n[k].length<=($(k).maxLength||50));
}
function add(evt){
 evt.preventDefault();
 if(current<0||!$('human').checked)return;
 const n={key:info.records[current].key,time:new Date().toISOString(),human:true};
 for(const id of values)n[id]=$(id).value.trim();
 if(!valid(n)){$('feedback').textContent=t('missing');return;}
 notes.push(n);unsaved=true;
 for(const id of ['step','actual','outcome'])$(id).value='';
 $('human').checked=false;
 renderNotes();select();
}
function exportNotes(){
 const data={version:info.version,site:info.site,notes};
 const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));
 const a=document.createElement('a');
 a.download='review-'+info.site.slice(0,12)+'.json';a.href=url;a.click();
 setTimeout(()=>URL.revokeObjectURL(url),30000);unsaved=false;
}
async function merge(){
 const input=$('restore'),file=input.files[0];
 if(!file)return;
 try{
  if(file.size>16000000)throw Error();
  const doc=JSON.parse(await file.text());
  if(doc.version!==info.version||doc.site!==info.site||!Array.isArray(doc.notes)||!doc.notes.every(valid))throw Error();
  const normalized=n=>JSON.stringify(n,Object.keys(n).sort());
  notes=[...new Map([...notes,...doc.notes].map(n=>[normalized(n),n])).values()];
  renderNotes();unsaved=true;
 }catch{$('feedback').textContent=t('err');}
 finally{input.value='';}
}
async function start(){
 translate();
 const resp=await fetch('routes.json');if(!resp.ok)throw Error();
 info=await resp.json();$('identity').textContent=info.site;
 $('locale').onclick=()=>{english=!english;translate();select();};
 $('find').oninput=()=>{if(dirty()){$('status').textContent=t('dirty');return;}select();};
 $('page').onchange=openPair;
 $('next').onclick=()=>{$('page').selectedIndex++;openPair();};
 $('kind').onchange=()=>{$('human').checked=false;instructions();};
 $('restore').onchange=merge;
 $('download').onclick=exportNotes;
 document.querySelector('form').onsubmit=add;
 window.onbeforeunload=e=>{if(unsaved||dirty()){e.preventDefault();e.returnValue=true;}};
 select();
}
start().catch(()=>{$('status').textContent=t('fail');});
