exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/giro5.py').read())
import random,struct,zlib,base64
J4=J5
# --- meno disordine
r4("caso(j, ex[j].s, 1) * 4 * quieta(j), r: caso(j, ex[j].s, 2) * .7 * quieta(j)","caso(j, ex[j].s, 1) * 2.2 * quieta(j), r: caso(j, ex[j].s, 2) * .36 * quieta(j)")
r4("cl((dito.x - dito.x0) * .5, -24, 24) + leva * cl(Math.abs(vC) * 7, 0, 10), gira = -leva * cl(vC * 2.6, -4.2, 4.2)","cl((dito.x - dito.x0) * .35, -16, 16) + leva * cl(Math.abs(vC) * 4.5, 0, 6.5), gira = -leva * cl(vC * 1.6, -2.6, 2.6)")
r4("f = cl(Math.abs(vC) * 4, 0, 5)","f = cl(Math.abs(vC) * 2.4, 0, 3)")
r4("usc * 30","usc * 20");r4("usc * 5 }","usc * 3.4 }")
r4("a5 * 74 *","a5 * 58 *");r4("a5 * 11 *","a5 * 8.6 *")
# --- il codice fa «pop» quando la card è già fuori, come nella 2
r4("X.cod.style.transform = 'translate(' + mix(22, 20, b) + 'px,18px) scale(' + mix(s0, 1, b) + ')';","const zp = cl((p - .5) / .4) - 1, bc = p <= .5 ? 0 : 1 + 2.9 * zp * zp * zp + 1.9 * zp * zp; X.cod.style.transform = 'translate(' + mix(22, 20, bc) + 'px,18px) scale(' + mix(s0, 1, bc) + ')';")
# --- girare la card
r4("const chiudi = () => { if (cur < 0 || !meta) return; if (fermo) prepara(); vai(0); };",r'''let ang = 0, angV = 0, angM = 0, rafG = 0, tG = 0, poiG = null, gv = null;
    const dietro = () => Math.cos(ang * Math.PI / 180) < 0;
    const faccia = () => { const s = Math.abs(Math.sin(ang * Math.PI / 180)), d = dietro(); X.cubo.style.transform = ang % 360 ? 'rotateY(' + ang + 'deg)' : ''; X.retro.style.visibility = ang % 360 ? 'visible' : 'hidden'; X.lu1.style.opacity = X.lu2.style.opacity = s; X.hero.style.pointerEvents = d ? 'none' : ''; X.retro.style.pointerEvents = d ? 'auto' : 'none'; X.hero.inert = d; X.retro.inert = !d; X.gira.setAttribute('aria-pressed', d); };
    const mollaG = (t) => { const dt = cl((t - tG) / 1000, .001, .04), N = Math.ceil(dt / .004); tG = t; for (let n = 0; n < N; n++) { angV += (150 * (angM - ang) - 17 * angV) * dt / N; ang += angV * dt / N; }
      if (calmo.matches || (Math.abs(angM - ang) < .08 && Math.abs(angV) < 2)) { ang = angM % 360; angM = ang; angV = 0; rafG = 0; faccia(); const f = poiG; poiG = null; if (f) f(); return; } faccia(); rafG = requestAnimationFrame(mollaG); };
    const giraA = (m, f) => { angM = m; poiG = f || null; tG = performance.now(); cancelAnimationFrame(rafG); if (calmo.matches) mollaG(tG); else rafG = requestAnimationFrame(mollaG); };
    const RETRO = @RETRO@;
    const riempiR = () => { const r = D[cur], S = X.retro.style, kg = (g) => (g >= 1000 ? (g / 1000).toFixed(1).replace('.', ',') + ' kg' : Math.round(g) + ' g');
      X.blk2.style.background = r.h; X.blk2.style.color = r.f; S.boxShadow = X.hero.style.boxShadow; S.minHeight = X.hero.offsetHeight + 'px'; S.top = '0'; S.transform = 'translate3d(0,' + su + 'px,0) rotateY(180deg)';
      const el = (tag, st, tx) => { const e = document.createElement(tag); e.style.cssText = st; if (tx !== undefined) e.textContent = tx; return e; }, riga5 = (primo, sin1, sin2, des, alto) => { const e = el('div', 'display:flex;align-items:center;gap:12px;flex:1 1 0;min-height:' + (alto || 52) + 'px;padding:0 6px;border-top:' + (primo ? '0' : '1px solid rgba(20,20,20,.10)')); const a = el('div', 'flex:1 1 0;min-width:0'); a.append(el('div', 'font-size:19px;line-height:1.2;font-weight:700', sin1)); if (sin2) a.append(el('div', 'font-size:14px;line-height:1.3;color:#63625D', sin2)); e.append(a); if (des) e.append(des); return e; };
      X.lista.textContent = '';
      if (RETRO === 1) { const q = r.d.map(([i, n, f]) => [i, n, f, SCORTE[i] || 0]), min = q.reduce((a, b) => (b[3] / b[2] < a[3] / a[2] ? b : a)), tot = min[3] / min[2], mancano = q.filter((x) => !x[3]);
        X.r1.textContent = tot ? 'Con le scorte di oggi' : 'Oggi non si può mescolare'; X.r2.textContent = tot ? kg(tot) : 'Manca ' + mancano[0][0]; X.r2.style.fontSize = tot ? '54px' : '44px'; X.r3.textContent = tot ? 'Finisce prima ' + min[0] : mancano.length > 1 ? 'e ' + mancano.slice(1).map((x) => x[0]).join(', ') : 'Da riordinare';
        X.tit.textContent = 'In magazzino'; q.forEach((x, n) => X.lista.append(riga5(!n, x[0], x[1], el('div', 'font-size:22px;font-weight:700;white-space:nowrap', x[3] ? kg(x[3]) : 'Finito')))); }
      else { const v = [1, 3, 5].map((i) => parseInt(r.h.slice(i, i + 2), 16)); X.r1.textContent = 'Il colore a schermo'; X.r2.textContent = r.h.toUpperCase(); X.r2.style.fontSize = '50px'; X.r3.textContent = 'RGB ' + v.join(' · ');
        X.tit.textContent = 'I più simili fra le tue ricette'; r.v.forEach((j, n) => { const z = D[j], c5 = el('div', 'width:84px;height:40px;border-radius:var(--pill);background:' + z.h); X.lista.append(riga5(!n, z.c + ' ' + z.u, z.n === z.c + ' ' + z.u ? '' : z.n, c5, 58)); });
        X.lista.append(riga5(false, 'Progetti', 'Ancora nessuno segnato', null, 58)); } };
    const gira = () => { if (cur < 0 || !meta || !fermo) return; if (!rafG && ang === 0) riempiR(); giraA(Math.round(angM / 180) * 180 + 180); };
    const chiudi = () => { if (cur < 0 || !meta) return; if (ang) { giraA(Math.round(ang / 360) * 360, chiudi); return; } if (fermo) prepara(); vai(0); };
    X.gira.addEventListener('click', gira);
    X.cubo.addEventListener('pointerdown', (e) => { if (!fermo || !meta || e.target.closest('[data-x=rul],input')) return; gv = { x: e.clientX, y: e.clientY, ux: e.clientX, t: performance.now(), v: 0, a: ang, via: false }; });
    X.cubo.addEventListener('pointermove', (e) => { if (!gv) return; const dx = (e.clientX - gv.x) / k(), dy = (e.clientY - gv.y) / k(); if (!gv.via) { if (Math.abs(dy) > 8 && Math.abs(dy) >= Math.abs(dx)) { if (!dietro()) gv = null; else gv.giu = dy; return; } if (Math.abs(dx) < 8 || gv.giu) return; gv.via = true; cancelAnimationFrame(rafG); rafG = 0; poiG = null; gv.a = ang; gv.x = e.clientX; if (!ang) riempiR(); try { X.cubo.setPointerCapture(e.pointerId); } catch (_) {} }
      const t = performance.now(); gv.v = .6 * gv.v + .4 * (e.clientX - gv.ux) / k() / Math.max(1, t - gv.t); gv.ux = e.clientX; gv.t = t; ang = gv.a + (e.clientX - gv.x) / k() * .5; faccia(); });
    const fineG = (e) => { if (!gv) return; const g5 = gv; gv = null; if (!g5.via) { if (g5.giu > 90) chiudi(); return; } const v = performance.now() - g5.t > 90 ? 0 : g5.v * .5; angV = v * 1000; const b5 = Math.round(g5.a / 180) * 180; giraA(cl(Math.round((ang + v * 260) / 180) * 180, b5 - 180, b5 + 180)); };
    X.cubo.addEventListener('pointerup', fineG); X.cubo.addEventListener('pointercancel', fineG);
    if (X.grain) X.grain.addEventListener('click', () => { const senza = R.classList.toggle('liscio'); X.grain.setAttribute('aria-pressed', !senza); txt(X.grain, senza ? 'Metti grain' : 'Togli grain'); });''')
r4("if (!tira) return; const dy = (e.clientY - tira.y) / k(); if (!tira.via && dy < 6) return;","if (!tira) return; if (gv && gv.via) { tira = null; return; } const dy = (e.clientY - tira.y) / k(); if (!tira.via && (dy < 9 || dy < Math.abs(e.clientX - tira.x) / k())) return;")
r4("tira = { y: e.clientY,","if (rafG || ang) return; tira = { x: e.clientX, y: e.clientY,")
r4("amp = 1; verso =","ang = angM = angV = 0; faccia(); amp = 1; verso =")
r4("R._prova = {","R._prova = { giro: () => [ang, X.retro.getBoundingClientRect(), X.hero.getBoundingClientRect()], ")
for x_,y_ in (("'Scorri da sola'","'Scorri'"),("'Al rallentatore' : 'Velocità normale'","'Rallenta' : 'Normale'")): r4(x_,y_)
J6=J4
# --- colori vicini
def lab(h):
    r,g,b=[(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in(1,3,5))]
    f=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116
    x,y,z=f((.4124*r+.3576*g+.1805*b)/.95047),f(.2126*r+.7152*g+.0722*b),f((.0193*r+.1192*g+.9505*b)/1.08883);return 116*y-16,500*(x-y),200*(y-z)
LA=[lab(d['h']) for d in D4]
D6=[dict(d,v=sorted((j for j in range(N4) if j!=i),key=lambda j:sum((a-b)**2 for a,b in zip(LA[i],LA[j])))[:3]) for i,d in enumerate(D4)]
SC={x['i']:x['g'] for x in M}
# --- grain: 256 px mostrati a 128
random.seed(7);n_=256;raw=b''
for y in range(n_):
    raw+=b'\0'+b''.join(bytes((0,min(40,int(abs(g)*13)//4*4)) if g<0 else (255,min(48,int(g*17)//4*4))) for g in (random.gauss(0,1) for _ in range(n_)))
ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
PNG=b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',n_,n_,8,4,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b'')
CSS6=':root{--grana:url(data:image/png;base64,'+base64.b64encode(PNG).decode()+')}.k,.carta{background-image:var(--grana)!important;background-size:128px 128px!important}.k{will-change:transform,opacity}.liscio .k,.liscio .carta{background-image:none!important}.fac{-webkit-backface-visibility:hidden;backface-visibility:hidden}\n'
GIR='<path d="M20 12.500c0 2.800-3.600 5-8 5s-8-2.200-8-5 3.600-5 8-5c2.500 0 4.800.7 6.300 1.900"/><path d="M18.900 5v4.600h-4.600"/>'
P['gira']=GIR
LU=lambda n:f'<div data-x="lu{n}" aria-hidden="true" style="position: absolute; inset: 0; border-radius: inherit; pointer-events: none; opacity: 0; background: linear-gradient(100deg, rgba(255,255,255,.42), rgba(255,255,255,0) 38%, rgba(20,20,20,.22))"></div>'
RET=f'<section data-x="retro" class="carta fac" aria-label="Retro della ricetta" style="position: absolute; left: 16px; right: 16px; top: 0; visibility: hidden; box-sizing: border-box; padding: 14px; display: flex; flex-direction: column; background: {SU}; border-radius: var(--fuori); overflow: hidden; touch-action: pan-y; cursor: grab"><div data-x="blk2" class="carta" style="position: relative; flex: none; height: 148px; border-radius: var(--dentro); padding: 18px 20px 16px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; touch-action: none"><div data-x="r1" style="font-size: 17px; line-height: 1.2"></div><div data-x="r2" style="font-size: 64px; line-height: 1; letter-spacing: -0.02em; font-weight: 700; white-space: nowrap"></div><div data-x="r3" style="font-size: 17px; line-height: 1.2; font-weight: 700"></div></div><h2 data-x="tit" style="margin: 0; padding: 18px 6px 6px; font-size: 15px; line-height: 1.3; font-weight: 400; color: {GR}"></h2><div data-x="lista" style="flex: 1 1 auto; display: flex; flex-direction: column"></div>{LU(2)}</section>'
def pagina6(p,tt,W,RT):
    global J5
    c=corpo4(W).replace('</main>','</main>'+STR,1)
    c=c.replace(AUTO,AUTO.replace('justify-content: center','justify-content: center; gap: 8px').replace('</button>','</button>'+bot+f'<button class="p" data-x="grain" type="button" aria-pressed="true" style="height: 44px; border-radius: var(--pill); border: 0; padding: 0 20px; background: {SU}; box-shadow: var(--rilievo); color: {INKC}; {FF}; font-size: 15px; font-weight: 700">Togli grain</button>'))
    def s_(x,y):
        nonlocal c
        assert c.count(x)==1,(c.count(x),x);c=c.replace(x,y)
    s_('Scorri da sola','Scorri');s_('Al rallentatore','Rallenta')
    for x_,y_ in (('left: 0; right: 0; top: 174px; bottom: 0; overflow-y: auto','left: 0; right: 0; top: 0; bottom: 0; overflow-y: auto'),('data-x="alto" style="','data-x="alto" style="box-sizing: border-box; padding-top: 174px; '),('left: 22px; top: 24px; margin: 0','left: 22px; top: 198px; margin: 0'),('position: sticky; top: 4px;','position: sticky; top: 178px;')): s_(x_,y_)
    s_('<div style="padding-bottom: 118px"><section data-x="hero" ','<div style="padding-bottom: 118px; perspective: 1300px; perspective-origin: 50% 400px"><div data-x="cubo" style="position: relative; user-select: none; -webkit-user-select: none; transform-style: preserve-3d; -webkit-transform-style: preserve-3d"><section data-x="hero" class="carta fac" ')
    s_('<div data-x="blk" ','<div data-x="blk" class="carta" ');s_('height: 148px; border-radius: var(--dentro); touch-action: none; cursor: grab','height: 148px; border-radius: var(--dentro); touch-action: none; cursor: grab; z-index: 1')
    i=c.index('</section>',c.index('data-x="hero"'));c=c[:i]+LU(1)+'</section>'+RET+'</div>'+c[i+10:]
    i=c.index('aria-label="Preferita"');i=c.rindex('<button',0,i);b_=rnd('gira','Gira la scheda').replace('<button ','<button data-x="gira" ');c=c[:i]+b_+c[i:]
    s_('position: relative; margin: 0 16px; background: #FFFFFF; border-radius: var(--fuori); overflow: hidden;','position: relative; margin: 0 16px; background: #FFFFFF; border-radius: var(--fuori); overflow: hidden; touch-action: pan-y;')
    js=J6.replace('@DATI@',json.dumps(D6,ensure_ascii=False,separators=(',',':'))).replace("const RETRO","const SCORTE = "+json.dumps(SC)+";\n    const RETRO")
    for a_,b_ in dict(START='lista',V=2,OMBRA='B',IND=0,W=W,CT=2,FS=1,RETRO=RT).items(): js=js.replace('@'+a_+'@',str(b_))
    assert not re.search(r'@[A-Z]+@',js)
    tav(p,tt,c+PUNTA,js)
    s=FILES[p]['src'].replace('</style>',CSS4+CSS2+CSS5+CSS6+'\n</style>',1).replace('<div style="width: 402px; height: 874px;','<div ref="{{root}}" style="width: 402px; height: 874px;',1)
    open(B+'tela/project/'+p+'.dc.html','w').write(s)
    cls=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    loc=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:'<script>class DCLogic{constructor(){this.props={};this.state={}}}\n'+cls+'\nconst co=new Component();co.root.current=document.querySelector("[ref]");co.componentDidMount()</script>',s,flags=re.S)
    loc=loc.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+'tela/vista/'+p+'.dc.html','w').write(loc)
for n,(t_,W,RT) in enumerate((('Mazzetto, retro magazzino',2,1),('Mazzetto, retro colore',2,2),('Una in primo piano, retro magazzino',4,1),('Una in primo piano, retro colore',4,2)),1):
    pagina6(f'G7-gira{n}',f'{n} · {t_}',W,RT)
    bd[f'G7-gira{n}.dc.html']=dict(x=(n-1)*482,y=0,w=402,h=874,title=f'{n} · {t_}',page='gira',is_interactive=True,radius=50)
idx['pages']=[dict(id='gira',name='Card che si gira')]+idx['pages']
idx['launch']=dict(view='canvas',page='gira');idx['order']=list(bd)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
print(len(PNG))
