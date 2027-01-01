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

const pos=async n=>JSON.parse(await ev(`const s=[...X('rul').querySelectorAll('span')].find(e=>e.textContent==='${n}').getBoundingClientRect(),r=X('rul').getBoundingClientRect();return [s.left+s.width/2,s.top+s.height/2,r.top+55]`));
const val=()=>J(`[parseInt(X('num').value),X('rul').scrollLeft/1.1,parseInt(QS()[3].textContent)]`),ok=(v,n)=>v[0]===n&&v[2]===n&&Math.abs(v[1]-n)<1;
const chk=async(d,n)=>{const v=await val();vedi(d+' → '+v[0],ok(v,n),v)};
await apri('Reflex Blue');await opz({apre:1});await tap(...await c5('QS()[3]'));await A(900);z=await val();console.log('parte da',z[0]);
let p=await pos(300);const f=ev(`return await new Promise(r=>{const a=[],t0=performance.now();const f=()=>{a.push([+X('num').value,Math.round(X('rul').scrollLeft/11)*10]);performance.now()-t0<700?requestAnimationFrame(f):r(a)};f()})`);await tap(p[0]+5,p[1]);const u=JSON.parse(await f);await A(300);await chk('tocco 300',300);vedi('i grammi scorrono: '+[...new Set(u.map(x=>x[0]))],new Set(u.map(x=>x[0])).size>2,u);
p=await pos(250);await tap(p[0]-6,p[1]);await A(900);await chk('tocco 250',250);await foto('t250');
await tap(...(p=await pos(250)).slice(0,2));await A(500);await chk('tocco 250 di nuovo',250);
p=await pos(250);await tap(p[0]+33,p[2]);await A(900);await chk('tacca del 280',280);
p=await pos(250);await tap(p[0]-1,p[1]);await A(60);p=await pos(350);await tap(p[0],p[1]);await A(1000);z=await val();vedi('due tocchi veloci: combaciano '+z,z[0]===z[2]&&Math.abs(z[1]-z[0])<1,z);
await trascina(200,p[1]+20,120,p[1]+20,260);await A(1100);z=await val();vedi('trascinare funziona ancora '+z[0],z[0]===z[2]&&Math.abs(z[1]-z[0])<1&&z[0]>300,z);
await ev(`X('rul').scrollLeft=0`);await A(300);await ev(`X('num').value='50';X('num').dispatchEvent(new Event('input',{bubbles:true}))`);await A(900);p=await pos(0);await tap(p[0],p[1]);await A(900);await chk('tocco 0: minimo 10',10);
await s('Emulation.setTouchEmulationEnabled',{enabled:false});p=await pos(100);await mouse('mousePressed',p[0],p[1]);await mouse('mouseReleased',p[0],p[1]);await A(900);await chk('clic del mouse su 100',100);
await mouse('mousePressed',250,p[1]);for(let i=1;i<9;i++){await mouse('mouseMoved',250-i*10,p[1]);await A(15)}await mouse('mouseReleased',170,p[1]);await A(900);z=await val();vedi('trascinare col mouse non conta come clic '+z[0],z[0]===z[2]&&z[0]>=160&&z[0]<=180,z);
z=await st();vedi('pannello ancora aperto',z.pan>150&&z.cur>=0,z);
console.log('== nuovi parte',PARTE);console.log(V.join('\n'));c.kill();process.exit()