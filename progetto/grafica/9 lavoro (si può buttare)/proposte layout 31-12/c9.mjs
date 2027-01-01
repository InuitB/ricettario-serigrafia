import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9394;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cprof9','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:1690,height:890,scale:.62}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Runtime.enable');await s('Page.navigate',{url:'file://'+S+'tela/vista/gira.html'});await A(1800);await ev(fs.readFileSync('t0.js','utf8'));

await foto('g0');const ap=n=>ev(`F.forEach((f,i)=>{const b=st(f).base,c=[...f.contentDocument.querySelectorAll('.k')],v=b.map((z,j)=>z&&z.o&&z.y>150?j:-1).filter(j=>j>=0);c[v[${n}]].click()})`);
const G="return F.map(f=>{const g=f.contentDocument.querySelector('[ref]')._prova.giro();return [Math.round(g[0]*10)/10,Math.round(g[1].top),Math.round(g[1].height),Math.round(g[2].height),st(f).cur]})";
await ap(1);await A(300);await foto('g1');await A(230);await foto('g2');await A(150);await foto('g3');await A(1000);
await ev(`F.forEach(f=>q(f,'gira').click())`);await A(200);await foto('g4');await A(1400);await foto('g5');console.log('retro',await ev(G));
console.log('raggi',await ev(`return F.slice(0,2).map(f=>{const h=q(f,'retro').getBoundingClientRect(),b=q(f,'blk2').getBoundingClientRect();return [h.left,h.top,b.left-h.left,b.top-h.top,h.right-b.right,getComputedStyle(q(f,'retro')).borderRadius,getComputedStyle(q(f,'blk2')).borderRadius,q(f,'retro').scrollHeight-q(f,'retro').clientHeight]})`));
await ev(`F.forEach(f=>q(f,'back').click())`);await A(2600);console.log('chiusa dal retro',await ev(G));
await ap(2);await A(1300);
for(const [i,y,d] of [[0,190,-1],[2,520,1]]){const x0=8+418*i+200;await mouse('mousePressed',x0,y);for(let k=1;k<=10;k++){await mouse('mouseMoved',x0+d*k*14,y+k);await A(14)}if(i==2)await foto('g6');await mouse('mouseReleased',x0+d*140,y+10);await A(1500);}
console.log('trascinate',await ev(G));await foto('g7');
{const x0=8+418+200;await mouse('mousePressed',x0,190);for(let k=1;k<=10;k++){await mouse('mouseMoved',x0+k,190+k*20);await A(14)}await mouse('mouseReleased',x0+10,390);await A(1300);console.log('tirata giu',await ev(G));}
console.log('err',await ev('return err'));
c.kill();process.exit()
