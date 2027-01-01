exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/giro6.py').read())
import glob,urllib.parse
# --- lineette del righello: niente piu' disegno con un nome (la copia nascosta lo rubava)
TAC=re.compile(r'<svg aria-hidden="true" width="2211" height="42"[^>]*>.*?</svg>',re.S)
u_=urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="11" height="42"><rect x="3.5" width="4" height="42" rx="2" fill="#141414"/></svg>')
TACN=f'<div aria-hidden="true" data-tacche style="position: absolute; left: 165.5px; top: 28px; width: 2211px; height: 42px; background: url(data:image/svg+xml,{u_}) 0 0 / 11px 42px repeat-x"></div>'
for d_ in ('project','vista'):
    for f_ in glob.glob(B+f'tela/{d_}/G[67]-*.dc.html'):
        t_=open(f_).read();t2,n_t=TAC.subn(lambda m:TACN,t_)
        if n_t: open(f_,'w').write(t2)
c4_=corpo4
def corpo4(W):
    c,n_t=TAC.subn(lambda m:TACN,c4_(W));assert n_t==1
    assert c.count('height: 560px')==1;return c.replace('height: 560px','height: calc(100% - 314px)')
# --- progetti trovati il 28 e 30/12
pt={};exec(open('/Users/marco/Claude app/pantone-app/progetto/nomi-colori/9 lavoro (si può buttare)/progetti trovati.py').read(),pt)
IX={(d['c']+' '+d['u']).lower():i for i,d in enumerate(D6)}
PG={}
for cz_,lz_ in pt['P'].items():
    iz_=IX.get(cz_.lower().replace('pantone ',''))
    if iz_ is None: print('non trovato',cz_);continue
    for nz_,stato,_z in lz_: PG.setdefault(nz_,{})[iz_]=1 if stato=='usato' else 0
NP=list(PG);PROG=[dict(n=n,a=' · '.join(pt['PROG'][n]),c=sorted(([i,s] for i,s in PG[n].items()),key=lambda x:(-x[1],x[0]))) for n in NP]
D6=[dict(d,j=[[k,PG[n][i]] for k,n in enumerate(NP) if i in PG[n]]) for i,d in enumerate(D6)]
for d in D6: d['j'].sort(key=lambda x:-x[1])
# --- codice
J4=J6
a_=J4.index('const RETRO = @RETRO@;');b_=J4.index('const gira = () =>')
J4=J4[:a_]+r'''const el = (tag, st, tx) => { const e = document.createElement(tag); e.style.cssText = st; if (tx !== undefined) e.textContent = tx; return e; };
    const tasto5 = (st, f) => { const b = el('button', 'border:0;font-family:inherit;color:inherit;' + st); b.type = 'button'; b.className = 'p'; b.addEventListener('click', f); return b; };
    const manca = (r) => r.d.filter((x) => !SCORTE[x[0]]).map((x) => x[0]);
    const titolo = (t) => el('h2', 'margin:0;padding:20px 6px 8px;font-size:15px;line-height:1.3;font-weight:400;color:#63625D', t);
    const riempiR = () => { const r = D[cur], S = X.retro.style;
      X.blk2.style.background = r.h; X.blk2.style.color = r.f; S.boxShadow = X.hero.style.boxShadow; S.minHeight = X.hero.offsetHeight + 'px'; S.top = '0'; S.transform = 'translate3d(0,' + su + 'px,0) rotateY(180deg)';
      const q = r.d.map(([i, n, f]) => [i, n, f, SCORTE[i] || 0]), min = q.reduce((a, b) => (b[3] / b[2] < a[3] / a[2] ? b : a)), tot = min[3] / min[2], no = manca(r);
      X.r1.textContent = tot ? 'Con le scorte di oggi' : 'Oggi non si può mescolare'; X.r4.textContent = r.h.toUpperCase(); X.r2.textContent = tot ? kg(tot) : 'Manca ' + no[0]; X.r2.style.fontSize = tot ? '54px' : '44px'; X.r3.textContent = tot ? 'Finisce prima ' + min[0] : no.length > 1 ? 'e ' + no.slice(1).join(', ') : 'Da riordinare';
      X.lista.textContent = ''; X.lista.append(titolo('In magazzino'));
      q.forEach((x, n) => { const e = el('div', 'display:flex;align-items:center;gap:8px;min-height:42px;padding:0 6px;border-top:' + (n ? '1px solid rgba(20,20,20,.10)' : '0')); e.append(el('div', 'font-size:18px;font-weight:700;white-space:nowrap', x[0]), el('div', 'flex:1 1 0;min-width:0;font-size:15px;color:#63625D;white-space:nowrap;overflow:hidden;text-overflow:ellipsis', x[1]), x[3] ? el('div', 'font-size:20px;font-weight:700;white-space:nowrap', kg(x[3])) : segno('Manca', true)); X.lista.append(e); });
      X.lista.append(titolo('I più simili')); const f5 = el('div', 'display:flex;gap:8px');
      r.v.forEach((j) => { const z = D[j], b = tasto5('flex:1 1 0;min-width:0;height:72px;border-radius:var(--dentro);padding:0 14px 12px;display:flex;align-items:flex-end;font-size:18px;font-weight:700;white-space:nowrap;letter-spacing:-.01em;background:' + z.h + ';color:' + z.f, () => { if (rafG) return; passaA(j); giraA(Math.round(ang / 360) * 360); }); b.classList.add('carta'); b.textContent = z.c.length > 6 ? z.c.replace('Reflex ', 'Refl. ') : z.c + ' ' + z.u; b.setAttribute('aria-label', 'Apri ' + z.c + ' ' + z.u); f5.append(b); }); X.lista.append(f5);
      X.lista.append(titolo('Progetti')); const f6 = el('div', 'display:flex;flex-wrap:wrap;gap:8px');
      r.j.forEach(([n, ok]) => { const b = tasto5('height:44px;border-radius:var(--pill);padding:0 14px;font-size:15px;font-weight:700;background:rgba(20,20,20,.07);max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis', () => apriP(n)); b.textContent = PROG[n].n + (ok ? '' : ' ?'); b.setAttribute('aria-label', PROG[n].n + (ok ? '' : ', da confermare')); f6.append(b); });
      if (!r.j.length) f6.append(el('div', 'padding:0 6px 10px;font-size:16px', 'Ancora nessuno segnato')); X.lista.append(f6); X.cubo.style.minHeight = X.retro.offsetHeight + 'px'; };
    // pagina di un progetto
    const apriP = (n) => { const Q = PROG[n], ferme = Q.c.filter(([j]) => manca(D[j]).length).length; X.pn.textContent = Q.n; X.pa.textContent = Q.a; X.ps.textContent = Q.c.length + (Q.c.length === 1 ? ' colore' : ' colori') + (ferme ? ' · ' + ferme + (ferme === 1 ? ' oggi non si può mescolare' : ' oggi non si possono mescolare') : ''); X.pl.textContent = '';
      [[1, ''], [0, 'Da confermare']].forEach(([ok, t]) => { const l = Q.c.filter((x) => x[1] === ok); if (!l.length) return; if (t) X.pl.append(titolo(t)); const z = el('div', 'display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px');
        l.forEach(([j]) => { const r = D[j], no = manca(r), b = tasto5('position:relative;height:128px;border-radius:var(--dentro);padding:14px 16px;text-align:left;display:flex;flex-direction:column;align-items:flex-start;background:' + r.h + ';color:' + r.f, () => { ang = angM = angV = 0; faccia(); if (j !== cur) passaA(j); chiudiP(); }); b.classList.add('carta'); b.append(el('span', 'font-size:' + (r.c.length > 6 ? 21 : 26) + 'px;line-height:1.1;font-weight:700;letter-spacing:-.02em;white-space:nowrap', r.c + ' ' + r.u), el('span', 'font-size:14px;line-height:1.35', r.n)); if (no.length) { const s = segno('Manca ' + no[0], true); s.style.marginTop = 'auto'; s.style.background = '#FFFFFF'; b.append(s); } z.append(b); }); X.pl.append(z); });
      X.prog.scrollTop = 0; X.prog.inert = false; X.prog.style.visibility = 'visible'; X.prog.style.transform = 'none'; X.pb.focus({ preventScroll: true }); };
    const chiudiP = () => { X.prog.inert = true; X.prog.style.transform = 'translateX(102%)'; setTimeout(() => { if (X.prog.inert) X.prog.style.visibility = 'hidden'; }, 460); };
    X.pb.addEventListener('click', chiudiP);
    // passare a un'altra ricetta senza richiudere il mazzo
    const passaA = (j) => { if (cards[j].style.display === 'none') { inp.value = ''; cards.forEach((e) => { e.style.display = 'block'; }); X.zero.style.display = 'none'; misura(); }
      const n = vis.indexOf(j); X.main.scrollTop = W === 4 ? n * PASSO : Math.max(0, n * P - P); sy = X.main.scrollTop; posa(); ordine = []; { let m = 0; cards.forEach((e, i) => { if (base[i] && base[i].o && i !== j) ordine[i] = m++; }); }
      if (CL) { CL.e.remove(); CL = null; } cur = j; da = { y: LT + base[j].y, h: 196, sotto: 0 }; X.wrap.scrollTop = 0; su = 118; scegli(0); riempi(j); X.hero.style.height = 'auto'; H = X.hero.offsetHeight; copia(j); disegna(); };
    '''+J4[b_:]
SG=json.dumps(SC)
r4("    const pesi = () => {","    const RETRO = 0, PROG = "+json.dumps(PROG,ensure_ascii=False,separators=(',',':'))+r''';
    const kg = (g) => (g >= 1000 ? (Math.floor(g / 100) / 10).toFixed(1).replace('.0', '').replace('.', ',') + ' kg' : Math.floor(g) + ' g');
    const segno = (t, grave) => { const e = document.createElement('span'); e.style.cssText = 'flex:none;height:24px;line-height:24px;padding:0 10px;border-radius:var(--pill);font-size:14px;font-weight:700;letter-spacing:0;white-space:nowrap;color:' + (grave ? '#B3261E' : '#7A4A00') + ';background:' + (grave ? '#FBE4E1' : '#FCEBCB'); e.textContent = t; return e; };
    righe.forEach((e) => { const b = e.querySelector('[data-i=a]'), w = document.createElement('div'); w.style.cssText = 'display:flex;align-items:center;gap:8px;min-height:24px'; b.before(w); b.style.cssText += ';white-space:nowrap'; w.append(b); });
    const segni = () => { if (cur < 0) return; D[cur].d.forEach((x, i) => { const w = righe[i].querySelector('[data-i=a]').parentNode, s = SCORTE[x[0]] || 0, m = s / x[2], t = !s ? 'Manca' : x[2] * g > s ? 'Basta per ' + kg(m < 1000 ? Math.floor(m / 10) * 10 : m) : ''; const c = w.children[1]; if ((c ? c.textContent : '') === t) return; if (c) c.remove(); if (t) w.append(segno(t, !s)); }); };
    const pesi = () => { segni();''')
r4("txt(righe[i].querySelector('[data-i=g]'), (x[2] * g).toFixed(1).replace('.', ','))","{ const e = righe[i].querySelector('[data-i=g]'), s = (x[2] * g).toFixed(1).replace('.', ','); txt(e, s); e.style.fontSize = d.length > 4 || s.length > 5 ? '34px' : '42px'; }")
r4("X.retro.style.visibility = ang % 360 ? 'visible' : 'hidden';","X.retro.style.visibility = ang % 360 ? 'visible' : 'hidden'; if (!(ang % 360)) X.cubo.style.minHeight = '';")
i_=J4.index("{ const e = X.hero.cloneNode(true)");j_=J4.index("cards[i].after(e); }",i_)+len("cards[i].after(e); }")
CO=J4[i_:j_];J4=J4[:i_]+"copia(i);"+J4[j_:]
r4("    const apri = (i, subito) => {","    const copia = (i) => "+CO+";\n    const apri = (i, subito) => {")
r4("P = 88, FONDO = 606;","P = 88; let FONDO = R.clientHeight - 268;")
r4("TUTTA = X.ind ? X.ind.clientHeight - 36 : 0, PASSO","PASSO");r4("    const S6 =","    let TUTTA = X.ind ? X.ind.clientHeight - 36 : 0;\n    const S6 =")
r4("X.hero.inert = d; X.retro.inert = !d;","X.hero.inert = d; X.retro.inert = !d; if (d !== eraD) { eraD = d; barra(); }")
r4("const dietro = () =>","let eraD = false; const dietro = () =>")
r4("    const pannello = (on) => {","    let panSu = false; const barra = () => { const az = X.act.firstElementChild, giu = panSu || eraD; az.inert = giu; az.style.transition = calmo.matches ? 'none' : 'transform .46s cubic-bezier(.32,.72,0,1)'; az.style.transform = giu ? 'translateY(130px)' : 'none'; };\n    const pannello = (on) => {")
i5=J4.index("const az = X.act.firstElementChild; az.inert = on;");j5=J4.index("};",i5);J4=J4[:i5]+"panSu = on; barra(); "+J4[j5:]
r4("e.style.height = D[cur].d.length > 4 ?","e.style.height = R.clientHeight < 760 ? (D[cur].d.length > 4 ? '54px' : '62px') : D[cur].d.length > 4 ?")
r4("752 - LT +","R.clientHeight - 122 - LT +")
r4("R._prova = {","R._alta = () => { FONDO = R.clientHeight - 268; TUTTA = X.ind.clientHeight - 36; misura(); posa(); if (cur >= 0) disegna(); };\n    R._prova = { apri: (c) => { const j = D.findIndex((d) => d.c === c); if (cur >= 0) passaA(j); else { X.main.scrollTop = vis.indexOf(j) * PASSO; sy = X.main.scrollTop; posa(); apri(j); } }, ")
# --- 31/12 pomeriggio: tre gesti chiesti da Marco
r4("qs.forEach((e, i) => e.addEventListener('click', () => scegli(i)));",r"""// 1. il selettore dei grammi si trascina; 3. il quarto tasto richiude il righello
    const SQ = qs[0].parentNode, BOX = X.pan.firstElementChild.firstElementChild; let sg = null, zitto = 0;
    qs.forEach((e, i) => e.addEventListener('click', () => { if (performance.now() < zitto) return; if (i === 3 && panSu) pannello(false); else scegli(i); }));
    SQ.style.touchAction = 'pan-y'; X.rul.style.touchAction = 'pan-x'; BOX.style.touchAction = 'none'; X.wrap.style.touchAction = 'pan-y';
    SQ.addEventListener('pointerdown', (e) => { if (e.button || !meta || p < .6) return; sg = { x: e.clientX, y: e.clientY, via: false, n: tasto }; });
    SQ.addEventListener('pointermove', (e) => { if (!sg) return; const dx = (e.clientX - sg.x) / k(), dy = (e.clientY - sg.y) / k(); if (!sg.via) { if (Math.abs(dy) > 8 && Math.abs(dy) > Math.abs(dx)) { sg = null; return; } if (Math.abs(dx) < 5) return; sg.via = true; try { SQ.setPointerCapture(e.pointerId); } catch (_) {} TH.dura(1500, 72); }
      const r = SQ.getBoundingClientRect(), q = cl(((e.clientX - r.left) / k() - 4) / (r.width / k() - 8) * 4 - .5, 0, 3), n = Math.round(q); TH.va(q); if (n !== sg.n) { sg.n = n; g = n < 3 ? [100, 500, 1000][n] : altra; pesi(); } });
    const fineS = () => { if (!sg) return; const s = sg; sg = null; if (!s.via) return; zitto = performance.now() + 350; TH.dura(420, 31); if (s.n === 3 && panSu) { TH.va(3); g = altra; pesi(); } else scegli(s.n); };
    SQ.addEventListener('pointerup', fineS); SQ.addEventListener('pointercancel', fineS);
    // 3. col righello aperto, dito verso l'alto = si richiude (dal riquadro, dal selettore, dal colore; dalle righe se la scheda sta tutta nello schermo)
    let alza = null, bordo = null; const entra = () => X.hero.offsetHeight + 118 <= R.clientHeight;
    const frena = () => { const f = panSu && entra(); X.hero.style.touchAction = f ? 'none' : 'pan-y'; SQ.style.touchAction = panSu ? 'none' : 'pan-y'; if (f && X.wrap.scrollTop) X.wrap.scrollTo({ top: 0, behavior: calmo.matches ? 'auto' : 'smooth' }); };
    const giuA = (e) => { alza = null; if (!panSu || !fermo || !meta || ang || e.button || e.target.closest('input')) return; const box = !!e.target.closest('[data-x=pan]'); if (!box && !SQ.contains(e.target) && !X.blk.contains(e.target) && !entra()) return; alza = { x: e.clientX, y: e.clientY, u: e.clientY, t: performance.now(), v: 0, via: 0, box, s: X.wrap.scrollTop, h: BOX.offsetHeight }; };
    const muoviA = (e) => { if (!alza) return; const dy = (e.clientY - alza.y) / k(); if (!alza.via) { if (Math.abs(e.clientX - alza.x) / k() > 8) { alza = null; return; } if (Math.abs(dy) < 8) return; if (dy > 0 && !alza.box) { alza = null; return; } alza.via = dy < 0 ? 1 : -1; sg = gv = mano = null; if (e.pointerId !== undefined) try { X.hero.setPointerCapture(e.pointerId); } catch (_) {} }
      const t = performance.now(); alza.v = .6 * alza.v + .4 * (e.clientY - alza.u) / k() / Math.max(1, t - alza.t); alza.u = e.clientY; alza.t = t;
      if (alza.via < 0) { X.wrap.scrollTop = alza.s - dy; return; } EP.metti(cl(1 + (dy + 8) / alza.h, 0, 1)); };
    const fineA = (e) => { if (!alza) return; const a = alza; alza = null; if (a.via !== 1) return; zitto = performance.now() + 350; const v = performance.now() - a.t > 90 ? 0 : a.v, dy = (e.clientY - a.y) / k(); pannello(!(e.type === 'pointerup' && (dy < -55 || v < -.35)), false, v * 1000 / a.h); };
    // col dito si ascolta il tocco e non il puntatore: Safari altrimenti si prende il gesto per scorrere
    [['pointerdown', giuA], ['pointermove', muoviA], ['pointerup', fineA], ['pointercancel', fineA]].forEach(([n, f]) => X.hero.addEventListener(n, (e) => { if (e.pointerType !== 'touch') f(e); }));
    const dito1 = (e, type) => { const q = e.changedTouches[0]; return { clientX: q.clientX, clientY: q.clientY, target: e.target, type }; };
    X.hero.addEventListener('touchstart', (e) => { if (e.touches.length > 1 || bordo) { alza = null; return; } giuA(dito1(e, 'pointerdown')); }, { passive: true });
    X.hero.addEventListener('touchmove', (e) => { if (!alza) return; const m = dito1(e, 'pointermove'); if (e.cancelable && (alza.via || Math.abs(m.clientY - alza.y) >= Math.abs(m.clientX - alza.x))) e.preventDefault(); muoviA(m); }, { passive: false });
    X.hero.addEventListener('touchend', (e) => fineA(dito1(e, 'pointerup'))); X.hero.addEventListener('touchcancel', (e) => fineA(dito1(e, 'pointercancel')));
    // 2. dal bordo sinistro verso destra = si torna al mazzo
    X.wrap.addEventListener('pointerdown', (e) => { bordo = null; if (e.button || !fermo || !meta || rafG || (e.clientX - R.getBoundingClientRect().left) / k() >= 30) return; bordo = { x: e.clientX, y: e.clientY, u: e.clientX, t: performance.now(), v: 0, via: false, d: !!ang }; e.stopPropagation(); }, true);
    X.wrap.addEventListener('pointermove', (e) => { if (!bordo) return; const dx = (e.clientX - bordo.x) / k(), dy = (e.clientY - bordo.y) / k(); if (!bordo.via) { if (Math.abs(dy) > 8 && Math.abs(dy) >= Math.abs(dx)) { bordo = null; return; } if (dx < 8) return; bordo.via = true; try { X.wrap.setPointerCapture(e.pointerId); } catch (_) {} if (!bordo.d) { prepara(); cancelAnimationFrame(this.raf); fermo = false; } }
      const t = performance.now(); bordo.v = .6 * bordo.v + .4 * (e.clientX - bordo.u) / k() / Math.max(1, t - bordo.t); bordo.u = e.clientX; bordo.t = t; if (!bordo.d) { p = cl(1 - (dx - 8) / 320, .02, 1); disegna(); } }, true);
    const fineB = (e) => { if (!bordo) return; const b = bordo; bordo = null; if (!b.via) return; zitto = performance.now() + 350; const vb = performance.now() - b.t > 90 ? 0 : b.v, si = e.type === 'pointerup' && ((e.clientX - b.x) / k() > 80 || vb > .4) && vb > -.2; if (b.d) { if (si) chiudi(); return; } v = 0; if (si) vai(0); else { su = 118; vai(1); } };
    X.wrap.addEventListener('pointerup', fineB, true); X.wrap.addEventListener('pointercancel', fineB, true);""")
r4("X.fatto.addEventListener('click', () => pannello(false));","X.fatto.addEventListener('click', () => { if (performance.now() >= zitto) pannello(false); });")
r4("e.target.closest('[data-x=rul],input')","e.target.closest('[data-x=pan],input') || SQ.contains(e.target)")
r4("panSu = on; barra();","panSu = on; barra(); frena(); qs[3].setAttribute('aria-expanded', on);")
# --- 31/12 ore 16: molle, cifre che contano, formula dopo e prima
r4("    const k = () =>",r"""    const elastico = (K, C, eps, set, fine) => { let x = 0, v = 0, m = 0, r = 0, t0 = 0;
      const via = (t) => { const dt = cl((t - t0) / 1000, .001, .034), N = Math.ceil(dt / .004); t0 = t; for (let n = 0; n < N; n++) { v += (K * (m - x) - C * v) * dt / N; x += v * dt / N; }
        if (Math.abs(m - x) < eps && Math.abs(v) < eps * 25) { x = m; v = 0; r = 0; set(x, 0); if (fine) fine(); return; } set(x, v); r = requestAnimationFrame(via); };
      return { va: (n, vi) => { m = n; if (vi !== undefined) v = vi; if (calmo.matches) { cancelAnimationFrame(r); r = 0; x = m; v = 0; set(x, 0); if (fine) fine(); } else if (!r) { t0 = performance.now(); r = requestAnimationFrame(via); } }, metti: (n) => { cancelAnimationFrame(r); r = 0; x = m = n; v = 0; set(x, 0); }, dura: (a, b) => { K = a; C = b; }, get x() { return x; }, get gira() { return !!r; } }; };
    const k = () =>""")
i7=J4.index("    const pesi = () => {");j7=J4.index("\n",i7)
J4=J4[:i7]+r"""    // le cifre contano da una quantità all'altra; col righello seguono il dito
    let gs = 0, rafN = 0; const cifre = (a) => { const d = cur < 0 ? [] : D[cur].d; d.forEach((x, i) => { const e = righe[i].querySelector('[data-i=g]'), f = (q) => (x[2] * q).toFixed(1).replace('.', ','); txt(e, f(gs)); const z = d.length > 4 || f(Math.max(gs, a)).length > 5 ? '34px' : '42px'; if (e.style.fontSize !== z) e.style.fontSize = z; }); };
    const pesi = (subito) => { segni(); cancelAnimationFrame(rafN); rafN = 0; if (subito || calmo.matches || gs === g) { gs = g; cifre(g); return; } const da5 = gs, a5 = g, t5 = performance.now(); const conta = (t) => { const z = cl((t - t5) / 520), q = 1 - (1 - z) ** 4; gs = z < 1 ? da5 + (a5 - da5) * q : a5; cifre(a5); rafN = z < 1 ? requestAnimationFrame(conta) : 0; }; rafN = requestAnimationFrame(conta); };"""+J4[j7:]
r4("      pesi();\n    };","      pesi(true);\n    };")
i7=J4.index("    const pannello = (on) => {");j7=J4.index("\n",i7)
J4=J4[:i7]+r"""    const altoR = (on) => R.clientHeight < 760 ? (D[cur].d.length > 4 ? 54 : 62) : D[cur].d.length > 4 ? 66 : on ? 68 : 82;
    X.pan.style.cssText = 'height:0;margin-top:0;overflow:hidden'; righe.forEach((e) => { e.style.transition = 'none'; }); X.th.style.transition = 'none';
    const EP = elastico(270, 32, .001, (f) => { const F = cl(f, 0, 1.04); X.pan.style.height = F * BOX.offsetHeight + 'px'; X.pan.style.marginTop = 14 * F + 'px'; BOX.style.opacity = cl(F * 1.5); if (cur >= 0) { const h = mix(altoR(false), altoR(true), F) + 'px'; righe.forEach((e) => { e.style.height = h; }); } }, () => frena());
    const TH = elastico(420, 31, .001, (x, v) => { const s = Math.min(1, Math.abs(v) / 14); X.th.style.transform = 'translateX(' + x * 100 + '%)' + (s > .02 ? ' scale(' + (1 + .1 * s) + ',' + (1 - .08 * s) + ')' : ''); });
    const pannello = (on, subito, spinta) => { X.pan.firstElementChild.inert = !on; panSu = on; barra(); qs[3].setAttribute('aria-expanded', on); if (subito) { EP.metti(on ? 1 : 0); frena(); } else { frena(); EP.va(on ? 1 : 0, spinta); } };"""+J4[j7:]
i7=J4.index("    const metti = (n, scrivi) => {");j7=J4.index("\n",i7);s7=J4[i7:j7];assert s7.count("pesi();")==1;J4=J4[:i7]+s7.replace("pesi();","pesi(!!tocco || scrivi !== true || gs === 0);")+J4[j7:]
i7=J4.index("    const scegli = (i) => {");j7=J4.index("\n",i7)
J4=J4[:i7]+"    const scegli = (i, sub) => { tasto = i; if (sub) TH.metti(i); else TH.va(i); if (i < 3) { g = [100, 500, 1000][i]; txt(qs[3], 'Altra'); pannello(false, sub); pesi(sub); } else { tocco = false; pannello(true, sub); metti(altra, true); riga(altra); } };"+J4[j7:]
assert J4.count("scegli(0);")==2;J4=J4.replace("cur = i; su = 118; scegli(0);","cur = i; su = 118; scegli(0, true);")
r4("const passaA = (j) => {","const passaA = (j, tieni5) => {")
r4("su = 118; scegli(0); riempi(j);","su = 118; if (tieni5) pannello(false, true); else scegli(0, true); riempi(j);")
r4("    let tira = null;",r"""    // formula dopo (dito verso l'alto) e prima (verso il basso)
    let sf = null, GI = null;
    const ES = elastico(190, 26, .4, (e) => { if (!GI) return; const q = GI, y = q.dir * e; q.A.style.transform = 'translate3d(0,' + (118 - q.s - y * q.r) + 'px,0) scale(' + (1 - .05 * cl(e / q.T)) + ')'; if (!q.muro) X.hero.style.transform = 'translate3d(0,' + (118 + q.dir * (q.T - e)) + 'px,0)'; }, () => posaS());
    const posaS = () => { if (!GI) return; const q = GI; GI = null; if (q.muro) X.hero.style.visibility = ''; else if (q.ok) passaA(cur, true); else svelto(q.i); q.A.remove(); disegna(); if (!q.ok) X.wrap.scrollTop = q.s; };
    const svelto = (j) => { cur = j; pannello(false, true); riempi(j); X.hero.style.height = 'auto'; H = X.hero.offsetHeight; };
    const subitoS = () => { if (GI) { ES.metti(GI.ok ? GI.T : 0); posaS(); } };
    const iniziaS = (dir) => { const i = cur, n = vis.indexOf(cur) + dir, A5 = X.hero.cloneNode(true), HA = X.hero.offsetHeight, s = X.wrap.scrollTop, alto = R.clientHeight; A5.querySelectorAll('[data-x]').forEach((e) => e.removeAttribute('data-x')); A5.removeAttribute('data-x'); A5.inert = true; A5.setAttribute('aria-hidden', 'true'); A5.style.position = 'absolute'; A5.style.left = A5.style.right = A5.style.top = '0'; A5.style.margin = '0 16px';
      const muro = n < 0 || n >= vis.length; if (!muro) { X.wrap.scrollTop = 0; su = 118; svelto(vis[n]); } else X.hero.style.visibility = 'hidden'; const T = dir > 0 ? alto - 118 : X.hero.offsetHeight + 118; GI = { dir, i, muro, A: A5, s, T, r: Math.max(1, dir > 0 ? (HA + 138 - s) / T : (alto - 98 + s) / T), ok: false }; X.cubo.append(A5); ES.metti(0); };
    const giuS = (e) => { subitoS(); sf = null; if (panSu || !fermo || !meta || ang || rafG || bordo || e.target.closest('input')) return; const s = X.wrap.scrollTop, h = X.hero.offsetHeight; sf = { x: e.clientX, y: e.clientY, u: e.clientY, t: performance.now(), v: 0, via: false, giu: s <= 0 && !X.blk.contains(e.target), su: 118 + h - s <= R.clientHeight - 90 || s + X.wrap.clientHeight >= X.wrap.scrollHeight - 2 }; };
    const muoviS = (e) => { if (!sf) return false; const dx = (e.clientX - sf.x) / k(), dy = (e.clientY - sf.y) / k(); if (!sf.via) { if (!dy && !dx) return false; if (Math.abs(dx) > Math.abs(dy)) { if (Math.abs(dx) > 8) sf = null; return false; } if (dy < 0 ? !sf.su : !sf.giu) { sf = null; return false; } if (Math.abs(dy) < 10) return true; sf.via = true; sf.dir = dy < 0 ? 1 : -1; sg = gv = tira = null; iniziaS(sf.dir); }
      const t = performance.now(); sf.v = .6 * sf.v + .4 * (e.clientY - sf.u) / k() / Math.max(1, t - sf.t); sf.u = e.clientY; sf.t = t; const d = Math.max(0, -sf.dir * dy - 10); ES.metti(GI.muro ? 90 * (1 - Math.exp(-d / 260)) : Math.min(GI.T, d)); return true; };
    const fineS2 = (e) => { if (!sf) return; const s = sf; sf = null; if (!s.via || !GI) return; zitto = performance.now() + 350; const v5 = performance.now() - s.t > 90 ? 0 : -s.dir * s.v; GI.ok = !GI.muro && e.type === 'pointerup' && v5 > -.15 && (ES.x > 130 || (v5 > .45 && ES.x > 24)); ES.va(GI.ok ? GI.T : 0, GI.muro ? 0 : v5 * 1000); };
    [['pointerdown', giuS], ['pointermove', muoviS], ['pointerup', fineS2], ['pointercancel', fineS2]].forEach(([n, f]) => X.wrap.addEventListener(n, (e) => { if (e.pointerType !== 'touch') f(e); }));
    X.wrap.addEventListener('touchstart', (e) => { if (e.touches.length > 1) { sf = null; return; } giuS(dito1(e, 'pointerdown')); }, { passive: true });
    X.wrap.addEventListener('touchmove', (e) => { if (muoviS(dito1(e, 'pointermove')) && e.cancelable) e.preventDefault(); }, { passive: false });
    X.wrap.addEventListener('touchend', (e) => fineS2(dito1(e, 'pointerup'))); X.wrap.addEventListener('touchcancel', (e) => fineS2(dito1(e, 'pointercancel')));
    let tira = null;""")
r4("const gira = () => { if (cur < 0","const gira = () => { subitoS(); if (cur < 0")
r4("const chiudi = () => { if (cur < 0","const chiudi = () => { subitoS(); if (cur < 0")
r4("giro: () => [ang,","molle: () => ({ f: EP.x, th: TH.x, gs, passa: GI ? ES.x : -1 }), giro: () => [ang,")
exec(open(B+'tela/pezzo16.py').read())
J6=J4
# --- retro e pagina progetto
o_='<div data-x="r1" style="font-size: 17px; line-height: 1.2"></div>'
assert RET.count(o_)==1
o2='<div data-x="r3" style="font-size: 17px; line-height: 1.2; font-weight: 700"></div>'
assert RET.count(o2)==1
RET=RET.replace(o2,'<div style="display: flex; justify-content: space-between; gap: 8px; font-size: 17px; line-height: 1.2; white-space: nowrap"><span data-x="r3" style="font-weight: 700"></span><span data-x="r4"></span></div>')
RET=re.sub(r'<h2 data-x="tit".*?</h2>','',RET)
PUNTA+=f'<section data-x="prog" class="s" inert aria-label="Colori del progetto" style="position: absolute; inset: 0; z-index: 60; background: {BG}; overflow-y: auto; box-sizing: border-box; padding: 62px 16px 40px; visibility: hidden; transform: translateX(102%); transition: transform .44s cubic-bezier(.32,.72,0,1)">'+rnd('back','Torna alla ricetta').replace('<button ','<button data-x="pb" ')+f'<h1 data-x="pn" style="margin: 18px 6px 0; font-size: 32px; line-height: 1.1; letter-spacing: -0.02em; font-weight: 700"></h1><div data-x="pa" style="margin: 6px 6px 0; font-size: 17px; line-height: 1.3"></div><div data-x="ps" style="margin: 2px 6px 18px; font-size: 15px; line-height: 1.35; color: {GR}"></div><div data-x="pl"></div></section>'
CSS6+='@media (prefers-reduced-motion:reduce){[data-x=prog]{transition:none!important}}\n'
VF={}
for n,(t_,W) in enumerate((('Mazzetto',2),('Una in primo piano',4)),1):
    pagina6(f'G8-retro{n}',f'{n} · {t_}, retro completo',W,0)
    VF[W]=open(B+f'tela/project/G8-retro{n}.dc.html').read()
    bd[f'G8-retro{n}.dc.html']=dict(x=(n-1)*482,y=0,w=402,h=874,title=f'{n} · {t_}',page='retro',is_interactive=True,radius=50)
idx['pages']=[dict(id='retro',name='Retro completo')]+idx['pages']
idx['launch']=dict(view='canvas',page='retro');idx['order']=list(bd)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
# --- pagina a tutto schermo per il telefono
def pezzi(s):
    h=s[s.index('<div ref="{{root}}"'):s.index('</x-dc>')];h=re.sub(r'<script.*?</script>','',h,flags=re.S).strip()
    cl_=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1);return h.replace('ref="{{root}}"','class="tel"').replace('href="A4-nuova.dc.html"',''),cl_
sty=re.search(r'<style>(.*?)</style>',VF[2],re.S).group(1)
H2,C2=pezzi(VF[2]);H4,C4=pezzi(VF[4]);assert '{{' not in H2+H4
IMPCSS=open(B+'tela/imp.css').read();IMPJS=open(B+'tela/pal/ospite.js').read()+'\n/*PAL_JS*/\n'+open(B+'tela/imp.js').read();IMPCSS+=open(B+'tela/pal/ospite.css').read()+'\n/*PAL_CSS*/\n'
tel=f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>Ricettario: prova su iPhone</title>
<meta name="claude:search" content="Prova a tutto schermo della nuova grafica di un ricettario di inchiostri da serigrafia, pensata per iPhone. Si scorre un mazzo di card colorate, si apre una ricetta, si gira la scheda per vedere scorte, colori simili e progetti. Disegno interattivo, non salva niente.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>{sty}
html,body{{height:100%;overflow:hidden;overscroll-behavior:none;background:#F2F2F0;color-scheme:light}}body{{position:fixed;inset:0;-webkit-text-size-adjust:100%}}
.tel{{position:absolute!important;top:0;transform-origin:0 0;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;touch-action:manipulation}}[data-x=auto],[data-x=lento]{{display:none!important}}
{IMPCSS}
</style></head><body>
<template id="t2">{H2}</template><template id="t4">{H4}</template>
<script>
class DCLogic{{constructor(){{this.props={{}};this.state={{}}}}}}
const FARE={{2:(()=>{{{C2}
return Component}})(),4:(()=>{{{C4}
return Component}})()}};
{IMPJS}
</script></body></html>'''
for n_f in ('Bold','Regular'):
    tel,n_t=re.subn(r'url\(/_blob/[0-9a-f]+\)','url(data:font/otf;base64,'+base64.b64encode(open(B+f'tela/vista/Nebulica-{n_f}.otf','rb').read()).decode()+')',tel,count=1);assert n_t==1
assert '/_blob/' not in tel
import os
open(B+'tela/pal/base.html','w').write(tel)
for a_ in 'ABM':
    for e_ in ('js','css'):
        q_=B+f'tela/pal/{a_}.{e_}'
        if os.path.exists(q_): tel=tel.replace(f'/*PAL_{e_.upper()}*/',lambda:0) if 0 else tel.replace(f'/*PAL_{e_.upper()}*/',open(q_).read()+f'\n/*PAL_{e_.upper()}*/')
os.makedirs(B+'tela/iphone',exist_ok=True);open(B+'tela/iphone/index.html','w').write(tel)
print(len(tel),[(p['n'],len(p['c'])) for p in PROG],sum(1 for d in D6 if d['j']))
