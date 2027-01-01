window.MAGAZZINO={monta(el,api){
const N=/*INCH*/,S=api.SCORTE,ps=c=>c==='AS 90'||c==='AS 91'||c==='AS 150'?3000:1000,num=c=>+c.slice(3);
const lum=h=>{const v=[1,3,5].map(i=>{const x=parseInt(h.substr(i,2),16)/255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},testo=h=>1.05/(lum(h)+.05)>=4.5?'#FFFFFF':'#141414';
const kg=g=>g>=1000?[(g/1000).toFixed(2).replace('.',','),'kg']:[String(g),'g'],pieni=g=>{const p=Math.floor(g/1000),a=g%1000;return !g?'':!p?'1 aperto':p+(p===1?' pieno':' pieni')+(a?' + '+a+' g':'')};
const V=Object.keys(S).map(c=>({c,g:S[c],n:(N[c]||['',''])[0],h:(N[c]||['','#D9D9D6'])[1],s:ps(c),r:api.D.filter(d=>d.d.some(x=>x[0]===c)).sort((a,b)=>b.d.find(x=>x[0]===c)[2]-a.d.find(x=>x[0]===c)[2])}));
V.forEach(v=>{v.f=testo(v.h);v.no=v.g<v.s});
const poco=V.filter(v=>v.no).sort((a,b)=>a.g-b.g),ok=V.filter(v=>!v.no).sort((a,b)=>num(a.c)-num(b.c)),TOT='In tutto '+kg(V.reduce((s,v)=>s+v.g,0)).join(' ')+', inventario del 10 dicembre';
const ic=(d,w=22)=>`<svg aria-hidden="true" width="${w}" height="${w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const come=OPZ.mag;el.dataset.v=come;
const eti=v=>`type="button" data-c="${v.c}" aria-label="${v.c}, ${v.n}, ${v.g?kg(v.g).join(' '):'finito'}"`,bia=v=>/Bianco|Base/.test(v.n)?' bia':'';
const testi=v=>`<span><b>${v.c}</b><i>${v.n}</i></span><span>${v.g?`<b>${kg(v.g).join(' ')}</b><i>${v.no?'mancano '+(v.s-v.g)+' g':pieni(v.g)}</i>`:'<i class="manca sola">Finito</i>'}</span>`;
const carta=v=>come===6?`<button ${eti(v)} class="in${bia(v)}" style="--c:${v.h};background-color:${v.h}"><span class="st sotto carta">${testi(v)}</span><span class="st sopra carta" aria-hidden="true" style="color:${v.f};clip-path:inset(0 ${(100-Math.min(100,v.g/v.s/3*100)).toFixed(1)}% 0 0)">${testi(v)}</span><s></s></button>`
:come===4?`<button ${eti(v)} class="in"><span class="vaso${bia(v)}" style="--c:${v.h}"><u class="carta" style="height:${Math.min(100,v.g/v.s/3*100).toFixed(1)}%"></u><s></s></span><span class="sotto"><b>${v.c}</b>${v.g?`<i>${kg(v.g).join(' ')}</i>`:'<i class="manca">Finito</i>'}<i class="nome">${v.n}</i></span></button>`
:come===5?`<button ${eti(v)} class="in"><span class="chi"><b>${v.c}</b><i>${v.n}</i></span><span class="riga"><u class="${bia(v)}" style="width:${Math.min(100,v.g/v.s/3*100).toFixed(1)}%;background:${v.h}"></u><s style="left:33.3%"></s></span><span class="qta">${v.g?`<b>${kg(v.g).join(' ')}</b>`:'<i class="manca">Finito</i>'}</span></button>`
:`<button type="button" class="in carta" data-c="${v.c}" aria-label="${v.c}, ${v.n}, ${v.g?kg(v.g).join(' '):'finito'}" style="background-color:${v.h};color:${v.f}"><span><b>${v.c}</b><i>${v.n}</i></span><span>${v.g?`<b>${kg(v.g).join(' ')}</b><i>${pieni(v.g)}</i>`:'<i class="manca sola">Finito</i>'}</span></button>`;const nota=come>3?'<p class="nota">Il trattino segna la soglia per riordinare'+(come===4?'. Pieno':come===5?'. Barra intera':'. Card piena')+' vuol dire almeno tre volte la soglia'+'</p>':'';
el.innerHTML=`<div class="cima"><h1>Magazzino</h1><button type="button" class="tondo-m p ing" aria-label="Impostazioni"></button><button type="button" class="tondo-m nero p scan" aria-label="Leggi un codice a barre">${ic('<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2M8 9v6M12 9v6M16 9v6"/>')}</button></div>
<label class="cerca">${ic('<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4"/>',20)}<input type="search" aria-label="Cerca un inchiostro" placeholder="Codice o nome" autocomplete="off"></label>
${[['Da riordinare',poco],['A posto',ok]].map(([t,l])=>`<div class="gr"><h2><span>${t}</span><span>${l.length}</span></h2><div class="mz">${l.map(carta).join('')}</div></div>`).join('')}${nota}<div class="tot">${TOT}</div>`;
const $=q=>el.querySelector(q),carte=[...el.querySelectorAll('.in')];
const ing=api.tel.querySelector('.ruota svg');if(ing)$('.ing').append(ing.cloneNode(true));$('.ing').onclick=()=>api.impostazioni();
const poi=()=>api.detto('Da disegnare');$('.scan').onclick=poi;
$('.cerca input').oninput=e=>{const q=e.target.value.trim().toLowerCase();let tutti=0;el.querySelectorAll('.gr').forEach(g=>{let k=0;g.querySelectorAll('.in').forEach(b=>{const v=V.find(x=>x.c===b.dataset.c),si=!q||(v.c+' '+v.c.replace(' ','')+' '+v.n).toLowerCase().includes(q);b.style.display=si?'':'none';k+=si});g.style.display=k?'':'none';g.querySelector('h2 span+span').textContent=k;tutti+=k});$('.tot').textContent=tutti?q?'':TOT:'Nessun inchiostro con questo nome'};
// scheda aperta: si sfila dal mazzo
const L=document.createElement('div');L.className='mzs';L.inert=true;L.setAttribute('role','dialog');L.innerHTML='<div class="fondo"></div><div class="muovi"></div>';api.tel.append(L);const M=L.querySelector('.muovi');
const CUR='cubic-bezier(.32,.72,0,1)',calmo=()=>api.calmo.matches,FA=16,origine=()=>da.querySelector('.vaso')||da;let ora=null,da=null,occ=false;
const dove=()=>{const o=origine(),r=o.getBoundingClientRect(),t=api.tel.getBoundingClientRect(),z=api.scala();return{y:(r.top-t.top)/z,h:come===1?Math.min(76,r.height/z):r.height/z,l:Math.max(0,(r.left-t.left)/z-FA),d:Math.max(0,(t.right-r.right)/z-FA),R:getComputedStyle(o).borderTopLeftRadius}};
const anima=(apre)=>{const s=M.querySelector('.sch'),m=M.querySelector('.manto'),q=dove(),H=s.offsetHeight,F=getComputedStyle(s).borderTopLeftRadius,ms=calmo()?1:apre?480:380;
const chiusa={transform:`translateY(${q.y-118}px)`,clipPath:`inset(0px ${q.d}px ${Math.max(0,H-q.h)}px ${q.l}px round ${q.R})`},aperta={transform:'translateY(0)',clipPath:`inset(0px 0px 0px 0px round ${F})`},o={duration:ms,easing:CUR,fill:'both'};
m.animate(apre?[{opacity:1},{opacity:0}]:[{opacity:0},{opacity:1}],{duration:ms*.6,fill:'both'});for(const e of[M.querySelector('.corpo'),M.querySelector('.testa')])e.animate(apre?[{opacity:0},{opacity:1}]:[{opacity:1},{opacity:0}],{duration:ms*.5,delay:apre?ms*.2:0,fill:'both'});
return s.animate(apre?[chiusa,aperta]:[aperta,chiusa],o).finished};
const apri=b=>{if(occ||ora)return;const v=V.find(x=>x.c===b.dataset.c);ora=v;da=b;occ=true;const [a,u]=kg(v.g),nb=Math.ceil(v.g/1000)||1;
M.innerHTML=`<div class="alone" style="background:${v.h}"></div><div class="barra"><button type="button" class="tondo-m p ind" aria-label="Torna al magazzino">${ic('<path d="m14 6-6 6 6 6"/>')}</button></div>
<div class="sch carta"><div class="testa carta${lum(v.h)>.8&&v.n.match(/Bianco|Base/)?" chiara":""}" style="background-color:${v.h};color:${v.f}"><b>${v.c}</b><div><strong>${v.n}</strong><span>avvisa sotto ${v.s/1000} kg</span></div></div>
<div class="corpo"><h2>In magazzino</h2><div class="quanto"><b>${a} <small>${u}</small></b>${v.g?v.no?'<span class="manca">Da riordinare</span>':`<span>${pieni(v.g)}</span>`:'<span class="manca">Finito</span>'}</div>
<div class="bar" aria-hidden="true">${Array.from({length:nb},(_,i)=>`<i><u style="background:${v.h};transform:scaleY(${Math.max(0,Math.min(1,(v.g-i*1000)/1000))})"></u></i>`).join('')}</div>
<h2>${v.r.length?(v.g?'Si usa in ':'Ferme senza questo: ')+v.r.length+(v.r.length===1?' ricetta':' ricette'):'Nessuna ricetta lo usa'}</h2><div class="us">${v.r.map(d=>`<button type="button" class="carta p" data-r="${d.c}" aria-label="Apri ${api.cod(d)}" style="background-color:${d.h};color:${d.f}">${api.cod(d).replace('Pantone ','').replace('Reflex','Refl.').replace('Orange','Or.')}</button>`).join('')}</div></div>
<div class="manto carta" style="background-color:${come===5?'#fff':v.h}"></div></div>
<div class="piede"><button type="button" class="p sto">Storico</button><button type="button" class="p nero agg">Aggiorna</button></div>`;
M.querySelector('.alone').style.height=M.querySelector('.sch').offsetHeight+'px';L.setAttribute('aria-label',v.c+' '+v.n);
M.querySelector('.ind').onclick=()=>chiudi();M.querySelector('.sto').onclick=M.querySelector('.agg').onclick=poi;M.querySelectorAll('[data-r]').forEach(k=>k.onclick=()=>{if(performance.now()>zitto)api.apri(k.dataset.r)});
const fin=anima(true);L.inert=false;el.inert=true;L.classList.add('su');da.style.visibility='hidden';fin.then(()=>{occ=false;const i=M.querySelector('.ind');if(i)i.focus({preventScroll:true})})};
const chiudi=()=>{if(occ||!ora)return;occ=true;L.classList.remove('su');L.inert=true;anima(false).then(()=>{da.style.visibility='';ora=null;occ=false;M.innerHTML='';el.inert=!el.classList.contains('su');da.focus({preventScroll:true})})};
carte.forEach(b=>b.onclick=()=>apri(b));
// giù col dito, o dal bordo sinistro: chiude
let g=null,zitto=0;const giu=(x,y)=>{const z=api.scala(),bx=(x-api.tel.getBoundingClientRect().left)/z;g=ora&&!occ?{x,y,z,bordo:bx<32,d:0,via:'',t:performance.now(),v:0}:null};
const muovi=(x,y)=>{if(!g)return false;const dx=(x-g.x)/g.z,dy=(y-g.y)/g.z;if(!g.via){if(Math.max(Math.abs(dx),Math.abs(dy))<8)return dy>Math.abs(dx);if(dy>Math.abs(dx))g.via='y';else if(g.bordo&&dx>0)g.via='x';else{g=null;return false}}
const d=Math.max(0,(g.via==='y'?dy:dx)-8),t=performance.now();g.v=.6*g.v+.4*(d-g.d)/Math.max(1,t-g.t);g.d=d;g.t=t;const s=M.querySelector('.sch'),a=M.querySelector('.alone');s.style.translate=a.style.translate=g.via==='y'?`0 ${d}px`:`${d}px 0`;s.style.scale=String(1-Math.min(.08,d/3000));return true};
const fine=si=>{if(!g)return;const q=g;g=null;if(!q.via)return;zitto=performance.now()+350;const v=performance.now()-q.t>90?0:q.v,via=si&&v>-.2&&(q.d>110||v>.4&&q.d>20),ms=calmo()?1:via?380:420;
for(const e of[M.querySelector('.sch'),M.querySelector('.alone')]){e.animate([{translate:e.style.translate||'0 0',scale:e.style.scale||'1'},{translate:'0 0',scale:'1'}],{duration:ms,easing:via?CUR:'cubic-bezier(.22,1.3,.36,1)'});e.style.translate='';e.style.scale=''}if(via)chiudi()};
const T=(n,f,o)=>M.addEventListener(n,f,o);T('touchstart',e=>{if(e.touches.length===1)giu(e.touches[0].clientX,e.touches[0].clientY);else fine(false)},{passive:true});
T('touchmove',e=>{const q=e.changedTouches[0];if(muovi(q.clientX,q.clientY)&&e.cancelable)e.preventDefault()},{passive:false});T('touchend',()=>fine(true));T('touchcancel',()=>fine(false));
T('pointerdown',e=>{if(e.pointerType==='mouse'&&!e.target.closest('button'))giu(e.clientX,e.clientY)});
const pm=e=>{if(e.pointerType==='mouse'&&g)muovi(e.clientX,e.clientY)},pu=e=>{if(e.pointerType==='mouse')fine(true)},ke=e=>{if(e.key==='Escape'&&ora&&!L.inert)chiudi()};
addEventListener('pointermove',pm);addEventListener('pointerup',pu);addEventListener('keydown',ke);
api.vista(on=>{L.style.display=on?'':'none';if(on&&ora)el.inert=true});
return()=>{L.remove();removeEventListener('pointermove',pm);removeEventListener('pointerup',pu);removeEventListener('keydown',ke)}}};
