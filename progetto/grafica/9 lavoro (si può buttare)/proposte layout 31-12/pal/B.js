// Palette, proposta B: «Da un'atmosfera»
PALETTE[2]={monta(el,api){
const {D}=api,CAL=()=>api.calmo.matches;
/* ---------- colore ---------- */
const lin=x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4;
const C={};D.forEach(d=>{const [r,g,b]=[1,3,5].map(i=>lin(parseInt(d.h.slice(i,i+2),16)/255)),l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459929*b),m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b),s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);
const L=.2104542553*l+.793617785*m-.0040720468*s,a=1.9779984951*l-2.428592205*m+.4505937099*s,B=.0259040371*l+.7827717662*m-.808675766*s;C[d.c]={d,L,a,B,k:Math.hypot(a,B),t:(Math.atan2(B,a)*180/Math.PI+360)%360,no:api.manca(d)}});
const TUTTI=Object.keys(C),giro=(a,b)=>{const x=Math.abs(a-b)%360;return x>180?360-x:x},lont=(x,y)=>Math.hypot(C[x].L-C[y].L,C[x].a-C[y].a,C[x].B-C[y].B);
/* Ogni atmosfera ha sei posti: chiarezza, intensità, tinta [centro, mezza ampiezza], spazio che prende sul foglio */
const P=(l1,l2,c1,c2,p,t)=>({l:[l1,l2],c:[c1,c2],p,t});
const ATM={
 Pastello:{manca:16,tono:x=>x.L>.71,no:x=>x.k>.108||(x.L<.7&&x.k>.07),salto:.33,tinte:3,posti:[P(.83,.95,.05,.11,3),P(.72,.84,.06,.125,2),P(.42,.56,.01,.09,1),P(.81,.95,.05,.12,1.6),P(.69,.8,.02,.12,1.4),P(.5,.65,.04,.12,1)]},
 Rilassato:{manca:8,no:x=>x.k>.108,salto:.36,tinte:3,posti:[P(.68,.82,.02,.1,3),P(.42,.53,.02,.08,2),P(.79,.95,.05,.08,1.5),P(.5,.65,.02,.085,1.4),P(.69,.86,.02,.09,1.2),P(.42,.5,0,.06,1)]},
 Tropicale:{salto:.38,tinte:4,posti:[P(.57,.72,.1,.2,2.6,[185,35]),P(.68,.82,.115,.2,2,[20,60]),P(.8,.95,.14,.2,1.2,[92,24]),P(.42,.54,.04,.14,1.6,[220,60]),P(.75,.88,.08,.16,1.2),P(.55,.68,.1,.2,1)]},
 Pop:{salto:.4,tinte:4,posti:[P(.55,.76,.15,.2,3),P(.8,.95,.1,.2,2),P(.42,.53,.09,.14,1.4),P(.58,.72,.13,.2,1.2),P(.42,.46,0,.045,1),P(.75,.88,.1,.16,1)]},
 Contrastato:{salto:.45,tinte:3,posti:[P(.42,.49,0,.075,3),P(.84,.95,.05,.2,2),P(.54,.73,.15,.2,1),P(.8,.95,.05,.12,1.2),P(.42,.52,.06,.14,1.2),P(.6,.72,.08,.14,1)]},
 Notturno:{tono:x=>x.L<.57,salto:.36,tinte:3,posti:[P(.42,.47,0,.09,3),P(.43,.53,.065,.14,2),P(.76,.95,.07,.19,1),P(.49,.6,.04,.14,1.4),P(.42,.52,.03,.11,1.2),P(.6,.7,.04,.13,1)]}};
const fuori=(v,[a,b],s)=>v<a?(a-v)/s:v>b?(v-b)/s:0;
const adatto=(c,p)=>{const x=C[c],q=fuori(x.L,p.l,.1)+fuori(x.k,p.c,.05)+(p.t?Math.max(0,giro(x.t,p.t[0])-p.t[1])/30:0);return Math.exp(-1.6*q*q-q*.6)};
const ovunque={};for(const m in ATM){ovunque[m]={};TUTTI.forEach(c=>ovunque[m][c]=ATM[m].no&&ATM[m].no(C[c])?0:Math.max(...ATM[m].posti.map(p=>adatto(c,p))))}
/* un posto preferisce i suoi colori, ma può prendere anche gli altri della stessa atmosfera: «quanto» dice quanto è libero */
const sta=(c,m,i,quanto)=>ovunque[m][c]?Math.max(adatto(c,ATM[m].posti[i]),quanto*ovunque[m][c]):0;
const voto=(l,A,n)=>{let min=1,s=0,salti=0;for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const x=C[l[i]],y=C[l[j]],e=lont(l[i],l[j]),dl=Math.abs(x.L-y.L);if(e<min)min=e;if(x.k>.045&&y.k>.045){const t=giro(x.t,y.t);s+=(t<38?.14:t<58?0:t<100?-.12:.06);if(t>65&&x.k>.115&&y.k>.115&&dl<.1)s-=.7}if(j===i+1)salti+=Math.min(dl,.16)/.16}
if(min<.1)return min*10-20;const Ls=l.map(c=>C[c].L),tt=l.filter(c=>C[c].k>.045).map(c=>C[c].t).sort((a,b)=>a-b);let fam=tt.length?0:1;tt.forEach((t,i)=>{const o=i?t-tt[i-1]:t+360-tt[tt.length-1];if(o>36)fam++});fam=Math.max(1,fam);
return Math.min(min,.2)*5+Math.min(Math.max(...Ls)-Math.min(...Ls),A.salto)/A.salto*1.5+salti/Math.max(1,l.length-1)*.8+s/l.length*2-Math.max(0,fam-A.tinte)*.6-l.filter(c=>C[c].no.length).length/l.length*(A.manca||2.8)-(A.tono?Math.max(0,.5-l.filter(c=>A.tono(C[c])).length/l.length)*6:0)};
/* ---------- memoria ---------- */
let S=null,n=4,aperto=-1,salvata=null,tenuti=[];const stati={},viste=[],ultime={};
const firma=l=>[...l].sort().join('|');const attivi=(s=S)=>s.ord.slice(0,n),codici=(s=S)=>attivi(s).map(i=>s.col[i]);
const segnaIdea=(m,l,lib)=>{viste.push(firma(l));if(viste.length>400)viste.shift();const u=ultime[m]||(ultime[m]=[]);u.unshift(lib);u.length=Math.min(u.length,8)};
const PESI=[1,.75,.55,.4,.3,.2,.15,.1];
const nuova=(nome,s)=>{const A=ATM[nome],v=attivi(s),lib=v.filter(i=>!s.ferm[i]);if(!lib.length)return false;const ten=v.filter(i=>s.ferm[i]).map(i=>s.col[i]);
 const ora=lib.map(i=>s.col[i]).filter(Boolean),prec=[ora,...(ultime[nome]||[]).filter(u=>firma(u)!==firma(ora))].filter(u=>u.length).slice(0,8);
 /* quanto un colore somiglia a quelli appena visti (a occhio, non per codice) */
 const usi={};TUTTI.forEach(c=>usi[c]=prec.reduce((t,u,k)=>t+PESI[k]*Math.max(...u.map(x=>Math.exp(-((lont(c,x)/.12)**2)))),0));
 const quanto=ten.length?.9:.5,sacchi={};for(const i of lib){let t=0;sacchi[i]=TUTTI.filter(c=>!ten.includes(c)).map(c=>{const a=sta(c,nome,i,!ten.length&&i===s.ord[0]?.25:quanto);return a>.3?[c,t+=a*a/(1+3*usi[c]*usi[c])*(C[c].no.length?.18:1),a]:0}).filter(Boolean);if(!sacchi[i].length)return false}
 const pesca=q=>{const r=Math.random()*q[q.length-1][1];return q.find(x=>x[1]>=r)};let best=null,bv=-1e9;
 for(let g=0;g<900;g++){const l={};let f=0,u=0;for(const i of lib){const x=pesca(sacchi[i]);l[i]=x[0];f+=x[2];u+=usi[x[0]]}const t=v.map(i=>l[i]||s.col[i]);if(new Set(t).size<t.length)continue;const li=lib.map(i=>l[i]);let q=voto(t,A)+f/lib.length*1.2-u/lib.length*1.5+Math.random()*.6;if(viste.includes(firma(t)))q-=3;if(prec.some(p=>li.every(c=>p.some(x=>lont(c,x)<.11))))q-=2.5;if(q>bv){bv=q;best=l}}
 if(!best)return false;Object.assign(s.col,best);segnaIdea(nome,codici(s),lib.map(i=>s.col[i]));return true};
/* i colori migliori per un posto solo, dati gli altri */
const perPosto=(i,quanti,no=[])=>{const A=ATM[S.m],m=S.m,alt=attivi().filter(j=>j!==i).map(j=>S.col[j]),v=attivi(),presi=[];let q=TUTTI.filter(c=>!alt.includes(c)&&c!==S.col[i]&&!no.includes(c)&&ovunque[m][c]).map(c=>{const t=v.map(j=>j===i?c:S.col[j]);return [c,voto(t,A)+sta(c,m,i,.7)*2.2]}).filter(x=>x[1]>-5);
 while(presi.length<quanti&&q.length){q.sort((a,b)=>b[1]-a[1]);const c=q[0][0];presi.push(c);q=q.slice(1).map(x=>[x[0],x[1]-.9*Math.exp(-lont(x[0],c)/.06)])}return presi};
const stato=nome=>{const s={m:nome,col:[0,0,0,0,0,0],ferm:[0,0,0,0,0,0],ord:[0,1,2,3,4,5],sto:[]};nuova(nome,s);return s};
const riempi=(s,cambia)=>{const A=ATM[s.m];attivi(s).forEach(i=>{if(!s.col[i]){const p=S;S=s;const t=attivi().filter(j=>S.col[j]).map(j=>S.col[j]);let b=null,bv=-1e9;TUTTI.forEach(c=>{if(t.includes(c)||!ovunque[s.m][c])return;const q=voto([...t,c],A)+adatto(c,A.posti[i])*2.2+Math.random()*.25;if(q>bv){bv=q;b=c}});s.col[i]=b;S=p}else if(cambia){const c=s.col[i];if(attivi(s).some(j=>j!==i&&s.col[j]&&lont(s.col[j],c)<.1)&&i===s.ord[n-1]&&!s.ferm[i]){s.col[i]=0;riempi(s,1)}}})};
/* ---------- pagina ---------- */
const I=(p,z=22)=>`<svg aria-hidden="true" width="${z}" height="${z}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${p}</svg>`;
const RUO='<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>';
const rot=`<button type="button" class="tondo p imposta" aria-label="Impostazioni">${I(RUO)}</button>`;
el.innerHTML=`<div class="vista inizio s su"><div class="testa"><h1>Palette</h1>${rot}</div><div class="griglia"></div><h2>Salvate</h2><div class="fila s"></div></div>
<div class="vista idea s" inert><div class="testa"><button type="button" class="tondo p torna" aria-label="Tutte le atmosfere">${I('<path d="m15 18-6-6 6-6"/>')}</button><h1></h1><button type="button" class="tondo p tieni" aria-label="Salva la palette">${I('<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/>')}</button>${rot}</div>
<div class="posto"><div class="alone"></div><div class="alone"></div><div class="foglio"></div><div class="annulla" role="status"><span></span><button type="button">Annulla</button></div></div>
<div class="azioni"><div class="conta"><button type="button" class="p meno" aria-label="Un colore in meno">${I('<path d="M5 12h14"/>')}</button><span role="status"><b></b>colori</span><button type="button" class="p agg" aria-label="Un colore in più">${I('<path d="M5 12h14M12 5v14"/>')}</button></div><button type="button" class="tondo p indietro" aria-label="Torna a prima">${I('<path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/>')}</button><button type="button" class="altra p">Altra idea</button></div></div>`;
const $=q=>el.querySelector(q),INI=$('.inizio'),IDE=$('.idea'),GR=$('.griglia'),FI=$('.fila'),FO=$('.foglio'),POS=$('.posto'),TI=IDE.querySelector('h1'),AN=$('.annulla'),AL=[...el.querySelectorAll('.alone')];
el.querySelectorAll('.imposta').forEach(b=>b.onclick=()=>api.impostazioni());
const corto=c=>c.replace('Orange ','Or. ').replace('Reflex','Refl.').replace(' Blue',' Bl.');
const col=(e,d)=>{e.style.backgroundColor=d.h;e.style.color=d.f};const pezzi=(l,q='i')=>l.map(c=>`<${q} class="carta" style="background-color:${C[c].d.h}"></${q}>`).join('');
/* bande: sei elementi fissi, mai tolti dalla pagina */
const B=ATM.Pop.posti.map((_,i)=>{const b=document.createElement('div');b.className='banda via';b.innerHTML=`<div class="binario">${'<div class="faccia carta"><div class="cod"></div><div class="nom"></div></div>'.repeat(3)}</div><button type="button" class="tocca" aria-expanded="false"></button><button type="button" class="ferma p" aria-pressed="false">${I('<rect x="4" y="11" width="16" height="10" rx="2.5"/><path d="M8 11V7a4 4 0 0 1 7.6-1.7"/>','20" class="ap')}${I('<rect x="4" y="11" width="16" height="10" rx="2.5" fill="currentColor"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>','20" class="ch')}</button><div class="piu"><button type="button" class="ric p">Apri ricetta</button><div class="vass carta" role="group" aria-label="Altri colori per questo posto"></div></div>`;FO.append(b);
 const o={b,bin:b.firstChild,f:[...b.firstChild.children],x:0,v:0,raf:0,fila:[],pos:0,vic:[0,0],tocca:b.querySelector('.tocca'),ferma:b.querySelector('.ferma'),vass:b.querySelector('.vass')};
 b.querySelectorAll('.ferma svg').forEach(s=>{s.setAttribute('width',20);s.setAttribute('height',20)});
 o.tocca.onclick=()=>{if(o.mosso){o.mosso=0;return}apriBanda(aperto===i?-1:i)};
 o.ferma.onclick=()=>{S.ferm[i]=S.ferm[i]?0:1;mostraFermi();conserva()};
 b.querySelector('.ric').onclick=()=>api.apri(S.col[i]);gesti(o,i);return o});
const pill=l=>l.length?`<b class="manca">Manca ${l.join(', ')}</b>`:'';
function faccia(f,c){const d=C[c].d;col(f,d);f.children[0].innerHTML=d.c+(d.u?' <span>'+d.u+'</span>':'');f.children[1].innerHTML=(d.n?`<span>${d.n}</span>`:'')+pill(C[c].no)}
const larg=()=>FO.clientWidth||370;
const poni=o=>{o.b.classList.toggle('tira',!!o.x);o.bin.style.transform=o.x?`translate3d(${o.x}px,0,0)`:''};
const molla=(o,a=0,poi)=>{cancelAnimationFrame(o.raf);if(CAL()){o.x=a;o.v=0;poni(o);if(poi)poi();return}let t=0;const g=q=>{const dt=t?Math.min(.032,(q-t)/1000):.016;t=q;for(let k=0;k<4;k++){o.v+=(-260*(o.x-a)-29*o.v)*dt/4;o.x+=o.v*dt/4}if(Math.abs(o.x-a)<.4&&Math.abs(o.v)<8){o.x=a;o.v=0;poni(o);if(poi)poi();return}poni(o);o.raf=requestAnimationFrame(g)};o.raf=requestAnimationFrame(g)};
/* cambia il colore di un posto: il nuovo entra di lato, il vecchio esce dall'altra parte */
const metti=(i,c,verso,ritardo=0)=>{const o=B[i],era=S.col[i];S.col[i]=c;faccia(o.f[verso>0?0:2],era);faccia(o.f[1],c);o.x+=verso*larg();poni(o);clearTimeout(o.t);if(ritardo&&!CAL())o.t=setTimeout(()=>molla(o),ritardo);else molla(o)};
const nomi=()=>{attivi().forEach(i=>{const d=C[S.col[i]].d,o=B[i];o.tocca.setAttribute('aria-label',`${api.cod(d)}${d.n?', '+d.n:''}. Altri colori e ricetta`);o.tocca.setAttribute('aria-expanded',aperto===i);o.ferma.style.color=d.f})};
const mostraFermi=()=>{B.forEach((o,i)=>{o.ferma.setAttribute('aria-pressed',!!S.ferm[i]);o.ferma.setAttribute('aria-label',(S.ferm[i]?'Lascia libero ':'Tieni fermo ')+(S.col[i]?api.cod(C[S.col[i]].d):''))})};
let al=0;const alone=()=>{const c=C[S.col[S.ord[0]]].d.h;if(AL[al].dataset.c===c)return;AL[al].classList.remove('su');al=1-al;AL[al].dataset.c=c;AL[al].style.background=c;AL[al].classList.add('su')};
const misure=()=>{const v=attivi(),p=ATM[S.m].posti,H=FO.clientHeight,m=76;if(aperto>=0&&v.includes(aperto)){const a=n===1?H:Math.max(214,Math.min(280,H-(n-1)*68));return v.map(i=>i===aperto?a:(H-a)/(n-1))}const tot=v.reduce((s,i)=>s+p[i].p,0),r=H-m*n;return v.map(i=>m+r*p[i].p/tot)};
const disponi=()=>{FO.style.minHeight=(aperto<0?n*76:Math.max(n*76,(n-1)*68+214))+'px';const h=misure();let y=0;const v=attivi();S.ord.forEach((i,k)=>{const o=B[i],on=k<n;o.b.style.zIndex=k;o.b.classList.toggle('via',!on);o.b.inert=!on;if(!on){o.b.style.transform='';o.b.classList.remove('aperta','stretta');return}o.b.style.transform=`translateY(${y}px)`;o.b.classList.toggle('stretta',h[k]<75.5);o.b.classList.toggle('aperta',aperto===i);if(aperto===i)o.vass.style.top=h[k]-74+'px';y+=h[k]})};
const vassoio=i=>{const o=B[i],l=perPosto(i,4,[]);o.vass.innerHTML='';l.forEach(c=>{const b=document.createElement('button');b.type='button';b.className='carta';const dip=()=>{const d=C[b._c].d;col(b,d);b.textContent=corto(d.c);b.setAttribute('aria-label','Metti '+api.cod(d)+(d.n?', '+d.n:''))};b._c=c;dip();b.onclick=()=>{ricorda();const era=S.col[i];cambiato(i,b._c,1);b._c=era;dip()};o.vass.append(b)})};
const apriBanda=i=>{aperto=i;if(i>=0)vassoio(i);disponi();nomi();const gi=IDE.scrollHeight-IDE.clientHeight;if(i>=0&&gi>4&&S.ord.indexOf(i)>=n-2)IDE.scrollTo({top:gi,behavior:CAL()?'auto':'smooth'})};
const NOMI_M=Object.keys(ATM),trovata=()=>api.salvate().find(x=>firma(x.c)===firma(codici()));
const cornice=()=>{salvata=trovata();TI.textContent=salvata?salvata.nome:S.m;const t=$('.tieni');t.setAttribute('aria-label',salvata?'Togli dalle salvate':'Salva la palette');t.setAttribute('aria-pressed',!!salvata);t.querySelector('path').setAttribute('fill',salvata?'currentColor':'none');$('.conta b').textContent=n;$('.meno').setAttribute('aria-disabled',n<=2);$('.agg').setAttribute('aria-disabled',n>=6);$('.indietro').setAttribute('aria-disabled',!S.sto.length);alone();nomi();mostraFermi();conserva()};
const cambiato=(i,c,verso)=>{const o=B[i];metti(i,c,verso);viste.push(firma(codici()));cornice()};
const foto=(s=S)=>JSON.stringify({col:s.col,ord:s.ord,ferm:s.ferm,n});const ricorda=()=>{S.sto.push(foto());if(S.sto.length>30)S.sto.shift();chiudiAnn()};
let tAnn=0,rimetti=null;const chiudiAnn=()=>{AN.classList.remove('su');AN.inert=true;clearTimeout(tAnn)};AN.inert=true;
const avviso=(t,f,ms=1900)=>{rimetti=f||null;AN.firstChild.textContent=t;AN.classList.toggle('solo',!f);AN.inert=!f;AN.classList.add('su');clearTimeout(tAnn);tAnn=setTimeout(chiudiAnn,ms)};
/* ---------- dito ---------- */
const vicino=(i,v)=>{const o=B[i];if(o.fila[o.pos]!==S.col[i]){o.fila=[S.col[i]];o.pos=0}const altri=attivi().filter(j=>j!==i).map(j=>S.col[j]),q=o.fila[o.pos+v];if(q&&!altri.some(c=>lont(c,q)<.1))return q;const c=perPosto(i,1,o.fila.slice(-14))[0]||perPosto(i,1)[0];if(v>0){o.fila.length=o.pos+1;o.fila.push(c)}else{o.fila=[c,...o.fila.slice(o.pos)];o.pos=1}return c};
function gesti(o,i){let g=null;const su=(x,y)=>{g={x,y,x0:x,t:performance.now(),lx:x,lt:performance.now(),v:0,via:0,da:o.x};};
 const muovi=(x,y,e)=>{if(!g)return;const z=api.scala(),dx=(x-g.x)/z,dy=(y-g.y)/z;if(!g.via){if(Math.abs(dy)>8&&Math.abs(dy)>=Math.abs(dx)){g=null;return}if(Math.abs(dx)<8)return;g.via=1;clearTimeout(o.t);cancelAnimationFrame(o.raf);g.da=o.x-Math.sign(dx)*8;if(!S.ferm[i]){o.vic=[vicino(i,-1),vicino(i,1)];if(Math.abs(o.x)<4){faccia(o.f[0],o.vic[0]);faccia(o.f[2],o.vic[1])}else faccia(o.f[o.x>0?2:0],o.vic[o.x>0?1:0])}}
  if(e&&e.cancelable)e.preventDefault();const t=performance.now();if(t-g.lt>4){g.v=.6*(x-g.lx)/z/(t-g.lt)*1000+.4*g.v;g.lx=x;g.lt=t}const W=larg();o.x=g.da+dx;if(S.ferm[i])o.x=Math.sign(o.x)*26*(1-Math.exp(-Math.abs(o.x)/70));o.x=Math.max(-W,Math.min(W,o.x));poni(o)};
 const giu=(annulla)=>{if(!g)return;const a=g;g=null;if(!a.via)return;o.mosso=1;setTimeout(()=>o.mosso=0,60);if(performance.now()-a.lt>90)a.v=0;o.v=a.v;if(S.ferm[i]){if(!annulla)avviso(api.cod(C[S.col[i]].d)+' è fermo');molla(o);return}const verso=annulla?0:(o.x<-110||(a.v<-380&&o.x<0))?1:(o.x>110||(a.v>380&&o.x>0))?-1:0;if(!verso){molla(o);return}
  const c=o.f[verso>0?2:0]._c||o.vic[verso>0?1:0];ricorda();o.pos+=verso;const q=o.fila[o.pos];cambiato(i,q||c,verso);if(aperto===i)vassoio(i);scoperto()};
 const b=o.b;b.addEventListener('touchstart',e=>{if(e.touches.length>1){giu(true);return}su(e.touches[0].clientX,e.touches[0].clientY)},{passive:true});b.addEventListener('touchmove',e=>muovi(e.touches[0].clientX,e.touches[0].clientY,e),{passive:false});b.addEventListener('touchend',()=>giu());b.addEventListener('touchcancel',()=>giu(true));
 b.addEventListener('mousedown',e=>{if(e.button)return;su(e.clientX,e.clientY);const m=q=>muovi(q.clientX,q.clientY,q),f=()=>{removeEventListener('mousemove',m);removeEventListener('mouseup',f);giu()};addEventListener('mousemove',m);addEventListener('mouseup',f)})}
/* ---------- azioni ---------- */

$('.altra').onclick=()=>{if(attivi().every(i=>S.ferm[i])){avviso('Sono tutti fermi');return}ricorda();const era=[...S.col],t={...S,col:[...S.col]};if(!nuova(S.m,t)){S.sto.pop();avviso('Lascia libero qualche colore');return}if(aperto>=0){aperto=-1;disponi()}let k=0;attivi().forEach(i=>{if(t.col[i]!==era[i])metti(i,t.col[i],1,45*k++)});cornice()};
const conta=v=>{const m=n+v;if(m<2||m>6)return;if(v<0){const u=[...attivi()].reverse().find(i=>!S.ferm[i]);if(u===undefined){avviso('Sono tutti fermi');return}ricorda();S.ord=S.ord.filter(i=>i!==u);S.ord.splice(m,0,u);n=m;S.col[u]=S.col[u]}else{ricorda();n=m;const i=S.ord[n-1];S.ferm[i]=0;riempi(S,1);faccia(B[i].f[1],S.col[i]);B[i].x=0;poni(B[i])}aperto=-1;disponi();cornice()};
$('.meno').onclick=()=>conta(-1);$('.agg').onclick=()=>conta(1);
$('.indietro').onclick=()=>{const p=S.sto.pop();if(!p)return;chiudiAnn();const v=JSON.parse(p),prima=attivi();const nn=v.n;aperto=-1;S.ord=v.ord;S.ferm=v.ferm;n=nn;v.col.forEach((c,i)=>{if(!c||c===S.col[i])return;if(prima.includes(i)&&attivi().includes(i))metti(i,c,-1);else{S.col[i]=c;faccia(B[i].f[1],c)}});disponi();cornice()};
$('.tieni').onclick=()=>{const l=api.salvate(),q=trovata();if(q){const k=l.findIndex(x=>x.id===q.id);l.splice(k,1);api.salva(l);cornice();avviso('Tolta dalle salvate',()=>{const z=api.salvate();z.splice(k,0,q);api.salva(z);cornice();listaSalvate()},6000)}else{const k=Math.max(0,...l.map(x=>x.nome.startsWith(S.m+' ')?parseInt(x.nome.slice(S.m.length+1))||0:0))+1;l.unshift({id:Date.now().toString(36)+Math.random().toString(36).slice(2,5),nome:S.m+' '+k,c:codici()});api.salva(l);avviso('Salvata');cornice()}listaSalvate()};
AN.querySelector('button').onclick=()=>{const f=rimetti;chiudiAnn();if(f)f()};
/* ---------- ricordo: l'idea aperta e quelle di ogni atmosfera ---------- */
const KB='ricettario-prova-palette-b';let dentro=0;
function conserva(){try{localStorage.setItem(KB,JSON.stringify({n,stati,tenuti,dentro:dentro?(S===stati[S.m]?S.m:S):0}))}catch(_){}}
const sano=s=>s&&ATM[s.m]&&[s.col,s.ferm,s.ord].every(x=>Array.isArray(x)&&x.length===6)&&s.col.every(c=>!c||C[c])&&firma(s.ord)==='0|1|2|3|4|5'?{...s,sto:Array.isArray(s.sto)?s.sto:[]}:null;
let riapri=null;try{const v=JSON.parse(localStorage.getItem(KB)||'null');if(v){if(v.n>=2&&v.n<=6)n=v.n;for(const m in ATM){const s=sano((v.stati||{})[m]);if(s)stati[m]=s}tenuti=(v.tenuti||[]).filter(c=>C[c]);riapri=typeof v.dentro==='string'?stati[v.dentro]:sano(v.dentro)}}catch(_){}
/* i colori fermi valgono per tutte le atmosfere: ognuna li mette nel posto più adatto e rifà il resto attorno */
const conFermi=s=>{const vuoi=tenuti.slice(0,n),v=attivi(s),ha=v.filter(i=>s.ferm[i]).map(i=>s.col[i]);if(firma(vuoi)===firma(ha)){riempi(s,1);return}if(codici(s).every(Boolean))s.sto.push(foto(s));s.ferm=[0,0,0,0,0,0];if(vuoi.length){const resta=[];vuoi.forEach(c=>{const i=v.find(j=>s.col[j]===c);if(i===undefined)resta.push(c);else s.ferm[i]=1});resta.forEach(c=>{const i=v.filter(j=>!s.ferm[j]).sort((a,b)=>adatto(c,ATM[s.m].posti[b])-adatto(c,ATM[s.m].posti[a]))[0];s.col[i]=c;s.ferm[i]=1});nuova(s.m,s)}riempi(s)};
/* ---------- inizio e passaggio ---------- */
const piastrelle=()=>{NOMI_M.forEach((m,k)=>{const s=stati[m]||(stati[m]=stato(m));if(s!==S)conFermi(s);else riempi(s);let b=GR.children[k];if(!b){b=document.createElement('button');b.type='button';b.className='atm p';b.onclick=()=>entra(stati[m],b);GR.append(b)}const l=codici(s);b.innerHTML=pezzi(l)+`<b>${m}</b>`;b.style.color=C[l[0]].d.f;b.setAttribute('aria-label',m)})};
const quale=x=>NOMI_M.find(m=>x.nome.startsWith(m))||NOMI_M.map(m=>[m,x.c.reduce((s,c,i)=>s+adatto(c,ATM[m].posti[i%6]),0)]).sort((a,b)=>b[1]-a[1])[0][0];
const listaSalvate=()=>{const l=api.salvate().map(x=>({...x,c:(x.c||[]).filter(c=>C[c]).slice(0,6)})).filter(x=>x.c.length>1);INI.querySelector('h2').style.display=FI.style.display=l.length?'':'none';FI.innerHTML='';l.forEach(x=>{const b=document.createElement('button'),no=[...new Set(x.c.flatMap(c=>C[c].no))];b.type='button';b.className='sal p';b.innerHTML=`<em><b></b>${pill(no)}</em><span>${pezzi(x.c)}</span><small>${x.c.map(c=>`<u>${corto(C[c].d.c)}</u>`).join('')}</small>`;b.querySelector('b').textContent=x.nome;b.dataset.id=x.id;b.setAttribute('aria-label',x.nome+': '+x.c.map(c=>api.cod(C[c].d)).join(', ')+(no.length?'. Manca '+no.join(', '):''));b.onclick=()=>{const col=[0,0,0,0,0,0];x.c.forEach((c,i)=>col[i]=c);n=x.c.length;entra({m:quale(x),col,ferm:[0,0,0,0,0,0],ord:[0,1,2,3,4,5],sto:[],sal:x.id},b)};FI.append(b)})};
let anim=null;const rel=(a,b)=>{const p=a.getBoundingClientRect(),q=b.getBoundingClientRect(),z=api.scala();return `translate(${(p.left-q.left)/z}px,${(p.top-q.top)/z}px) scale(${p.width/q.width},${p.height/q.height})`};
const entra=(s,da)=>{S=s;riempi(S);aperto=-1;dentro=1;B.forEach((o,i)=>{cancelAnimationFrame(o.raf);clearTimeout(o.t);o.x=o.v=0;poni(o);o.fila=[];if(S.col[i])faccia(o.f[1],S.col[i]);o.b.style.transition='none'});IDE.scrollTop=0;disponi();disponi();cornice();FO.offsetHeight;B.forEach(o=>o.b.style.transition='');IDE.inert=false;INI.inert=true;IDE.classList.add('su');INI.classList.remove('su');
 if(da&&!CAL()){POS.classList.add('muta');if(anim)anim.cancel();anim=FO.animate([{transform:rel(da.querySelector('span')||da,FO)},{transform:'none'}],{duration:480,easing:'cubic-bezier(.3,1.12,.4,1)'});setTimeout(()=>POS.classList.remove('muta'),190)}
 if(da)$('.torna').focus({preventScroll:true});mostraGesto()};
const esci=()=>{chiudiAnn();clearTimeout(tG);aperto=-1;dentro=0;disponi();const f=attivi().filter(i=>S.ferm[i]).map(i=>S.col[i]);if(!S.sal||f.length)tenuti=f;
 /* una salvata cambiata e non risalvata resta come idea della sua atmosfera (quella di prima si ritrova con «torna a prima») */
 if(S.sal&&!trovata()){const v=stati[S.m];delete S.sal;if(v)S.sto.unshift(foto(v));stati[S.m]=S}
 piastrelle();conserva();listaSalvate();const id=S.sal,k=NOMI_M.indexOf(S.m),b=id?[...FI.children].find(x=>x.dataset.id===id):GR.children[k];IDE.inert=true;INI.inert=false;const fine=()=>{IDE.classList.remove('su');INI.classList.add('su');POS.classList.remove('muta')};
 if(CAL()||!b){fine()}else{POS.classList.add('muta');if(anim)anim.cancel();anim=FO.animate([{transform:'none'},{transform:rel(b.querySelector('span')||b,FO)}],{duration:340,easing:'cubic-bezier(.32,.72,0,1)',fill:'forwards'});INI.classList.add('su');IDE.classList.remove('su');const a=anim;setTimeout(()=>{POS.classList.remove('muta');a.cancel()},360)}if(b)b.focus({preventScroll:true})};
$('.torna').onclick=esci;
/* il gesto si spiega una volta sola in tutto, sopra il foglio e non sul menu */
let tG=0;const KV='ricettario-prova-palette-dito',visto=()=>{try{return localStorage.getItem(KV)}catch(_){return 1}},scoperto=()=>{try{localStorage.setItem(KV,1)}catch(_){}};
const mostraGesto=()=>{clearTimeout(tG);if(visto())return;tG=setTimeout(()=>{if(IDE.inert||!el.classList.contains('su'))return;scoperto();avviso('Trascina un colore per cambiarlo',null,4200)},900)};
[INI,IDE].forEach(v=>v.addEventListener('scroll',()=>v.classList.toggle('scesa',v.scrollTop>2),{passive:true}));
const ridim=new ResizeObserver(()=>{if(S&&!IDE.inert)disponi()});ridim.observe(FO);
piastrelle();listaSalvate();if(riapri)entra(riapri,null);el._b={nuova,stato,ATM,C,voto,S:()=>S,n:v=>v?n=v:n,codici,ultime,B};
return ()=>{ridim.disconnect();clearTimeout(tG);clearTimeout(tAnn);B.forEach(o=>{cancelAnimationFrame(o.raf);clearTimeout(o.t)});if(anim)anim.cancel()}}};
