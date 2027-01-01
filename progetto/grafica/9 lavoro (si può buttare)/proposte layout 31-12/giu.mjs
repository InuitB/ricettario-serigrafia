import {spawn} from 'node:child_process';import fs from 'node:fs';
const S='/private/tmp/claude-501/s/415767189965/scratchpad/',MODO=+process.argv[2],ALT=+process.argv[3],APRE=ALT<800?3:MODO===2?2:4,PARTE=+process.argv[4],P=9460+PARTE;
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

await ev(`PR().apri('286')`);await A(1300);await ev(`X('gira').click()`);await A(1300);for(let i=0;i<40&&!await J(`[...X('lista').querySelectorAll('button')].some(b=>/Pini|Risanamento/.test(b.textContent))`);i++)await A(150);await A(400);
await foto('girata');const pil=async()=>{await ev(`window.PL=[...X('lista').querySelectorAll('button')].find(b=>/Pini|Risanamento/.test(b.textContent));PL.scrollIntoView({block:'center'})`);await A(200);return c5('PL')};

const sta=()=>J(`[X('prog').inert,getComputedStyle(X('prog')).visibility,+PR().molle().pp.toFixed(3),X('prog').style.transform,X('prog').scrollTop,getComputedStyle(X('prog')).overflowY,X('wrap').firstElementChild.style.transform]`);
const su=z=>!z[0]&&z[1]==='visible'&&z[2]===1&&z[3]==='none'&&z[5]==='auto',giu=z=>z[0]&&z[1]==='hidden'&&z[2]===0&&!z[6];
const apriP=async()=>{await tap(...await pil());await A(1200);for(let i=0;i<20&&!su(await sta());i++)await A(100)};
for(const m of [3,1,2,4]){await opz({prog:m});await apriP();vedi('modo '+m+' aperta',su(await sta()),await sta());
await trascina(200,260,204,330,260,async()=>{await A(120);z=await J(`X('prog').getBoundingClientRect().top-document.querySelector('.tel').getBoundingClientRect().top`);if(m===3)await foto('gp1')});vedi('  segue il dito: '+z+' px su 62',Math.abs(z-62)<3,z);await A(900);z=await sta();vedi('  di poco: resta',su(z),z);
await trascina(200,260,204,520,320,async()=>{if(m===3)await foto('gp2')});await A(1000);z=await sta();vedi('  giù: si chiude',giu(z),z);
await apriP();await trascina(200,300,202,370,60);await A(1000);z=await sta();vedi('  di scatto: si chiude',giu(z),z);
await apriP();await trascina(200,260,204,330,260);await A(700);await ev(`X('pb').click()`);await A(1000);z=await sta();vedi('  poi la freccia va ancora',giu(z)&&await J('PR().molle().mP')===m,z)}
await opz({prog:3});await apriP();await trascina(200,600,203,250,220);await A(900);const y0=(await sta())[4];await trascina(200,300,203,420,300);await A(900);z=await sta();vedi('a metà pagina il dito giù scorre soltanto '+[y0,z[4]],su(z)&&z[4]<y0,z);
await ev(`X('prog').scrollTop=0`);await A(200);await trascina(200,300,203,560,300);await A(900);z=await sta();vedi('tornati in cima: si chiude',giu(z),z);
await apriP();r=await c5(`X('pl').querySelectorAll('button')[0]`);await trascina(r[0],r[1],r[0]+2,r[1]+40,300,async()=>A(200));await A(900);z=await sta();vedi('partendo da un colore: non lo apre',su(z)&&(await st()).cur>=0,z);
await trascina(8,400,240,403,240);await A(1000);z=await sta();vedi('il bordo sinistro va ancora',giu(z),z);
await s('Emulation.setTouchEmulationEnabled',{enabled:false});await ev('PL.click()');await A(1200);await mouse('mousePressed',300,200);for(let i=1;i<12;i++){await mouse('mouseMoved',300,200+i*20);await A(14)}await mouse('mouseReleased',300,420);await A(1000);z=await sta();vedi('anche col mouse',giu(z),z);
console.log('== nuovi parte',PARTE);console.log(V.join('\n'));c.kill();process.exit()