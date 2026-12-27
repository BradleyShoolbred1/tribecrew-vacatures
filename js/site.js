{
/* Oude link naar de privacyverklaring op de one-pager */
if(location.hash==='#privacy')location.replace('/privacy/');

const menu=document.getElementById('menu'),mk=document.querySelector('.menuknop');
const navs=[...menu.querySelectorAll('a')];
const dicht=()=>{menu.classList.remove('open');mk.setAttribute('aria-expanded','false')};
mk.addEventListener('click',e=>{const o=menu.classList.toggle('open');mk.setAttribute('aria-expanded',String(o));
  // met het toetsenbord geopend: meteen naar de eerste link
  if(o&&e.detail===0)setTimeout(()=>menu.querySelector('a').focus(),60)});
navs.forEach(a=>a.addEventListener('click',dicht));
addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open')){dicht();mk.focus()}});
addEventListener('click',e=>{if(menu.classList.contains('open')&&!e.target.closest('.nav'))dicht()});

/* Op de homepage volgt het menu de sectie uit de adresbalk */
if(document.body.dataset.p==='home'){
  const zet=()=>{const h=location.hash||'#top';navs.forEach(a=>a.classList.toggle('on',a.getAttribute('href')===h))};
  addEventListener('hashchange',zet);zet();
}

/* Binnenkomen op een kopje van een andere pagina (bijv. /over-tribecrew/#team): zeker weten dat we daar ook uitkomen */
addEventListener('load',()=>{const h=location.hash.slice(1),d=h&&document.getElementById(h);
  if(d&&scrollY<10)d.scrollIntoView({behavior:'instant'})});

/* Uitklapmenu Over ons */
const sub=document.querySelector('.sub'),sk=sub.querySelector('.subknop');
const klap=o=>{sub.classList.toggle('open',o);sk.setAttribute('aria-expanded',String(o))};
sk.addEventListener('click',()=>klap(!sub.classList.contains('open')));
addEventListener('click',e=>{if(!e.target.closest('.sub'))klap(false)});
sub.addEventListener('focusout',e=>{if(e.relatedTarget&&!sub.contains(e.relatedTarget))klap(false)});
sub.addEventListener('keydown',e=>{if(e.key==='Escape'){klap(false);sk.focus()}});
sub.querySelectorAll('.submenu a').forEach(a=>a.addEventListener('click',()=>klap(false)));

const nb=document.querySelector('.naarboven');
const kijk=()=>nb.classList.toggle('zie',scrollY>500);
addEventListener('scroll',kijk,{passive:true});kijk();
document.querySelectorAll('a[href="#top"]').forEach(a=>a.addEventListener('click',e=>{
  e.preventDefault();history.replaceState(null,'',location.pathname+location.search);
  scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  if(document.body.dataset.p==='home')navs.forEach(n=>n.classList.toggle('on',n.getAttribute('href')==='#top'));
}));

/* Aanmelden: keuzes en naam in het WhatsApp-bericht zetten. Er gaat niks naar deze site. */
document.querySelectorAll('.meldform').forEach(f=>{
  const knop=f.querySelector('.wabtn'),mail=f.querySelector('.meldmail'),vb=f.querySelector('.voorbeeld'),ok=f.querySelector('.gelukt'),tip=f.querySelector('.tip');
  /* Alleen met toestemming (js/cookies.js). Nooit de naam, leeftijd of woonplaats zelf, alleen of het veld is ingevuld. */
  const meet=n=>{const d=new FormData(f);window.posthog?.capture?.(n,{functies:d.getAll('functie'),zoekt:d.get('zoek')||null,samen:!!d.get('samen'),
    naam_ingevuld:!!(d.get('naam')||'').trim(),leeftijd_ingevuld:!!(d.get('leeftijd')||'').trim(),plaats_ingevuld:!!(d.get('plaats')||'').trim()})};
  const zet=()=>{
    const d=new FormData(f),fu=d.getAll('functie'),echt=fu.filter(x=>x!=='Weet ik nog niet');
    const naam=(d.get('naam')||'').trim(),plaats=(d.get('plaats')||'').trim(),zoek=d.get('zoek'),jaar=(d.get('leeftijd')||'').replace(/\D/g,'');
    const t=['Hoi TribeCrew! Ik wil me graag aanmelden.'];
    if(echt.length)t.push('Dit lijkt me leuk: '+echt.join(', ')+'.');
    else if(fu.length)t.push('Ik weet nog niet welke functie bij me past.');
    if(zoek)t.push('Ik zoek '+zoek+'.');
    if(d.get('samen'))t.push('Ik kom graag samen met een vriend of vriendin.');
    if(jaar)t.push('Ik ben '+jaar+' jaar.');
    if(plaats)t.push('Ik woon in '+plaats+'.');
    t.push(naam?'Mijn naam is '+naam+'.':'Mijn naam is ');
    /* Vriendelijke tip bij de leeftijd, houdt niemand tegen */
    tip.textContent=jaar.length<2||jaar>16&&jaar<80?'':jaar<17?'Je kunt bij ons beginnen vanaf 17 jaar. App gerust, dan kijken we wat er kan.':'Klopt je leeftijd?';
    /* Laat zien wat er verstuurd wordt, zodra er iets is ingevuld */
    vb.hidden=!(fu.length||zoek||jaar||plaats||naam||d.get('samen'));vb.lastElementChild.textContent=t.join('\n')+(naam?'':'…');
    const b=encodeURIComponent(t.join('\n'));
    knop.href='https://wa.me/'+f.dataset.wa+'?text='+b;
    mail.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Aanmelding TribeCrew')+'&body='+b;
  };
  f.elements.leeftijd.addEventListener('input',e=>{const s=e.target.value.replace(/\D/g,'');if(s!==e.target.value)e.target.value=s});
  /* 'Weet ik nog niet' en een gekozen functie sluiten elkaar uit */
  const functies=[...f.querySelectorAll('input[name=functie]')],kies=c=>{if(c.checked)functies.forEach(x=>{if(x!==c&&(c.value==='Weet ik nog niet'||x.value==='Weet ik nog niet'))x.checked=false})};
  f.addEventListener('change',e=>{if(e.target.name==='functie')kies(e.target)});
  f.addEventListener('input',zet);f.addEventListener('change',zet);
  /* Telefoon: twee korte schermen in plaats van één lang formulier (de stijl staat in css/pagina.css) */
  const kop=f.querySelector('.fkop'),naarStap=n=>{f.dataset.stap=n;kop.firstElementChild.textContent='Stap '+n+' van 2';
    const r=f.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)scrollTo({top:scrollY+r.top-16,behavior:'instant'})};
  f.classList.add('stapt');f.dataset.stap=1;kop.hidden=false;kop.firstElementChild.textContent='Stap 1 van 2';kop.firstElementChild.tabIndex=-1;
  const verder=f.querySelector('.verder');verder.hidden=false;
  const klein=()=>getComputedStyle(verder).display!=='none',naarTwee=()=>{naarStap(2);kop.firstElementChild.focus({preventScroll:true});meet('aanmelden_stap_2')};
  verder.addEventListener('click',naarTwee);
  /* Enter: naar het volgende veld, pas bij het laatste veld versturen */
  f.addEventListener('keydown',e=>{if(e.key!=='Enter'||!e.target.matches('input'))return;e.preventDefault();
    if(e.target.type!=='text'){if(klein()&&f.dataset.stap==='1')naarTwee();return}
    const v=[...f.querySelectorAll('.velden input')],n=v[v.indexOf(e.target)+1];n?n.focus():knop.click()});
  kop.querySelector('.terug').addEventListener('click',()=>{naarStap(1);kop.firstElementChild.focus({preventScroll:true})});
  f.addEventListener('submit',e=>{e.preventDefault();zet();knop.click()});
  /* Zonder naam: één keer vragen, daarna mag het gewoon */
  let gevraagd=false;
  knop.addEventListener('click',e=>{if(!f.elements.naam.value.trim()&&!gevraagd){e.preventDefault();gevraagd=true;ok.textContent='Vul je naam nog even in, dan weten we wie je bent. Liever niet? Tik dan nog een keer op de knop.';f.elements.naam.focus();return}
    ok.textContent='WhatsApp gaat open. Druk daar nog op versturen, dan hebben wij je appje. Gebeurt er niks? Stuur dan een mail via de link hieronder.';meet('whatsapp_geopend')});
  mail.addEventListener('click',()=>meet('mail_geopend'));
  f.addEventListener('change',()=>meet('aanmelden_begonnen'),{once:true});
  /* Knop bij een vacature: die functie staat alvast aangevinkt */
  document.addEventListener('click',e=>{const a=e.target.closest('[data-functie]');if(!a)return;
    functies.forEach(c=>{if(c.value===a.dataset.functie){c.checked=true;kies(c)}});f.dataset.stap=1;kop.firstElementChild.textContent='Stap 1 van 2';zet()});
  addEventListener('pageshow',zet);zet();
});

/* Open diensten uit Fleks (data/diensten.json, elk uur ververst). Leeg, voorbij of te oud: het blok blijft weg */
const open_=document.getElementById('diensten');
if(open_)fetch('/data/diensten.json',{cache:'no-cache'}).then(r=>r.json()).then(d=>{
  const nu=new Date(),vandaag=nu.toLocaleDateString('sv-SE',{timeZone:'Europe/Amsterdam'});
  if(!d.bijgewerkt||nu-new Date(d.bijgewerkt)>2*864e5)return;
  const rij=d.diensten.filter(x=>x.datum>vandaag).slice(0,6);if(!rij.length)return;
  const maak=(t,k,x)=>{const n=document.createElement(t);if(k)n.className=k;n.textContent=x||'';return n};
  const ul=open_.querySelector('ul');
  rij.forEach(x=>{const dag=new Date(x.datum+'T12:00:00'),deel=o=>dag.toLocaleDateString('nl-NL',o).replace('.','');
    const li=maak('li','kaart'),tm=maak('time','');tm.dateTime=x.datum;tm.append(maak('small','',deel({weekday:'short'})),maak('b','',String(dag.getDate())),maak('small','',deel({month:'short'})));
    const m=maak('div','');m.append(maak('h3','',x.functie),maak('p','',x.plaats+', '+(x.eind?x.begin+' tot '+x.eind:'vanaf '+x.begin)));
    const a=maak('a','btn ol','Meld je aan');a.href='#aanmelden';a.dataset.functie=x.functie;a.setAttribute('aria-label','Meld je aan voor '+x.functie+' in '+x.plaats);
    li.append(tm,m,a);ul.append(li)});
  open_.hidden=false}).catch(()=>{});

/* Crew inloggen: op een telefoon alleen de knop van je eigen appwinkel */
const soort=/android/i.test(navigator.userAgent)?'android':/iphone|ipad|ipod/i.test(navigator.userAgent)?'ios':'';
if(soort)document.querySelectorAll('[data-app]').forEach(a=>{if(a.dataset.app!==soort)a.remove();else{a.textContent='Open de crew-app';document.querySelectorAll('[data-crewapp]').forEach(k=>{k.href=a.href;k.target='_blank';k.rel='noopener'})}});

/* Loon per week uitrekenen (/loon/) */
const rek=document.querySelector('.rekenaar');
if(rek){
  const uit=rek.querySelector('.uitkomst'),geld=n=>'€'+n.toLocaleString('nl-NL',{minimumFractionDigits:2,maximumFractionDigits:2});
  const reken=()=>{const d=new FormData(rek),u=+d.get('uren'),l=+d.get('rl');rek.querySelector('.uren').textContent=u+' uur';rek.elements.uren.setAttribute('aria-valuetext',u+' uur');
    rek.elements.uren.style.setProperty('--v',(u-4)/36*100+'%');
    const was=uit.children[1].textContent;uit.children[1].textContent=geld(u*l);if(was&&was!==geld(u*l)){uit.children[1].classList.remove('tik');void uit.offsetWidth;uit.children[1].classList.add('tik')}uit.children[2].textContent=u+' uur × '+geld(l)+' per uur. In vier weken is dat '+geld(u*l*4)+'.'};
  rek.addEventListener('input',reken);rek.addEventListener('submit',e=>e.preventDefault());reken();rek.closest('section').hidden=false;
}

/* Telefoon: aanmeldknop onderin zodra je voorbij de kop bent, weg als het formulier in beeld is */
const doel=document.getElementById('aanmelden');
if(doel){
  const m=document.createElement('a');m.className='meldvast';m.href='#aanmelden';m.textContent='Meld je aan';document.body.append(m);
  let bij=false;const toon=()=>{const z=!bij&&scrollY>500;m.classList.toggle('zie',z);m.tabIndex=z?0:-1};
  const vormen=[doel,document.querySelector('.waband'),document.querySelector('footer')].filter(Boolean),zicht=new Set();
  const io=new IntersectionObserver(l=>{l.forEach(e=>e.isIntersecting?zicht.add(e.target):zicht.delete(e.target));bij=zicht.size>0;document.body.classList.toggle('bijform',zicht.has(doel));toon()});
  vormen.forEach(v=>io.observe(v));addEventListener('scroll',toon,{passive:true});toon();
}
}
