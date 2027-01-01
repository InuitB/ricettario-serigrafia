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

vedi('di serie: Dal tasto',await J('OPZ.apre===2&&OPZ.chiude===0&&OPZ.prog===3'));
await ev(`localStorage.setItem('ricettario-prova-opz','{"mazzo":4,"grain":1,"apre":3,"chiude":1,"prog":2}')`);await s('Page.reload');await A(1200);
await ev(`window.X=n=>document.querySelector('.tel [data-x='+n+']');window.QS=()=>[...X('hero').querySelectorAll('.q')];window.PR=()=>document.querySelector('.tel')._prova`);
vedi('scelte vecchie: passa a Dal tasto, il resto resta',await J('OPZ.apre===2&&OPZ.chiude===0&&OPZ.prog===3'));
await ev(`document.querySelector('[data-c=apre][data-v="3"]').click()`);await s('Page.reload');await A(1200);
await ev(`window.X=n=>document.querySelector('.tel [data-x='+n+']');window.QS=()=>[...X('hero').querySelectorAll('.q')];window.PR=()=>document.querySelector('.tel')._prova`);
vedi('scelta nuova ricordata',await J('OPZ.apre===3'));await ev(`document.querySelector('[data-c=apre][data-v="2"]').click()`);
await apri('Reflex Blue');const q3=await c5('QS()[3]');
const pulito=()=>J(`(()=>{const b=X('pan').firstElementChild.firstElementChild,t=b.querySelector('[data-tacche]');return [t.parentElement.querySelectorAll('i').length,[...b.querySelectorAll('*')].filter(e=>e!==X('rul')&&(e.style.transform||(e.style.opacity!==''))).length,b.style.clipPath,b.style.opacity]})()`);
const fl=ev(`return await new Promise(r=>{const a=[],b=X('pan').firstElementChild.firstElementChild,f0=b.lastElementChild,o=e=>+(e.style.opacity===''?1:e.style.opacity),t0=performance.now();const f=()=>{const i=[...b.querySelectorAll('i')],sc=e=>+(e.style.transform.match(/scaleY\\(([-\\d.e]+)/)||[0,1])[1];a.push([Math.round(performance.now()-t0),X('pan').offsetHeight,i.length?sc(i[17]):-1,i.length?sc(i[4]):-1,o(f0.lastElementChild),o(f0.firstElementChild)].map(x=>+x.toFixed(2)));performance.now()-t0<1500?requestAnimationFrame(f):r(a)};f()})`);
await tap(...q3);for(let i=0;i<6;i++){await foto('s'+i)}const u=JSON.parse(await fl);
const mezzo=k=>(u.find(x=>x[k]>=.5&&(k<4||x[1]>5))||[-1])[0];const m=[2,3,4,5].map(mezzo);vedi('entrano in ordine (centro, bordo, grammi, Fatto) ms '+m,m[0]>0&&m[0]<m[1]&&m[0]<m[2]&&m[2]<m[3],u);
z=await pulito();vedi('alla fine tutto pulito '+z,z[0]===0&&z[1]===0&&!z[2]&&!z[3],z);await foto('s9');
const q4=await c5('QS()[3]');await tap(...q4);await A(110);await foto('sc');await A(800);z=await st();vedi('si chiude',z.pan<1,z);z=await pulito();vedi('chiuso pulito '+z,z[0]===0,z);
await tap(...q4);await A(120);await tap(...q4);await A(120);await tap(...q4);await A(1500);z=await st();const pz=await pulito();vedi('tocchi ravvicinati: finisce bene',(z.pan>150||z.pan<1)&&pz[0]===0&&(z.pan<1||pz[1]===0),[z,pz]);
if(z.pan>1){await tap(...q4);await A(900)}
await tap(...q4);await A(150);r=await c5(`X('rul')`);await trascina(r[0]+40,r[1],r[0]-60,r[1],200);await A(1300);z=await J(`[parseInt(X('num').value),Math.round(X('rul').scrollLeft/11)*10]`);const p2=await pulito();vedi('trascino il righello mentre entra '+z,z[0]===z[1]&&z[0]>250&&p2[0]===0&&p2[1]===0,[z,p2]);
r=await c5(`X('num')`);await trascina(r[0],r[1],r[0]+3,r[1]-130,220);await A(900);z=await st();vedi('su dai grammi: si chiude',z.pan<1,z);
for(const m of [1,3,4,2]){await opz({apre:m,chiude:m===2?1:2});await tap(...q4);await A(1300);const a=await pulito();await tap(...q4);await A(900);vedi('misto: apre '+m,a[0]===0&&a[1]===0&&(await st()).pan<1,a)}
console.log('== nuovi parte',PARTE);console.log(V.join('\n'));c.kill();process.exit()