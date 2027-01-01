import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',MODO=+process.argv[2],ALT=+process.argv[3],APRE=ALT<800?3:MODO===2?2:4,PARTE=+process.argv[4],P=9586;
const c=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir='+S+'cpG'+P,'--hide-scrollbars','--window-size=1700,980','about:blank'],{stdio:'ignore'});
const A=ms=>new Promise(r=>setTimeout(r,ms));let t;for(let i=0;i<125&&!t;i++){await A(160);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(x=>x.type==='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let id=0;const M={};w.onmessage=e=>{const m=JSON.parse(e.data);if(m.method==='Runtime.exceptionThrown')console.log('ERR',m.params.exceptionDetails.exception?.description);if(m.id)M[m.id](m)};
const s=(method,params={})=>new Promise(r=>{M[++id]=r;w.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const r=(await s('Runtime.evaluate',{expression:'(async()=>{'+x+'})()',awaitPromise:true,returnByValue:true})).result;return r.exceptionDetails?r.exceptionDetails.exception.description:JSON.stringify(r.result.value)};
const foto=async n=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:80,clip:{x:0,y:0,width:402,height:812,scale:1}});fs.writeFileSync(n+'.jpg',Buffer.from(r.result.data,'base64'))};
const mouse=(type,x,y)=>s('Input.dispatchMouseEvent',{type,x,y,button:'left',buttons:type==='mouseReleased'?0:1,clickCount:1});

await s('Runtime.enable');await s('Emulation.setDeviceMetricsOverride',{width:402,height:ALT,deviceScaleFactor:1,mobile:true});await s('Emulation.setTouchEmulationEnabled',{enabled:true});
await s('Page.navigate',{url:'http://127.0.0.1:8767/'});await A(900);await ev(`localStorage.setItem('ricettario-prova-opz','{}')`);await s('Page.reload');await A(1200);
await ev(`window.X=n=>document.querySelector('.tel [data-x='+n+']');window.QS=()=>[...X('hero').querySelectorAll('.q')];window.PR=()=>document.querySelector('.tel')._prova`);
const tocca=(type,x,y)=>s('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const trascina=async(x,y,x2,y2,ms=260,meta)=>{await tocca('touchStart',x,y);const n=Math.round(ms/16);for(let i=1;i<=n;i++){await tocca('touchMove',x+(x2-x)*i/n,y+(y2-y)*i/n);await A(14)}if(meta)await meta();await tocca('touchEnd')};
const tap=async(x,y)=>{await tocca('touchStart',x,y);await A(30);await tocca('touchEnd')};
const st=async()=>JSON.parse(await ev(`const p=PR();return {cur:p.stato().cur,ang:Math.round(p.giro()[0]),pan:X('pan').offsetHeight,g:QS()[3].textContent,exp:QS()[3].getAttribute('aria-expanded'),dose:X('hero').querySelector('[data-i=g]').textContent,th:X('th').style.transform,scroll:X('wrap').scrollTop}`));
const c5=async e=>JSON.parse(await ev(`const r=${e}.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]`));
const film=ms=>ev(`return await new Promise(r=>{const a=[],t0=performance.now();const f=t=>{a.push(X('pan').offsetHeight);t-t0<${ms}?requestAnimationFrame(f):r(a)};requestAnimationFrame(f)})`).then(JSON.parse);const V=[];const vedi=(n,ok,x)=>V.push((ok?'ok  ':'NO  ')+n+(ok?'':' '+JSON.stringify(x)));
const apri=async(c='286')=>{await ev(`PR().apri('${c}')`);await A(1300)};let z,r;const J=async e=>JSON.parse(await ev('return '+e));
const mol=()=>J('PR().molle()');const opz=async(o)=>{await ev(`Object.assign(OPZ,${JSON.stringify(o)})`)};
const voce=async n=>{const[x,y]=await c5(`document.querySelector('.voce[aria-label=${n}]')`);for(const t of ['mousePressed','mouseReleased'])await mouse(t,x,y);await A(700)};
const S2=()=>J(`(()=>{const e=document.querySelector('.pal');return e&&[e.dataset.pal,e.classList.contains('su'),e.inert,getComputedStyle(e).opacity,PR().stato().cur]})()`);

await voce('Palette');vedi('si apre la prima',String(await S2())==='1,true,false,1,-1',await S2());
const TX=t=>`[...document.querySelectorAll('.pal button')].find(b=>b.textContent.trim().startsWith('${t}')&&b.offsetWidth)`;
await A(400);await tap(...await c5(TX('7499')));await A(1300);await foto('pal/F1');vedi('A: scheda col nero',await J(`!!${TX('Altra proposta')}`));
const fuori=()=>J(`[...document.querySelectorAll('.pal button')].filter(b=>b.checkVisibility()&&!b.closest('[inert]')&&(b.offsetHeight<43.5||b.offsetWidth<43.5)).map(b=>(b.getAttribute('aria-label')||b.textContent)+' '+b.offsetWidth+'x'+b.offsetHeight)`);
z=await fuori();vedi('A: pulsanti almeno 44',z.length===0,z);
await ev(`IMPO(true)`);await A(500);await ev(`document.querySelector('[data-c=pal][data-v="2"]').click();document.querySelector('.fatto').click()`);await A(900);await foto('pal/F2');z=await S2();vedi('passa alla B',z[0]==='2'&&z[1],z);
await tap(...await c5(TX('Pop')));await A(1300);await foto('pal/F3');vedi('B: si apre',await J(`!!${TX('Altra idea')}`));z=await fuori();vedi('B: pulsanti almeno 44',z.length===0,z);
await voce('Ricette');z=await S2();vedi('torna alla lista',!z[1]&&z[2],z);await ev(`PR().apri('286')`);await A(1300);vedi('la scheda si apre ancora',(await S2())[4]>=0);await foto('pal/F4');
await s('Page.reload');await A(1400);await ev(`window.X=n=>document.querySelector('.tel [data-x='+n+']');window.PR=()=>document.querySelector('.tel')._prova`);await voce('Palette');z=await S2();vedi('dopo la ricarica resta la B',z[0]==='2'&&z[1],z);
console.log(V.join(String.fromCharCode(10)));w.close();c.kill();process.exit(0);
