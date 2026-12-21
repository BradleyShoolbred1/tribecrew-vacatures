{
/* Oude link naar de privacyverklaring op de one-pager */
if(location.hash==='#privacy')location.replace('/privacy/');

const menu=document.getElementById('menu'),mk=document.querySelector('.menuknop');
const navs=[...menu.querySelectorAll('a')];
const dicht=()=>{menu.classList.remove('open');mk.setAttribute('aria-expanded','false')};
mk.addEventListener('click',()=>{const o=menu.classList.toggle('open');mk.setAttribute('aria-expanded',String(o))});
navs.forEach(a=>a.addEventListener('click',dicht));
addEventListener('keydown',e=>{if(e.key==='Escape')dicht()});
addEventListener('click',e=>{if(menu.classList.contains('open')&&!e.target.closest('.nav'))dicht()});

/* Op de homepage volgt het menu de sectie uit de adresbalk */
if(document.body.dataset.p==='home'){
  const zet=()=>{const h=location.hash||'#top';navs.forEach(a=>a.classList.toggle('on',a.getAttribute('href')===h))};
  addEventListener('hashchange',zet);zet();
}

const nb=document.querySelector('.naarboven');
const kijk=()=>nb.classList.toggle('zie',scrollY>500);
addEventListener('scroll',kijk,{passive:true});kijk();
document.querySelectorAll('a[href="#top"]').forEach(a=>a.addEventListener('click',e=>{
  e.preventDefault();history.replaceState(null,'',location.pathname+location.search);
  scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  if(document.body.dataset.p==='home')navs.forEach(n=>n.classList.toggle('on',n.getAttribute('href')==='#top'));
}));
}
