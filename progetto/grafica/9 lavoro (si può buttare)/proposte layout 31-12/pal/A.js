// Proposta A «Dal tuo colore»: un colore resta fermo, l'app propone cosa stampargli accanto.
window.PALETTE[1]={monta(el,api){
const D=api.D,PER={},KS='ricettario-prova-palette-a',calmo=()=>!!api.calmo.matches;
// ── colore: OKLCH ──
const ok=h=>{const [r,g,b]=[1,3,5].map(i=>{const c=parseInt(h.slice(i,i+2),16)/255;return c<=.04045?c/12.92:((c+.055)/1.055)**2.4});
const l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459929*b),m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b),s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);
const L=.2104542553*l+.793617785*m-.0040720468*s,a=1.9779984951*l-2.428592205*m+.4505937099*s,B=.0259040371*l+.7827717662*m-.808675766*s;return{L,a,b:B,C:Math.hypot(a,B),H:(Math.atan2(B,a)*180/Math.PI+360)%360}};
D.forEach((d,i)=>PER[d.c]={d,i,k:ok(d.h),no:api.manca(d)});
const COD=D.map(d=>d.c),dh=(a,b)=>{const d=Math.abs(a-b)%360;return d>180?360-d:d},dist=(a,b)=>Math.hypot(a.L-b.L,a.a-b.a,a.b-b.b),mira=(x,a,b)=>x<a?a-x:x>b?x-b:0;
// relazioni di tinta col colore di partenza: a ogni proposta ne tocca una diversa
const REL={vicini:[-45,-25,25,45],opposti:[165,195,180,15],tre:[120,240,-15],aperti:[150,210,30],tono:[-10,0,10]};
const ATM={'':{n:'Libera'},
pastello:{n:'Pastello',f:k=>mira(k.L,.74,1)*7+mira(k.C,0,.13)*8,r:.16,scuro:0},
rilassato:{n:'Rilassato',f:k=>mira(k.C,0,.09)*11,r:.3,rel:['vicini','tono','aperti']},
tropicale:{n:'Tropicale',f:k=>mira(k.C,.11,1)*12+mira(k.L,.6,1)*5+(k.H>225&&k.H<325?.6:0),r:.22,scuro:0,vivi:1,rel:['opposti','tre','aperti']},
pop:{n:'Pop',f:k=>mira(k.C,.14,1)*12,r:.3,scuro:0,vivi:1,rel:['opposti','tre','aperti']},
contrastato:{n:'Contrastato',f:k=>k.L>.58&&k.L<.76?.45:0,r:.5,forza:1.8},
notturno:{n:'Notturno',f:k=>mira(k.L,0,.58)*5,r:.16,scuro:.5}};
let recenti=[],viste=[],sacco=[],sacScuri=[],uso={},conScuro=true,finivaScuro=false;
const spento=k=>k.L<.52&&k.C<.075,MENO={'Black 6':.45,'3517':.4};
// con un'atmosfera si pesca solo fra i colori che la rispettano
const adatti=(l,atm,min)=>{const f=ATM[atm].f;if(!f)return l;const si=l.filter(c=>f(PER[c].k)<.02);return si.length>=min?si:[...l].sort((a,b)=>f(PER[a].k)-f(PER[b].k)).slice(0,min)};
const voto=(cs,liberi,rel,tinta,atm)=>{const k=cs.map(c=>PER[c].k),n=k.length,A=ATM[atm];let v=0;
for(let i=0;i<n;i++)for(let j=0;j<i;j++){const e=dist(k[i],k[j]);if(e<.115)v-=liberi.includes(cs[i])||liberi.includes(cs[j])?6:0;else if(e<.17)v-=.5;
if(k[i].C>.11&&k[j].C>.11&&dh(k[i].H,k[j].H)>50&&Math.abs(k[i].L-k[j].L)<.07)v-=.45}
const L=k.map(x=>x.L).sort((a,b)=>a-b),r=L[n-1]-L[0];v+=Math.min(r,A.r||.42)*3*(A.forza||1);let g=0;for(let i=1;i<n;i++)g+=Math.min(L[i]-L[i-1],.09);v+=g/(n-1)*6;
const vivi=k.filter(x=>x.C>.135).length,quieti=k.filter(x=>x.C<.075).length;if(!A.vivi)v-=Math.max(0,vivi-Math.ceil(n/2))*.45;
if(n>2){if(quieti&&!A.vivi)v+=.35;v-=Math.max(0,quieti-Math.ceil(n/2))*.35;if(L[0]<.52&&conScuro)v+=A.scuro??.35;if(L[n-1]>.8)v+=.2}
for(const c of liberi){const p=PER[c],o=rel?Math.min(...REL[rel].map(z=>dh(p.k.H,tinta+z+720))):0;v-=Math.min(o,70)/40*Math.min(1,p.k.C/.11)*.8;if(p.no.length)v-=atm?.75:.35;if(A.f){const f=A.f(p.k);v-=f*1.6+(f>=.02?1.2:0)}v-=(MENO[c]||0)+Math.min(.6,(uso[c]||0)*.14);if(atm!=='notturno'){if(!conScuro&&p.k.L<.53)v-=1.2;else if(spento(p.k))v-=.3}
recenti.forEach((q,i)=>{if(q.includes(c))v-=.55/(1+i*.6)})}
return v};
const tintaDi=cs=>{const p=PER[cs[0]].k;if(p.C>.035)return p.H;const v=cs.slice(1).find(c=>PER[c].k.C>.05);return PER[v||COD[Math.random()*COD.length|0]].k.H};
// riempie i posti liberi: tanti tentativi a caso, si tiene il migliore
const proponi=(fissi,n,atm)=>{const manca=n-fissi.length;if(manca<1)return[];const lista=ATM[atm].rel||Object.keys(REL);sacco=sacco.filter(r=>lista.includes(r));if(!sacco.length)sacco=[...lista].sort(()=>Math.random()-.5);const rel=sacco.pop(),t=tintaDi(fissi);if(!sacScuri.length)sacScuri=[1,1,1,0,0].sort(()=>Math.random()-.5);conScuro=!!sacScuri.pop();
const base=adatti(COD.filter(c=>!fissi.includes(c)),atm,manca+4),singoli=base.map(c=>({c,v:voto([...fissi,c],[c],rel,t,atm)+Math.random()*.5})).sort((a,b)=>b.v-a.v).map(x=>x.c);
const libere=COD.filter(c=>!fissi.includes(c)),riserva=ATM[atm].f?libere.sort((x,y)=>ATM[atm].f(PER[x].k)-ATM[atm].f(PER[y].k)):libere,stacca=(c,s)=>!s.includes(c)&&[...fissi,...s].every(x=>dist(PER[x].k,PER[c].k)>=.115);
let best=null,bv=-1e9;for(let q=0;q<900;q++){const s=[];let giri=0;while(s.length<manca&&giri++<60){const c=singoli[(Math.random()**1.5*singoli.length)|0];if(stacca(c,s))s.push(c)}
// l'atmosfera non basta a riempire: si prende il più vicino che non faccia doppione
for(const c of riserva){if(s.length>=manca)break;if(stacca(c,s))s.push(c)}for(const c of riserva){if(s.length>=manca)break;if(!s.includes(c))s.push(c)}
const v=voto([...fissi,...s],s,rel,t,atm)+Math.random()*.12-(viste.includes([...fissi,...s].sort().join('|'))?5:0);if(v>bv){bv=v;best=s}}
conScuro=true;viste=[[...fissi,...best].sort().join('|'),...viste].slice(0,30);recenti=[best,...recenti].slice(0,5);for(const c in uso)uso[c]*=.92;best.forEach(c=>uso[c]=(uso[c]||0)+1);return best};
// cosa può stare in un posto solo, dal più adatto; cs può essere più corto di i (posto nuovo)
const alternative=(cs,i,atm,n)=>{const resto=cs.filter((_,j)=>j!==i),t=tintaDi(cs),r=recenti;recenti=[];const o=adatti(COD.filter(c=>!cs.includes(c)),atm,n).map(c=>({c,v:Math.max(...['vicini','opposti','tre'].map(q=>voto([...resto,c],[c],q,t,atm)))})).sort((a,b)=>b.v-a.v);recenti=r;
const out=[];for(const x of o){if(out.length>=n)break;if(out.every(c=>dist(PER[c].k,PER[x.c].k)>.07))out.push(x.c)}return out};
// ── stato ──
let S={c:[],f:[],atm:''},storia=[],altPer={},vista='';const timer=new Set();
const dopo=(f,ms)=>{const t=setTimeout(()=>{timer.delete(t);f()},ms);timer.add(t);return t};
try{const v=JSON.parse(localStorage.getItem(KS)||'null');if(v&&v.c.length>1&&v.c.every(c=>PER[c]))S={c:v.c,f:v.f.filter(c=>v.c.includes(c)),atm:ATM[v.atm]?v.atm:''}}catch(_){}
const ricorda=()=>{try{localStorage.setItem(KS,JSON.stringify(S))}catch(_){}},copia=()=>({c:[...S.c],f:[...S.f],atm:S.atm}),segnaStoria=()=>{storia.push(copia());if(storia.length>40)storia.shift()};
// ── pezzi ──
const I=(p,z=22)=>`<svg aria-hidden="true" width="${z}" height="${z}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
const RUOTA=document.querySelector('.ruota svg');
const ic={ruota:RUOTA?RUOTA.innerHTML:'<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="8"/>',
segna:'<path d="M6 4.5A1.5 1.5 0 0 1 7.5 3h9A1.5 1.5 0 0 1 18 4.5V21l-6-4.5L6 21z"/>',lente:'<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4"/>',su:'<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',via:'<path d="M6 6l12 12M18 6 6 18"/>',ind:'<path d="m15 5-7 7 7 7"/>',
chiuso:'<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',aperto:'<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 7.6-1.7"/>',meno:'<path d="M6 12h12"/>',piu:'<path d="M12 6v12M6 12h12"/>',cesto:'<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5"/>',matita:'<path d="M4 20l1-4L16 5l3 3L8 19z"/>'};
const esc=t=>String(t).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m])),cod=c=>api.cod(PER[c].d),codH=c=>{const d=PER[c].d;return `<b>${esc(d.c)}${d.u?`<i> ${esc(d.u)}</i>`:''}</b>`};
const mancaH=c=>PER[c].no.length?`<span class="manca">Manca ${esc(PER[c].no.join(', '))}</span>`:'';
const tondo=(cls,lab,p)=>`<button type="button" class="p tondo ${cls}" aria-label="${lab}">${I(p)}</button>`;
el.innerHTML=`<div class="corpo"><header><h1>Palette</h1>${tondo('v-salvate','Palette salvate',ic.segna)}${tondo('v-imp','Impostazioni',ic.ruota)}</header>
<div class="nastro" aria-hidden="true"><div class="scorre">${D.map(d=>`<span class="carta" data-c="${esc(d.c)}" style="background-color:${d.h}"></span>`).join('')}</div><div class="lente"><span class="carta"></span></div></div>
<div class="pila"></div>
<div class="riga"><div class="quanti" role="group" aria-label="Quanti colori"><button type="button" class="p meno" aria-label="Un colore in meno">${I(ic.meno)}</button><span role="status"></span><button type="button" class="p piu" aria-label="Un colore in più">${I(ic.piu)}</button></div><button type="button" class="p atm"></button></div></div>
<div class="azioni"><button type="button" class="p tondo indietro" aria-label="Torna a prima">${I(ic.su)}</button><button type="button" class="p nero altra">Altra proposta</button><button type="button" class="p salva"></button></div>
<div class="vista scelta" inert><header>${tondo('torna','Torna alla palette',ic.ind)}<h1></h1>${tondo('v-salvate','Palette salvate',ic.segna)}${tondo('v-imp','Impostazioni',ic.ruota)}</header><p class="dom">Da quale colore parti?</p><div class="fissa"><label class="cerca">${I(ic.lente,20)}<input type="search" enterkeyhint="search" autocomplete="off" autocorrect="off" spellcheck="false" aria-label="Cerca un colore" placeholder="Codice o nome"></label></div><div class="griglia"></div></div>
<div class="vista salvate" inert><header>${tondo('torna','Torna indietro',ic.ind)}<h1>Salvate</h1></header><div class="elenco"></div></div>
<div class="fuori"></div><div class="foglio" role="dialog" inert></div>`;
const q=s=>el.querySelector(s),corpo=q('.corpo'),pila=q('.pila'),scorre=q('.scorre'),lente=q('.lente span'),scelta=q('.scelta'),salv=q('.salvate'),fg=q('.foglio'),fuori=q('.fuori'),campo=q('input'),griglia=q('.griglia'),elenco=q('.elenco');
// ── misure della pila ──
let H=448;const QUOTA={2:.58,3:.45,4:.385,5:.325,6:.265};
const misura=()=>{const n=S.c.length||4,min=118+66*(n-1);H=Math.round(Math.max(min,Math.min(el.clientHeight-414,540)));pila.style.height=H+'px'};
const posti=()=>{const n=S.c.length,p=Math.round(Math.min(H-66*(n-1),Math.max(118,H*QUOTA[n]))),s=(H-p)/(n-1);return S.c.map((_,i)=>i?{y:Math.round(p+s*(i-1)),h:s}:{y:0,h:p})};
const veste=(e,c,i)=>{const d=PER[c].d;e.dataset.c=c;e.style.backgroundColor=d.h;e.style.color=d.f;const fermo=S.f.includes(c);
e.innerHTML=`<button type="button" class="apri" aria-label="${esc(cod(c)+' '+d.n)}: ricetta e altre scelte"><span class="uno">${codH(c)}${mancaH(c)}</span><span class="nome">${esc(d.n)}</span></button>`+(i?`<button type="button" class="p fermo" aria-pressed="${fermo}" aria-label="Tieni fermo ${esc(cod(c))}">${I(fermo?ic.chiuso:ic.aperto)}</button>`:`<button type="button" class="p cambia">Cambia</button>`)};
const crea=(c,i)=>{const e=document.createElement('div');e.className='c carta';veste(e,c,i);pila.append(e);return e};
const MO='cubic-bezier(.32,.72,0,1)',SU='cubic-bezier(.26,1.22,.4,1)';let carte=[],ordT=0;
const va=(e,x,y,ms,mol,rit=0)=>{e._x=x;e._y=y;e.style.transition=ms&&!calmo()?`transform ${ms}ms ${mol||MO} ${rit}ms,opacity ${Math.min(ms,240)}ms ease ${rit}ms`:'none';e.style.transform=`translate3d(${x}px,${y}px,0)`};
const abito=(e,i,p)=>{e.classList.toggle('primo',!i);e.classList.toggle('largo',i>0&&p.h>=88);e.style.zIndex=i*2+1};
const blocco=(f,c)=>{const on=S.f.includes(c);f.setAttribute('aria-pressed',on);f.innerHTML=I(on?ic.chiuso:ic.aperto)};
// porta sullo schermo lo stato S. modo: 'gira' le nuove entrano da destra, 'sale' dal basso, '' subito
const disegna=(modo='')=>{misura();const P=posti(),vecchie=carte;let r=0;carte=S.c.map((c,i)=>{const gia=vecchie.find(e=>e.dataset.c===c&&e.classList.contains('primo')===!i);
if(gia){const f=gia.querySelector('.fermo');if(f)blocco(f,c);abito(gia,i,P[i]);va(gia,0,P[i].y,modo?460:0,SU);return gia}
const e=crea(c,i);abito(e,i,P[i]);if(modo){e.style.zIndex=i*2+2;if(modo==='gira')va(e,386,P[i].y,0);else{va(e,0,P[i].y+(i?150:0),0);e.style.opacity=0}e.offsetWidth;e.style.opacity=1;va(e,0,P[i].y,modo==='gira'?520:560,modo==='gira'?MO:SU,calmo()?0:55*r++)}else va(e,0,P[i].y,0);return e});
vecchie.forEach((e,i)=>{if(carte.includes(e))return;e.inert=true;e.classList.add('andata');if(modo==='gira'&&!calmo())va(e,-386,e._y,520,MO,Math.max(0,55*(i-1)));dopo(()=>e.remove(),modo&&!calmo()?900:0)});contorno();clearTimeout(ordT);ordT=dopo(ordina,1000)};
// a schermo fermo rimette le schede in ordine anche per chi legge con VoiceOver
const ordina=()=>{if(g||pila.contains(document.activeElement)||pila.children.length!==carte.length||carte.every((e,i)=>pila.children[i]===e))return;carte.forEach(e=>{e.style.transition='none';pila.append(e)})};
const chiave=c=>[...c].sort().join('|'),gia=()=>api.salvate().find(p=>chiave(p.c)===chiave(S.c));
const contorno=()=>{const n=S.c.length;q('.quanti span').textContent=n+' colori';q('.meno').disabled=n<=2;q('.piu').disabled=n>=6;const a=q('.atm');a.textContent=S.atm?ATM[S.atm].n:'Atmosfera';a.setAttribute('aria-pressed',!!S.atm);a.setAttribute('aria-label',S.atm?'Atmosfera: '+ATM[S.atm].n:'Scegli un’atmosfera');q('.indietro').disabled=!storia.length;
const s=n&&gia(),b=q('.salva');b.classList.toggle('si',!!s);b.textContent=s?'Salvata':'Salva';if(n)lente.style.backgroundColor=PER[S.c[0]].d.h;if(n>1)ricorda()};
// i colori fermi restano al loro posto, gli altri riempiono i buchi
const unisci=(c0,fermi,nuovi,n)=>{const o=Array(n).fill(null);o[0]=c0;const senza=[];fermi.forEach(c=>{const i=S.c.indexOf(c);if(i>0&&i<n)o[i]=c;else senza.push(c)});const resto=[...senza,...nuovi];return o.map(x=>x||resto.shift()).filter(Boolean)};
// ordine in pila: vicini ben staccati, e lo scuro non sempre in fondo
const ordini=(l)=>l.length<2?[l]:l.flatMap((x,i)=>ordini([...l.slice(0,i),...l.slice(i+1)]).map(r=>[x,...r]));
const rifai=(c0,n)=>{const nuovi=proponi([c0,...S.f],n,S.atm);let best=null,bv=-1e9;for(const o of ordini(nuovi)){const t=unisci(c0,S.f,o,n),k=t.map(c=>PER[c].k);let v=Math.random()*.22;for(let i=1;i<k.length;i++)v+=Math.min(dist(k[i],k[i-1]),.28)/(k.length-1)*2;if(n>2&&finivaScuro&&k[n-1].L<.53)v-=.5;if(v>bv){bv=v;best=t}}finivaScuro=PER[best[n-1]].k.L<.53;return best};
// ── nastro ──
const PASSO=44;let mio=0,sosta=0,inMano=false,nastroDa=null;
const nastroA=(c,liscio)=>{const x=PER[c].i*PASSO;if(Math.abs(scorre.scrollLeft-x)<1)return;mio=performance.now()+(liscio?900:200);scorre.scrollTo({left:x,behavior:liscio&&!calmo()?'smooth':'instant'})};
const suNastro=()=>{if(performance.now()<mio||!S.c.length||vista)return;const c=COD[Math.max(0,Math.min(COD.length-1,Math.round(scorre.scrollLeft/PASSO)))];if(!nastroDa){if(c===S.c[0])return;nastroDa=copia()}if(c!==carte[0].dataset.c){veste(carte[0],c,0);lente.style.backgroundColor=PER[c].d.h}clearTimeout(sosta);sosta=setTimeout(posa,170)};
const posa=()=>{if(inMano){sosta=setTimeout(posa,170);return}const c=carte[0].dataset.c,da=nastroDa;nastroDa=null;if(!da||c===da.c[0])return;storia.push(da);const n=S.c.length;S.f=S.f.filter(x=>x!==c);S.c=rifai(c,n);disegna('gira')};
scorre.addEventListener('scroll',suNastro,{passive:true});scorre.addEventListener('touchstart',()=>{inMano=true;mio=0},{passive:true});const lascia=()=>{inMano=false};scorre.addEventListener('touchend',lascia);scorre.addEventListener('touchcancel',lascia);scorre.addEventListener('wheel',()=>{mio=0},{passive:true});
scorre.onclick=e=>{const s=e.target.closest('[data-c]');if(s){mio=0;scorre.scrollTo({left:PER[s.dataset.c].i*PASSO,behavior:calmo()?'instant':'smooth'})}};
// ── azioni ──
q('.altra').onclick=()=>{if(S.c.length-1<=S.f.length)return api.detto('Sono tutti fermi: sbloccane uno');segnaStoria();S.c=rifai(S.c[0],S.c.length);disegna('gira')};
q('.indietro').onclick=()=>{const p=storia.pop();if(!p)return;S=p;disegna('sale');nastroA(S.c[0],true)};
q('.piu').onclick=()=>{if(S.c.length>=6)return;segnaStoria();const tutte=alternative(S.c,S.c.length,S.atm,8),nuove=tutte.filter(c=>!recenti.some(r=>r.includes(c))),a=nuove.length?nuove:tutte;S.c=[...S.c,a[Math.random()*Math.min(3,a.length)|0]];disegna('sale')};
q('.meno').onclick=()=>{if(S.c.length<=2)return;let i=S.c.length-1;while(i>0&&S.f.includes(S.c[i]))i--;if(i<1)return api.detto('Sono tutti fermi: sbloccane uno');segnaStoria();S.c=S.c.filter((_,j)=>j!==i);disegna('sale')};
const chiama=c=>PER[c].d.n||cod(c);
const battezza=l=>{const preso=t=>l.some(p=>p.nome===t),a=chiama(S.c[0]),altri=[...new Set(S.c.slice(1).sort((x,y)=>PER[y].k.C-PER[x].k.C).map(chiama))].filter(x=>x!==a),prove=altri.map(x=>`${a} e ${x}`);altri.forEach((x,i)=>altri.slice(i+1).forEach(y=>prove.push(`${a}, ${x} e ${y}`)));const b=prove.find(t=>!preso(t)&&t.length<=40);if(b)return b;let i=2;while(preso(`${prove[0]||a} ${i}`))i++;return`${prove[0]||a} ${i}`};
q('.salva').onclick=()=>{if(gia())return mostra('salvate');const l=api.salvate(),nome=battezza(l);api.salva([{id:Date.now().toString(36),nome,c:[...S.c]},...l]);api.detto(gia()?'Palette salvata':'Non riesco a salvare');contorno()};
q('.atm').onclick=()=>foglioAtm();
el.querySelectorAll('.v-imp').forEach(b=>b.onclick=()=>api.impostazioni());el.querySelectorAll('.v-salvate').forEach(b=>b.onclick=()=>mostra('salvate'));
// ── scorri una scheda di lato: cambia solo quel colore ──
let g=null,saltaClic=0;const alt=i=>{const k=S.c.filter((_,j)=>j!==i).join('|')+S.atm,a=altPer[i];if(a&&a.k===k&&a.l.includes(S.c[i]))return a.l;return(altPer[i]={k,l:[S.c[i],...alternative(S.c,i,S.atm,14)]}).l};
const giu=(t,x,y)=>{const e=t.closest('.c');if(!e||g)return;const i=carte.indexOf(e);if(i<1)return;g={e,i,x,y,d:0,v:0,ux:x,ut:performance.now(),dir:0,z:api.scala()}};
const muovi=(x,y,ev)=>{if(!g)return;const dx=(x-g.x)/g.z,dy=(y-g.y)/g.z;if(!g.dir){if(Math.abs(dy)>8&&Math.abs(dy)>=Math.abs(dx)){g=null;return}if(Math.abs(dx)<8)return;g.dir=1;g.x+=Math.sign(dx)*8*g.z;g.fermo=S.f.includes(g.e.dataset.c);g.vic={}}
if(ev.cancelable)ev.preventDefault();const n=performance.now();if(n>g.ut){g.v=g.v*.4+.6*(x-g.ux)/g.z/(n-g.ut);g.ux=x;g.ut=n}
const d=(x-g.x)/g.z;g.d=d;if(g.fermo){va(g.e,Math.sign(d)*18*(1-Math.exp(-Math.abs(d)/60)),g.e._y,0);return}
const lato=d<0?1:-1;if(!g.vic[lato]){const l=alt(g.i),c=l[(l.indexOf(g.e.dataset.c)+lato+l.length)%l.length],e=crea(c,g.i);abito(e,g.i,posti()[g.i]);e.style.zIndex=g.i*2+2;g.vic[lato]=e}
va(g.e,d,g.e._y,0);for(const s of[1,-1])if(g.vic[s])va(g.vic[s],d+s*386,g.e._y,0)};
const su=()=>{if(!g)return;const a=g;g=null;if(!a.dir)return;saltaClic=performance.now()+350;if(a.fermo){va(a.e,0,a.e._y,420,SU);api.detto('È fermo: sblocca per cambiarlo');return}
const fresca=performance.now()-a.ut<90,lato=a.d<0?1:-1,si=(Math.abs(a.d)>120&&!(fresca&&a.v*a.d<0&&Math.abs(a.v)>.2))||(fresca&&Math.abs(a.v)>.4&&a.v*a.d>0),ms=si?Math.max(240,Math.min(460,(386-Math.abs(a.d))/Math.max(.9,Math.abs(a.v)))):380,n=a.vic[lato],o=a.vic[-lato];if(o)o.remove();if(!n)return;
if(si&&carte[a.i]===a.e){segnaStoria();S.c[a.i]=n.dataset.c;carte[a.i]=n;va(a.e,-lato*386,a.e._y,ms);va(n,0,a.e._y,ms);a.e.inert=true;dopo(()=>a.e.remove(),ms+60);contorno()}else{va(a.e,0,a.e._y,ms);va(n,lato*386,a.e._y,ms);n.inert=true;dopo(()=>n.remove(),ms+60)}};
pila.addEventListener('touchstart',e=>{if(e.touches.length===1)giu(e.target,e.touches[0].clientX,e.touches[0].clientY)},{passive:true});pila.addEventListener('touchmove',e=>muovi(e.touches[0].clientX,e.touches[0].clientY,e),{passive:false});pila.addEventListener('touchend',su);pila.addEventListener('touchcancel',su);
const mm=e=>muovi(e.clientX,e.clientY,e),mu=()=>{removeEventListener('mousemove',mm);removeEventListener('mouseup',mu);su()};pila.addEventListener('mousedown',e=>{if(e.button)return;giu(e.target,e.clientX,e.clientY);addEventListener('mousemove',mm);addEventListener('mouseup',mu)});
pila.onclick=e=>{if(performance.now()<saltaClic)return;const k=e.target.closest('.c');if(!k||!carte.includes(k))return;const c=k.dataset.c;
if(e.target.closest('.fermo')){segnaStoria();S.f=S.f.includes(c)?S.f.filter(x=>x!==c):[...S.f,c];blocco(k.querySelector('.fermo'),c);contorno()}else if(e.target.closest('.cambia'))mostra('scelta');else if(e.target.closest('.apri'))foglioColore(carte.indexOf(k))};
// ── fogli dal basso ──
const foglio=on=>{fg.classList.toggle('su',on);fuori.classList.toggle('su',on);fg.inert=!on;corpo.inert=on;q('.azioni').inert=on;fg.style.transition='';fg.style.transform=''};
fuori.onclick=()=>foglio(false);
const foglioColore=i=>{const riempi=()=>{const c=S.c[i],d=PER[c].d;fg.setAttribute('aria-label',cod(c));const m=fg.querySelector('.mini');if(m)m.innerHTML=S.c.map((x,j)=>`<span style="background-color:${PER[x].d.h};flex:${j?1:1.7}"></span>`).join('');fg.querySelector('.capo').innerHTML=`<span class="uno">${codH(c)}${mancaH(c)}</span><span class="nome">${esc(d.n)}</span>`};
const l=i?alt(i).slice(0,12):[],p=posti()[i],coperta=i>0&&pila.offsetTop-corpo.scrollTop+p.y+60>el.clientHeight-98-256;fg.innerHTML=`${coperta?'<div class="mini" aria-hidden="true"></div>':''}<div class="testa"><div class="capo"></div>${tondo('chiudi','Chiudi',ic.via)}</div>${i?`<p>Al suo posto</p><div class="posto">${l.map(c=>`<button type="button" class="p carta" data-c="${esc(c)}" aria-label="${esc(cod(c)+' '+PER[c].d.n)}" aria-pressed="${c===S.c[i]}" style="background-color:${PER[c].d.h};color:${PER[c].d.f}">${esc(PER[c].d.c.replace('Reflex','Refl.').replace('Orange','Or.'))}</button>`).join('')}</div>`:''}<div class="due"><button type="button" class="p bianco secondo">${i?'Parti da questo':'Cambia colore'}</button><button type="button" class="p nero ricetta">Apri ricetta</button></div>`;riempi();
fg.querySelector('.chiudi').onclick=()=>foglio(false);fg.querySelector('.ricetta').onclick=()=>{foglio(false);api.apri(S.c[i])};
fg.querySelector('.secondo').onclick=()=>{foglio(false);if(!i)return mostra('scelta');segnaStoria();const c=S.c[i];S.c[i]=S.c[0];S.c[0]=c;S.f=S.f.filter(x=>x!==c);disegna('sale');nastroA(c,true)};
const po=fg.querySelector('.posto');if(po)po.onclick=e=>{const b=e.target.closest('[data-c]');if(!b||b.dataset.c===S.c[i])return;segnaStoria();const era=S.c[i];S.f=S.f.map(x=>x===era?b.dataset.c:x);S.c[i]=b.dataset.c;po.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));disegna('gira');riempi()};
foglio(true)};
const foglioAtm=()=>{fg.setAttribute('aria-label','Atmosfera');fg.innerHTML=`<div class="testa"><div class="capo"><b>Atmosfera</b></div>${tondo('chiudi','Chiudi',ic.via)}</div><div class="scelte">${Object.keys(ATM).map(k=>`<button type="button" class="p" data-a="${k}" aria-pressed="${k===S.atm}">${ATM[k].n}</button>`).join('')}</div>`;fg.querySelector('.chiudi').onclick=()=>foglio(false);
fg.querySelector('.scelte').onclick=e=>{const b=e.target.closest('[data-a]');if(!b||b.dataset.a===S.atm)return;segnaStoria();S.atm=b.dataset.a;fg.querySelectorAll('[data-a]').forEach(x=>x.setAttribute('aria-pressed',x===b));recenti=[];S.c=rifai(S.c[0],S.c.length);disegna('gira')};foglio(true)};
{let t=null;fg.addEventListener('touchstart',e=>{const p=e.touches[0];t=e.touches.length===1?{x:p.clientX,y:p.clientY,n:performance.now(),via:0,d:0}:null},{passive:true});
fg.addEventListener('touchmove',e=>{if(!t)return;const p=e.touches[0],d=(p.clientY-t.y)/api.scala();if(!t.via){if(d<-6||Math.abs(p.clientX-t.x)>8){t=null;return}if(d<8)return;t.via=1;fg.style.transition='none'}if(e.cancelable)e.preventDefault();t.d=Math.max(0,d-8);fg.style.transform=`translateY(${t.d}px)`},{passive:false});
const f=()=>{if(!t)return;const a=t;t=null;if(!a.via)return;fg.style.transition='';fg.offsetHeight;fg.style.transform='';if(a.d>80||a.d/(performance.now()-a.n)>.5)foglio(false)};fg.addEventListener('touchend',f);fg.addEventListener('touchcancel',f)}
// ── viste ──
const mostra=v=>{const era=vista;vista=v;[[scelta,'scelta'],[salv,'salvate']].forEach(([e,n])=>{e.classList.toggle('su',v===n);e.inert=v!==n});corpo.inert=!!v;q('.azioni').inert=!!v;
if(v==='scelta'){const primo=!S.c.length;scelta.classList.toggle('prima',primo);scelta.querySelector('h1').textContent=primo?'Palette':'Scegli';if(era!=='salvate'){campo.value='';filtra();scelta.scrollTop=0}}
if(v==='salvate'){salv._da=era;salv.scrollTop=0;listaSalvate()}if(!v&&S.c.length){contorno();nastroA(S.c[0])}};
el.querySelectorAll('.torna').forEach(b=>b.onclick=()=>mostra(vista==='salvate'&&(!S.c.length||salv._da==='scelta')?'scelta':''));
// ── scegli il colore ──
griglia.innerHTML=D.map(d=>`<button type="button" class="p carta" data-c="${esc(d.c)}" aria-label="${esc(cod(d.c)+' '+d.n)}" style="background-color:${d.h};color:${d.f}">${codH(d.c).replace('Reflex','Refl.').replace('Orange','Or.').replace(/^<b>(?=[^<]{9})/,'<b class="lungo">')}<span>${esc(d.n)}</span></button>`).join('')+'<p class="vuoto" hidden></p>';
const piatto=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\s]/g,'');
const filtra=()=>{const t=piatto(campo.value);let n=0;griglia.querySelectorAll('[data-c]').forEach(b=>{const d=PER[b.dataset.c].d,si=!t||piatto(d.c+d.u+d.n).includes(t);b.hidden=!si;n+=si});const v=griglia.querySelector('.vuoto');v.hidden=!!n;v.textContent=n?'':`Nessuna ricetta per «${campo.value.trim()}»`};
campo.oninput=()=>{filtra();scelta.scrollTop=0};campo.onkeydown=e=>{if(e.key==='Enter')campo.blur()};
griglia.onclick=e=>{const b=e.target.closest('[data-c]');if(!b)return;const c=b.dataset.c,z=api.scala(),r=b.getBoundingClientRect();campo.blur();if(S.c.length){if(c===S.c[0])return mostra('');segnaStoria()}
const n=S.c.length||4;S.f=S.f.filter(x=>x!==c);S.c=rifai(c,n);carte.forEach(x=>x.remove());carte=[];corpo.scrollTop=0;mostra('');disegna('sale');
// la tessera toccata cresce e diventa la scheda di partenza
if(!calmo()){const p=pila.getBoundingClientRect(),e0=carte[0];pila.classList.add('vola');e0.style.zIndex=20;e0.style.transition='none';e0.style.transform=`translate3d(${(r.left-p.left)/z}px,${(r.top-p.top)/z}px,0) scale(${r.width/p.width})`;e0.offsetWidth;e0.style.transition=`transform 520ms ${MO}`;e0.style.transform='translate3d(0,0,0)';dopo(()=>{pila.classList.remove('vola');if(carte[0]===e0)e0.style.zIndex=1},540)}};
// ── salvate ──
const listaSalvate=()=>{const l=api.salvate().filter(p=>p.c.every(c=>PER[c]));elenco.innerHTML=l.length?'':'<p class="vuoto">Qui trovi le palette che salvi.</p>';
l.forEach(p=>{const e=document.createElement('article');elenco.append(e);const pieno=()=>{const no=[...new Set(p.c.flatMap(c=>PER[c].no))];e.className='';e.innerHTML=`<button type="button" class="p strisce" aria-label="Apri la palette ${esc(p.nome)}">${p.c.map((c,i)=>`<span style="background-color:${PER[c].d.h};flex:${i?1:1.7}"></span>`).join('')}</button><div class="sotto"><label>${I(ic.matita,16)}<input type="text" maxlength="40" enterkeyhint="done" autocomplete="off" aria-label="Nome della palette" value="${esc(p.nome)}"></label><button type="button" class="p tondo togli" aria-label="Togli ${esc(p.nome)}">${I(ic.cesto)}</button></div><p class="cod">${p.c.map(c=>esc(PER[c].d.c)).join(' · ')}</p>${no.length?`<span class="manca">Manca ${esc(no.join(', '))}</span>`:''}`;
e.querySelector('.strisce').onclick=()=>{if(S.c.length)segnaStoria();S={c:[...p.c],f:[],atm:''};mostra('');disegna('sale')};
const n=e.querySelector('input');n.onkeydown=k=>{if(k.key==='Enter')n.blur()};n.onchange=()=>{const t=n.value.trim();if(!t){n.value=p.nome;return}p.nome=t;api.salva(api.salvate().map(x=>x.id===p.id?{...x,nome:t}:x))};
e.querySelector('.togli').onclick=()=>{const tutte=api.salvate(),k=tutte.findIndex(x=>x.id===p.id);api.salva(tutte.filter(x=>x.id!==p.id));e.className='tolta';e.innerHTML=`<span>«${esc(p.nome)}» tolta</span><button type="button" class="p bianco">Annulla</button>`;const b=e.querySelector('button');b.onclick=()=>{const o=api.salvate();o.splice(Math.min(k,o.length),0,p);api.salva(o);pieno()};b.focus({preventScroll:true})}};pieno()})};
// ── avvio ──
if(S.c.length)disegna();else{misura();contorno();mostra('scelta')}
const ro=new ResizeObserver(()=>{if(S.c.length&&!g){disegna();if(!vista)nastroA(S.c[0])}});ro.observe(el);
el._prova={stato:copia,proponi,PER,storia:()=>storia.length,azzera:()=>{recenti=[]},rifai:(c,n,atm)=>{const v=S;S={c:[c],f:[],atm};const x=rifai(c,n);S=v;return x},adatto:(c,atm)=>!ATM[atm].f||ATM[atm].f(PER[c].k)<.02};
return()=>{ro.disconnect();timer.forEach(clearTimeout);clearTimeout(sosta);removeEventListener('mousemove',mm);removeEventListener('mouseup',mu)};
}};
