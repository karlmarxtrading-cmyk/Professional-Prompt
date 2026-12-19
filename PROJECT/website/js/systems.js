'use strict';
(()=>{
  const {get,tr,locales}=window.Jago;
  const $=id=>document.getElementById(id);
  const root=document.documentElement;
  function reveal(){
    const target=$(location.hash.slice(1));
    if(!target)return;
    let panel=target.closest('details');
    while(panel){panel.open=true;panel=panel.parentElement.closest('details');}
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  if(!$('sx-q')){
    const panel=$('feedback');
    if(panel)panel.addEventListener('toggle',()=>{
      const url=new URL(location.href);
      if(panel.open){
        if($(url.hash.slice(1))?.closest('#feedback'))return;
        url.hash='feedback';
      }else if($(url.hash.slice(1))?.closest('#feedback'))url.hash='practice';
      else return;
      history.replaceState(null,'',url);
      locales();
    });
    reveal();
    window.addEventListener('hashchange',reveal);
    return;
  }
  const lessons=[...document.querySelectorAll('[data-lesson]')];
  const q=$('sx-q'),status=$('sx-status');
  let bank,loading,timer;
  const normalize=s=>s.toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const state=()=>new URL(location.href);
  function persist(key,value){
    const url=state();
    if(value)url.searchParams.set(key,value);else url.searchParams.delete(key);
    history.replaceState(null,'',url);
    locales();
  }
  function resume(){
    const container=$('sx-resume');
    container.replaceChildren();
    const done=x=>get('done.SX-'+x.dataset.lesson)==='1';
    const next=lessons.find(x=>!done(x));
    if(!lessons.some(done))return;
    const a=document.createElement('a');
    a.href=next?next.querySelector('a').href:'#map';
    a.textContent=next?tr('Lanjutkan','Resume')+' · '+next.querySelector('strong').firstChild.textContent:tr('Semua selesai. Tinjau lagi','All complete. Review');
    container.append(a);
  }
  function score(which){
    const right=which==='right',wrong=which==='wrong';
    $('sx-score').textContent=right?'50%':wrong?'75%':'60%';
    $('sx-fraction').textContent=right?'2 / 4':wrong?'3 / 4':'3 / 5';
    $('sx-reason').textContent=right?tr('Satu jawaban benar ikut dikeluarkan. Pembilang dan penyebut sama-sama turun satu.','One correct answer is removed. Both numerator and denominator fall by one.'):wrong?tr('Tiga jawaban benar tetap dihitung. Hanya penyebut yang berkurang.','All three correct answers still count. Only the denominator falls.'):tr('Prediksi dulu. Apakah pembilang juga berubah?','Predict first. Will the numerator change too?');
    for(const b of document.querySelectorAll('[data-score]'))b.setAttribute('aria-pressed',String(which===b.dataset.score));
  }
  for(const b of document.querySelectorAll('[data-score]'))b.onclick=()=>{
    const choice=b.getAttribute('aria-pressed')==='true'?'':b.dataset.score;
    score(choice);persist('case',choice);
  };
  async function filter(){
    const query=normalize(q.value);
    const words=query.split(' ');
    let limited=false;
    if(query&&!bank){
      status.textContent=tr('Membaca indeks…','Reading index…');
      try{
        if(!loading)loading=fetch(root.dataset.root+'data/search/'+root.lang+'-systems.json').then(r=>{if(!r.ok)throw Error();return r.json()});
        bank=await loading;
      }catch{limited=true;loading=null;}
      if(query!==normalize(q.value))return;
    }
    let n=0;
    for(const li of lessons){
      const id=li.dataset.lesson;
      const values=normalize(li.textContent+' '+(bank?.[id]||''));
      const hit=/^[va]\d\d$/.test(query)?normalize(li.textContent).split(' ').includes(query):words.every(w=>values.includes(w));
      li.hidden=!hit;
      if(hit)n++;
    }
    for(const section of document.querySelectorAll('.sx .mc-part'))section.hidden=!section.querySelector('li:not([hidden])');
    status.textContent=(limited?tr('Indeks tidak tersedia. Hanya judul dan kode. Coba lagi. ','Index unavailable. Titles and codes only. Retry. '):'')+(n?n+' '+tr('topik',n===1?'topic':'topics'):tr('Tidak ada hasil. Ubah kata kunci atau pilih Hapus.','No results. Change keywords or choose Clear.'));
  }
  q.addEventListener('input',()=>{clearTimeout(timer);persist('q',q.value.trim());timer=setTimeout(filter,75)});
  $('sx-clear').onclick=()=>{q.value='';persist('q','');filter();q.focus()};
  function restore(){
    const p=state().searchParams;
    q.value=(p.get('q')||'').slice(0,120);score(p.get('case'));filter();resume();
  }
  restore();
  window.addEventListener('pageshow',restore);
  window.addEventListener('popstate',restore);
  window.addEventListener('storage',resume);
})();
