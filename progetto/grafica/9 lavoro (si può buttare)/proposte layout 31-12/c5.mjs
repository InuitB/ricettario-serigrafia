import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9391;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cprof5','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:r.result.value};
const foto=async(n,clip)=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:82,clip:{x:0,y:0,width:1690,height:890,scale:1,...clip}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y,b='left')=>s('Input.dispatchMouseEvent',{type,x,y,button:b,buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Page.navigate',{url:'file://'+S+'tela/vista/carta.html'});await A(1800);
await ev(fs.readFileSync('t0.js','utf8'));
const M1=`return F.map(f=>{const p=f.contentDocument.querySelector('[ref]')._prova,b=p.stato().base,e=p.ex.filter((_,j)=>b[j]&&b[j].o);return e.map(z=>z.x.toFixed(1)+'/'+z.r.toFixed(1)).join(' ')})`;
await foto('h0');
await ev(`F.forEach(f=>q(f,'auto').click())`);await A(330);await foto('h1');console.log('colpo',await ev(M1));
await A(5400);await foto('h2');
await A(7000);console.log('riposo',await ev(M1),await ev("return F.map(f=>q(f,'auto').textContent)"));
// trascino col mouse nella prima e nella 4, poi click deve ancora aprire
for(const [i,x0] of [[0,8+300],[3,8+418*3+260]]){await mouse('mousePressed',x0,650);for(let k=1;k<=12;k++){await mouse('mouseMoved',x0-k*3,650-k*22);await A(14)}
 console.log('trascino',i,await ev(`return [st(F[${i}]).sy,st(F[${i}]).cur]`));await mouse('mouseReleased',x0-36,386);await A(1500);console.log('dopo',await ev(`return [st(F[${i}]).sy,st(F[${i}]).cur]`));}
// menu: trascino il blob
const X=8+30,Y=8+818;await mouse('mousePressed',X+30,Y);for(let k=1;k<=8;k++){await mouse('mouseMoved',X+30+k*22,Y);await A(15)}
console.log('blob',await ev("return [q(F[0],'blob').style.transform,q(F[0],'blob').style.left]"));await foto('d1',{x:8,y:760,width:402,height:122,scale:2});await mouse('mouseMoved',X+30+260,Y);await mouse('mouseReleased',X+30+260,Y);await A(700);
console.log('arrivo',await ev("return [q(F[0],'blob').style.left,q(F[0],'blob').offsetWidth,F[0].contentDocument.querySelector('[aria-current]').textContent]"));await foto('d2',{x:8,y:760,width:402,height:122,scale:2});
await mouse('mousePressed',8+418+200,500);await mouse('mouseReleased',8+418+200,500);await A(1600);console.log('apre',await ev("const h=q(F[1],'hero').getBoundingClientRect();return [st(F[1]).cur,h.top]"),'err',await ev('return err'));
await ev("q(F[1],'back').click()");await A(1300);console.log('chiude',await ev("return st(F[1]).cur"));
c.kill();process.exit()
