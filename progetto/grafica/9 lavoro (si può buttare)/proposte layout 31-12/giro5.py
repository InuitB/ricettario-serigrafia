exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/giro4.py').read())
J4base=J4
# --- movimento durante lo scorrimento
r4("const riposo = (j) => CT === 2 ? {","const FS = @FS@, quieta = (j) => (W === 4 && base[j] && base[j].q !== undefined ? cl(Math.abs(base[j].q)) : 1);\n    const riposo = (j) => CT === 2 ? {")
r4("caso(j, ex[j].s, 1) * 4, r: caso(j, ex[j].s, 2) * .7 }","caso(j, ex[j].s, 1) * 4 * quieta(j), r: caso(j, ex[j].s, 2) * .7 * quieta(j) }")
r4("return { x: z.x + w * (spinta + caso(j, 0, 3) * f), r: z.r + w * (gira + caso(j, 0, 4) * f * .16) }; });",
   "const qq = base[j].q, usc = W === 4 && qq > 0 && qq < 1 ? Math.sin(Math.PI * qq) * (j % 2 ? 1 : -1) : 0; return { x: z.x + w * (spinta + caso(j, 0, 3) * f) * (usc ? .4 : 1) + usc * 30, r: z.r + w * (gira + caso(j, 0, 4) * f * .16) * (usc ? .4 : 1) + usc * 5 }; });")
r4("C = CT === 3 ? 19 : 21,","C = CT === 3 ? 19 : W === 4 ? 12.5 : 16,")
r4("if (b.y > 700) b.o = 0; base[j] = b;","if (b.y > 700) b.o = 0; b.q = n - Math.max(0, sy) / PASSO; base[j] = b;")
r4("if (dito.giu || performance.now() < dito.fino + 900) sveglia();","if (dito.giu || W === 4 || performance.now() < dito.fino + 900) sveglia(); if (indSu || (dito.x > 290 && (dito.giu || performance.now() < dito.fino))) chiama();")
# trascinare col mouse quando le card si fermano una per una
r4("if (tr.via) X.main.scrollTop = tr.s - dy;","if (tr.via) { if (W === 4) X.main.style.scrollSnapType = 'none'; X.main.scrollTop = tr.s - dy; }")
r4("let p5 = X.main.scrollTop; const sc =","let p5 = X.main.scrollTop; if (W === 4) { const m5 = cl(Math.round((p5 + v * 300) / PASSO), 0, vis.length - 1) * PASSO; const s4 = (t) => { const d = t - u; u = t; p5 += (m5 - p5) * (1 - Math.exp(-d / 110)); if (Math.abs(m5 - p5) < .6) { X.main.scrollTop = m5; X.main.style.scrollSnapType = 'y mandatory'; return; } X.main.scrollTop = p5; inerzia = requestAnimationFrame(s4); }; inerzia = requestAnimationFrame(s4); return; } const sc =")
r4('const n = cl(Math.round(sy / P), 0, L - 1); X.pom','const n = cl(Math.round(sy / PASSO), 0, L - 1); X.pom')
# --- indice che compare
r4("const mostra = () => cards.forEach(","""let indT = 0, indSu = false, tieni = false;
    const indice = (on) => { indSu = on; const Z = X.ind.style; Z.opacity = on ? 1 : 0; Z.transform = on ? 'none' : 'translateX(88px)'; Z.pointerEvents = on ? 'auto' : 'none'; X.strato.classList.toggle('conind', on); };
    const chiama = () => { if (!X.lembo || cur >= 0) return; if (!indSu) indice(true); clearTimeout(indT); indT = setTimeout(() => { if (!tieni) indice(false); }, 1700); };
    const mostra = () => cards.forEach(""")
r4("if (X.ind) { X.ind.style.opacity = cur","if (X.ind && !X.lembo) { X.ind.style.opacity = cur")
i=J4.index("    if (X.ind) { let giu = false; const va = (e)");j=J4.index("\n",i)
J4=J4[:i]+r'''    const segna = (n, y) => { n = cl(n, 0, vis.length - 1); const d = D[vis[n]]; if (!d) return; X.main.scrollTop = n * PASSO; X.bolla.textContent = d.c + ' ' + d.u; X.bolla.style.top = cl(y - 28, 0, TUTTA - 20) + 'px'; X.bolla.style.opacity = 1; };
    const altezza = () => 8 + 10 + (vis[cl(Math.round(sy / PASSO), 0, vis.length - 1)] || 0) / (cards.length - 1) * TUTTA;
    { let giu = false; const yi = (e) => { const r = X.ind.getBoundingClientRect(); return (e.clientY - r.top) / k(); }, va = (e) => { fermaGiro(); segna(Math.round(cl((yi(e) - 8) / (X.ind.clientHeight - 16)) * (vis.length - 1)), yi(e)); };
      X.ind.addEventListener('pointerdown', (e) => { giu = tieni = true; X.ind.setPointerCapture(e.pointerId); va(e); }); X.ind.addEventListener('pointermove', (e) => { if (giu) va(e); });
      ['pointerup', 'pointercancel'].forEach((n) => X.ind.addEventListener(n, () => { giu = tieni = false; X.bolla.style.opacity = 0; chiama(); }));
      X.ind.addEventListener('focus', () => { if (X.ind.matches(':focus-visible')) { tieni = true; chiama(); } }); X.ind.addEventListener('blur', () => { tieni = false; chiama(); });
      X.ind.addEventListener('keydown', (e) => { const d = { ArrowDown: 1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); X.main.scrollTop += d * PASSO; } });
      let l = null; const L5 = X.lembo;
      L5.addEventListener('pointerdown', (e) => { fermaGiro(); l = { y: e.clientY, n: Math.round(sy / PASSO), h: altezza(), via: false }; L5.setPointerCapture(e.pointerId); });
      L5.addEventListener('pointermove', (e) => { if (!l) return; const dy = (e.clientY - l.y) / k(); if (!l.via && Math.abs(dy) < 6) return; if (!l.via) { l.via = tieni = true; chiama(); } segna(l.n + Math.round(dy / TUTTA * (vis.length - 1)), l.h + dy); });
      ['pointerup', 'pointercancel'].forEach((n) => L5.addEventListener(n, (e) => { const via = l && l.via; l = null; tieni = false; X.bolla.style.opacity = 0; if (via) return chiama(); if (n !== 'pointerup') return; L5.style.pointerEvents = 'none'; const s = L5.getRootNode().elementFromPoint(e.clientX - 20 * k(), e.clientY), c5 = s && s.closest('.k'); L5.style.pointerEvents = ''; if (c5) { dito.x = 380; apri(cards.indexOf(c5)); } }));
      L5.addEventListener('wheel', (e) => { X.main.scrollTop += e.deltaY; chiama(); }, { passive: true }); }'''+J4[j:]
# --- scorrimento da solo: a sinistra, a destra (indice), poi il dito sull'indice
i=J4.index("    const colpi = () => {");j=J4.index("    const avvia = () => {")
J4=J4[:i]+r'''    const colpi = () => { X.auto.setAttribute('aria-pressed', true); txt(X.auto, 'Ferma'); X.main.style.scrollSnapType = 'none'; const C5 = [[95, 120, 640, 340], [80, 104, 640, 300], [326, 300, 640, 330], [320, 338, 640, 280]]; let n = 0, t0 = performance.now(), s0 = X.main.scrollTop, fase = 0;
      const punto = (x, y) => { X.punta.style.transform = 'translate(' + (x - 24) + 'px,' + (y - 24) + 'px)'; };
      const va = (t) => { const q = (t - t0) / 1000, c5 = C5[n], D5 = .62;
        if (c5) { const tot = W === 4 ? Math.round((c5[2] - c5[3]) * 1.75 / PASSO) * PASSO : (c5[2] - c5[3]) * 1.75, dir = tot / 1.75;
          if (q < D5) { const z = q / D5, e = z * z * (3 - 2 * z) * .55 + z * .45; if (!fase) { fase = 1; dito.x0 = c5[0]; dito.giu = true; X.punta.style.opacity = 1; } dito.x = mix(c5[0], c5[1], e); dito.y = mix(c5[2], c5[3], e); punto(dito.x, dito.y); X.main.scrollTop = s0 + dir * e; }
          else if (q < 1.75) { if (fase === 1) { fase = 2; dito.giu = false; X.punta.style.opacity = 0; } X.main.scrollTop = s0 + dir + dir * .75 * (1 - Math.exp(-(q - D5) * 3.6)); }
          else { X.main.scrollTop = s0 + tot; n++; t0 = t; s0 = X.main.scrollTop; fase = 0; } }
        else { const n0 = Math.round(s0 / PASSO); if (!fase) { fase = 1; tieni = true; chiama(); X.punta.style.opacity = 1; } if (q > 4.4) { X.bolla.style.opacity = 0; tieni = false; chiama(); return fermaGiro(); }
          const e = q < .4 ? 0 : q < 2.4 ? ease((q - .4) / 2) * 46 : 46 - ease(cl((q - 2.6) / 1.5)) * 28; segna(n0 + Math.round(e), altezza()); punto(350, 204 + altezza()); }
        sveglia(); giro = requestAnimationFrame(va); }; giro = requestAnimationFrame(va); };
'''+J4[j:]
r4("if (CT) { dito.giu = false; X.punta.style.opacity = 0; }","if (CT) { dito.giu = false; X.punta.style.opacity = 0; X.bolla.style.opacity = 0; tieni = false; if (indSu) chiama(); }")
# --- apertura: esce storta, si assesta; il foglio bianco esce subito o dopo
r4("const V = 2, ease" if "const V = 2, ease" in J4 else "const V = @V@, ease","let CL = null, amp = 1, verso = 1, risIn = 0;\n    const esce = () => { if (calmo.matches) return { x: 0, r: 0 }; const q = cl(p), a5 = amp * verso * cl(q / .07) * cl((1 - q) * 8); return { x: a5 * 74 * Math.sin(5.6 * q) * Math.exp(-3.2 * q), r: a5 * 11 * Math.sin(6.6 * q) * Math.exp(-3.4 * q) }; };\n    const V = @V@, ease")
r4("b = p <= .5 ? 0 : apre(cl((p - .5) / .5)); y1 = 190; h1 = 196; sw = .5;","b = FS ? (p <= .08 ? 0 : apre(cl((p - .08) / .8))) : p <= .5 ? 0 : apre(cl((p - .5) / .5)); y1 = 190; h1 = 196; sw = .5;")
r4("S.transform = 'translate3d(0,' + mix(y0, su, b) + 'px,0)' + (V","const us = esce(), yq = mix(y0, su, b); S.transform = 'translate3d(' + us.x + 'px,' + yq + 'px,0) rotate(' + us.r + 'deg)' + (V")
r4("      const M = X.main.style; M.opacity","""      if (cur >= 0) { const al5 = (z) => D[cur].h + Math.round(cl(z) * 255).toString(16).padStart(2, '0'); S.boxShadow = '0 -8px 14px -8px rgba(20,20,20,' + .22 * (1 - t) + '), 0 0 ' + 64 * t + 'px ' + 4 * t + 'px ' + al5(.5 * t) + ', 0 10px 26px -8px ' + al5(.3 * t); }
      if (CL && cur >= 0) { if (prima) { CL.v.forEach(([da5, a5]) => { a5.style.cssText = da5.style.cssText; }); const z = base[cur], q5 = storto(cur, 1 - t), G = CL.e.style; G.position = 'absolute'; G.left = G.right = G.top = '0'; G.margin = '0'; G.borderTopLeftRadius = G.borderTopRightRadius = 'var(--fuori)'; G.opacity = mix(z.o, 1, cl(t * 5)); G.pointerEvents = 'none'; G.visibility = 'visible'; G.transform = q5.x + 'translate3d(' + us.x + 'px,' + (mix(mix(z.y, 190 - LT, a), su - LT, b)) + 'px,0) rotate(' + us.r + 'deg)' + q5.r + ' scale(' + mix(z.s, 1, t) + ')'; CL.ln.style.transform = 'translateX(' + -50 * risIn * (1 - cl(t * 3)) + 'px)'; if (CL.ink) CL.ink.style.opacity = cl((z.ink || 0) * (1 - t * 2)); } else CL.e.style.visibility = 'hidden'; }
      const M = X.main.style; M.opacity""")
r4("if (j === cur) { if (!prima) { Z","if (j === cur) { if (CL || !prima) { Z")
r4("const chiuso = () => { cur = -1;","const chiuso = () => { if (CL) { CL.e.remove(); CL = null; } cur = -1;")
r4("D2 = [0, 0, .92, .5, .78][V] * (meta ? 1 : .8)","D2 = [0, 0, 1, .5, .78][V] * (meta ? 1 : .8)")
r4("const vai = (m) => { meta = m;","const vai = (m) => { meta = m; if (!m && p > .98) amp = .55;")
r4("X.wrap.scrollTop = 0; X.wrap.style.visibility = 'visible';","""X.wrap.scrollTop = 0; X.wrap.style.visibility = 'visible';
      amp = 1; verso = dito.x < 160 ? -1 : 1; risIn = indSu ? 1 : 0; clearTimeout(indT); tieni = false; if (indSu) indice(false);
      { const e = X.hero.cloneNode(true), c5 = (n) => e.querySelector('[data-x=' + n + ']'); e.inert = true; e.setAttribute('aria-hidden', 'true'); CL = { e, ln: c5('ln'), v: [[X.hero, e], ...['blk', 'cod', 'ln', 'met', 'rest'].map((n) => [X[n], c5(n)])] }; if (W === 4) { CL.ink = cards[i].lastElementChild.cloneNode(true); c5('blk').appendChild(CL.ink); } e.querySelectorAll('[data-x]').forEach((x) => x.removeAttribute('data-x')); e.removeAttribute('data-x'); cards[i].after(e); }""")
J5=J4
CSS5='.k>span:nth-child(2){transition:transform .28s cubic-bezier(.32,.72,0,1)}.conind .k>span:nth-child(2){transform:translateX(-50px)}@media (prefers-reduced-motion:reduce){.k>span,.striscia{transition:none!important}}\n'
STR=f'<div data-x="lembo" aria-hidden="true" style="position: absolute; right: 0; top: 178px; bottom: 100px; width: 28px; z-index: 5; touch-action: none"></div><div data-x="ind" class="striscia" role="slider" tabindex="0" aria-label="Vai al colore" aria-valuemin="1" aria-valuemax="{N4}" aria-valuenow="1" style="position: absolute; right: calc(16px + var(--gap)); top: 204px; width: 44px; height: 560px; z-index: 6; opacity: 0; transform: translateX(88px); pointer-events: none; transition: opacity .2s, transform .34s cubic-bezier(.32,.72,0,1); touch-action: none; cursor: grab; border-radius: var(--pill); background: {SU}; box-shadow: var(--rilievo); padding: 8px; box-sizing: border-box"><div style="position: relative; height: 100%; border-radius: var(--pill); overflow: hidden; display: flex; flex-direction: column">'+''.join(f'<span style="flex: 1 1 0; background: {R[k]["h"]}"></span>' for k in tutte)+f'</div><div data-x="pom" aria-hidden="true" style="position: absolute; left: 4px; right: 4px; top: 0; height: 20px; border-radius: var(--pill); border: 3px solid {SU}; box-shadow: 0 0 0 1.5px {INKC}; box-sizing: border-box"></div><div data-x="bolla" aria-hidden="true" style="position: absolute; right: 58px; top: 0; height: 56px; border-radius: var(--pill); padding: 0 22px; background: {INKC}; color: #FFFFFF; font-size: 30px; line-height: 56px; font-weight: 700; letter-spacing: -0.02em; white-space: nowrap; pointer-events: none; opacity: 0; transition: opacity .16s"></div></div>'
bot=LENTO[LENTO.index('<button'):LENTO.index('</button>')+9]
def pagina5(p,tt,W,FS):
    c=corpo4(W).replace('</main>','</main>'+STR,1);assert c.count(AUTO)==1
    for x_,y_ in (('left: 0; right: 0; top: 174px; bottom: 0; overflow-y: auto','left: 0; right: 0; top: 0; bottom: 0; overflow-y: auto'),('data-x="alto" style="','data-x="alto" style="box-sizing: border-box; padding-top: 174px; '),('left: 22px; top: 24px; margin: 0','left: 22px; top: 198px; margin: 0'),('position: sticky; top: 4px;','position: sticky; top: 178px;')):
        assert c.count(x_)==1,x_; c=c.replace(x_,y_)
    c=c.replace(AUTO,AUTO.replace('justify-content: center','justify-content: center; gap: 8px').replace('</button>','</button>'+bot))
    js=J5.replace('@DATI@',json.dumps(D4,ensure_ascii=False,separators=(',',':')))
    for a_,b_ in dict(START='lista',V=2,OMBRA='B',IND=0,W=W,CT=2,FS=FS).items(): js=js.replace('@'+a_+'@',str(b_))
    assert not re.search(r'@[A-Z]+@',js)
    tav(p,tt,c+PUNTA,js)
    s=FILES[p]['src'].replace('</style>',CSS4+CSS2+CSS5+'\n</style>',1).replace('<div style="width: 402px; height: 874px;','<div ref="{{root}}" style="width: 402px; height: 874px;',1)
    open(B+'tela/project/'+p+'.dc.html','w').write(s)
    cls=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    loc=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:'<script>class DCLogic{constructor(){this.props={};this.state={}}}\n'+cls+'\nconst co=new Component();co.root.current=document.querySelector("[ref]");co.componentDidMount()</script>',s,flags=re.S)
    loc=loc.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+'tela/vista/'+p+'.dc.html','w').write(loc)
for n,(t_,W,FS) in enumerate((('Mazzetto, formula subito',2,1),('Mazzetto, formula dopo',2,0),('Una in primo piano, formula subito',4,1),('Una in primo piano, formula dopo',4,0)),1):
    pagina5(f'G6-giro{n}',f'{n} · {t_}',W,FS)
    bd[f'G6-giro{n}.dc.html']=dict(x=(n-1)*482,y=0,w=402,h=874,title=f'{n} · {t_}',page='sfila',is_interactive=True,radius=50)
idx['pages']=[dict(id='sfila',name='Si sfila storta')]+idx['pages']
idx['launch']=dict(view='canvas',page='sfila');idx['order']=list(bd)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
