import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9411;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cpA','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:850,height:890,scale:1}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Runtime.enable');await s('Page.navigate',{url:'file://'+S+'tela/vista/retro.html'});await A(1800);await ev(fs.readFileSync('t0.js','utf8'));


const G="return F.map(f=>{const g=f.contentDocument.querySelector('[ref]')._prova.giro();return [Math.round(g[0]),Math.round(g[1].top),Math.round(g[1].height),Math.round(g[2].height),st(f).cur]})";
const op=c=>ev(`F.forEach(f=>f.contentDocument.querySelector('[ref]')._prova.apri('${c}'))`);const cl=x=>ev(`F.forEach(f=>q(f,'${x}').click())`);
await op('3515');await A(1500);await ev(`F.forEach(f=>q(f,'hero').querySelectorAll('.q')[3].click())`);await A(900);await ev(`F.forEach(f=>{const n=q(f,'num');n.value='1500';n.dispatchEvent(new Event('input',{bubbles:true}))})`);await A(500);await foto('h1');console.log('righello',await ev(`return F.map(f=>[...q(f,'hero').querySelectorAll('.riga')].map(r=>r.textContent))`));
await ev(`F.forEach(f=>q(f,'hero').querySelectorAll('.q')[2].click())`);await A(700);await foto('h2');await op('286');await A(300);
await cl('gira');await A(1500);await foto('h3');console.log('retro',await ev(G),await ev(`return F.map(f=>{const h=q(f,'retro').getBoundingClientRect(),b=q(f,'blk2').getBoundingClientRect();return [b.left-h.left,b.top-h.top,h.right-b.right,getComputedStyle(q(f,'retro')).borderRadius,getComputedStyle(q(f,'blk2')).borderRadius,q(f,'retro').scrollHeight-q(f,'retro').clientHeight,q(f,'wrap').scrollHeight-q(f,'wrap').clientHeight]})`));
await ev(`F.forEach(f=>[...q(f,'lista').querySelectorAll('button')].find(b=>b.textContent.includes('Risanamento')).click())`);await A(900);await foto('h4');console.log('progetto',await ev(`return F.map(f=>[q(f,'pn').textContent,q(f,'pa').textContent,q(f,'ps').textContent,q(f,'pl').querySelectorAll('button').length])`));
await ev(`F.forEach(f=>q(f,'pl').querySelectorAll('button')[1].click())`);await A(900);await foto('h5');console.log('dal progetto',await ev(G));
await cl('back');await A(1500);await foto('h6');console.log('chiusa',await ev(G));
console.log('err',await ev('return err'));c.kill();process.exit()