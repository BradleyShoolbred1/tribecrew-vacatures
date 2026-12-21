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

  /* groeipad: lijn vult zich tijdens scrollen, levels lichten op */
  const pad=document.querySelector('.pad'),lvls=pad?$$('.lvl',pad):[];
  const band=document.querySelector('.band'),rij=document.querySelector('.rij');
  let loop=null,laatst=scrollY,snel=0,rot=0,bezig=false;

  const tik=()=>{
    bezig=false;
    if(pad){const r=pad.getBoundingClientRect(),vh=innerHeight;
      const p=Math.min(1,Math.max(0,(vh*.8-r.top)/(vh*.45)));
      pad.style.setProperty('--vul',p.toFixed(3));
      const smal=innerWidth<=1080;
      lvls.forEach((l,i)=>{const aan=smal?l.getBoundingClientRect().top<vh*.8:p>=i/(lvls.length-1)*.98;l.classList.toggle('aan',aan);});}
    /* band: sneller (of achteruit) met scrollen, zonnetjes draaien mee */
    const d=scrollY-laatst;laatst=scrollY;
    snel=snel*.85+d*.15;rot+=d*.4;
    if(band)band.style.setProperty('--rot',rot.toFixed(1)+'deg');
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
