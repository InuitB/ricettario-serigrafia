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

console.log(JSON.stringify(await ev(`const P=F.map(f=>f.contentDocument.querySelector('[ref]')._prova);F.forEach(f=>q(f,'auto').click());const mx=P.map(()=>[0,0]);let n=0,big=0,u=performance.now(),t0=u;await new Promise(z=>{const g=t=>{n++;big=Math.max(big,t-u);u=t;P.forEach((p,i)=>{const b=p.stato().base;p.ex.forEach((e,j)=>{if(b[j]&&b[j].o){mx[i][0]=Math.max(mx[i][0],Math.abs(e.x));mx[i][1]=Math.max(mx[i][1],Math.abs(e.r))}})});t-t0<4000?requestAnimationFrame(g):z()};requestAnimationFrame(g)});return {mx,fps:n/4,big,or:F.map(f=>{const m=q(f,'main');return [m.scrollWidth,m.clientWidth]})}`)));
await A(8000);
await ev(`F.forEach(f=>q(f,'auto').click())`);for(const [i,ms] of [[1,450],[2,150],[3,2100]]){await A(ms);await foto('k'+i)}
await A(9000);await foto('k4');
c.kill();process.exit()
