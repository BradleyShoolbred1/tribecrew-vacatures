/* TribeCrew thema: donker is standaard, licht is een keuze die onthouden wordt.
   Staat in de <head> (zonder defer) zodat de pagina meteen in het goede thema verschijnt. */
(()=>{
  const h=document.documentElement;
  /* Zet iemand onze site in een venster op zijn eigen site, dan tonen we niks behalve een link naar de echte site */
  if(self!==top){let eigen=false;try{eigen=top.location.origin===location.origin}catch(e){}
    if(!eigen){h.style.display='none';document.addEventListener('DOMContentLoaded',()=>{const a=document.createElement('a');a.href=location.href;a.target='_top';a.textContent='Open de echte site van TribeCrew';document.body.replaceChildren(a);h.style.display=''});return}}
  let t='donker';try{t=localStorage.getItem('tc-thema')||'donker';}catch(e){}
  if(t==='licht')h.dataset.thema='licht';

  const zet=n=>{
    if(n==='licht')h.dataset.thema='licht';else delete h.dataset.thema;
    try{localStorage.setItem('tc-thema',n);}catch(e){}
    const m=document.querySelector('meta[name="theme-color"]');if(m)m.content=n==='licht'?'#fbf8f5':'#0a0708';
    const b=document.querySelector('.themaknop');
    if(b){b.setAttribute('aria-label',n==='licht'?'Donkere weergave':'Lichte weergave');b.title=b.getAttribute('aria-label');}
  };

  const knop=()=>{
    const r=document.querySelector('.nav .rechts');if(!r||r.querySelector('.themaknop'))return;
    const b=document.createElement('button');b.type='button';b.className='themaknop';
    const teken=(n,o,...k)=>{const x=document.createElementNS('http://www.w3.org/2000/svg',n);for(const a in o)x.setAttribute(a,o[a]);x.append(...k);return x},
      vak=(c,...k)=>teken('svg',{class:c,viewBox:'0 0 24 24','aria-hidden':'true'},...k);
    b.append(vak('zon',teken('circle',{cx:12,cy:12,r:4.5}),teken('path',{d:'M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1'})),
      vak('maan',teken('path',{d:'M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z'})));
    b.addEventListener('click',()=>{
      const n=h.dataset.thema==='licht'?'donker':'licht';
      if(document.startViewTransition&&!matchMedia('(prefers-reduced-motion: reduce)').matches){h.classList.add('wissel');document.startViewTransition(()=>zet(n)).finished.finally(()=>h.classList.remove('wissel'));}else zet(n);
    });
    r.prepend(b);zet(h.dataset.thema==='licht'?'licht':'donker');
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',knop);else knop();
})();
