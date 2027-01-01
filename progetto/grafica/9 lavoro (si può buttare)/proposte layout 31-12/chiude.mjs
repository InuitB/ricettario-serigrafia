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


await apri('Reflex Blue');const q3=await c5('QS()[3]'),F=await (async()=>0)();
const pul=()=>J(`(()=>{const b=X('pan').firstElementChild.firstElementChild,t=b.querySelector('[data-tacche]');return [t.parentElement.querySelectorAll('i').length,X('hero').querySelectorAll('input').length,QS()[3].style.opacity,X('pan').offsetHeight,[...b.querySelectorAll('*')].filter(e=>e.style.transform||(e.style.opacity!=='')).length]})()`);
const chiuso=(z)=>z[0]===0&&z[1]===1&&z[2]===''&&z[3]===0,aperto=z=>z[0]===0&&z[1]===1&&z[2]===''&&z[3]>150&&z[4]===0;
const filma=()=>ev(`return await new Promise(r=>{const a=[],b=X('pan').firstElementChild.firstElementChild,t0=performance.now();const f=()=>{const i=[...b.querySelectorAll('i')],sc=e=>+(e.style.transform.match(/scaleY\\(([-\\d.e]+)/)||[0,1])[1],v=[...X('hero').querySelectorAll('input')].find(e=>!e.dataset.x),o=e=>+(e.style.opacity===''?1:e.style.opacity);let p=0;if(v){const l=v.parentElement.getBoundingClientRect();p=l.top+l.height/2}a.push([Math.round(performance.now()-t0),X('pan').offsetHeight,i.length?sc(i[17]):-1,i.length?sc(i[2]):-1,o(b.lastElementChild.firstElementChild),Math.round(p),o(QS()[3])].map(x=>+x.toFixed(2)));performance.now()-t0<1100?requestAnimationFrame(f):r(a)};f()})`).then(JSON.parse);
await tap(...q3);await A(1400);let z0=await pul();vedi('aperto pulito',aperto(z0),z0);
const f1=filma();await tap(...q3);for(let i=0;i<7;i++)await foto('c'+i);const u=await f1;const prima=(k)=>(u.find((x,n)=>n>4&&x[k]>=0&&x[k]<.5&&u.slice(0,n).some(y=>y[k]>.9))||[-1])[0];const m=[prima(4),prima(3),prima(2),(u.find(x=>x[1]<80)||[-1])[0]];
vedi('escono in ordine (Fatto, bordo, centro, riquadro) ms '+m,m[0]>0&&m[0]<=m[1]+20&&m[1]<m[2]&&m[2]<=m[3]+40,u);const fine=(u.find(x=>x[1]===0&&x[6]===1)||[-1])[0];vedi('finito in ms '+fine,fine>0&&fine<900,u);
{let s=0;const g=u.map(x=>x[1]);for(let i=1;i<g.length;i++)s=Math.max(s,Math.abs(g[i]-g[i-1])/163);vedi('riquadro senza scatti '+s.toFixed(2),s<.25)}
{const v=u.filter(x=>x[5]);let s=0;for(let i=1;i<v.length;i++)s=Math.max(s,Math.abs(v[i][5]-v[i-1][5]));vedi('i grammi volano: da '+v[0]?.[5]+' a '+v.at(-1)?.[5]+', tasto a '+Math.round(q3[1])+', passo max '+s,v.length>8&&Math.abs(v.at(-1)[5]-q3[1])<3&&s<40,v)}
z=await pul();vedi('chiuso pulito '+z,chiuso(z),z);z=await st();vedi('resta su 250 g',z.g==='250 g'&&z.dose==='187,5',z);
for(const ms of [40,120,220,330,450]){await tap(...q3);await A(1300);await tap(...q3);await A(ms);await tap(...q3);await A(1500);z=await pul();vedi('riapro dopo '+ms+' ms: '+z,aperto(z),z);await tap(...q3);await A(1100);z=await pul();vedi('  e si richiude',chiuso(z),z)}
await tap(...q3);await A(200);await tap(...q3);await A(1200);z=await pul();vedi('chiudo mentre si apre',chiuso(z),z);
await tap(...q3);await A(1300);await tap(...await c5('QS()[0]'));await A(90);await foto('c100');await A(1100);z=await pul();const z1=await st();vedi('tocco 100 g: si chiude, niente volo '+z1.dose,chiuso(z)&&z1.g==='Altra'&&z1.dose==='75,0',[z,z1]);
await tap(...q3);await A(1300);await tap(...await c5(`X('fatto')`));await A(1200);z=await pul();vedi('Fatto: si chiude',chiuso(z),z);
await tap(...q3);await A(1300);r=await c5(`X('num')`);await trascina(r[0],r[1],r[0]+2,r[1]-75,300,async()=>foto('cdito'));await A(120);await foto('cdito2');await A(1200);z=await pul();vedi('swipe in su: si chiude',chiuso(z),z);
await tap(...q3);await A(1300);r=await c5(`X('rul')`);await trascina(r[0],r[1],r[0]+2,r[1]-30,500,async()=>A(200));await A(1200);z=await pul();vedi('swipe corto: resta aperto e pulito '+z,aperto(z),z);
await tap(...q3);await A(60);await ev(`X('back').click()`);await A(1500);await apri('286');z=await pul();vedi('chiudo la scheda a metà: tutto pulito',z[0]===0&&z[1]===1&&z[2]==='',z);
console.log('== nuovi parte',PARTE);console.log(V.join('\n'));c.kill();process.exit()