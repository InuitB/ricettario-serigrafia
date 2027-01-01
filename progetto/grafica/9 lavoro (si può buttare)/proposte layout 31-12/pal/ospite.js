// Ospite delle pagine Palette (1) e Magazzino (2). Palette: window.PALETTE[n]={monta(el,api)}; Magazzino: window.MAGAZZINO={monta(el,api)}. monta può restituire una funzione che smonta.
window.PALETTE=window.PALETTE||{};
{let pg={},rr=null,dati=null,qui=0,attesa=0;
const su=(n,on)=>{const p=pg[n];if(!p)return;p.sez.classList.toggle('su',on);p.sez.inert=!on;if(p.vista)p.vista(on)};
const monta=n=>{const v=pg[n];if(v){if(v.via)try{v.via()}catch(_){}v.sez.remove()}
const q=n===1?(PALETTE[OPZ.pal]?OPZ.pal:+Object.keys(PALETTE)[0]):'m',cosa=n===1?PALETTE[q]:window.MAGAZZINO;if(!cosa){delete pg[n];return}
const sez=document.createElement('section'),p=pg[n]={sez,scelta:OPZ.pal,via:null,vista:null};sez.className='pal s';sez.setAttribute('aria-label',n===1?'Palette':'Magazzino');sez.dataset.pal=q;sez.inert=true;rr.append(sez);
const {D,SCORTE,PROG}=dati,K='ricettario-prova-palette';
const api={D,SCORTE,PROG,tel:rr,cod:d=>d.c+(d.u?' '+d.u:''),manca:d=>d.d.filter(x=>!SCORTE[x[0]]).map(x=>x[0]),scala:()=>rr.getBoundingClientRect().width/402,calmo:matchMedia('(prefers-reduced-motion:reduce)'),
detto:t=>window.OPZ_scrive&&OPZ_scrive(t),impostazioni:()=>window.IMPO&&IMPO(true),vista:f=>{p.vista=f},
salvate:()=>{try{return JSON.parse(localStorage.getItem(K)||'[]')}catch(_){return[]}},salva:l=>{try{localStorage.setItem(K,JSON.stringify(l))}catch(_){}},
apri:c=>{const r=rr._prova;su(n,false);r.apri(c);cancelAnimationFrame(attesa);const t0=performance.now();const g=()=>{if(performance.now()-t0>700&&r.stato().cur<0){if(qui===n)su(n,true);return}attesa=requestAnimationFrame(g)};attesa=requestAnimationFrame(g)}};
p.via=cosa.monta(sez,api)||null};
window.PAG=(R,n,d)=>{if(R!==rr){rr=R;dati=d;pg={}}qui=n;if(n&&(!pg[n]||n===1&&pg[1].scelta!==OPZ.pal))monta(n);for(const i of [1,2])if(pg[i]){pg[i].sez.offsetWidth;su(i,i===n)}};
window.MAG_cambia=()=>{if(pg[2]){monta(2);pg[2].sez.offsetWidth;su(2,qui===2)}};
window.PAL_cambia=()=>{if(pg[1]){monta(1);pg[1].sez.offsetWidth;su(1,qui===1)}};}
