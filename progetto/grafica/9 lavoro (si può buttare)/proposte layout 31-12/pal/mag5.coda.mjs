await voce('Magazzino');
const ap=()=>J(`document.querySelector('.mzs').classList.contains('su')`);
for(const n of [1,2,3,4,5,6]){
await ev(`document.querySelector('.imp [data-c=mag][data-v="${n}"]').click();window.sez=document.querySelector('.pal[data-pal=m]')`);await A(400);
vedi(n+' scelta',await J(`sez.dataset.v==='${n}'&&sez.classList.contains('su')&&document.querySelectorAll('.pal[data-pal=m]').length===1&&document.querySelectorAll('.mzs').length===1`));
await ev(`sez.scrollTop=0`);await foto('pal/v'+n);
z=await J(`(()=>{const q=[...document.querySelectorAll('.in')],T=document.querySelector('.tel').getBoundingClientRect();const f=q.filter(b=>{const r=b.getBoundingClientRect();return r.width<44||r.height<44||r.left<T.left+15||r.right>T.right-15||[...b.querySelectorAll('b,i')].some(e=>{const c=e.getBoundingClientRect();return c.left<r.left-1||c.right>r.right+1||c.bottom>r.bottom+1||e.scrollWidth>e.clientWidth+1})});return [q.length,f.map(b=>b.dataset.c)]})()`);vedi(n+' 25, niente tagliato',z[0]===25&&!z[1].length,z);
if(n===5)vedi('5 angoli',await J(`(()=>{const f=getComputedStyle,m=document.querySelector('.mz'),r=document.querySelector('.in');return parseFloat(f(m).borderTopLeftRadius)-parseFloat(f(m).paddingTop)===parseFloat(f(r).borderTopLeftRadius)})()`));
await ev(`const c=document.querySelector('.in[data-c="AS 90"]').getBoundingClientRect(),s=sez.getBoundingClientRect();sez.scrollTop+=c.top-s.top-380`);await A(200);await foto('pal/b'+n);
await tap(...await c5(`document.querySelector('.in[data-c="AS 90"] b')`));await A(130);await foto('pal/m'+n);await A(900);vedi(n+' si apre',await ap());if(n===4)await foto('pal/a4');
await trascina(200,150,203,380,260);await A(900);vedi(n+' si chiude',!await ap()&&await J(`!sez.inert&&document.querySelector('.in[data-c="AS 90"]').style.visibility===''`));}
await ev(`const i=sez.querySelector('input');i.value='zzz';i.dispatchEvent(new Event('input'))`);vedi('nessuno',await J(`sez.querySelector('.tot').textContent.startsWith('Nessun')`));
console.log(V.join(String.fromCharCode(10)));w.close();c.kill();process.exit(0);
