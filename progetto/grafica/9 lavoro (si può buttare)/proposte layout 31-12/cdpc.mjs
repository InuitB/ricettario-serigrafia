import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/';
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--remote-debugging-port=9379','--user-data-dir='+S+'cprof4','--hide-scrollbars','--window-size=3370,890','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(250);try{t=(await(await fetch('http://127.0.0.1:9379/json')).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:r.result.value};
await s('Page.navigate',{url:'http://127.0.0.1:8796/prova4.html'});await A(2500);
await ev(fs.readFileSync('t0.js','utf8'));
console.log(JSON.stringify(await ev(`return F.map(f=>st(f).sy)`)));
await ev(`F.forEach(f=>q(f,'auto').click())`);
for(const [n,ms] of [['f1',2000],['f2',5400]]){await A(ms);const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'));console.log(n,JSON.stringify(await ev(`return F.map(f=>Math.round(st(f).sy))`)))}
await A(12500);
await ev("const f=F[7],i=q(f,'ind'),r=i.getBoundingClientRect();i.setPointerCapture=()=>{};i.dispatchEvent(new f.contentWindow.PointerEvent('pointerdown',{clientY:r.top+400,pointerId:1,bubbles:true}));await A(500)");{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:2508,y:0,width:850,height:890,scale:1}});fs.writeFileSync('f8.jpg',Buffer.from(r.result.data,'base64'))};await ev("q(F[7],'ind').dispatchEvent(new F[7].contentWindow.PointerEvent('pointerup',{pointerId:1,bubbles:true}));await A(400);");
console.log(JSON.stringify(await ev(fs.readFileSync('t1.js','utf8')),null,0));
c.kill();process.exit()
