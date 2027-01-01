const o={testo:F.map(f=>q(f,'auto').textContent),sy:F.map(f=>st(f).sy)};
const pos=f=>[...f.contentDocument.querySelectorAll('.k')].map(e=>e.style.visibility=='hidden'?'':e.style.transform+e.style.opacity).join('|');
const pr=F.map(pos);
const sc=F.map(f=>{const b=st(f).base;let k=-1;b.forEach((z,j)=>{if(z&&z.o==1&&z.y>150&&k<0)k=j});f.contentDocument.querySelectorAll('.k')[k].click();return k});
await A(2000);
o.aperte=F.map((f,i)=>{const h=q(f,'hero').getBoundingClientRect(),b=q(f,'blk').getBoundingClientRect(),cs=f.contentWindow.getComputedStyle;return [st(f).cur===sc[i],h.left,h.top,b.left-h.left,b.top-h.top,cs(q(f,'hero')).borderTopLeftRadius,cs(q(f,'blk')).borderTopLeftRadius].join(' ')});
F.forEach(f=>q(f,'back').click());await A(2000);
o.torna=F.map((f,i)=>st(f).cur===-1&&pos(f)===pr[i]);
const scr=v=>F.forEach(f=>{const e=q(f,'lh').querySelector('input');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))});
scr('blu');await A(500);o.cerca=F.map(f=>[st(f).L,[...f.contentDocument.querySelectorAll('.k')].filter(e=>e.style.visibility!='hidden'&&e.style.display!='none').length].join('/'));scr('');await A(300);
{const f=F[6],i=q(f,'ind'),r=i.getBoundingClientRect();i.setPointerCapture=()=>{};const E=(t,y)=>i.dispatchEvent(new f.contentWindow.PointerEvent(t,{clientY:y,pointerId:1,bubbles:true}));E('pointerdown',r.top+280);await A(300);o.ind=[st(f).sy/88];E('pointermove',r.bottom);await A(300);o.ind.push(st(f).sy/88);E('pointerup',r.bottom)}
F.forEach(f=>{q(f,'main').scrollTop=1e6});await A(600);
o.fine=F.map(f=>{const b=st(f).base[88];return b&&b.o?Math.round(b.y):null});o.err=err;return o
