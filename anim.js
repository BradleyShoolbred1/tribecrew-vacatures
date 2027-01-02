/* TribeCrew animaties: knoppen, groeipad, kaarten en band.
   Geen laad-animaties. Doet niets bij "minder beweging" in de systeeminstellingen. */
(()=>{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const muis=matchMedia('(hover: hover) and (pointer: fine)').matches;
  document.documentElement.classList.add('anim');

  /* magnetische knoppen */
  if(muis)$$('.btn:not(.vac .btn),.wabtn').forEach(b=>{
    b.classList.add('mag');
    b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();
      b.classList.add('hov');
      b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.22}px,${(e.clientY-r.top-r.height/2)*.3}px)`;});
    b.addEventListener('pointerleave',()=>{b.classList.remove('hov');b.style.transform='';});
  });

  /* kaarten kantelen licht */
  if(muis)$$('.vac,.wie').forEach(k=>{
    k.classList.add('tilt');
    k.addEventListener('pointermove',e=>{const r=k.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
      k.classList.add('hov');
      k.style.setProperty('--mx',x*100+'%');k.style.setProperty('--my',y*100+'%');
      k.style.transform=`perspective(900px) rotateX(${(.5-y)*5}deg) rotateY(${(x-.5)*6}deg) translateY(-4px)`;});
    k.addEventListener('pointerleave',()=>{k.classList.remove('hov');k.style.transform='';});
  });

  /* ---- uit het prototype: verschijnen bij het scrollen. Wat bij het openen al in beeld staat, blijft gewoon staan. */
  const later=el=>el.getBoundingClientRect().top>innerHeight*.92;
  const oog=new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){x.target.classList.add('zien');oog.unobserve(x.target)}}),{rootMargin:'0px 0px -12% 0px'});
  const woorden=h=>{let i=0;const loop=n=>[...n.childNodes].forEach(k=>{
    if(k.nodeType===1)return loop(k);
    if(k.nodeType!==3||!k.data.trim())return;
    const f=document.createDocumentFragment();
    k.data.split(/(\s+)/).forEach(w=>{if(!w)return;if(!w.trim()){f.append(' ');return}
      const a=document.createElement('span'),b=document.createElement('span');a.className='wd';b.textContent=w;b.style.setProperty('--i',i++);a.append(b);f.append(a)});
    k.replaceWith(f)});loop(h)};
  const begin=()=>{
    $$('main h2').filter(later).forEach(h=>{if(h.closest('[hidden],#privacy,.cookiepagina'))return;woorden(h);oog.observe(h)});
    $$('.metfoto>.tegel>img,.over>figure>img,.verhaal figure>img').forEach(b=>{if(later(b)){b.classList.add('schuif-in');oog.observe(b.parentElement)}});
    [['.tijdlijn','li'],['.chat','.scherm>p']].forEach(([a,b])=>$$(a).forEach(r=>{if(!later(r))return;r.classList.add('rijtje');$$(b,r).forEach((s,i)=>{s.classList.add('stukje');s.style.setProperty('--i',i)});oog.observe(r)}));
  };
  if(document.readyState==='complete')begin();else addEventListener('load',begin);


  /* stappenlijn op Crew nodig: de lijn loopt van 1 naar 4 en zet elke stap aan. Op de telefoon loopt hij mee met het scrollen */
  const lijn=document.querySelector('.toog.vanaf');
  if(lijn)addEventListener('load',()=>{
    const st=[...lijn.children];if(!later(lijn))return;
    lijn.classList.add('wacht');
    const aan=i=>{const smal=innerWidth<=760,r=lijn.getBoundingClientRect(),v=st[i+1]?.getBoundingClientRect();
      st.slice(0,i+1).forEach(x=>x.classList.add('aan'));
      lijn.style.setProperty('--tot',v?(smal?(v.top-r.top)/r.height:(v.left-r.left)/r.width):1)};
    const kijk=new IntersectionObserver(l=>l.forEach(x=>{if(!x.isIntersecting)return;kijk.unobserve(x.target);
      if(innerWidth<=760)aan(st.indexOf(x.target));
      else{st.forEach(s=>kijk.unobserve(s));st.forEach((s,i)=>setTimeout(aan,i*620,i))}}),{rootMargin:'0px 0px -26% 0px'});
    st.forEach(s=>kijk.observe(s))});

  /* groeipad: komt het in beeld, dan loopt de lijn in één keer helemaal door */
  const pad=document.querySelector('.pad'),lvls=pad?$$('.lvl',pad):[];
  const rij=document.querySelector('.rij');
  let loop=null,laatst=scrollY,snel=0,bezig=false;

  const tik=()=>{
    bezig=false;
    if(pad){const vh=innerHeight,smal=innerWidth<=1080,start=smal||pad.getBoundingClientRect().top<vh*.8;
      if(start)pad.classList.add('loopt');
      lvls.forEach(l=>{if(smal?l.getBoundingClientRect().top<vh*.8:start)l.classList.add('aan');});}
    /* band: sneller (of achteruit) met scrollen */
    const d=scrollY-laatst;laatst=scrollY;
    snel=snel*.85+d*.15;
    if(!loop&&rij)loop=rij.getAnimations()[0]||null;
    if(loop){const v=1+Math.min(Math.abs(snel)*.12,5);loop.playbackRate=snel<-1?-v:v;}
    if(Math.abs(snel)>.05){vraag();}
  };
  const vraag=()=>{if(!bezig){bezig=true;requestAnimationFrame(tik);}};
  addEventListener('scroll',vraag,{passive:true});
  addEventListener('resize',vraag);
  tik();

  /* inzoomen: het aangeklikte stuk wordt de bovenkant van de nieuwe pagina */
  if('onpagereveal' in window||document.startViewTransition){
    document.addEventListener('click',e=>{
      const a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank')return;
      const u=new URL(a.href,location.href);
      if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash))return;
      document.querySelectorAll('.zoombron').forEach(x=>x.classList.remove('zoombron'));
      document.querySelectorAll('[data-zoom]').forEach(x=>x.style.viewTransitionName='none');
      (a.closest('.kaart,.vac,.lvl,.stap,.cijfers>div')||a).classList.add('zoombron');
    });
    addEventListener('pageshow',()=>{document.querySelectorAll('.zoombron').forEach(x=>x.classList.remove('zoombron'));document.querySelectorAll('[data-zoom]').forEach(x=>x.style.viewTransitionName='');});
  }
})();
