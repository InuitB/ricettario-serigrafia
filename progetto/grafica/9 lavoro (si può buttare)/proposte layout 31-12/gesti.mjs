import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',MODO=+process.argv[2],ALT=+process.argv[3],APRE=ALT<800?3:MODO===2?2:4,P=9420+MODO+(ALT>800?0:10);
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cpG'+P,'--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<125&&!t;i++){await A(160);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:402,height:812,scale:1}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});

await s('Runtime.enable');await s('Emulation.setDeviceMetricsOverride',{width:402,height:ALT,deviceScaleFactor:1,mobile:true});await s('Emulation.setTouchEmulationEnabled',{enabled:true});
await s('Page.navigate',{url:'http://127.0.0.1:8767/'});await A(900);await ev(`localStorage.setItem('ricettario-prova-opz',JSON.stringify({mazzo:${MODO},apre:${APRE}}))`);await s('Page.reload');await A(1200);
await ev(`window.X=n=>document.querySelector('.tel [data-x='+n+']');window.QS=()=>[...X('hero').querySelectorAll('.q')];window.PR=()=>document.querySelector('.tel')._prova`);
const tocca=(type,x,y)=>s('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const trascina=async(x,y,x2,y2,ms=260,meta)=>{await tocca('touchStart',x,y);const n=Math.round(ms/16);for(let i=1;i<=n;i++){await tocca('touchMove',x+(x2-x)*i/n,y+(y2-y)*i/n);await A(14)}if(meta)await meta();await tocca('touchEnd')};
const tap=async(x,y)=>{await tocca('touchStart',x,y);await A(30);await tocca('touchEnd')};
const st=async()=>JSON.parse(await ev(`const p=PR();return {cur:p.stato().cur,ang:Math.round(p.giro()[0]),pan:X('pan').offsetHeight,g:QS()[3].textContent,exp:QS()[3].getAttribute('aria-expanded'),dose:X('hero').querySelector('[data-i=g]').textContent,th:X('th').style.transform,scroll:X('wrap').scrollTop}`));
const c5=async e=>JSON.parse(await ev(`const r=${e}.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]`));
const V=[];const vedi=(n,ok,x)=>V.push((ok?'ok  ':'NO  ')+n+(ok?'':' '+JSON.stringify(x)));
const apri=async(c='286')=>{await ev(`PR().apri('${c}')`);await A(1500)};let z;
await apri();const q=[];for(let i=0;i<4;i++)q.push(await c5(`QS()[${i}]`));const d0=(await st()).dose;await tap(...q[0]);await A(400);
await trascina(q[0][0],q[0][1],q[2][0],q[2][1],300,async()=>{z=await st()});vedi('dosi cambiano mentre trascino',z.dose!==d0&&z.cur>=0,z);await A(500);z=await st();vedi('grammi 100 > 1 kg, scheda ferma',z.ang===0&&z.th==='translateX(200%)'&&z.pan<5,z);
await trascina(q[2][0],q[2][1],q[3][0],q[3][1]);await A(700);z=await st();vedi('trascino su Altra: si apre',z.pan>100&&z.ang===0,z);await foto('w'+MODO+ALT);
await tap(...q[3]);await A(700);z=await st();vedi('ritocco i grammi: si chiude',z.pan<5&&z.g!=='Altra',z);
await tap(...q[3]);await A(700);z=await st();vedi('ritocco: si riapre',z.pan>100,z);
let r=await c5(`X('rul')`);await trascina(r[0],r[1],r[0]+4,r[1]-150,220);await A(800);z=await st();vedi('su dalle lineette: si chiude',z.pan<5&&z.g!=='Altra',z);
await tap(...q[3]);await A(700);await trascina(q[1][0],q[1][1],q[1][0],q[1][1]-140,220);await A(800);z=await st();vedi('su dal selettore: si chiude',z.pan<5&&z.th==='translateX(300%)',z);
await tap(...q[3]);await A(700);r=await c5(`X('rul')`);await trascina(r[0],r[1],r[0],r[1]-25,500);await A(700);z=await st();vedi('su di poco: resta aperto',z.pan>100,z);
const g0=z.g;await trascina(r[0]+60,r[1],r[0]-80,r[1],300);await A(900);z=await st();vedi('lineette in orizzontale: cambiano i grammi',z.g!==g0&&z.pan>100&&z.ang===0,z);
r=await c5(`X('hero').querySelector('.riga')`);await trascina(r[0],r[1],r[0],r[1]-140,220);await A(900);z=await st();vedi('su dalle righe: chiude, o scorre se non ci sta',z.pan<5||z.scroll>0,z);
await tap(...q[3]);await A(700);if((await st()).pan<5){await tap(...q[3]);await A(700)}r=await c5(`X('fatto')`);await tap(...r);await A(700);z=await st();vedi('Fatto: si chiude',z.pan<5,z);
await trascina(10,480,60,480,500);await A(900);z=await st();vedi('bordo, poco: resta aperta',z.cur>=0&&z.ang===0,z);
await trascina(10,480,240,485,300,async()=>{await foto('b'+MODO+ALT)});await A(1500);z=await st();vedi('bordo sinistro: torna al mazzo',z.cur===-1,z);
await apri();r=await c5(`X('hero').querySelector('.riga')`);await trascina(120,r[1],300,r[1],240);await A(1500);z=await st();vedi('dal centro: la scheda si gira ancora',Math.abs(z.ang)===180,z);
await trascina(10,480,240,485,300);await A(2200);z=await st();vedi('bordo dal retro: torna al mazzo',z.cur===-1,z);
await apri();await trascina(200,210,205,480,300);await A(1500);z=await st();vedi('tirata giu: chiude ancora',z.cur===-1,z);
await apri('486');await tap(...q[3]);await A(700);z=await st();r=await c5(`X('hero').querySelectorAll('.riga')[1]`);await trascina(r[0],r[1],r[0],r[1]-180,250);await A(700);const z2=await st();vedi('4 inchiostri: dalle righe si scorre o si chiude',z2.scroll>z.scroll||z2.pan<5,[z,z2]);console.log(`modo ${MODO} alto ${ALT}`);console.log(V.join('\n'));c.kill();process.exit()