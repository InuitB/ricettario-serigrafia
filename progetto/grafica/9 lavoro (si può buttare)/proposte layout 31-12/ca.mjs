import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',P=9395;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cprofa','--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<40&&!t;i++){await A(200);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:1690,height:890,scale:.62}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});
await s('Runtime.enable');await s('Page.navigate',{url:'file://'+S+'tela/vista/gira.html'});await A(1800);await ev(fs.readFileSync('t0.js','utf8'));

const ap=n=>ev(`F.forEach((f,i)=>{const b=st(f).base,c=[...f.contentDocument.querySelectorAll('.k')],v=b.map((z,j)=>z&&z.o&&z.y>150?j:-1).filter(j=>j>=0);c[v[${n}]].click()})`);
const G="return F.map(f=>{const g=f.contentDocument.querySelector('[ref]')._prova.giro();return [Math.round(g[0]*10)/10,Math.round(g[1].top),Math.round(g[1].height),Math.round(g[2].height),st(f).cur]})";
await ap(2);await A(1300);await ev("window.LG=[];[\"pointerdown\",\"pointermove\",\"pointerup\",\"pointercancel\"].forEach(n=>F[1].contentDocument.addEventListener(n,e=>LG.push(n.slice(7)+\" \"+(e.target.dataset?e.target.dataset.x:0)+\" \"+Math.round(e.clientY)),true))");{const x0=8+418+200;await mouse('mousePressed',x0,190);for(let k=1;k<=10;k++){await mouse('mouseMoved',x0+k,190+k*20);await A(14)}await mouse('mouseReleased',x0+10,390);await A(1300);console.log('tirata giu',await ev(G));}
console.log(await ev('return LG'));console.log('err',await ev('return err'));
c.kill();process.exit()

