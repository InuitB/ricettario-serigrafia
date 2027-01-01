exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/fai.py').read())
base=dict(idx)
def dati(k):
    r=R[k];a,_,u=k.rpartition(' ');t=sum(d for _,d in r['d'])
    m=' · '.join(x for x in ('pag. %d'%float(r['p']) if r['p'] else '',r['k']) if x)
    return dict(c=a.replace('Pantone ',''),u=u,n=nome(r),h=r['h'],f=fg(r['h']),m=m,d=[[i,iname(i),round(d/t,6)] for i,d in r['d']])
DD=[dati(k) for k in lista]
cc=''
for i,k in enumerate(lista):
    r=R[k];f=fg(r['h'])
    cc+=f'<button type="button" class="k" data-s="{k.lower()} {nome(r).lower()}" style="position: sticky; top: 0; display: block; width: 100%; text-align: left; border: 0; {FF}; height: 196px; margin-top: {0 if i==0 else -108}px; border-radius: var(--fuori); box-sizing: border-box; padding: 0; background: {r["h"]}; color: {f}; box-shadow: 0 -8px 14px -8px rgba(20,20,20,.22)"><span style="position: absolute; left: 22px; top: 18px; line-height: 34px; display: block">{cod(k,34,f)}</span><span style="position: absolute; right: 22px; top: 18px; line-height: 34px; font-size: 15px">{nome(r)}</span></button>'
righe=''.join(f'<div class="riga" style="transition: height .46s cubic-bezier(.32,.72,0,1); height: 82px; display: flex; align-items: center; gap: 12px; border-top: {"0" if i==0 else "1px solid "+HL}"><div style="flex: 1 1 0; min-width: 0"><div data-i="a" style="font-size: 19px; line-height: 1.2; font-weight: 700">AS</div><div data-i="b" style="font-size: 14px; line-height: 1.3; color: {GR}">Inchiostro</div></div><div style="font-weight: 700; letter-spacing: -0.02em; line-height: 1; font-variant-numeric: tabular-nums; white-space: nowrap"><span data-i="g" style="font-size: 42px">0</span><span style="font-size: 20px; font-weight: 400"> g</span></div></div>' for i in range(6))
qb=''.join(f'<button type="button" class="q" style="position: relative; flex: 1 1 0; height: 44px; margin: -4px 0; border: 0; padding: 0; border-radius: var(--pill); background: transparent; {FF}; font-size: 16px; font-weight: 700; color: {INKC}; white-space: nowrap">{t}</button>' for t in ('100 g','500 g','1 kg','Altra'))
ST=11;N=200;PW=342
lab=''.join(f'<span style="position: absolute; left: {i*ST-30}px; width: 60px; top: 0; text-align: center; font-size: 16px; line-height: 20px; font-weight: 700">{i*10}</span>' for i in range(0,N+1,5))
rig=f'''<div data-x="pan" style="display: grid; grid-template-rows: 0fr; transition: grid-template-rows .46s cubic-bezier(.32,.72,0,1), margin-top .46s cubic-bezier(.32,.72,0,1); margin-top: 0"><div style="min-height: 0; overflow: hidden"><div style="background: #ECECE9; border-radius: var(--fuori); padding: 14px; display: flex; flex-direction: column; gap: 6px"><div style="position: relative; height: 84px; margin: 0 -14px; clip-path: inset(0 3px); -webkit-mask-image: linear-gradient(to right, transparent 3%, #000 24%, #000 76%, transparent 97%); mask-image: linear-gradient(to right, transparent 3%, #000 24%, #000 76%, transparent 97%)"><div data-x="rul" class="s" tabindex="0" role="slider" aria-label="Quantità in grammi" aria-valuemin="10" aria-valuemax="2000" aria-valuenow="250" style="position: absolute; left: 0; right: 0; top: 0; height: 72px; overflow-x: auto; overflow-y: hidden; cursor: grab"><div style="position: relative; height: 72px; width: {PW+N*ST}px"><div style="position: absolute; left: {PW//2}px; top: 4px; height: 20px">{lab}</div><svg aria-hidden="true" width="{N*ST+ST}" height="42" style="position: absolute; left: {PW/2-ST/2}px; top: 28px; display: block"><defs><pattern id="tacche" width="{ST}" height="42" patternUnits="userSpaceOnUse"><rect x="{ST/2-2}" width="4" height="42" rx="2" fill="{INKC}"></rect></pattern></defs><rect width="{N*ST+ST}" height="42" fill="url(#tacche)"></rect></svg></div></div><div aria-hidden="true" style="position: absolute; left: calc(50% + 4px); right: 0; top: 26px; bottom: 12px; background: rgba(236,236,233,.66); pointer-events: none"></div><div aria-hidden="true" style="position: absolute; left: calc(50% + 26px); right: 0; top: 0; height: 26px; background: rgba(236,236,233,.66); pointer-events: none"></div><svg aria-hidden="true" width="16" height="11" viewBox="0 0 16 11" style="position: absolute; left: calc(50% - 8px); top: 73px"><path d="M8 1.500 14.500 10h-13z" fill="{AC}" stroke="{AC}" stroke-width="1.500" stroke-linejoin="round"></path></svg></div><div style="display: flex; align-items: center; justify-content: space-between; gap: 10px"><button type="button" class="p" data-x="fatto" style="height: 44px; border-radius: var(--pill); border: 0; padding: 0 22px; background: {INKC}; color: #FFFFFF; {FF}; font-size: 16px; font-weight: 700">Fatto</button><label style="display: flex; align-items: baseline; gap: 6px; font-size: 24px; padding-right: 6px"><input data-x="num" type="text" inputmode="numeric" aria-label="Grammi" value="250" style="width: 130px; height: 44px; border: 0; padding: 0; background: transparent; text-align: right; {FF}; font-size: 46px; font-weight: 700; letter-spacing: -0.02em; color: {INKC}; outline-offset: 2px">g</label></div></div></div></div>'''
corpo=f'''<div data-x="glow" aria-hidden="true" style="position: absolute; inset: 0; opacity: 0; pointer-events: none; overflow: hidden"><div class="b1" style="position: absolute; left: -150px; top: 40px; width: 560px; height: 560px"></div><div class="b2" style="position: absolute; right: -170px; bottom: -130px; width: 600px; height: 600px"></div></div>
<main data-x="main" class="s" style="position: absolute; left: 0; right: 0; top: 174px; bottom: 0; overflow-y: auto; overflow-x: hidden; padding: 4px 16px 124px; box-sizing: border-box">{cc}<p data-x="zero" style="display: none; margin: 24px 6px; font-size: 17px">Nessuna ricetta con questo codice o nome.</p></main>
<div data-x="lh" style="position: absolute; left: 0; right: 0; top: 0; height: 170px; z-index: 5">{testa('Ricette',rnd('plus','Nuova ricetta',INKC,'#FFFFFF','A4-nuova.dc.html')).replace(f'background: {BG}; display','display')}{cerca}</div>
<div data-x="nav" style="position: absolute; inset: 0; z-index: 25; pointer-events: none">{tab('A',0).replace('z-index: 25; display: flex; gap: 10px"','z-index: 25; display: flex; gap: 10px; pointer-events: auto"')}</div>
<div data-x="wrap" class="s" style="position: absolute; inset: 0; z-index: 26; overflow-x: hidden; overflow-y: auto; visibility: hidden; pointer-events: none"><div style="padding-bottom: 118px"><section data-x="hero" aria-label="Ricetta" style="position: relative; margin: 0 16px; background: {SU}; border-radius: var(--fuori); overflow: hidden; will-change: transform; transform-origin: 50% 0"><div data-x="blk" style="position: absolute; left: 14px; right: 14px; top: 14px; height: 148px; border-radius: var(--dentro); touch-action: none; cursor: grab"><div data-x="cod" style="position: absolute; left: 0; top: 0; transform-origin: 0 0; font-size: 68px; line-height: 1; letter-spacing: -0.02em; font-weight: 700; white-space: nowrap"><span data-x="c1">0</span><span data-x="c2" style="font-weight: 400"> U</span></div><div data-x="ln" style="position: absolute; right: 22px; top: 18px; line-height: 34px; font-size: 15px">nome</div><div data-x="met" style="position: absolute; left: 20px; right: 20px; bottom: 16px; display: flex; justify-content: space-between; font-size: 17px"><span data-x="n1" style="font-weight: 700">nome</span><span data-x="n2">pagina</span></div></div><div data-x="rest" style="padding: 176px 14px 14px"><div style="position: relative; height: 44px; border-radius: var(--pill); padding: 4px; box-sizing: border-box; background: rgba(20,20,20,.07); display: flex"><div style="position: absolute; left: 4px; right: 4px; top: 4px; bottom: 4px"><div data-x="th" class="seg" style="width: 25%; height: 100%; border-radius: var(--pill); background: #FFFFFF; box-shadow: 0 2px 8px rgba(20,20,20,.14)"></div></div>{qb}</div>{rig}<div style="padding: 14px 6px 0">{righe}</div></div></section></div></div>
<div data-x="dh" style="position: absolute; left: 0; right: 0; top: 0; z-index: 30; opacity: 0; pointer-events: none"><header style="position: absolute; left: 16px; right: 16px; top: 62px; display: flex; align-items: center; gap: 8px"><button class="p" data-x="back" type="button" aria-label="Torna alle ricette" style="width: 44px; height: 44px; border-radius: var(--pill); border: 0; padding: 0; background: {SU}; box-shadow: var(--rilievo); color: {INKC}; display: flex; align-items: center; justify-content: center">{ic('back')}</button><span style="flex: 1 1 0"></span>{rnd('star','Preferita')}{rnd('edit','Modifica')}</header></div>
<div data-x="act" style="position: absolute; inset: 0; z-index: 30; pointer-events: none; transform: translateY(130px)">{sotto.replace('display: flex; gap: 10px">','display: flex; gap: 10px; pointer-events: auto">',1)}</div>'''
JS=r'''root = { current: null };
  renderVals() { return { root: this.root }; }
  componentWillUnmount() { cancelAnimationFrame(this.raf); }
  componentDidMount() {
    const R = this.root.current, D = @DATI@, START = '@START@', X = {};
    R.querySelectorAll('[data-x]').forEach((e) => { X[e.dataset.x] = e; });
    const cards = [...R.querySelectorAll('.k')], qs = [...R.querySelectorAll('.q')], righe = [...R.querySelectorAll('.riga')];
    const calmo = matchMedia('(prefers-reduced-motion: reduce)');
    const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t;
    const txt = (e, s) => { if (e.firstChild) e.firstChild.nodeValue = s; else e.textContent = s; };
    const k = () => R.getBoundingClientRect().width / 402 || 1;
    let p = 0, v = 0, meta = 0, cur = -1, da = { y: 0, h: 88, sotto: 88 }, H = 500, su = 118, fermo = true, s0 = .5, g = 100, altra = 250, tasto = 0, tocco = false, ultimo = 0;

    const pesi = () => { const d = cur < 0 ? [] : D[cur].d; d.forEach((x, i) => txt(righe[i].querySelector('[data-i=g]'), (x[2] * g).toFixed(1).replace('.', ','))); };
    const riempi = (i) => {
      const r = D[i], L = r.c.length > 6, lungo = r.c.length > 4;
      txt(X.c1, r.c); txt(X.c2, ' ' + r.u); txt(X.ln, r.n); txt(X.n1, r.n); txt(X.n2, r.m);
      const f = L ? 48 : lungo ? 60 : 68; X.cod.style.fontSize = f + 'px'; s0 = 34 / f;
      X.blk.style.background = r.h; X.blk.style.color = r.f;
      const al = (a) => r.h + Math.round(a * 255).toString(16).padStart(2, '0');
      R.querySelectorAll('.b1,.b2').forEach((b, j) => { b.style.background = 'radial-gradient(closest-side, ' + al(j ? .62 : .5) + ', ' + al(j ? .3 : .22) + ' 48%, ' + al(0) + ')'; });
      X.hero.style.boxShadow = '0 26px 60px -14px ' + al(.6) + ', 0 6px 18px -6px ' + al(.35);
      righe.forEach((e, j) => { const d = r.d[j]; e.style.display = d ? 'flex' : 'none'; if (!d) return; const fitto = r.d.length > 4; txt(e.querySelector('[data-i=a]'), d[0]); txt(e.querySelector('[data-i=b]'), d[1]); e.querySelector('[data-i=g]').style.fontSize = fitto ? '34px' : '42px'; });
      pesi();
    };
    const disegna = () => {
      const c = cl(p), i = 14 * c, S = X.hero.style, B = X.blk.style;
      S.transform = 'translate3d(0,' + mix(da.y, su, p) + 'px,0)';
      S.height = fermo && meta ? 'auto' : Math.max(40, mix(da.h, H, p)) + 'px';
      S.borderBottomLeftRadius = S.borderBottomRightRadius = 'calc(var(--fuori) * ' + cl(p * 5) + ')';
      B.left = B.right = B.top = i + 'px'; B.height = mix(da.h, 148, p) + 'px';
      B.borderRadius = 'calc(var(--fuori) - ' + i + 'px)';
      if (p < .2) B.borderBottomLeftRadius = B.borderBottomRightRadius = 'calc(var(--fuori) * ' + cl(p * 5) + ')';
      X.cod.style.transform = 'translate(' + mix(22, 20, p) + 'px,18px) scale(' + mix(s0, 1, p) + ')';
      X.ln.style.opacity = cl(1 - c * 4); X.met.style.opacity = cl((c - .45) / .4);
      X.rest.style.opacity = cl((c - .25) / .5); X.rest.style.transform = 'translateY(' + (1 - c) * 36 + 'px)';
      cards.forEach((e, j) => { const n = j - cur; if (cur < 0) { e.style.transform = ''; e.style.opacity = ''; e.style.visibility = ''; return; }
        if (!n) { e.style.visibility = 'hidden'; return; }
        e.style.transform = 'translate3d(0,' + (n < 0 ? -p * (da.y + 24) : p * (890 - da.sotto + 34 * Math.min(8, n - 1))) + 'px,0)'; });
      X.lh.style.opacity = cl(1 - c * 2.4); X.lh.style.transform = 'translateY(' + -18 * c + 'px)'; X.lh.style.pointerEvents = c > .1 ? 'none' : 'auto';
      X.nav.style.transform = 'translateY(' + 130 * c + 'px)'; X.act.style.transform = 'translateY(' + 130 * (1 - p) + 'px)';
      X.dh.style.opacity = cl((c - .35) / .5); X.dh.style.transform = 'translateY(' + -14 * (1 - c) + 'px)';
      X.glow.style.opacity = c;
    };
    const chiuso = () => { cur = -1; X.wrap.style.visibility = 'hidden'; disegna(); };
    const passo = (t) => {
      const dt = cl((t - ultimo) / 1000, .001, .1), N = Math.ceil(dt / .004); ultimo = t;
      const K = meta ? 250 : 300, C = meta ? 25 : 34;
      for (let n = 0; n < N; n++) { v += (K * (meta - p) - C * v) * dt / N; p += v * dt / N; }
      if (calmo.matches || (Math.abs(meta - p) < .0008 && Math.abs(v) < .01)) { p = meta; v = 0; fermo = true; if (!meta) return chiuso(); disegna(); return; }
      disegna(); this.raf = requestAnimationFrame(passo);
    };
    const vai = (m) => { meta = m; fermo = false; ultimo = performance.now(); cancelAnimationFrame(this.raf); X.dh.style.pointerEvents = m ? 'auto' : 'none'; X.wrap.style.pointerEvents = m ? 'auto' : 'none'; if (calmo.matches) passo(ultimo); else this.raf = requestAnimationFrame(passo); };
    const apri = (i, subito) => {
      if (cur >= 0) return;
      const q = k(), r0 = R.getBoundingClientRect(), r = cards[i].getBoundingClientRect(), dopo = cards.slice(i + 1).find((e) => e.style.display !== 'none');
      const y = (r.top - r0.top) / q, y2 = dopo ? (dopo.getBoundingClientRect().top - r0.top) / q : y + 196;
      da = { y, h: cl(y2 - y, 44, 196), sotto: y2 }; cur = i; su = 118; scegli(0); riempi(i);
      const fissi = [X.pan, ...righe], era = fissi.map((e) => e.style.transition); fissi.forEach((e) => { e.style.transition = 'none'; }); X.hero.style.height = 'auto'; H = X.hero.offsetHeight; fissi.forEach((e, n) => { e.style.transition = era[n]; }); X.wrap.scrollTop = 0; X.wrap.style.visibility = 'visible';
      if (subito) { meta = 1; p = 1; fermo = true; X.dh.style.pointerEvents = X.wrap.style.pointerEvents = 'auto'; disegna(); } else { p = 0; v = 0; vai(1); }
    };
    const prepara = () => { H = X.hero.offsetHeight; su = 118 - X.wrap.scrollTop; X.wrap.scrollTop = 0; };
    const chiudi = () => { if (cur < 0 || !meta) return; if (fermo) prepara(); vai(0); };
    cards.forEach((e, i) => e.addEventListener('click', () => apri(i)));
    X.back.addEventListener('click', chiudi);

    let tira = null;
    X.blk.addEventListener('pointerdown', (e) => { if (!meta) return; tira = { y: e.clientY, t: e.timeStamp, via: false }; X.blk.setPointerCapture(e.pointerId); });
    X.blk.addEventListener('pointermove', (e) => { if (!tira) return; const dy = (e.clientY - tira.y) / k(); if (!tira.via && dy < 6) return; if (!tira.via) { tira.via = true; if (fermo) prepara(); cancelAnimationFrame(this.raf); fermo = false; } p = cl(1 - dy / 460, .2, 1); disegna(); });
    const lascia = (e) => { if (!tira) return; const t = tira, dy = (e.clientY - t.y) / k(); tira = null; if (!t.via) return; v = 0; if (dy > 90 || dy / Math.max(1, e.timeStamp - t.t) > .5) vai(0); else { su = 118; vai(1); } };
    X.blk.addEventListener('pointerup', lascia); X.blk.addEventListener('pointercancel', lascia);

    const pannello = (on) => { if (cur >= 0) righe.forEach((e) => { e.style.height = D[cur].d.length > 4 ? '66px' : on ? '68px' : '82px'; }); X.pan.style.gridTemplateRows = on ? '1fr' : '0fr'; X.pan.style.marginTop = on ? '14px' : '0px'; X.pan.firstElementChild.inert = !on; const az = X.act.firstElementChild; az.inert = on; az.style.transition = calmo.matches ? 'none' : 'transform .46s cubic-bezier(.32,.72,0,1)'; az.style.transform = on ? 'translateY(130px)' : 'none'; };
    const riga = (n, dolce) => { X.rul.scrollTo({ left: cl(n, 0, 2000) / 10 * 11, behavior: dolce && !calmo.matches ? 'smooth' : 'auto' }); };
    const metti = (n, scrivi) => { altra = n; g = n; if (scrivi) X.num.value = n; txt(qs[3], n + ' g'); X.rul.setAttribute('aria-valuenow', n); pesi(); };
    const scegli = (i) => { tasto = i; X.th.style.transform = 'translateX(' + i * 100 + '%)'; if (i < 3) { g = [100, 500, 1000][i]; txt(qs[3], 'Altra'); pannello(false); pesi(); } else { tocco = false; pannello(true); metti(altra, true); riga(altra); } };
    qs.forEach((e, i) => e.addEventListener('click', () => scegli(i)));
    X.fatto.addEventListener('click', () => pannello(false));
    let poi = 0;
    X.rul.addEventListener('scroll', () => { if (!tocco || tasto !== 3) return; const n = cl(Math.round(X.rul.scrollLeft / 11) * 10, 10, 2000); if (n !== altra) metti(n, true); clearTimeout(poi); poi = setTimeout(() => { if (!mano && tocco) { tocco = false; riga(altra, true); } }, 140); });
    let mano = null;
    X.rul.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') return; mano = { x: e.clientX, s: X.rul.scrollLeft }; tocco = true; X.rul.setPointerCapture(e.pointerId); });
    X.rul.addEventListener('pointermove', (e) => { if (mano) X.rul.scrollLeft = mano.s - (e.clientX - mano.x) / k(); });
    const molla = () => { if (!mano) return; mano = null; tocco = false; riga(altra, true); };
    X.rul.addEventListener('pointerup', molla); X.rul.addEventListener('pointercancel', molla);
    X.rul.addEventListener('touchstart', () => { tocco = true; }, { passive: true });
    X.rul.addEventListener('wheel', () => { tocco = true; }, { passive: true });
    X.rul.addEventListener('keydown', (e) => { const d = { ArrowRight: 10, ArrowUp: 10, ArrowLeft: -10, ArrowDown: -10 }[e.key]; if (!d) return; e.preventDefault(); metti(cl(altra + d, 10, 2000), true); riga(altra); });
    X.num.addEventListener('focus', () => X.num.select());
    X.num.addEventListener('input', () => { const n = parseInt(X.num.value.replace(/\D/g, ''), 10); if (n > 0 && n < 10000) { tocco = false; metti(n, false); riga(n); } });
    X.num.addEventListener('blur', () => { X.num.value = altra; });

    const inp = X.lh.querySelector('input');
    inp.addEventListener('input', () => { const q = inp.value.trim().toLowerCase(); let primo = true; cards.forEach((e) => { const si = e.dataset.s.includes(q); e.style.display = si ? 'block' : 'none'; if (si) { e.style.marginTop = primo ? '0px' : '-108px'; primo = false; } }); X.zero.style.display = primo ? 'block' : 'none'; X.main.scrollTop = 0; });
    pannello(false);
    if (START !== 'lista') apri(10, true);
    if (START === 'righello') scegli(3);
  }'''
CSS2='''@keyframes g1{0%,100%{transform:none}50%{transform:translate(46px,38px) scale(1.08)}}
@keyframes g2{0%,100%{transform:none}50%{transform:translate(-40px,-46px) scale(1.06)}}
.b1{animation:g1 11s ease-in-out infinite}.b2{animation:g2 14s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.b1,.b2{animation:none}}'''
G={}
for p,(tt,st) in {'G2-prova':('1 · Tocca una card','lista'),'G2-scheda':('2 · Scheda A, ombra colorata','scheda'),'G2-righello':('3 · Altra quantità','righello')}.items():
    tav(p,tt,corpo,JS.replace('@DATI@',json.dumps(DD,ensure_ascii=False,separators=(',',':'))).replace('@START@',st))
    s=FILES[p]['src'].replace('</style>',CSS2+'\n</style>',1).replace('<div style="width: 402px; height: 874px;','<div ref="{{root}}" style="width: 402px; height: 874px;',1)
    G[p]=s
    json_b=dict(x=len(boards),y=0)
    open(B+'tela/project/'+p+'.dc.html','w').write(s)
    cls=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    loc=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:'<script>class DCLogic{constructor(){this.props={};this.state={}}}\n'+cls+'\nconst co=new Component();co.root.current=document.querySelector("[ref]");co.componentDidMount()</script>',s,flags=re.S)
    loc=loc.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+'tela/vista/'+p+'.dc.html','w').write(loc)
idx['pages']=[dict(id='giro2',name='Secondo giro'),dict(id='tel',name='Telefono'),dict(id='mac',name='Computer')]
idx['launch']=dict(view='canvas',page='giro2')
for i,p in enumerate(G): boards[p+'.dc.html']=dict(x=i*482,y=0,w=402,h=874,title=FILES[p]['title'],page='giro2',is_interactive=True,radius=50)
idx['order']=list(boards)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
print({p:len(s) for p,s in G.items()})