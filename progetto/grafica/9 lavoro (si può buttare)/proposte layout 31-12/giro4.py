exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/giro3.py').read())
import colorsys
from html import escape
def tinta(k):
    r,g,b=[int(R[k]['h'][i:i+2],16)/255 for i in(1,3,5)];h,l,s=colorsys.rgb_to_hls(r,g,b);c=max(r,g,b)-min(r,g,b)
    return (1,0,-l) if c<.09 else (0,-int(((h*360-62)%360)/15),-l)
tutte=sorted(R,key=tinta)
def pag(x):
    try: return 'pag. %d'%float(x)
    except ValueError: return 'pag. '+str(x)
def dati(k):
    r=R[k];a,_,u=k.rpartition(' ');t=sum(d for _,d in r['d'])
    if not a: a,u=k,''
    return dict(c=a.replace('Pantone ',''),u=u,n=nome(r),h=r['h'],f=fg(r['h']),m=' · '.join(x for x in (pag(r['p']) if r['p'] else '',r['k']) if x),d=[[i,iname(i),round(d/t,6)] for i,d in r['d']])
D4=[dati(k) for k in tutte];N4=len(tutte)
def carte(W):
    o=''
    for i,k in enumerate(tutte):
        r=R[k];f=fg(r['h']);H=80 if W==5 else 196;t=23 if W==5 else 18;dx=70 if W==7 else 22
        ink='<span class="ink" style="position: absolute; left: 22px; right: 22px; bottom: 18px; opacity: 0; display: flex; gap: '+('14px' if len(r['d'])<6 else '10px')+'; white-space: nowrap; font-size: 15px; line-height: 1.25; font-weight: 700">'+''.join(f'<span>{x}</span>' for x,_ in r['d'])+'</span>' if W==4 else ''
        o+=f'<button type="button" class="k" data-s="{escape(k.lower())} {escape(nome(r).lower())}" style="position: absolute; left: 0; right: 0; top: 0; width: 100%; text-align: left; border: 0; {FF}; height: {H}px; border-radius: var(--fuori); box-sizing: border-box; padding: 0; background: {r["h"]}; color: {f}; box-shadow: 0 -8px 14px -8px rgba(20,20,20,.22); transform-origin: 50% {"50%" if W==5 else "0"}"><span style="position: absolute; left: 22px; top: {t}px; line-height: 34px; display: block">{cod(k,34,f)}</span><span style="position: absolute; right: {dx}px; top: {t}px; line-height: 34px; font-size: 15px">{nome(r)}</span>{ink}</button>'
    return o
a=corpo.index('<main data-x="main"');b=corpo.index('</main>',a)+7
BLU='#0088FF'
def icona(n,pieno):
    if not pieno: return ic(n,24)
    d={'flask':'<path d="M9 4h6M10 4v6l-5 8.5c-.6 1 .1 1.5 1 1.5h12c.9 0 1.6-.5 1-1.5L14 10V4z" fill="currentColor"/>',
       'pal':'<path d="M12 4a8 8 0 1 0 0 16c1.5 0 1.8-1 1.3-2-.6-1.3.2-2.5 1.7-2.5H17a3 3 0 0 0 3-3.2C20 7.5 16.5 4 12 4z" fill="currentColor"/><g stroke="#EAEAEA" fill="#EAEAEA"><circle cx="8.500" cy="11" r=".4"/><circle cx="12" cy="8.500" r=".4"/><circle cx="15.500" cy="10.500" r=".4"/></g>',
       'box':'<path d="m12 3.500 7.500 4.200v8.600L12 20.500l-7.500-4.200V7.700z" fill="currentColor"/><path d="M5.500 8.300 12 12l6.500-3.700M12 12v7.400" stroke="#EAEAEA" stroke-width="1.700"/>'}[n]
    return f'<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display: block">{d}</svg>'
DOCK=f'<nav data-x="dock" aria-label="Pagine" style="position: relative; flex: 1 1 0; height: 68px; border-radius: var(--pill); padding: 6px; box-sizing: border-box; background: rgba(255,255,255,.9); -webkit-backdrop-filter: blur(16px) saturate(1.1); backdrop-filter: blur(16px) saturate(1.1); box-shadow: 0 0 0 1px rgba(20,20,20,.07), 0 8px 24px rgba(20,20,20,.12), 0 1px 3px rgba(20,20,20,.08); display: flex; gap: 2px; touch-action: none; user-select: none; -webkit-user-select: none; cursor: grab"><div data-x="blob" aria-hidden="true" style="position: absolute; left: 6px; top: 6px; width: calc((100% - 16px) / 3); height: 56px; border-radius: var(--pill); background: #EAEAEA"></div>'+''.join(f'<button type="button" class="voce" aria-label="{l}" style="position: relative; flex: 1 1 0; height: 56px; border: 0; padding: 0; background: transparent; {FF}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; font-size: 13px; line-height: 1; font-weight: 700; color: {INKC}; cursor: inherit; touch-action: none"><span class="gi" style="position: relative; width: 24px; height: 24px; transition: transform .46s cubic-bezier(.34,1.5,.5,1)"><span class="vu" style="position: absolute; inset: 0">{icona(i,False)}</span><span class="pi" style="position: absolute; inset: 0; opacity: 0">{icona(i,True)}</span></span>{l}</button>' for i,l in (('flask','Ricette'),('pal','Palette'),('box','Magazzino')))+'</nav>'
JDOCK=r"""    { const voci = [...R.querySelectorAll('.voce')], B = X.blob.style, MOLLA = 'cubic-bezier(.34,1.4,.5,1)'; let qui = 0, g = null, relax = 0;
      const lista = () => voci.map((e) => ({ l: e.offsetLeft, w: e.offsetWidth }));
      const luce = (n) => voci.forEach((e, i) => { const si = i === n; e.style.color = si ? '@BLU@' : '#141414'; e.querySelector('.gi').style.transform = si ? 'rotate(-10deg) scale(1.12)' : 'none'; e.querySelector('.vu').style.opacity = si ? 0 : 1; e.querySelector('.pi').style.opacity = si ? 1 : 0; if (i === qui) e.setAttribute('aria-current', 'page'); else e.removeAttribute('aria-current'); });
      const posto = () => { const a = lista()[qui]; B.transition = calmo.matches ? 'none' : 'left .44s ' + MOLLA; B.left = a.l + 'px'; B.transform = ''; luce(qui); };
      const sotto = (x) => { const a = lista(); let m = 0, d = 1e9; a.forEach((q, i) => { const z = Math.abs(x - q.l - q.w / 2); if (z < d) { d = z; m = i; } }); return m; };
      const forma = (vx) => { const s = calmo.matches ? 0 : Math.min(.42, Math.abs(vx) * .14), k2 = calmo.matches ? 0 : cl(-vx * 2.4, -9, 9); B.transform = 'scaleX(' + (1 + s) + ') scaleY(' + (1 - s * .55) + ') skewX(' + k2 + 'deg)'; };
      const xd = (e) => (e.clientX - X.dock.getBoundingClientRect().left) / k();
      X.dock.addEventListener('pointerdown', (e) => { const a = lista()[qui]; g = { x0: xd(e), x: xd(e), t: performance.now(), via: false, l: a.l, w: a.w }; try { X.dock.setPointerCapture(e.pointerId); } catch (_) {} });
      X.dock.addEventListener('pointermove', (e) => { if (!g) return; const x = xd(e), t = performance.now(), vx = (x - g.x) / Math.max(1, t - g.t); g.x = x; g.t = t; if (Math.abs(x - g.x0) > 5) g.via = true; if (!g.via) return;
        B.animation = 'none'; B.transition = 'none'; B.left = cl(g.l + x - g.x0, 6, X.dock.offsetWidth - g.w - 6) + 'px'; forma(vx); luce(sotto(x)); clearTimeout(relax); relax = setTimeout(() => { B.transition = 'transform .3s ' + MOLLA; forma(0); }, 70); });
      const su3 = (e) => { if (!g) return; const via = g.via; clearTimeout(relax); if (e.type === 'pointerup') { const n = sotto(xd(e)); if (n === qui && !via) X.main.scrollTo({ top: 0, behavior: calmo.matches ? 'auto' : 'smooth' }); qui = n; } g = null; posto(); if (via && !calmo.matches) { B.animation = 'none'; X.blob.offsetWidth; B.animation = 'blobLand .52s cubic-bezier(.3,1.2,.5,1) both'; } };
      X.dock.addEventListener('pointerup', su3); X.dock.addEventListener('pointercancel', su3);
      voci.forEach((e, i) => e.addEventListener('keydown', (q) => { if (q.key === 'Enter' || q.key === ' ') { q.preventDefault(); qui = i; posto(); } const d = { ArrowRight: 1, ArrowLeft: -1 }[q.key]; if (d) { q.preventDefault(); qui = (qui + d + 3) % 3; posto(); voci[qui].focus(); } }));
      posto(); }
""".replace('@BLU@',BLU)
CSS4='@keyframes blobLand{0%{transform:scaleX(1.14) scaleY(.9)}42%{transform:scaleX(.95) scaleY(1.06)}72%{transform:scaleX(1.02) scaleY(.985)}100%{transform:none}}\n'
AUTO=LENTO.replace('data-x="lento"','data-x="auto"').replace('Al rallentatore','Scorri da sola')
def corpo4(W):
    persp='; perspective: 1000px; perspective-origin: 50% 300px' if W==5 else ''
    snap='; scroll-snap-type: y mandatory' if W in(4,5) else ''
    m=f'<main data-x="main" class="s" style="position: absolute; left: 0; right: 0; top: 174px; bottom: 0; overflow-y: auto; overflow-x: hidden; box-sizing: border-box{snap}"><div data-x="alto" style="position: relative"><div data-x="strato" style="position: sticky; top: 4px; height: 0; margin: 0 {70 if W==8 else 16}px 0 16px{persp}">{carte(W)}</div><div data-x="soste"></div><p data-x="zero" style="display: none; position: absolute; left: 22px; top: 24px; margin: 0; font-size: 17px">Nessuna ricetta con questo codice o nome.</p></div></main>'
    if W in(7,8): m+=f'<div data-x="ind" role="slider" tabindex="0" aria-label="Vai al colore" aria-valuemin="1" aria-valuemax="{N4}" aria-valuenow="1" style="position: absolute; right: {16 if W==8 else 22}px; top: {178 if W==8 else 204}px; width: 44px; height: {592 if W==8 else 560}px; z-index: 6; touch-action: none; cursor: grab; border-radius: var(--pill); background: {SU}; box-shadow: var(--rilievo); padding: 8px; box-sizing: border-box"><div style="position: relative; height: 100%; border-radius: var(--pill); overflow: hidden; display: flex; flex-direction: column">'+''.join(f'<span style="flex: 1 1 0; background: {R[k]["h"]}"></span>' for k in tutte)+f'</div><div data-x="pom" aria-hidden="true" style="position: absolute; left: 4px; right: 4px; top: 0; height: 20px; border-radius: var(--pill); border: 3px solid {SU}; box-shadow: 0 0 0 1.5px {INKC}; box-sizing: border-box"></div><div data-x="bolla" aria-hidden="true" style="position: absolute; right: 56px; top: 0; height: 56px; border-radius: var(--pill); padding: 0 22px; background: {INKC}; color: #FFFFFF; font-size: 30px; line-height: 56px; font-weight: 700; letter-spacing: -0.02em; white-space: nowrap; pointer-events: none; opacity: 0; transition: opacity .16s"></div></div>'
    c=corpo[:a]+m+corpo[b:]+AUTO;i=c.index('<nav style');j=c.index('</nav>',i)+6
    return (c[:i]+DOCK+c[j:]).replace(AC,BLU)
J4=J.replace(AC,BLU)
def r4(x,y):
    global J4
    assert J4.count(x)==1,(J4.count(x),x); J4=J4.replace(x,y)
CART4=r'''    const CT = @CT@, ex = cards.map(() => ({ x: 0, r: 0, vx: 0, vr: 0, s: 0 })), dito = { giu: false, x: 201, y: 520, x0: 201, forza: 0, fino: 0 };
    let rafC = 0, tC = 0, syC = 0, vC = 0;
    const caso = (j, s, q) => { const z = Math.sin(j * 127.1 + s * 311.7 + q * 74.7) * 43758.5453; return (z - Math.floor(z)) * 2 - 1; };
    const riposo = (j) => CT === 2 ? { x: caso(j, ex[j].s, 1) * 4, r: caso(j, ex[j].s, 2) * .7 } : { x: 0, r: 0 };
    const storto = (j, q) => { const e = ex[j]; return CT && q > .001 && (Math.abs(e.x) > .02 || Math.abs(e.r) > .004) ? { x: 'translateX(' + e.x * q + 'px) ', r: ' rotate(' + e.r * q + 'deg)' } : { x: '', r: '' }; };
    const mossa = (t) => {
      const dt = Math.min(.034, Math.max(.001, (t - tC) / 1000)); const v = (sy - syC) / (dt * 1000); syC = sy; tC = t; vC += (v - vC) * Math.min(1, dt * 14);
      const attivo = dito.giu || t < dito.fino; dito.forza += ((attivo ? 1 : 0) - dito.forza) * Math.min(1, dt * (attivo ? 16 : 7));
      const leva = cl((dito.x - 201) / 150, -1, 1), S = CT === 2 ? 120 : 84, spinta = cl((dito.x - dito.x0) * .5, -24, 24) + leva * cl(Math.abs(vC) * 7, 0, 10), gira = -leva * cl(vC * 2.6, -4.2, 4.2);
      const viste = []; base.forEach((b, j) => { if (b && b.o) viste.push(j); });
      const cy = (j) => LT + base[j].y + 44; let vicina = -1, dm = 1e9; viste.forEach((j, n) => { const d = Math.abs(cy(j) - dito.y); if (d < dm) { dm = d; vicina = n; } });
      const meta2 = viste.map((j) => { const z = riposo(j), d = (cy(j) - dito.y) / S, w = dito.forza * Math.exp(-d * d / 2), f = cl(Math.abs(vC) * 4, 0, 5); if (w > .35 && Math.abs(vC) > .25) ex[j].mosso = true; return { x: z.x + w * (spinta + caso(j, 0, 3) * f), r: z.r + w * (gira + caso(j, 0, 4) * f * .16) }; });
      if (CT === 3 && vicina >= 0) { const q = dito.forza; meta2[vicina] = { x: q * spinta * 1.5, r: q * gira * .8 }; for (let n = vicina - 1; n >= 0; n--) { const u = ex[viste[n + 1]]; meta2[n] = { x: u.x * .86, r: u.r * .8 }; } for (let n = vicina + 1; n < viste.length; n++) { const u = ex[viste[n - 1]]; meta2[n] = { x: u.x * .86, r: u.r * .8 }; } }
      let vivo = attivo || dito.forza > .01 || Math.abs(vC) > .01;
      const K = CT === 3 ? 260 : 210, C = CT === 3 ? 19 : 21, N = Math.ceil(dt / .005);
      viste.forEach((j, n) => { const e = ex[j], m = meta2[n]; for (let q = 0; q < N; q++) { const h = dt / N; e.vx += (K * (m.x - e.x) - C * e.vx) * h; e.x += e.vx * h; e.vr += (K * (m.r - e.r) - C * e.vr) * h; e.r += e.vr * h; } if (Math.abs(m.x - e.x) + Math.abs(e.vx) * .1 > .03 || Math.abs(m.r - e.r) > .01) vivo = true; });
      if (CT === 2 && !attivo) ex.forEach((e) => { if (e.mosso) { e.mosso = false; e.s++; vivo = true; } });
      ex.forEach((e, j) => { if (!base[j] || !base[j].o) { const z = riposo(j); e.x = z.x; e.r = z.r; e.vx = e.vr = 0; } });
      if (cur < 0) mostra();
      if (vivo) rafC = requestAnimationFrame(mossa); else rafC = 0;
    };
    const sveglia = () => { if (!CT || calmo.matches || rafC) return; tC = performance.now() - 16; syC = sy; rafC = requestAnimationFrame(mossa); };
    if (CT) {
      const la = (e) => { const r = R.getBoundingClientRect(); dito.x = (e.clientX - r.left) / k(); dito.y = (e.clientY - r.top) / k(); };
      const giu4 = (e) => { la(e); dito.x0 = dito.x; dito.giu = true; sveglia(); };
      X.main.addEventListener('touchstart', (e) => giu4(e.touches[0]), { passive: true });
      X.main.addEventListener('touchmove', (e) => { la(e.touches[0]); sveglia(); }, { passive: true });
      ['touchend', 'touchcancel'].forEach((n) => X.main.addEventListener(n, () => { dito.giu = false; sveglia(); }, { passive: true }));
      X.main.addEventListener('wheel', (e) => { la(e); dito.x0 = dito.x; dito.fino = performance.now() + 140; sveglia(); }, { passive: true });
      let tr = null, inerzia = 0;
      X.main.addEventListener('pointerdown', (e) => { cancelAnimationFrame(inerzia); if (e.pointerType !== 'mouse' || e.button) return; giu4(e); tr = { y: e.clientY, s: X.main.scrollTop, via: false, v: 0, uy: e.clientY, ut: performance.now() }; });
      X.main.addEventListener('pointermove', (e) => { if (!tr) return; la(e); const dy = (e.clientY - tr.y) / k(); if (!tr.via && Math.hypot(dy, dito.x - dito.x0) > 6) { tr.via = true; X.main.setPointerCapture(e.pointerId); } const t = performance.now(); tr.v = .7 * tr.v + .3 * (tr.uy - e.clientY) / k() / Math.max(1, t - tr.ut); tr.uy = e.clientY; tr.ut = t; if (tr.via) X.main.scrollTop = tr.s - dy; sveglia(); });
      const su5 = () => { if (!tr) return; let v = performance.now() - tr.ut > 80 ? 0 : tr.v, u = performance.now(); tr = null; dito.giu = false; sveglia(); let p5 = X.main.scrollTop; const sc = (t) => { const d = t - u; u = t; p5 += v * d; v *= Math.pow(.997, d); X.main.scrollTop = p5; if (Math.abs(v) > .02) inerzia = requestAnimationFrame(sc); }; if (Math.abs(v) > .05) inerzia = requestAnimationFrame(sc); };
      X.main.addEventListener('pointerup', su5); X.main.addEventListener('pointercancel', su5);
      ex.forEach((e, j) => { const z = riposo(j); e.x = z.x; e.r = z.r; });
    }
    '''
MOTO=r'''const W = @W@, LT = 178, P = 88, FONDO = 606;
    let vis = [], base = [], sy = 0, stretto = 1, rapido = 0, rafS = 0, syP = 0, tP = 0, blocco = false, giro = 0;
    const S6 = W === 6 || W === 8, TUTTA = X.ind ? X.ind.clientHeight - 36 : 0, PASSO = { 1: 88, 2: 88, 3: 64, 4: 130, 5: 84, 6: 88, 7: 88, 8: 88 }[W], hh = (z) => z / Math.sqrt(1 + z * z);
    const mazzetto = (n, T) => ({ y: T - 8 * n, s: 1 - .045 * n, o: cl(3.6 - n) });
    const dove = (n, L) => {
      const u = n * P - sy, F = Math.max(0, sy) / PASSO, x = n - F;
      if (W === 1) return { y: sy < 0 ? u : Math.max(0, u), s: 1, o: u < -P ? 0 : 1 };
      if (W === 2 || W === 7) { const T = 22 * cl(sy / P); return u >= 0 ? { y: T + u, s: 1, o: 1 } : mazzetto(-u / P, T); }
      if (W === 3) { const c = Math.max(Math.min(215, F * 72), 410 - (L - 1 - F) * 45), sopra = Math.max(1, c), sotto = Math.max(120, FONDO + 6 - c), q = 150;
        return { y: x < 0 ? c - sopra * hh(-x * q / sopra) : c + sotto * hh(x * q / sotto), s: 1, o: x > 0 ? (x < 7 ? 1 : 0) : cl(6.5 + x) }; }
      if (W === 4) { const T = 22 * cl(F); if (x <= 0) return { ...mazzetto(-x, T), ink: cl(1 + x * 3) }; return { y: T + (x < 1 ? x * 208 : 208 + (x - 1) * 76), s: 1, o: 1, ink: cl(1 - x * 2.5) }; }
      if (W === 5) { const t = x * 16.5, a = t * Math.PI / 180, r = 296; if (Math.abs(t) > 84) return { y: 0, s: 1, o: 0 }; return { y: 262 + r * Math.sin(a), s: 1, o: cl((86 - Math.abs(t)) / 26), rx: -t, tz: r * (Math.cos(a) - 1) }; }
      const c = cl(sy, 0, 300), w = c + (u - c) * stretto, T = 22 * cl(sy / P); return w >= 0 ? { y: T + w, s: 1, o: 1 } : mazzetto(-w / (P * stretto), T);
    };
    '''+CART4+r'''const mostra = () => cards.forEach((e, j) => { const b = base[j], Z = e.style; if (!b || !b.o) { if (Z.visibility !== 'hidden') Z.visibility = 'hidden'; return; }
      Z.visibility = ''; Z.opacity = b.o; if (W === 5) Z.height = '80px'; if (W === 8) Z.width = '100%'; const q4 = storto(j, 1); Z.transform = q4.x + 'translate3d(0,' + b.y + 'px,' + (b.tz || 0) + 'px)' + q4.r + (b.rx ? ' rotateX(' + b.rx + 'deg)' : '') + (b.s !== 1 ? ' scale(' + b.s + ')' : ''); if (W === 4) e.lastElementChild.style.opacity = b.ink || 0; if (S6) { const su6 = 'translateY(' + -15 * cl((1 - stretto) / .56) + 'px)'; e.children[0].style.transform = e.children[1].style.transform = su6; } });
    const posa = () => {
      const L = vis.length; base = [];
      vis.forEach((j, n) => { const b = dove(n, L); if (b.y > 700) b.o = 0; base[j] = b; });
      if (cur < 0) mostra();
      if (X.pom) { const n = cl(Math.round(sy / P), 0, L - 1); X.pom.style.top = 8 + (vis[n] || 0) / (cards.length - 1) * TUTTA + 'px'; X.ind.setAttribute('aria-valuenow', n + 1); }
    };
    const misura = () => { vis = cards.map((e, j) => j).filter((j) => cards[j].style.display !== 'none'); const L = vis.length;
      const max = Math.max(0, W === 3 || W === 4 || W === 5 ? (L - 1) * PASSO : L * P + 108 + 22 - FONDO); X.alto.style.height = max + X.main.clientHeight + 'px';
      if (W === 4 || W === 5) X.soste.innerHTML = vis.map((_, n) => '<i style="position:absolute;left:0;width:1px;height:' + PASSO + 'px;top:' + n * PASSO + 'px;scroll-snap-align:start"></i>').join(''); };
    const corsa = (t) => { const dt = Math.max(1, t - tP), vv = Math.abs(sy - syP) / dt; syP = sy; tP = t; rapido += (vv - rapido) * Math.min(1, dt / 90); const m = calmo.matches ? 1 : 1 - .56 * cl((rapido - .5) / 2.6); stretto += (m - stretto) * Math.min(1, dt / 110); posa(); if (Math.abs(1 - stretto) > .002 || rapido > .004) rafS = requestAnimationFrame(corsa); else { stretto = 1; rafS = 0; posa(); } };
    const fermaGiro = () => { if (!giro) return; cancelAnimationFrame(giro); giro = 0; if (CT) { dito.giu = false; X.punta.style.opacity = 0; } X.main.style.scrollSnapType = W === 4 || W === 5 ? 'y mandatory' : ''; X.auto.setAttribute('aria-pressed', false); txt(X.auto, 'Scorri da sola'); };
    const TAPPE = [[0, 0], [5, 6], [6.2, 6], [8.6, 46], [9.8, 46], [13, 58], [14, 58], [16.5, 10], [17.5, 10]];
    const colpi = () => { X.auto.setAttribute('aria-pressed', true); txt(X.auto, 'Ferma'); const C5 = [[310, 285, 640, 340], [300, 322, 650, 300], [318, 280, 640, 280], [95, 120, 650, 330], [80, 70, 330, 640], [305, 270, 640, 330]]; let n = 0, t0 = performance.now(), s0 = X.main.scrollTop, fase = 0;
      const va = (t) => { const q = (t - t0) / 1000, c5 = C5[n]; if (!c5) return fermaGiro(); const D5 = .62, dir = c5[2] - c5[3];
        if (q < D5) { const z = q / D5, e = z * z * (3 - 2 * z) * .55 + z * .45; if (!fase) { fase = 1; dito.x0 = c5[0]; dito.giu = true; X.punta.style.opacity = 1; } dito.x = mix(c5[0], c5[1], e); dito.y = mix(c5[2], c5[3], e); X.punta.style.transform = 'translate(' + (dito.x - 24) + 'px,' + (dito.y - 24) + 'px)'; X.main.scrollTop = s0 + dir * e; }
        else if (q < 1.75) { if (fase === 1) { fase = 2; dito.giu = false; X.punta.style.opacity = 0; } X.main.scrollTop = s0 + dir + dir * .75 * (1 - Math.exp(-(q - D5) * 3.6)); }
        else { n++; t0 = t; s0 = X.main.scrollTop; fase = 0; }
        sveglia(); giro = requestAnimationFrame(va); }; giro = requestAnimationFrame(va); };
    const avvia = () => { if (cur >= 0) return; if (giro) return fermaGiro(); if (CT) return colpi(); const t0 = performance.now(), n0 = Math.min(10, sy / PASSO); X.main.style.scrollSnapType = 'none'; X.auto.setAttribute('aria-pressed', true); txt(X.auto, 'Ferma');
      const va = (t) => { const s = (t - t0) / 1000; let i = TAPPE.findIndex((q) => q[0] > s); if (i < 0) return fermaGiro(); if (i < 1) i = 1; const [a0, b0] = TAPPE[i - 1], [a1, b1] = TAPPE[i], z = cl((s - a0) / (a1 - a0)), e = z < .5 ? 2 * z * z : 1 - 2 * (1 - z) * (1 - z), da0 = i === 1 ? n0 : b0; X.main.scrollTop = mix(da0, i === 1 ? Math.max(b1, n0 + 5) : i === 2 ? Math.max(b1, n0 + 5) : b1, e) * PASSO; giro = requestAnimationFrame(va); };
      giro = requestAnimationFrame(va); };
    X.auto.addEventListener('click', avvia);
    ['wheel', 'touchstart', 'pointerdown'].forEach((n) => X.main.addEventListener(n, fermaGiro, { passive: true }));
    X.main.addEventListener('scroll', () => { const eraSy = sy; sy = X.main.scrollTop; if (dito.giu || performance.now() < dito.fino + 900) sveglia(); if (S6 && !rafS && !blocco) { syP = eraSy; tP = performance.now() - 16; rafS = requestAnimationFrame(corsa); } if (!S6 || !rafS) posa(); }, { passive: true });
    '''
i=J4.index('const V = @V@, ease');J4=J4[:i]+MOTO+J4[i:]
i=J4.index("cards.forEach((e, j) => { const n = j - cur, Z = e.style;");j=J4.index("const u = V === 2 ? t : due ? t : c;")
J4=J4[:i]+r'''if (X.ind) { X.ind.style.opacity = cur < 0 ? 1 : cl(1 - t * 2.4); X.ind.style.pointerEvents = cur < 0 ? 'auto' : 'none'; }
      if (cur < 0) mostra(); else cards.forEach((e, j) => { const z = base[j], Z = e.style;
        if (!z || !z.o) { Z.visibility = 'hidden'; return; }
        const sc = mix(z.s, 1, t), gira = z.rx ? ' rotateX(' + z.rx * (1 - t) + 'deg)' : '', prof = (z.tz || 0) * (1 - t);
        Z.opacity = mix(z.o, 1, cl(t * 5)); if (W === 5) Z.height = mix(80, 196, t) + 'px'; if (W === 8) Z.width = 'calc(100% + ' + 54 * t + 'px)'; if (W === 4) e.lastElementChild.style.opacity = cl((z.ink || 0) * (1 - t * 2));
        let y;
        if (j === cur) { if (!prima) { Z.visibility = 'hidden'; return; } y = mix(z.y, 190 - LT, a); }
        else y = mix(z.y, 752 - LT + cl(ordine[j], 0, 7) * 11, t) + 190 * ease(c);
        const q4 = storto(j, 1 - t); Z.visibility = ''; Z.transform = q4.x + 'translate3d(0,' + y + 'px,' + prof + 'px)' + q4.r + gira + (sc !== 1 ? ' scale(' + sc + ')' : ''); });
      '''+J4[j:]
r4("let pos = [], primoVis","let ordine = [], pos = [], primoVis")
i=J4.index("const q = k(), r0 = R.getBoundingClientRect(), r = cards[i]");j=J4.index("cur = i; su = 118;")
J4=J4[:i]+"if (!base[i] || !base[i].o) return; fermaGiro(); if (rafS) { cancelAnimationFrame(rafS); rafS = 0; stretto = 1; rapido = 0; posa(); } X.main.scrollTo({ top: X.main.scrollTop }); { let n = 0; ordine = []; cards.forEach((e, j) => { if (base[j] && base[j].o && j !== i) ordine[j] = n++; }); } da = { y: LT + base[i].y, h: 196, sotto: 0 }; "+J4[j:]
i=J4.index(" pos = cards.map((e) => (e.getB");j=J4.index("scegli(0); riempi(i);");J4=J4[:i]+" "+J4[j:]
i=J4.index("let primo = true; cards.forEach(");j=J4.index("X.main.scrollTop = 0; });",i)
J4=J4[:i]+"fermaGiro(); cards.forEach((e) => { e.style.display = e.dataset.s.includes(q) ? 'block' : 'none'; }); misura(); X.zero.style.display = vis.length ? 'none' : 'block'; sy = 0; posa(); "+J4[j:]
r4("pannello(false);\n    if (START","misura(); pannello(false); posa();\n    if (X.ind) { let giu = false; const va = (e) => { const r = X.ind.getBoundingClientRect(), f = cl((e.clientY - r.top - 8 * k()) / (r.height - 16 * k())); fermaGiro(); const n = Math.round(f * (vis.length - 1)), d = D[vis[n]]; if (!d) return; blocco = true; if (rafS) { cancelAnimationFrame(rafS); rafS = 0; } stretto = 1; rapido = 0; X.main.scrollTop = n * P; X.bolla.textContent = d.c + ' ' + d.u; X.bolla.style.top = cl((e.clientY - r.top) / k() - 28, 0, TUTTA - 20) + 'px'; X.bolla.style.opacity = 1; }; X.ind.addEventListener('pointerdown', (e) => { giu = true; X.ind.setPointerCapture(e.pointerId); va(e); }); X.ind.addEventListener('pointermove', (e) => { if (giu) va(e); }); ['pointerup', 'pointercancel'].forEach((n) => X.ind.addEventListener(n, () => { giu = false; blocco = false; X.bolla.style.opacity = 0; })); X.ind.addEventListener('keydown', (e) => { const d = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); X.main.scrollTop += d * P; } }); }\n    { const via = () => { X.main.scrollTop = 10 * PASSO; sy = X.main.scrollTop; posa(); }; via(); requestAnimationFrame(via); }\n    JJDOCK    R._prova = { ex, ditoA: (o) => { Object.assign(dito, o); sveglia(); }, vai: (n) => { X.main.scrollTop = n * PASSO; sy = X.main.scrollTop; posa(); }, stringi: (q) => { cancelAnimationFrame(rafS); blocco = true; stretto = q; posa(); }, stato: () => ({ sy, L: vis.length, cur, base }) };\n    if (START")
J4=J4.replace('JJDOCK',JDOCK)
PUNTA='<div data-x="punta" aria-hidden="true" style="position: absolute; left: 0; top: 0; width: 48px; height: 48px; border-radius: var(--pill); background: rgba(20,20,20,.28); box-shadow: 0 0 0 2px rgba(255,255,255,.75); z-index: 24; opacity: 0; pointer-events: none; transition: opacity .16s"></div>'
MODI={1:('Come ora','Ogni card si ferma in cima e la prossima la copre.'),2:('Mazzetto in cima','Le card passate restano in un mazzetto: se ne vedono i bordi.'),3:('Fisarmonica','Al centro le card si allargano, sopra e sotto si stringono.'),4:('Una in primo piano','Si ferma su una card per volta, intera, con i suoi inchiostri.'),5:('Ruota','Gira come il timer dell’iPhone e si ferma su una card.'),6:('Più corri, più si stringono','Scorrendo veloce si vedono più colori insieme.'),7:('Indice dei colori','Una striscia a destra: ci scorri il dito e salti al colore.'),8:('6 e 7 insieme','')}
def pagina4(p,tt,W,CT=0):
    js=J4.replace('@DATI@',json.dumps(D4,ensure_ascii=False,separators=(',',':'))).replace('@START@','lista').replace('@V@','2').replace('@OMBRA@','B').replace('@IND@','0').replace('@W@',str(W)).replace('@CT@',str(CT))
    assert not re.search(r'@[A-Z]+@',js)
    tav(p,tt,corpo4(W)+(PUNTA if CT else ''),js)
    s=FILES[p]['src'].replace('</style>',CSS4+CSS2+'\n</style>',1).replace('<div style="width: 402px; height: 874px;','<div ref="{{root}}" style="width: 402px; height: 874px;',1)
    open(B+'tela/project/'+p+'.dc.html','w').write(s)
    cls=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    loc=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:'<script>class DCLogic{constructor(){this.props={};this.state={}}}\n'+cls+'\nconst co=new Component();co.root.current=document.querySelector("[ref]");co.componentDidMount()</script>',s,flags=re.S)
    loc=loc.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+'tela/vista/'+p+'.dc.html','w').write(loc)
for W,(t_,d_) in MODI.items():
    pagina4(f'G4-scorri{W}',f'{W} · {t_}',W)
    bd[f'G4-scorri{W}.dc.html']=dict(x=(W-1)*482,y=0,w=402,h=874,title=f'{W} · {t_}'+(': si stringe in corsa, striscia a lato' if W==8 else ''),page='scorri',is_interactive=True,radius=50)
for n,(t_,m_) in enumerate((('Sotto il dito',2),('Mazzo vissuto',2),('A onda',2),('Mazzo vissuto + proposta 8',8)),1):
    pagina4(f'G5-carta{n}',f'{n} · {t_}',m_,2 if n==4 else n)
    bd[f'G5-carta{n}.dc.html']=dict(x=(n-1)*482,y=0,w=402,h=874,title=f'{n} · {t_}',page='carta',is_interactive=True,radius=50)
idx['pages']=[dict(id='carta',name='Cartoncini'),dict(id='scorri',name='Scorrimento')]+idx['pages']
idx['launch']=dict(view='canvas',page='carta');idx['order']=list(bd)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
print(N4,tutte,len(FILES['G4-scorri3']['src']))
