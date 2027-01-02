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
  const zet=()=>{const h=location.hash||'#top',l=navs.find(a=>a.getAttribute('href')===h),hoofd=l&&(l.closest('.sub')?.querySelector('a')||l);navs.forEach(a=>a.classList.toggle('on',a===hoofd))};
  addEventListener('hashchange',zet);zet();
}

/* Binnenkomen op een kopje van een andere pagina (bijv. /over-tribecrew/#team): zeker weten dat we daar ook uitkomen */
addEventListener('load',()=>{const h=location.hash.slice(1),d=h&&document.getElementById(h);
  if(d&&scrollY<10)d.scrollIntoView({behavior:'instant'})});

/* Uitklapmenu's. In de balk staat er steeds één open; op de telefoon blijven ze open staan, anders verspringt de lijst onder je duim */
const telmenu=matchMedia('(max-width:1080px)');
const subs=[...document.querySelectorAll('.sub')];
const klap=(sub,o)=>{sub.classList.toggle('open',o);sub.querySelector('.subknop').setAttribute('aria-expanded',String(o))};
subs.forEach(sub=>{
  const sk=sub.querySelector('.subknop');
  sk.addEventListener('click',()=>{const o=!sub.classList.contains('open');telmenu.matches?klap(sub,o):subs.forEach(x=>klap(x,x===sub&&o))});
  sub.addEventListener('focusout',e=>{if(!telmenu.matches&&e.relatedTarget&&!sub.contains(e.relatedTarget))klap(sub,false)});
  sub.addEventListener('keydown',e=>{if(e.key==='Escape'&&sub.classList.contains('open')){e.stopPropagation();klap(sub,false);sk.focus()}});
  sub.querySelectorAll('.submenu a').forEach(a=>a.addEventListener('click',()=>klap(sub,false)));
});
addEventListener('click',e=>{if(!e.target.closest('.sub'))subs.forEach(x=>klap(x,false))});

const nb=document.querySelector('.naarboven');
const kijk=()=>nb.classList.toggle('zie',scrollY>500);
addEventListener('scroll',kijk,{passive:true});kijk();
document.querySelectorAll('a[href="#top"]').forEach(a=>a.addEventListener('click',e=>{
  e.preventDefault();history.replaceState(null,'',location.pathname+location.search);
  scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  if(document.body.dataset.p==='home')navs.forEach(n=>n.classList.toggle('on',n.getAttribute('href')==='#top'));
}));

/* Aanmelden: keuzes en naam in het WhatsApp-bericht zetten. Er gaat niks naar deze site. */
document.querySelectorAll('.meldform:not(.aanvraag)').forEach(f=>{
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

/* Aanvraag van een klant (/personeel-nodig/): aantallen, datum en tijden in het bericht zetten. Er gaat niks naar deze site. */
document.querySelectorAll('.meldform.aanvraag').forEach(f=>{
  const q=x=>f.querySelector(x),knop=q('.wabtn'),mail=q('.meldmail'),vb=q('.voorbeeld'),ok=q('.gelukt'),tip=q('.tip'),fout=q('.fout'),el=f.elements;
  const soort=()=>q('[name=soort]:checked');
  const meer=q('.meerfn small'),meerstd=meer.textContent,velden=[...f.querySelectorAll('[data-rol]')],aantal=i=>Math.min(99,+i.value.replace(/\D/g,'')||0);
  const dag=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  const min=t=>{const[a,b]=t.split(':');return a*60+ +b};
  /* Eindigt de dienst eerder dan hij begint, dan loopt hij door na middernacht */
  const minuten=()=>el.van.value&&el.tot.value?(min(el.tot.value)-min(el.van.value)+1440)%1440:null;
  const duur=m=>{const u=Math.floor(m/60),r=m%60;return(u?u+' uur':'')+(u&&r?' en ':'')+(r?r+' minuten':'')};
  /* Het eerste wat nog niet klopt: [melding, veld] */
  const mis=()=>{
    if(!velden.some(aantal))return['Kies eerst wie je nodig hebt.',velden[0].nextElementSibling];
    if(el.datum.validity.badInput)return['Deze datum klopt niet. Kijk hem nog even na.',el.datum];
    if(!el.datum.value)return['Kies nog een datum.',el.datum];
    if(el.datum.value<dag())return['Deze datum is al geweest. Kies een nieuwe datum.',el.datum];
    if(el.datum.value>'2099')return['Kijk het jaartal nog even na.',el.datum];
    if(el.van.validity.badInput||!el.van.value&&el.tot.value)return['Vul ook in hoe laat het begint.',el.van];
    if(el.tot.validity.badInput||el.van.value&&!el.tot.value)return['Vul ook in tot hoe laat het duurt.',el.tot];
    const m=minuten();
    if(m===0)return['De begintijd en eindtijd zijn hetzelfde. Kijk ze nog even na.',el.tot];
    if(m!==null&&m<180)return['Een dienst duurt minimaal 3 uur. Dit is '+duur(m)+'.',el.tot];
    if(!el.naam.value.trim())return['Vul je naam nog in, dan weet Bradley wie hij aan de lijn krijgt.',el.naam];
  };
  const zet=()=>{
    const m=minuten(),pl=el.plaats.value.trim(),crew=velden.filter(aantal),nacht=m&&min(el.tot.value)<min(el.van.value)&&min(el.tot.value)>0;
    velden.forEach(i=>i.closest('.aantal').classList.toggle('op',aantal(i)>0));
    const d=el.datum.value&&new Date(el.datum.value+'T12:00:00');
    const s=soort(),xtra=el.extra.value.trim(),t=['Hoi Bradley, ik zoek mensen'+(s?s.dataset.zin?' voor '+s.dataset.zin:'':' voor mijn evenement of zaak')+'.','',...crew.map(i=>aantal(i)+'x '+i.dataset.rol),'',
      'Datum: '+(d?d.toLocaleDateString('nl-NL',{weekday:'long',day:'numeric',month:'long',year:'numeric'}):''),'Plaats: '+(pl||'weet ik nog niet'),
      'Tijden: '+(m?el.van.value+' tot '+el.tot.value+(nacht?' de volgende dag':'')+' ('+duur(m)+')':'weet ik nog niet'),...(xtra?['','Goed om te weten: '+xtra]:[]),'','Mijn naam is '+el.naam.value.trim()+(el.bedrijf.value.trim()?', van '+el.bedrijf.value.trim():'')+(el.naam.value.trim()?'.':'')];
    const mens=crew.reduce((n,i)=>n+aantal(i),0);
    const over=d?Math.round((d-new Date(dag()+'T12:00:00'))/864e5):99,regels=[];
    if(m>=180)regels.push((mens?mens+(mens===1?' persoon':' mensen')+', ':'Dat is ')+duur(m)+(mens===1?'':' per persoon')+(nacht?', tot de volgende dag.':'.'));
    if(over>=0&&over<7)regels.push('Dit is binnen 7 dagen. Stuur je aanvraag gerust, dan kijken we of het nog lukt.');
    if(tip.textContent!==regels.join(' '))tip.textContent=regels.join(' ');
    /* Het voorbeeld groeit mee: alleen wat al is ingevuld */
    const los=s||xtra||crew.length||d||pl||m||el.naam.value.trim();
    vb.classList.toggle('leeg',!los);
    vb.lastElementChild.textContent=los?t.filter(r=>!/^(Datum: |Mijn naam is )$|^Mijn naam is , |weet ik nog niet$/.test(r)).join('\n').replace(/\n{3,}/g,'\n\n').trim():'Kies wie je nodig hebt. Je appje groeit hier vanzelf mee.';
    const extra=velden.slice(4).reduce((n,i)=>n+aantal(i),0);meer.textContent=extra?extra+' gekozen':meerstd;
    const b=encodeURIComponent(t.join('\n'));
    knop.href='https://wa.me/'+f.dataset.wa+'?text='+b;
    mail.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Personeel nodig')+'&body='+encodeURIComponent(t.join('\r\n'));
    if(fout.textContent)fout.textContent=(mis()||[''])[0];
    ok.textContent='';
  };
  const mag=e=>{zet();const x=mis();if(!x)return true;e.preventDefault();fout.textContent=x[0];x[1].focus();return false};
  f.addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(!b)return;const i=b.parentElement.querySelector('input');i.value=Math.max(0,Math.min(99,aantal(i)+ +b.dataset.d));zet()});
  f.addEventListener('input',zet);f.addEventListener('change',zet);
  velden.forEach(i=>{i.addEventListener('focus',()=>i.select());i.addEventListener('blur',()=>{i.value=aantal(i);zet()})});
  knop.addEventListener('click',e=>{if(mag(e))ok.textContent='WhatsApp gaat open. Druk daar nog op versturen, dan hebben wij je aanvraag en hoor je binnen 24 uur van ons. Gebeurt er niks? Stuur dan een mail via de link hieronder.'});
  mail.addEventListener('click',mag);
  f.addEventListener('submit',e=>{e.preventDefault();knop.click()});
  f.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.matches('input')){e.preventDefault();knop.click()}});
  /* Kaarten hoger op de pagina: soort dienst of functie staat alvast in de aanvraag */
  document.addEventListener('click',e=>{const a=e.target.closest('[data-soort],[data-erbij]');if(!a)return;
    if(a.dataset.soort)f.querySelector('[name=soort][value='+a.dataset.soort+']').checked=true;
    else{const i=velden.find(x=>x.dataset.rol===a.dataset.erbij);if(!aantal(i))i.value=1}zet()});
  /* Eigen link per soort klant, bijvoorbeeld /personeel-nodig/?voor=festival: kop en eerste keuze passen zich aan */
  const voor={bruiloft:'feest',festival:'evenement',cafe:'zaak',restaurant:'zaak',terras:'zaak',catering:'diner'},
    koppen={feest:'Horecapersoneel voor jouw feest',bruiloft:'Horecapersoneel voor jullie bruiloft',evenement:'Horecapersoneel voor je evenement',festival:'Horecapersoneel voor je festival',zaak:'Horecapersoneel voor jouw zaak',cafe:'Horecapersoneel voor jouw café',restaurant:'Horecapersoneel voor je restaurant',terras:'Horecapersoneel voor jouw terras',diner:'Horecapersoneel voor je diner',catering:'Horecapersoneel voor je catering'},
    wens=(new URLSearchParams(location.search).get('voor')||'').toLowerCase();
  if(Object.hasOwn(koppen,wens)){document.querySelector('.klantkop h1').textContent=koppen[wens];f.querySelector('[name=soort][value='+(voor[wens]||wens)+']').checked=true}
  el.datum.min=dag();q('.invul').hidden=false;addEventListener('pageshow',zet);zet();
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
if(soort)document.querySelectorAll('[data-app]').forEach(a=>{if(a.dataset.app!==soort)a.remove();else a.textContent='Open de app'});

/* Kort bericht aan Bradley (/contact/). Je verstuurt het zelf in WhatsApp of mail, de site bewaart niks */
document.querySelectorAll('.berichtform').forEach(f=>{
  const el=f.elements,knop=f.querySelector('.wabtn'),mail=f.querySelector('.meldmail'),fout=f.querySelector('.fout');
  const snel=f.querySelector('.snel'),vak=[['Wanneer',el.wanneer],['Waar',el.waar],['Gasten',el.gasten]];
  const regels=()=>snel.hidden?[]:vak.filter(x=>x[1].value.trim()).map(x=>x[0]+': '+x[1].value.trim());
  const zet=()=>{const k=f.querySelector('[name=over]:checked'),o=k.dataset.zin,n=el.naam.value.trim(),b=el.bericht.value.trim();snel.hidden=k.value!=='crew';
    document.querySelectorAll('.daarna').forEach(d=>{d.hidden=d.dataset.voor!==k.value;d.firstElementChild.hidden=true});
    const r=regels(),t='Hoi Bradley,'+(r.length?' ik zoek '+o+'.':o?' ik heb een vraag over '+o+'.':'')+(r.length?'\n\n'+r.join('\n'):'')+(b?'\n\n'+b:'')+(n?'\n\nGroetjes, '+n:'');
    knop.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(t);
    mail.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Bericht via tribecrew.nl')+'&body='+encodeURIComponent(t.replace(/\n/g,'\r\n'));if(b||r.length)fout.textContent=''};
  const mag=e=>{zet();if(el.bericht.value.trim()||regels().length)return;e.preventDefault();const crew=!snel.hidden;fout.textContent=crew?'Vul eerst nog even in wanneer of waar het is, of typ een bericht.':'Typ eerst nog even je bericht.';(crew?el.wanneer:el.bericht).focus()};
  knop.addEventListener('click',mag);mail.addEventListener('click',mag);f.addEventListener('input',zet);f.addEventListener('submit',e=>e.preventDefault());
  f.querySelector('.invul').hidden=false;addEventListener('pageshow',zet);zet();
});

/* Vaak gevraagd: kies een onderwerp, dan blijven alleen die vragen staan */
document.querySelectorAll('.faqfilter').forEach(f=>{f.hidden=false;
  const kies=()=>{let eerste=true;const w=f.querySelector(':checked').value;f.parentElement.querySelectorAll('details').forEach(d=>{const mag=!w||d.dataset.onderwerp===w;d.hidden=!mag;d.open=mag&&eerste;if(mag)eerste=false})};
  f.addEventListener('change',kies);kies()});

/* Rekenhulp voor klanten (/personeel-nodig/): gasten worden mensen, mensen worden een ruime schatting */
const kost=document.querySelector('.kosten');
if(kost){
  const q=x=>kost.querySelector(x),t=kost.dataset,eu=n=>'€'+n.toLocaleString('nl-NL');
  let ploeg=[];
  const reken=()=>{
    const s=q('[name=ksoort]:checked'),g=+kost.elements.gasten.value,u=+kost.elements.uren.value,chief=kost.elements.chief.checked?1:0;
    kost.querySelectorAll('[type=range]').forEach(i=>{const w=i.value+' '+i.dataset.een;i.previousElementSibling.lastElementChild.textContent=w;i.setAttribute('aria-valuetext',w);i.style.setProperty('--v',(i.value-i.min)/(i.max-i.min)*100+'%')});
    let bed=Math.ceil(g/s.dataset.bed);const bar=Math.ceil(g/s.dataset.bar),cap=bed+bar>=8?1:0;bed-=cap;
    ploeg=[['Chief',chief],['Captain',cap],['Bediening',bed],['Bar',bar]].filter(x=>x[1]);
    const som=i=>ploeg.reduce((n,x)=>n+x[1]*(t[x[0].toLowerCase()]||t.crew).split(',')[i],0)*u,stap=som(0)>=1000?100:50;
    q('.bonkop').textContent=s.nextElementSibling.textContent+', '+g+' gasten, '+u+' uur';
    q('.bon ul').replaceChildren(...ploeg.map(([a,b])=>{const l=document.createElement('li'),x=document.createElement('span'),y=document.createElement('b');x.textContent=a;y.textContent=b;l.append(x,y);return l}));
    q('.som b').textContent=eu(Math.floor(som(0)/stap)*stap)+' tot '+eu(Math.ceil(som(1)/stap)*stap)};
  kost.addEventListener('input',reken);kost.addEventListener('submit',e=>e.preventDefault());
  q('.neem').addEventListener('click',()=>{const f=document.querySelector('.meldform.aanvraag');
    f.querySelectorAll('[data-rol]').forEach(i=>{i.value=(ploeg.find(x=>x[0]===i.dataset.rol)||[0,0])[1]});
    if(ploeg.some(x=>/Captain|Chief/.test(x[0])))f.querySelector('.meerfn').open=true;
    const x=f.elements.extra,r='Ongeveer '+kost.elements.gasten.value+' gasten, '+q('[name=ksoort]:checked').nextElementSibling.textContent.toLowerCase()+', '+kost.elements.uren.value+' uur.';
    if(!x.value.trim()||/^Ongeveer \d+ gasten, /.test(x.value))x.value=r;
    f.dispatchEvent(new Event('input'))});
  q('.draai').hidden=false;addEventListener('pageshow',reken);reken();
}

/* Loon per week uitrekenen (/loon/) */
const rek=document.querySelector('.rekenaar');
if(rek){
  const uit=rek.querySelector('.uitkomst'),geld=n=>'€'+n.toLocaleString('nl-NL',{minimumFractionDigits:2,maximumFractionDigits:2});
  const mnd=rek.elements.mnd;
  const reken=()=>{const d=new FormData(rek),u=+d.get('uren'),l=+d.get('rl'),k=mnd?+mnd.value:0,wk=k?k*52/12:1,tot=Math.round(u*l*wk*(k?1:100))/(k?1:100);
    if(mnd){rek.querySelector('.mnd').textContent=k+(k===1?' maand':' maanden');mnd.setAttribute('aria-valuetext',k+(k===1?' maand':' maanden'));mnd.style.setProperty('--v',(k-1)/11*100+'%')}
    rek.querySelector('.uren').textContent=u+' uur';rek.elements.uren.setAttribute('aria-valuetext',u+' uur');
    rek.elements.uren.style.setProperty('--v',(u-4)/36*100+'%');
    const nu=k?'€'+tot.toLocaleString('nl-NL'):geld(tot),was=uit.children[1].textContent;uit.children[1].textContent=nu;if(was&&was!==nu){uit.children[1].classList.remove('tik');void uit.offsetWidth;uit.children[1].classList.add('tik')}uit.children[2].textContent=u+' uur × '+geld(l)+' per uur'+(k?', elke week. Per week is dat '+geld(u*l)+'.':'. In vier weken is dat '+geld(u*l*4)+'.')};
  rek.addEventListener('input',reken);rek.addEventListener('submit',e=>e.preventDefault());reken();rek.closest('section').hidden=false;
}

/* Telefoon: aanmeldknop onderin zodra je voorbij de kop bent, weg als het formulier in beeld is */
const doel=document.getElementById('aanmelden')||document.getElementById('aanvraag');
if(doel){
  const m=document.createElement('a');m.className='meldvast';m.href='#'+doel.id;m.textContent=doel.id==='aanvraag'?'Vraag crew aan':'Meld je aan';document.body.append(m);
  let bij=false;const toon=()=>{const z=!bij&&scrollY>500;m.classList.toggle('zie',z);m.tabIndex=z?0:-1};
  const vormen=[doel,document.querySelector('.waband'),document.querySelector('footer')].filter(Boolean),zicht=new Set();
  const io=new IntersectionObserver(l=>{l.forEach(e=>e.isIntersecting?zicht.add(e.target):zicht.delete(e.target));bij=zicht.size>0;document.body.classList.toggle('bijform',zicht.has(doel));toon()});
  vormen.forEach(v=>io.observe(v));addEventListener('scroll',toon,{passive:true});toon();
}
}

/* 3D-vormen draaien mee met het scrollen. De draaibeelden laden pas als een vorm bijna in beeld is, en alleen op een groot scherm */
if(CSS.supports('animation-timeline:view()')&&matchMedia('(min-width:1260px) and (prefers-reduced-motion:no-preference)').matches&&!navigator.connection?.saveData){
  const io=new IntersectionObserver(l=>l.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);
    const v=e.target,n=['ruit','haak'].find(x=>v.classList.contains('v-'+x)),b=new Image();b.src='/img/3d-'+n+'-draai.webp';b.decode().then(()=>v.classList.add('draait')).catch(()=>{})}),{rootMargin:'700px 0px'});
  document.querySelectorAll('.vorm').forEach(v=>io.observe(v));
}

/* Telefoon: de lange lijsten onderin dicht, open met een tik */
if(matchMedia('(max-width:760px)').matches)document.querySelectorAll('.fuit').forEach(d=>{d.open=false});
