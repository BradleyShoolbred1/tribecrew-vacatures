/* Cookiekeuze van TribeCrew.
   Bewaart alleen de keuze (localStorage tc-cookies). Statistieken laden pas na een ja.
   Statistieken aanzetten: vul STAT_URL in met het script van het meetprogramma, verhoog VERSIE
   (dan vragen we iedereen opnieuw) en beschrijf het programma op /cookies/ (tools/bouw.py). */
(()=>{
const VERSIE=1,STAT_URL='',SLEUTEL='tc-cookies',GELDIG=182*864e5;
const lees=()=>{try{const k=JSON.parse(localStorage.getItem(SLEUTEL));return k&&k.v===VERSIE&&Date.now()-k.t<GELDIG?k:null}catch{return null}};
const laad=()=>{if(!STAT_URL||document.querySelector('script[data-stat]'))return;const s=document.createElement('script');s.src=STAT_URL;s.async=true;s.dataset.stat='';document.head.append(s)};
const stand=()=>{const el=document.querySelector('[data-cookiestand]');if(!el)return;const k=lees();
  el.textContent=!k?'Je hebt nog geen keuze gemaakt.':k.stat?'Je vindt statistieken goed. Op dit moment meten we nog niks.':'Je hebt gekozen voor alleen noodzakelijk.'};
let balk=null,vorige=null;
const dicht=()=>{if(!balk)return;balk.remove();balk=null;if(vorige)vorige.focus();vorige=null};
const kies=stat=>{const oud=lees();try{localStorage.setItem(SLEUTEL,JSON.stringify({v:VERSIE,stat,t:Date.now()}))}catch{}
  dicht();stand();if(stat)laad();else if(oud&&oud.stat&&STAT_URL)location.reload()};
const open=vanKnop=>{if(balk)return;balk=document.createElement('section');balk.className='cookies';balk.setAttribute('aria-label','Cookies');
  balk.innerHTML='<p><b>Cookies</b>We bewaren alleen wat nodig is, zoals je keuze voor licht of donker. Mogen we later ook meten hoe de site gebruikt wordt? <a href="/cookies/">Lees meer</a></p><div><button type="button" data-k="0">Alleen noodzakelijk</button><button type="button" data-k="1">Alles goed</button></div>';
  balk.addEventListener('click',e=>{const k=e.target.closest('[data-k]');if(k)kies(k.dataset.k==='1')});
  document.body.append(balk);if(vanKnop){vorige=vanKnop;balk.querySelector('button').focus()}};
document.querySelectorAll('[data-cookies]').forEach(b=>b.addEventListener('click',()=>open(b)));
stand();const k=lees();if(!k)open();else if(k.stat)laad();
})();
