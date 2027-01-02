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
  const knop=f.querySelector('.wabtn'),mail=f.querySelector('.meldmail'),vb=f.querySelector('.voorbeeld'),ok=f.querySelector('.gelukt'),tip=f.querySelector('.tip'),cvtip=f.querySelector('.cvtip');
  /* Alleen met toestemming (js/cookies.js). Nooit de naam, leeftijd of woonplaats zelf, alleen of het veld is ingevuld. */
  const meet=n=>{const d=new FormData(f);window.posthog?.capture?.(n,{functies:d.getAll('functie'),zoekt:d.get('zoek')||null,samen:!!d.get('samen'),cv:!!d.get('cv'),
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
    const cv=!!d.get('cv'),slot=naam?'Mijn naam is '+naam+'.':'Mijn naam is ',post=[...t,...(cv?['Mijn cv zit in de bijlage.']:[]),slot];
    if(cv)t.push('Mijn cv stuur ik hierna in dit gesprek.');
    t.push(slot);
    /* Een WhatsApp-link kan geen bestand meesturen: dus uitleggen hoe het wel gaat */
    cvtip.textContent=cv?'Verstuur eerst je appje. Stuur daarna je cv in hetzelfde gesprek, met het plusje of de paperclip. Een foto van je cv is ook goed.':'';
    /* Vriendelijke tip bij de leeftijd, houdt niemand tegen */
    tip.textContent=jaar.length<2||jaar>16&&jaar<80?'':jaar<17?'Je kunt bij ons beginnen vanaf 17 jaar. App gerust, dan kijken we wat er kan.':'Klopt je leeftijd?';
    /* Laat zien wat er verstuurd wordt, zodra er iets is ingevuld */
    vb.hidden=!(fu.length||zoek||jaar||plaats||naam||cv||d.get('samen'));vb.lastElementChild.textContent=t.join('\n')+(naam?'':'…');
    const b=encodeURIComponent(t.join('\n'));
    knop.href='https://wa.me/'+f.dataset.wa+'?text='+b;
    mail.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Aanmelding TribeCrew')+'&body='+encodeURIComponent(post.join('\r\n'));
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
    ok.textContent='WhatsApp gaat open. Druk daar nog op versturen, dan hebben wij je appje. '+(f.elements.cv.checked?'Stuur daarna je cv erachteraan. ':'')+'Gebeurt er niks? Stuur dan een mail via de link hieronder.';meet('whatsapp_geopend')});
  mail.addEventListener('click',()=>meet('mail_geopend'));
  f.addEventListener('change',()=>meet('aanmelden_begonnen'),{once:true});
  /* Knop bij een vacature: die functie staat alvast aangevinkt */
  document.addEventListener('click',e=>{const a=e.target.closest('[data-functie]');if(!a)return;
    functies.forEach(c=>{if(c.value===a.dataset.functie){c.checked=true;kies(c)}});f.dataset.stap=1;kop.firstElementChild.textContent='Stap 1 van 2';zet()});
  addEventListener('pageshow',zet);zet();
});

/* Uit een gewone zin halen wat we nodig hebben: klus, gasten, tijden, datum, plaats en functies. Blijft op dit scherm */
const leesPlan=zin=>{
  const GETAL={twee:2,drie:3,vier:4,vijf:5,zes:6,zeven:7,acht:8,negen:9,tien:10,twaalf:12,vijftien:15,twintig:20,dertig:30,veertig:40,vijftig:50,zestig:60,zeventig:70,tachtig:80,negentig:90,honderd:100,tweehonderd:200,driehonderd:300,vierhonderd:400,vijfhonderd:500,duizend:1000};
  const t=zin.toLowerCase().replace(/[\u2013\u2014]/g,'-').replace(/\p{L}+/gu,w=>Object.hasOwn(GETAL,w)?GETAL[w]:w).replace(/(\d)\.(\d{3})(?!\d)/g,'$1$2'),u={rollen:[],aantal:{}};
  const WAT=[['borrel',/borrel|receptie|bedrijfsfeest|personeelsfeest|netwerk|opening/],['strand',/strand|terras|beach/],['feest',/bruiloft|trouw|huwelijk|feest|verjaardag|jubileum|communie/],['diner',/diner|buffet|catering|lunch|barbecue|bbq|walking/],['festival',/festival|evenement|event|concert|carnaval|kermis|markt/],['zaak',/restaurant|caf[eé]|kroeg|hotel|lunchroom|rooster|\bziek|\bmis\b|invall/]];
  const eerst=WAT.map(([n,r])=>[t.search(r),n]).filter(x=>x[0]>=0).sort((a,b)=>a[0]-b[0])[0];if(eerst)u.klus=eerst[1];
  const ROL={Bar:'bar(?:man|mannen|personeel|keepers?|medewerkers?)?|tap(?:pen|pers?)?',Bediening:'bediening|bedienen|serveren|obers?|serveersters?',Runner:'runners?',Keukenhulp:'keuken(?:hulp(?:en)?)?',Garderobe:'garderobe|jassen',Afwas:'afwas(?:sers?)?|spoelkeuken',Captain:'captain|teamleider',Chief:'chief'};
  for(const[n,r]of Object.entries(ROL)){if(!new RegExp('(?:^|[^\\p{L}])(?:'+r+')(?!\\p{L})','u').test(t))continue;u.rollen.push(n);
    const m=t.match(new RegExp('(\\d{1,2})\\s*(?:x\\s*)?(?:(?:mensen|man|personen|medewerkers)\\s+)?(?:nodig\\s+)?(?:(?:voor|achter|in|aan|bij)\\s+)?(?:de\\s+|het\\s+)?(?:'+r+')(?!\\p{L})','u'));if(m&&+m[1])u.aantal[n]=+m[1]}
  const rest=t.replace(/\d{1,2}\s*(?:mensen|man|personen|medewerkers)\s+(?:nodig|tekort|te kort|personeel|(?:voor|achter|in|aan|bij)\s+(?:de\s+|het\s+)?(?:bar|bediening|keuken|garderobe|afwas))/g,' ');
  const g=rest.match(/(\d{1,5})(?:\s*(?:-|tot|à|a)\s*(\d{1,5}))?\s*(?:\p{L}+\s+)?(?:gasten|bezoekers|mensen|man|personen|pers|collega['’]?s|genodigden|couverts|vrienden|deelnemers)(?!\p{L})/u);if(g)u.gasten=+(g[2]||g[1]);
  const T='(\\d{1,2})(?:[.:](\\d{2}))?\\s*(?:uur|u)?',k=t.match(new RegExp('(?:van|vanaf|om)\\s+'+T+'\\s*(?:tot en met|tot|-)\\s*'+T))||t.match(new RegExp('(?:^|[^\\d.:-])'+T+'\\s*(?:tot|-)\\s*(\\d{1,2})(?:[.:](\\d{2})|(?=\\s*(?:uur|u)(?!\\p{L})))','u'));
  if(k&&+k[1]<=24&&+k[3]<=24&&+(k[2]||0)<60&&+(k[4]||0)<60){const a=k[1]%24*60+ +(k[2]||0),b=k[3]%24*60+ +(k[4]||0),d=(b-a+1440)%1440,z=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');if(d){u.van=z(a);u.tot=z(b);u.uren=Math.ceil(d/60)}}
  else{const d=t.match(/(?:(om|vanaf|van|tot)\s+|^|[^\d.:])(\d{1,2})\s*(?:uur|uren)(?!\p{L})/u);if(d&&!d[1]&&+d[2])u.uren=+d[2]}
  const MND=['jan','feb','maart|mrt','apr','mei','juni|jun','juli|jul','aug','sep','okt','nov','dec'],nu=new Date(),iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  const dm=t.match(new RegExp('(?:^|\\D)(\\d{1,2})\\s+('+MND.join('|')+')\\p{L}*\\.?(?:\\s+(20\\d\\d))?','u'));
  if(dm){const m=MND.findIndex(x=>x.split('|').includes(dm[2])),d=new Date(+(dm[3]||nu.getFullYear()),m,+dm[1],12);if(!dm[3]&&iso(d)<iso(nu))d.setFullYear(d.getFullYear()+1);if(d.getDate()===+dm[1])u.datum=iso(d)}
  else if(/overmorgen|(?:^|[^\p{L}])morgen(?!\p{L})/u.test(t)){const d=new Date(nu);d.setDate(d.getDate()+(/overmorgen/.test(t)?2:1));u.datum=iso(d)}
  const pl=zin.match(/(?:^|[^\p{L}])(?:in|te|bij)\s+((?:(?:Den|De|Sint|Berg|'s)[ -])?\p{Lu}[\p{L}-]{2,})/u)||zin.match(/(?:^|[^\p{L}])(veghel|gemert|tilburg|zoelen|oss|den bosch|eindhoven|uden|helmond|breda|nijmegen|boxtel|schijndel)(?!\p{L})/iu);
  if(pl&&!/^(jan|feb|maa|apr|mei|jun|jul|aug|sep|okt|nov|dec|maandag|dinsdag|woensdag|donderdag|vrijdag|zaterdag|zondag)/i.test(pl[1]))u.plaats=pl[1].replace(/(^|[ ])(\p{L})/gu,(a,b,c)=>b+c.toUpperCase());
  u.feestdag=/kerst(?!-?\s?(?:borrel|diner|feest|markt|party|lunch))|koningsdag|nieuwjaarsdag|pasen|paasdag|pinkster|hemelvaart/.test(t);u.bouw=/opbouw|afbouw|tent opzetten|podium/.test(t);u.cocktail=/cocktail|barista|koffiebar/.test(t);
  return u};
const DICHTBIJ=/^(veghel|gemert|tilburg|zoelen|oss)$/i;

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
    if(mens>=8&&!crew.some(i=>/^C(aptain|hief)$/.test(i.dataset.rol)))regels.push('Vanaf ongeveer 8 mensen raden we een Captain aan. Die staat bij Meer functies.');
    if(m>=360)regels.push('Bij een dienst vanaf 6 uur vragen we jou om een maaltijd voor de crew.');
    if(pl.length>2&&!DICHTBIJ.test(pl))regels.push('We werken nu in Veghel, Gemert, Tilburg en Zoelen. Is het ergens anders, dan kijken we eerst of het past.');
    if(tip.textContent!==regels.join('\n'))tip.textContent=regels.join('\n');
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

/* Rekenhulp voor klanten (/personeel-nodig/): je typt je plan, wij geven advies en een ruime schatting */
const kost=document.querySelector('.kosten');
if(kost){
  const q=x=>kost.querySelector(x),el=kost.elements,t=kost.dataset,eu=n=>'€'+n.toLocaleString('nl-NL'),maak=(n,k,x)=>{const e=document.createElement(n);if(k)e.className=k;if(x)e.textContent=x;return e};
  const BASIS={Bar:55,Bediening:25,Runner:120,Keukenhulp:80,Garderobe:120,Afwas:100},rijen=[...kost.querySelectorAll('.bon li')],heel=(i,v)=>+i.value.replace(/\D/g,'')||v;
  const klus=()=>JSON.parse(el.ksoort.selectedOptions[0].dataset.k);
  let aan,eigen={},vorig=leesPlan(''),ploeg=[],gegokt=true;
  const begin=()=>{aan=new Set(klus().aan);eigen={}};
  rijen.forEach(l=>{const r=l.dataset.r,v=maak('span','hoeveel'),i=maak('input'),knop=(d,s)=>{const b=maak('button','',s);b.type='button';b.setAttribute('aria-label',(d<0?'Eén minder: ':'Eén meer: ')+r);b.onclick=()=>{eigen[r]=Math.max(0,Math.min(99,heel(i,0)+d));if(!eigen[r])aan.delete(r);else aan.add(r);reken();if(!eigen[r])(q('.bij button')||q('.neem')).focus()};return b};
    i.type='text';i.inputMode='numeric';i.maxLength=2;i.autocomplete='off';i.setAttribute('aria-label','Aantal '+r);i.addEventListener('input',e=>{e.stopPropagation();eigen[r]=heel(i,0);if(eigen[r])aan.add(r);reken()});i.addEventListener('focus',()=>i.select());i.addEventListener('blur',()=>{if(!heel(i,0))aan.delete(r);reken()});
    v.append(knop(-1,'−'),i,knop(1,'+'));l.lastElementChild.replaceWith(v);
    const b=maak('button','',r);b.type='button';b.dataset.bij=r;b.onclick=()=>{delete eigen[r];aan.add(r);if(/Ca|Ch/.test(r))eigen[r]=1;reken();l.querySelector('input').focus()};q('.bij').append(b)});
  const advies=(g,u,mens)=>{const p=vorig,r=[],heeft=x=>ploeg.some(y=>y[0]===x);
    if(!el.plan.value.trim())return['Vertel erbij wat je viert of doet, hoeveel gasten er komen en hoe laat. Nu zie je een voorbeeld.'];
    if(gegokt)r.push('Hoeveel gasten verwacht je? We rekenen nu met '+g+' als voorbeeld.');
    if(p.bouw)r.push('Een tent of podium opbouwen doen we niet. Tafels dekken en een bar inrichten wel.');
    if(u<3)r.push('Een dienst duurt bij ons minimaal 3 uur. Daar rekenen we nu mee.');
    if(u>12)r.push('Langer dan 12 uur achter elkaar mag niemand werken. Dan wisselen we de ploeg af.');
    if(p.datum){const over=Math.round((new Date(p.datum+'T12:00')-new Date(new Date().setHours(12,0,0,0)))/864e5);if(over<7)r.push('Dat is al snel. Bel Bradley even, dan weet je meteen of het nog lukt.')}
    if(p.plaats&&!DICHTBIJ.test(p.plaats))r.push('In '+p.plaats+' hebben we nog geen vaste plek. Vraag het gerust, dan kijken we of het past.');
    /* feestdagen van 2027: 1 januari, Pasen, Koningsdag, Hemelvaart, Pinksteren en Kerst; vaste dagen gelden elk jaar */
    if(p.datum?/-(01-01|04-27|12-25|12-26)$|^2027-(03-2[89]|05-06|05-1[67])$/.test(p.datum):p.feestdag)r.push('Op een feestdag ligt de prijs hoger dan hier staat. In je voorstel zie je hoeveel.');
    if(p.cocktail)r.push('Een cocktailbartender of barista kan in overleg. Zet het in je aanvraag.');
    if(mens>=15)r.push('Dit is een grote ploeg en we zijn net begonnen. Vraag het op tijd aan, dan zeggen we eerlijk of het lukt.');
    if(heeft('Bar')&&!heeft('Runner')&&g>=150)r.push('Met zoveel gasten is een runner slim. Dan hoeft niemand achter de bar weg om een vat of glazen te halen.');
    if(heeft('Captain')&&!p.rollen.includes('Captain')&&eigen.Captain===undefined)r.push('Vanaf 8 mensen zetten we er een Captain bij. Die stuurt de ploeg aan, zodat jij dat niet hoeft te doen.');
    if(el.ksoort.value==='diner'&&!heeft('Bediening'))r.push('Eten jullie aan tafel? Reken dan op één iemand in de bediening per 10 tot 15 gasten.');
    if(u>=6)r.push('Bij een dienst vanaf 6 uur vragen we jou om een maaltijd voor de crew.');
    if(!p.uren&&!p.van)r.push('Weet je al hoe laat het is? Typ het erbij, dan klopt de schatting beter.');
    if(!p.datum)r.push('Zet de datum erbij als je die weet. Liefst vragen we 7 dagen om de juiste mensen te vinden.');
    r.push(klus().tip);return r.slice(0,2)};
  const reken=()=>{
    const k=klus(),per={...BASIS,...k.per},g=heel(el.gasten,0)||k.gasten,echt=heel(el.uren,0)||k.uren,u=Math.max(3,echt),n={};
    for(const r of Object.keys(per))n[r]=eigen[r]!==undefined?eigen[r]:aan.has(r)?Math.max(1,Math.ceil(g/per[r])):0;
    const crew=Object.values(n).reduce((a,b)=>a+b,0);n.Chief=eigen.Chief||0;n.Captain=eigen.Captain!==undefined?eigen.Captain:crew>=8?1:0;
    if(n.Captain&&eigen.Captain===undefined){const m=Object.keys(per).filter(r=>eigen[r]===undefined).reduce((a,b)=>!a||n[b]>n[a]?b:a,'');if(n[m]>1)n[m]--}
    rijen.forEach(l=>{const r=l.dataset.r,i=l.querySelector('input'),bezig=document.activeElement===i;l.hidden=!n[r]&&!bezig;if(!bezig)i.value=n[r];q('[data-bij="'+r+'"]').hidden=!l.hidden});
    ploeg=rijen.map(l=>[l.dataset.r,n[l.dataset.r]]).filter(x=>x[1]);
    const mens=ploeg.reduce((a,x)=>a+x[1],0),som=i=>ploeg.reduce((a,x)=>a+x[1]*(t[x[0].toLowerCase()]||t.crew).split(',')[i],0)*u,stap=som(0)>=1000?100:50,groot=g>600||mens>40;
    q('.bonkop b').textContent=k.bon;q('.bonkop span').textContent=(el.ksoort.value==='zaak'&&gegokt?'':g+' gasten, ')+u+' uur';
    q('.som span').textContent=!mens?'Kies eerst wie je nodig hebt':groot?'Zo groot?':'Reken ongeveer op';
    q('.som b').textContent=!mens?'':groot?'Dat rekenen we samen uit':eu(Math.floor(som(0)/stap)*stap)+' tot '+eu(Math.ceil(som(1)/stap)*stap);
    const r=advies(g,echt,mens),ul=q('.raad ul');if(ul.textContent!==r.join(''))ul.replaceChildren(...r.map(x=>maak('li','',x)))};
  /* Alleen overnemen wat er in de zin veranderd is. Wat je zelf hebt aangepast, blijft staan */
  const typ=()=>{const p=leesPlan(el.plan.value),o=vorig,s=x=>JSON.stringify(x);vorig=p;
    if(p.klus&&p.klus!==o.klus){el.ksoort.value=p.klus;begin();if(!p.gasten&&gegokt)el.gasten.value=klus().gasten;if(!p.uren)el.uren.value=klus().uren}
    if(s([p.rollen,p.aantal])!==s([o.rollen,o.aantal])||p.klus!==o.klus){if(p.rollen.length){aan=new Set(p.rollen);eigen={...p.aantal};for(const r of ['Captain','Chief'])if(aan.has(r)&&!eigen[r])eigen[r]=1;if(!p.rollen.some(r=>BASIS[r]))klus().aan.forEach(r=>aan.add(r))}else begin()}
    if(p.gasten&&p.gasten!==o.gasten){el.gasten.value=p.gasten;gegokt=false}else if(Object.keys(p.aantal).length)gegokt=el.ksoort.value!=='zaak'&&gegokt;
    if(p.uren&&p.uren!==o.uren)el.uren.value=p.uren;
    reken()};
  let wacht;el.plan.addEventListener('input',()=>{clearTimeout(wacht);wacht=setTimeout(typ,250)});
  el.ksoort.addEventListener('change',()=>{begin();if(gegokt)el.gasten.value=klus().gasten;reken()});
  el.gasten.addEventListener('input',()=>{gegokt=!heel(el.gasten,0);reken()});el.uren.addEventListener('input',reken);
  [el.gasten,el.uren].forEach(i=>i.addEventListener('blur',()=>{if(!heel(i,0))i.value=klus()[i.name]}));
  kost.addEventListener('click',e=>{const b=e.target.closest('[data-start]');if(!b)return;el.plan.value=JSON.parse([...el.ksoort.options].find(o=>o.value===b.dataset.start).dataset.k).start;vorig=leesPlan('');gegokt=true;el.ksoort.value=b.dataset.start;typ();el.plan.focus()});
  kost.addEventListener('submit',e=>e.preventDefault());
  let gezet='';
  q('.neem').addEventListener('click',()=>{clearTimeout(wacht);typ();const f=document.querySelector('.meldform.aanvraag'),fe=f.elements,p=vorig,x=fe.extra,plan=el.plan.value.trim();
    f.querySelectorAll('[data-rol]').forEach(i=>{i.value=(ploeg.find(y=>y[0]===i.dataset.rol)||[0,0])[1]});
    if(ploeg.some(y=>!/^(Bar|Bediening|Keukenhulp)$/.test(y[0])))f.querySelector('.meerfn').open=true;
    f.querySelector('[name=soort][value='+klus().soort+']').checked=true;
    if(p.datum)fe.datum.value=p.datum;if(p.plaats)fe.plaats.value=p.plaats;if(p.van){fe.van.value=p.van;fe.tot.value=p.tot}
    const r=plan||'Ongeveer '+el.gasten.value+' gasten, '+el.uren.value+' uur.';
    if(!x.value.trim()||x.value===gezet)x.value=gezet=r;
    f.dispatchEvent(new Event('input'))});
  q('.draai').hidden=false;q('.bij').hidden=false;begin();addEventListener('pageshow',()=>el.plan.value.trim()?typ():reken());reken();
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
