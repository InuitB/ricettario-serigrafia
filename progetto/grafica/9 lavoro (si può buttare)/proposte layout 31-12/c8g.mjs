import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9398;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cprofd','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:1690,height:890,scale:.62}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Runtime.enable');await s('Page.navigate',{url:'file://'+S+'tela/vista/gira.html'});await A(1800);await ev(fs.readFileSync('t0.js','utf8'));

console.log('fondo',await ev(`F.forEach(f=>q(f,'main').scrollTop=1e6);await A(900);return F.map(f=>[st(f).sy/(q(f,'strato').querySelector('.k').lastElementChild.style.opacity===''?88:130),q(f,'main').scrollWidth])`));await foto('z1');
await ev(`F.forEach(f=>{const c=[...f.contentDocument.querySelectorAll('.k')];c[88].click()})`);await A(1300);console.log('ultima',await ev(`return F.map(f=>st(f).cur)`));await ev(`F.forEach(f=>q(f,'back').click())`);await A(1200);
await ev(`F.forEach(f=>{const i=q(f,'lh').querySelector('input');i.value='blu';i.dispatchEvent(new Event('input',{bubbles:true}))})`);await A(600);console.log('cerca',await ev(`return F.map(f=>[st(f).L,st(f).sy])`));await foto('z2');
console.log('err',await ev('return err'));
c.kill();process.exit()
