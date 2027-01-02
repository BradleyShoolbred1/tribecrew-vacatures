/* Cookiekeuze van TribeCrew.
   Zonder projectsleutel wordt er niks gemeten en komt er dus ook geen melding in beeld.
   Bewaart de keuze (localStorage tc-cookies). PostHog laadt pas na een ja, en alleen als er een
   projectsleutel is ingevuld (POSTHOG in tools/inhoud.py, komt als data-ph op de footer).
   Met een sleutel telt een oude keuze niet meer en vragen we het iedereen opnieuw. */
(()=>{
const PH=document.querySelector('footer')?.dataset.ph||'',VERSIE=PH?2:1,SLEUTEL='tc-cookies',GELDIG=182*864e5;
const lees=()=>{try{const k=JSON.parse(localStorage.getItem(SLEUTEL));return k&&k.v===VERSIE&&Date.now()-k.t<GELDIG?k:null}catch{return null}};
/* In een WhatsApp- of maillink staat iemands naam: alles na het vraagteken gaat eraf voor er iets wordt verstuurd */
const schoon=x=>typeof x==='string'?x.replace(/((?:https?:\/\/)?(?:wa\.me|api\.whatsapp\.com)[^\s"'?]*|mailto:[^\s"'?]*)\?[^\s"']*/gi,'$1'):
  Array.isArray(x)?x.map(schoon):x&&typeof x==='object'?Object.fromEntries(Object.entries(x).map(([k,v])=>[k,schoon(v)])):x;
const laad=()=>{if(!PH||document.querySelector('script[data-stat]'))return;const s=document.createElement('script');
  s.src='https://eu-assets.i.posthog.com/static/array.js';s.async=true;s.crossOrigin='anonymous';s.dataset.stat='';
  s.onload=()=>window.posthog?.init?.(PH,{api_host:'https://eu.i.posthog.com',ui_host:'https://eu.posthog.com',persistence:'localStorage',
    person_profiles:'identified_only',respect_dnt:true,capture_pageview:true,capture_pageleave:true,capture_exceptions:true,capture_dead_clicks:true,enable_heatmaps:true,
    session_recording:{maskAllInputs:true,maskTextSelector:'.voorbeeld'},
    before_send:e=>e&&(e.event==='$snapshot'?e:{...e,properties:schoon(e.properties)})});
  document.head.append(s)};
const stand=()=>{const el=document.querySelector('[data-cookiestand]');if(!el)return;const k=lees();
  el.textContent=!k?'Je hebt nog geen keuze gemaakt.':k.stat?PH?'Je vindt statistieken goed. Dank je, daar maken we de site beter mee.':'Je vindt statistieken goed. Op dit moment meten we nog niks.':'Je hebt gekozen voor alleen noodzakelijk.'};
let balk=null,vorige=null;
const dicht=()=>{if(!balk)return;balk.remove();balk=null;if(vorige)vorige.focus();vorige=null};
const kies=stat=>{const oud=lees();try{localStorage.setItem(SLEUTEL,JSON.stringify({v:VERSIE,stat,t:Date.now()}))}catch{}
  dicht();stand();if(stat)laad();else if(oud&&oud.stat&&PH){try{Object.keys(localStorage).filter(k=>/^(ph_|__ph)/.test(k)).forEach(k=>localStorage.removeItem(k))}catch{}location.reload()}};
const open=vanKnop=>{if(balk)return;balk=document.createElement('section');balk.className='cookies';balk.setAttribute('aria-label','Cookies');
  /* zonder innerHTML: de browser weigert tekst die als code binnenkomt (trusted types in de CSP) */
  const el=(n,x,o)=>Object.assign(document.createElement(n),{textContent:x},o),p=el('p',''),d=el('div','');
  p.append(el('b','Cookies'),'We bewaren alleen wat nodig is, zoals je keuze voor licht of donker. '+(PH?'Mogen we ook meten hoe je de site gebruikt? Daar maken we hem beter van. Wat je typt, zien we niet.':'Mogen we later ook meten hoe de site gebruikt wordt?')+' ',el('a','Lees meer',{href:'/cookies/'}));
  [['0','Alleen noodzakelijk'],['1','Alles goed']].forEach(([k,x])=>{const b=el('button',x,{type:'button'});b.dataset.k=k;d.append(b)});
  balk.append(p,d);
  balk.addEventListener('click',e=>{const k=e.target.closest('[data-k]');if(k)kies(k.dataset.k==='1')});
  document.body.append(balk);if(vanKnop){vorige=vanKnop;balk.querySelector('button').focus()}};
document.querySelectorAll('[data-cookies]').forEach(b=>b.addEventListener('click',()=>open(b)));
stand();const k=lees();if(!k){if(PH)open()}else if(k.stat)laad();
})();
