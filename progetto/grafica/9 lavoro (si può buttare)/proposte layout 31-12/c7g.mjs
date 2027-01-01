import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9397;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cprofc','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:1690,height:890,scale:.62}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Runtime.enable');await s('Page.navigate',{url:'file://'+S+'tela/vista/gira.html'});await A(1800);await ev(fs.readFileSync('t0.js','utf8'));
await foto('y0');
// apertura fotogramma per fotogramma, al rallentatore
await ev(`F.forEach(f=>q(f,'lento').click())`);
await ev(`F.forEach((f,i)=>{const b=st(f).base,c=[...f.contentDocument.querySelectorAll('.k')],v=b.map((z,j)=>z&&z.o&&z.y>150?j:-1).filter(j=>j>=0);c[v[1]].click()})`);
for(let i=1;i<=6;i++){await A(i<3?500:620);await foto('a'+i)}
await A(3500);await foto('a7');console.log('aperta',await ev(`return F.map(f=>{const h=q(f,'hero').getBoundingClientRect(),b=q(f,'blk').getBoundingClientRect();return [h.left,h.top,b.left-h.left,b.top-h.top,getComputedStyle(q(f,'hero')).borderTopLeftRadius,getComputedStyle(q(f,'blk')).borderTopLeftRadius,q(f,'hero').style.transform]})`));
await ev(`F.forEach(f=>{q(f,'lento').click();q(f,'back').click()})`);await A(1300);console.log('chiusa',await ev(`return F.map(f=>[st(f).cur,f.contentDocument.querySelectorAll('.k').length,f.contentDocument.querySelectorAll('section').length])`));
// scorrere a destra
await mouse('mousePressed',330,620);for(let k=1;k<=12;k++){await mouse('mouseMoved',330,620-k*18);await A(14)}await mouse('mouseReleased',330,404);
await mouse('mousePressed',8+418*2+330,620);for(let k=1;k<=12;k++){await mouse('mouseMoved',8+418*2+330,620-k*18);await A(14)}await foto('i1');await mouse('mouseReleased',8+418*2+330,404);
await A(900);await foto('i2');console.log('indice',await ev(`return F.map(f=>[q(f,'ind').style.opacity,st(f).sy/130])`));
// bordo destro
await mouse('mousePressed',8+418+392,400);for(let k=1;k<=10;k++){await mouse('mouseMoved',8+418+392,400+k*14);await A(14)}await foto('i3');console.log('lembo',await ev(`return [st(F[1]).sy/88,q(F[1],'bolla').textContent]`));await mouse('mouseReleased',8+418+392,540);
await A(2600);console.log('sparisce',await ev(`return F.map(f=>q(f,'ind').style.opacity)`));
// da sola
console.log('sola',await ev(`F.forEach(f=>q(f,'auto').click());let n=0,big=0,u=performance.now(),t0=u,mx=F.map(()=>[0,0]);const P=F.map(f=>f.contentDocument.querySelector('[ref]')._prova);await new Promise(z=>{const g=t=>{n++;big=Math.max(big,t-u);u=t;P.forEach((p,i)=>{const b=p.stato().base;p.ex.forEach((e,j)=>{if(b[j]&&b[j].o){mx[i][0]=Math.max(mx[i][0],Math.abs(e.x));mx[i][1]=Math.max(mx[i][1],Math.abs(e.r))}})});t-t0<3300?requestAnimationFrame(g):z()};requestAnimationFrame(g)});return [n/3.3,big,mx]`));
await foto('v1');await A(180);await foto('v2');await A(5600);await foto('v3');await A(5000);await foto('v4');
console.log('fine',await ev(`return [F.map(f=>[q(f,'auto').textContent,st(f).sy,q(f,'ind').style.opacity]),err]`));
c.kill();process.exit()
