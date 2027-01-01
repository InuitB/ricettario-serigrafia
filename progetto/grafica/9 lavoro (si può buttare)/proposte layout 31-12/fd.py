s=open('c9.mjs').read();i=s.index("await foto('g0')");testa=s[:i].replace('width:1690','width:850').replace('scale:.62','scale:1')
open('vista/retro.html','w').write(open('vista/gira.html').read().replace('i<5','i<3').replace('G7-gira','G8-retro'))
a=testa.replace('gira.html','retro.html').replace('9394','9411').replace('cprof9','cpA')+r'''
const G="return F.map(f=>{const g=f.contentDocument.querySelector('[ref]')._prova.giro();return [Math.round(g[0]),Math.round(g[1].top),Math.round(g[1].height),Math.round(g[2].height),st(f).cur]})";
const op=c=>ev(`F.forEach(f=>f.contentDocument.querySelector('[ref]')._prova.apri('${c}'))`);const cl=x=>ev(`F.forEach(f=>q(f,'${x}').click())`);
await op('3515');await A(1500);await ev(`F.forEach(f=>q(f,'hero').querySelectorAll('.q')[3].click())`);await A(900);await ev(`F.forEach(f=>{const n=q(f,'num');n.value='1500';n.dispatchEvent(new Event('input',{bubbles:true}))})`);await A(500);await foto('h1');console.log('righello',await ev(`return F.map(f=>[...q(f,'hero').querySelectorAll('.riga')].map(r=>r.textContent))`));
await ev(`F.forEach(f=>q(f,'hero').querySelectorAll('.q')[2].click())`);await A(700);await foto('h2');await op('286');await A(300);
await cl('gira');await A(1500);await foto('h3');console.log('retro',await ev(G),await ev(`return F.map(f=>{const h=q(f,'retro').getBoundingClientRect(),b=q(f,'blk2').getBoundingClientRect();return [b.left-h.left,b.top-h.top,h.right-b.right,getComputedStyle(q(f,'retro')).borderRadius,getComputedStyle(q(f,'blk2')).borderRadius,q(f,'retro').scrollHeight-q(f,'retro').clientHeight,q(f,'wrap').scrollHeight-q(f,'wrap').clientHeight]})`));
await ev(`F.forEach(f=>[...q(f,'lista').querySelectorAll('button')].find(b=>b.textContent.includes('Risanamento')).click())`);await A(900);await foto('h4');console.log('progetto',await ev(`return F.map(f=>[q(f,'pn').textContent,q(f,'pa').textContent,q(f,'ps').textContent,q(f,'pl').querySelectorAll('button').length])`));
await ev(`F.forEach(f=>q(f,'pl').querySelectorAll('button')[1].click())`);await A(900);await foto('h5');console.log('dal progetto',await ev(G));
await cl('back');await A(1500);await foto('h6');console.log('chiusa',await ev(G));
console.log('err',await ev('return err'));c.kill();process.exit()'''
open('d1.mjs','w').write(a)
b=testa.replace('gira.html','retro.html').replace('9394','9412').replace('cprof9','cpB')+r'''
const G="return F.map(f=>{const g=f.contentDocument.querySelector('[ref]')._prova.giro();return [Math.round(g[0]),Math.round(g[1].top),Math.round(g[1].height),Math.round(g[2].height),st(f).cur]})";
const op=c=>ev(`F.forEach(f=>f.contentDocument.querySelector('[ref]')._prova.apri('${c}'))`);const cl=x=>ev(`F.forEach(f=>q(f,'${x}').click())`);
await op('1235');await A(1500);await foto('i1');await cl('gira');await A(1500);await foto('i2');
await ev(`F.forEach(f=>q(f,'lista').querySelectorAll('button')[0].click())`);await A(260);await foto('i3');await A(1500);await foto('i4');console.log('simile',await ev(G));
await cl('back');await A(260);await foto('i5');await A(1300);await foto('i6');console.log('chiusa',await ev(G));
let peggio=[];for(let n=0;n<89;n++){const r=JSON.parse(await ev(`const f=F[1],d=f.contentDocument,C=[...d.querySelectorAll('.k')];const c5=C[${n}].querySelector('span span').firstChild.nodeValue;d.querySelector('[ref]')._prova.apri(c5);await A(st(f).cur===${n}&&${n}>0?0:${n}?0:1200);q(f,'hero').querySelectorAll('.q')[3].click();const N=q(f,'num');N.value='2000';N.dispatchEvent(new Event('input',{bubbles:true}));const over=[...q(f,'hero').querySelectorAll('.riga')].filter(e=>e.style.display!=='none').filter(e=>{const a=e.children[0].firstElementChild;return a.scrollWidth>a.clientWidth+1||[...e.children].reduce((s,c)=>s+c.scrollWidth,12)>e.clientWidth+1}).length;q(f,'gira').click();await A(${n}?30:30);const sc=[...q(f,'lista').querySelectorAll('button')].filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent);const r2=q(f,'r2').scrollWidth>q(f,'r2').clientWidth+1;d.querySelector('[ref]')._prova.zero&&0;return [c5,st(f).cur,over,sc,r2,q(f,'retro').offsetHeight]`));if(r[1]!==n||r[2]||r[3].length||r[4])peggio.push(r);await ev(`q(F[1],'gira').click();await A(20)`)}
console.log('89 ricette, da guardare:',JSON.stringify(peggio));console.log('err',await ev('return err'));c.kill();process.exit()'''
open('d2.mjs','w').write(b)
