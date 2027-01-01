# --- 31/12 ore 16: angoli, righello, impostazioni, animazioni a scelta
r4("A5.style.position = 'absolute';","['TopLeft', 'TopRight', 'BottomLeft', 'BottomRight'].forEach((a) => { A5.style['border' + a + 'Radius'] = 'var(--fuori)'; }); A5.style.position = 'absolute';")
# righello: col dito giù la posizione si legge sempre
r4("X.rul.addEventListener('scroll', () => { if (!tocco","let tieniR = false; const fermoR = () => { clearTimeout(poi); poi = setTimeout(() => { if (!mano && !tieniR && tocco) { tocco = false; riga(altra, true); } }, 140); };\n    ['touchend', 'touchcancel'].forEach((n) => X.rul.addEventListener(n, () => { tieniR = false; fermoR(); }, { passive: true }));\n    X.rul.addEventListener('scroll', () => { if (tieniR) tocco = true; if (!tocco")
r4("clearTimeout(poi); poi = setTimeout(() => { if (!mano && tocco) { tocco = false; riga(altra, true); } }, 140); });","fermoR(); });")
r4("X.rul.addEventListener('touchstart', () => { tocco = true; }","X.rul.addEventListener('touchstart', () => { tocco = tieniR = true; }")
r4("|| ang || e.button || e.target.closest('input')) return; const box","|| ang || e.button || e.target === document.activeElement && e.target === X.num) return; const box")
r4("alza.via = dy < 0 ? 1 : -1;","alza.via = dy < 0 ? 1 : -1; if (dy < 0) vesti(false);")
# animazioni
r4("    const elastico = (K, C","""    const OPZ = window.OPZ || { apre: 1, chiude: 1, prog: 1 }, TURNO = { righello: 0, prog: 0 }, DICE = (k, n) => { if (window.OPZ_dice) window.OPZ_dice(k, n); };
    const elastico = (K, C""")
i7=J4.index("    const EP = elastico(");j7=J4.index("\n",i7)
J4=J4[:i7]+r"""    // righello: 1 si srotola, 2 dal tasto, 3 si ripiega, 4 le tacche crescono
    let mA = 1, hB = 0; const BO5 = X.pan.firstElementChild.firstElementChild, TAC5 = BO5.querySelector('[data-tacche]'), NUM5 = TAC5.previousElementSibling || TAC5.nextElementSibling, FON5 = BO5.lastElementChild;
    const vesti = (on) => { if (on ? EP.x > .001 : EP.x < .999) return; if (on && !OPZ.apre) { TURNO.righello = TURNO.righello % 4 + 1; DICE('apre', TURNO.righello); } mA = on ? OPZ.apre || TURNO.righello : OPZ.chiude || (OPZ.apre || TURNO.righello || 1); };
    const EP = elastico(270, 32, .001, (f) => { const F = cl(f, 0, 1.04), u = cl(f), S = BO5.style, piena = u === 1; if (!hB) hB = BO5.offsetHeight; X.pan.style.height = F * hB + 'px'; X.pan.style.marginTop = 14 * F + 'px';
      const giu = (1 - u) * hB; S.transformOrigin = '50% 0';
      S.clipPath = piena || mA === 3 ? '' : mA === 2 ? 'inset(0 0 ' + giu + 'px ' + (1 - u) * BO5.offsetWidth * .76 + 'px round calc(var(--fuori) * ' + mix(.5, 1, u) + '))' : 'inset(0 0 ' + giu + 'px 0 round var(--fuori))';
      S.transform = mA === 3 && !piena ? 'perspective(700px) rotateX(' + -Math.acos(u) + 'rad)' : ''; S.opacity = piena ? '' : mA === 3 ? cl(.25 + u) * cl(u * 8) : mA === 2 ? cl(u * 5) : cl(u * 1.5);
      const dentro = piena || (mA !== 2 && mA !== 4) ? 1 : cl((u - .4) / .5); FON5.style.opacity = NUM5.style.opacity = dentro === 1 ? '' : dentro; FON5.style.transform = mA === 4 && !piena ? 'translateY(' + (1 - dentro) * 22 + 'px)' : '';
      TAC5.style.transformOrigin = '50% 100%'; TAC5.style.transform = mA === 4 && !piena ? 'scaleY(' + cl((u - .25) / .7) + ')' : ''; TAC5.style.opacity = mA === 2 && !piena ? dentro : '';
      if (cur >= 0) { const h = mix(altoR(false), altoR(true), F) + 'px'; righe.forEach((e) => { e.style.height = h; }); } }, () => frena());"""+J4[j7:]
r4("panSu = on; barra();","if (!subito) vesti(on); hB = BO5.offsetHeight; panSu = on; barra();")
# pagina progetto: 1 da destra, 2 dalla pillola, 3 dal basso, 4 si gira
r4("() => apriP(n)); b.textContent","(e) => { daP = e.currentTarget; apriP(n); }); b.textContent")
r4("    // pagina di un progetto\n",r"""    // pagina di un progetto
    let daP = null, mP = 1, qP = null; const qui5 = (e) => { const a = R.getBoundingClientRect(), b = e.getBoundingClientRect(), z = k(); return { l: (b.left - a.left) / z, t: (b.top - a.top) / z, r: (a.right - b.right) / z, b: (a.bottom - b.bottom) / z }; };
    const PP = elastico(230, 30, .001, (f) => { const u = cl(f), S = X.prog.style, B = X.wrap.firstElementChild.style, tutta = u === 1; S.visibility = u ? 'visible' : 'hidden'; S.transition = 'none';
      S.transform = 'none'; S.clipPath = S.borderRadius = S.boxShadow = S.opacity = S.overflowY = ''; B.transform = ''; B.opacity = ''; B.transformOrigin = '50% ' + (X.wrap.scrollTop + R.clientHeight / 2) + 'px'; [...X.prog.children].forEach((e) => { e.style.opacity = ''; }); if (!u || tutta) return; S.overflowY = 'hidden';
      if (mP === 1) { S.transform = 'translate3d(' + (1 - u) * 100 + '%,0,0)'; S.borderRadius = 'var(--foglio) 0 0 var(--foglio)'; S.boxShadow = '0 0 40px rgba(20,20,20,.16)'; B.transform = 'translate3d(' + -90 * u + 'px,0,0)'; }
      if (mP === 2 && qP) { const w = 1 - u; S.clipPath = 'inset(' + qP.t * w + 'px ' + qP.r * w + 'px ' + qP.b * w + 'px ' + qP.l * w + 'px round ' + mix(qP.g, 50, u) + 'px)'; S.opacity = cl(u * 7); const o = cl((u - .3) / .5); [...X.prog.children].forEach((e) => { e.style.opacity = o; }); }
      if (mP === 3) { S.transform = 'translate3d(0,' + (1 - u) * 100 + '%,0)'; S.borderRadius = 'var(--foglio) var(--foglio) 0 0'; S.boxShadow = '0 0 40px rgba(20,20,20,.16)'; B.transform = 'scale(' + (1 - .08 * u) + ')'; }
      if (mP === 4) { const z = ' scale(' + (1 - .14 * Math.sin(Math.PI * u)) + ')'; if (u < .5) { S.visibility = 'hidden'; B.transform = 'perspective(1300px) rotateY(' + -180 * u + 'deg)' + z; } else { B.opacity = 0; S.borderRadius = 'var(--foglio)'; S.transform = 'perspective(1300px) rotateY(' + 180 * (1 - u) + 'deg)' + z; } } });
    const dopoP = () => { const e = daP && daP.isConnected ? daP : null; qP = e ? { ...qui5(e), g: 22 } : { l: 16, r: 16, t: 118, b: Math.max(20, R.clientHeight - 118 - X.hero.offsetHeight), g: 36 }; };
""")
r4("X.prog.scrollTop = 0; X.prog.inert = false; X.prog.style.visibility = 'visible'; X.prog.style.transform = 'none'; X.pb.focus({ preventScroll: true }); };","X.prog.scrollTop = 0; X.prog.inert = false; if (!OPZ.prog) { TURNO.prog = TURNO.prog % 4 + 1; DICE('prog', TURNO.prog); } mP = OPZ.prog || TURNO.prog; dopoP(); PP.metti(.002); PP.va(1); X.pb.focus({ preventScroll: true }); };")
i7=J4.index("    const chiudiP = () => {");j7=J4.index("\n",i7)
J4=J4[:i7]+r"""    const chiudiP = (carta, v5) => { X.prog.inert = true; if (carta === true) daP = null; dopoP(); PP.va(0, typeof v5 === 'number' ? v5 : undefined); };
    // dal bordo sinistro verso destra si torna alla scheda
    let bP = null; const giuP = (x, y) => { bP = !X.prog.inert && (x - R.getBoundingClientRect().left) / k() < 32 ? { x, y, u: x, t: performance.now(), v: 0, via: false } : null; };
    const muoviP = (x, y) => { if (!bP) return false; const dx = (x - bP.x) / k(), dy = (y - bP.y) / k(); if (!bP.via) { if (Math.abs(dy) > 8 && Math.abs(dy) >= Math.abs(dx)) { bP = null; return false; } if (dx < 8) return dx > Math.abs(dy); bP.via = true; dopoP(); } const t = performance.now(); bP.v = .6 * bP.v + .4 * (x - bP.u) / k() / Math.max(1, t - bP.t); bP.u = x; bP.t = t; PP.metti(cl(1 - (dx - 8) / (mP === 1 ? 402 : 320), .002, .999)); return true; };
    const fineP = (su) => { if (!bP) return; const b = bP; bP = null; if (!b.via) return; zitto = performance.now() + 350; const v = performance.now() - b.t > 90 ? 0 : b.v; if (su && v > -.2 && ((b.u - b.x) / k() > 80 || v > .4)) chiudiP(false, -v * 2.5); else PP.va(1); };
    X.prog.addEventListener('touchstart', (e) => { const q = e.touches[0]; if (e.touches.length > 1) { fineP(false); return; } giuP(q.clientX, q.clientY); }, { passive: true });
    X.prog.addEventListener('touchmove', (e) => { const q = e.changedTouches[0]; if (muoviP(q.clientX, q.clientY) && e.cancelable) e.preventDefault(); }, { passive: false });
    X.prog.addEventListener('touchend', () => fineP(true)); X.prog.addEventListener('touchcancel', () => fineP(false));
    X.prog.addEventListener('pointerdown', (e) => { if (e.pointerType === 'mouse') giuP(e.clientX, e.clientY); }); X.prog.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') muoviP(e.clientX, e.clientY); }); X.prog.addEventListener('pointerup', (e) => { if (e.pointerType === 'mouse') fineP(true); });"""+J4[j7:]
r4("X.pb.addEventListener('click', chiudiP);","X.pb.addEventListener('click', () => { if (performance.now() >= zitto) chiudiP(); });")
r4("() => { ang = angM = angV = 0; faccia(); if (j !== cur) passaA(j); chiudiP(); });","() => { if (performance.now() < zitto) return; ang = angM = angV = 0; faccia(); if (j !== cur) passaA(j); chiudiP(true); });")
r4("molle: () => ({ f: EP.x,","molle: () => ({ mA, mP, pp: PP.x, f: EP.x,")
# --- 31/12 ore 17.45: tocco sul righello (sui numeri: quello toccato; sulle tacche: la decina)
r4("if (mano) X.rul.scrollLeft = mano.s - (e.clientX - mano.x) / k(); });","if (mano) { if (Math.abs(e.clientX - mano.x) > 4) mosso = true; X.rul.scrollLeft = mano.s - (e.clientX - mano.x) / k(); } });")
r4("mano = { x: e.clientX, s: X.rul.scrollLeft }; tocco = true;","mosso = false; mano = { x: e.clientX, s: X.rul.scrollLeft }; tocco = true;")
r4("    let mano = null;\n","""    let mano = null, mosso = false;
    X.rul.addEventListener('click', (e) => { if (mosso) { mosso = false; return; } if (tasto !== 3 || performance.now() < zitto) return; const b = X.rul.getBoundingClientRect(), z = k(), su = (e.clientY - b.top) / z < 32 ? 50 : 10;
      const n = cl(Math.round((X.rul.scrollLeft + (e.clientX - b.left - b.width / 2) / z) / 11 * 10 / su) * su, 10, 2000), s = n / 10 * 11; clearTimeout(poi); X.num.blur();
      if (Math.abs(X.rul.scrollLeft - s) < 1) { tocco = false; if (n !== altra) metti(n, true); return; } tocco = true; riga(n, true); });
""")
# --- 31/12 ore 18.15: la pagina progetto torna a scorrere
r4("S.boxShadow = S.opacity = S.overflowY = '';","S.boxShadow = S.opacity = ''; S.overflowY = 'auto';")
# «Dal tasto»: gli elementi entrano uno dopo l'altro (triangolo, tacche dal centro, numeri, grammi, Fatto)
r4("    const vesti = (on) => {",r"""    let sfT = 0, sfR = 0, sfO = []; const FAT5 = FON5.firstElementChild, GRA5 = FON5.lastElementChild, TRI5 = X.rul.parentElement.querySelector('svg:last-of-type');
    const MO5 = (t) => t <= 0 ? 0 : 1 - Math.exp(-11.5 * t) * (Math.cos(12.4 * t) + .927 * Math.sin(12.4 * t));
    const sfVia = () => { sfO.forEach((q) => q.e.remove()); sfO = []; cancelAnimationFrame(sfR); sfT = 0; if (calmo.matches) return; sfT = performance.now(); const c = Math.round(altra / 10);
      for (let i = Math.max(0, c - 17); i <= Math.min(200, c + 17); i++) { const e = el('i', 'pointer-events:none;position:absolute;top:28px;width:4px;height:42px;border-radius:2px;background:#141414;transform-origin:50% 100%;transform:scaleY(0);left:' + (169 + 11 * i) + 'px'); e.setAttribute('aria-hidden', 'true'); TAC5.parentElement.append(e); sfO.push({ e, d: Math.abs(i - c) }); }
      const giro = () => { if (!sfT) return; if (performance.now() - sfT > 1000) sfT = 0; sfuma(cl(EP.x)); if (sfT) sfR = requestAnimationFrame(giro); }; sfR = requestAnimationFrame(giro); };
    const sfuma = (u) => { if (!u && performance.now() - sfT > 150) sfT = 0; const t = sfT ? (performance.now() - sfT) / 1000 : 9, w = (a, b) => cl((u - a) / b), via = !sfT && (u === 1 || !u), c = Math.round(altra / 10);
      const da = (e, x, f) => { e.style.opacity = via ? '' : cl(x * 1.4); e.style.transform = via ? '' : f(x); };
      if (!sfT && sfO.length) { sfO.forEach((q) => q.e.remove()); sfO = []; } TAC5.style.opacity = sfO.length ? 0 : via ? '' : w(.2, .5);
      sfO.forEach((q) => { q.e.style.transform = 'scaleY(' + Math.max(0, Math.min(MO5(t - .1 - q.d * .016), w(.05, .4))) + ')'; });
      da(TRI5, Math.min(MO5(t - .05), w(.1, .4)), (x) => 'translateY(' + (1 - x) * 12 + 'px) scale(' + Math.max(0, x) + ')');
      [...NUM5.children].forEach((e, i) => { const d = Math.abs(i * 5 - c); if (d > 20) { e.style.opacity = e.style.transform = ''; return; } da(e, Math.min(MO5(t - .17 - d * .016), w(.25, .5)), (x) => 'translateY(' + (1 - x) * 12 + 'px)'); });
      da(GRA5, Math.min(MO5(t - .26), w(.4, .5)), (x) => 'translateY(' + (1 - x) * 22 + 'px)');
      da(FAT5, Math.min(MO5(t - .35), w(.5, .45)), (x) => 'scale(' + mix(.7, 1, x) + ')'); };
    ['touchstart', 'pointerdown'].forEach((n) => X.rul.addEventListener(n, () => { if (sfT) { sfT = 0; sfuma(cl(EP.x)); } }, { passive: true }));
    const vesti = (on) => {""")
r4("OPZ.chiude || (OPZ.apre || TURNO.righello || 1); };","OPZ.chiude || (OPZ.apre || TURNO.righello || 1); if (on && mA === 2) sfVia(); };")
r4("(mA !== 2 && mA !== 4) ? 1","mA !== 4 ? 1")
r4("TAC5.style.opacity = mA === 2 && !piena ? dentro : '';","if (mA === 2) sfuma(u); else { sfT = 0; if (sfO.length || TRI5.style.transform) sfuma(1); }")
# --- 31/12 sera: chiusura «Dal tasto»: Fatto, tacche dai lati al triangolo, grammi che volano nel tasto, poi il riquadro
i7=J4.index("    const sfVia = () => {");j7=J4.index("    ['touchstart', 'pointerdown'].forEach((n) => X.rul.addEventListener(n, () => { if (sfT)")
J4=J4[:i7]+r"""    let chi = false, sfC = null; const dolce5 = (x) => x * x * (3 - 2 * x);
    const tacche5 = (s) => { const c = Math.round(altra / 10); for (let i = Math.max(0, c - 17); i <= Math.min(200, c + 17); i++) { const e = el('i', 'pointer-events:none;position:absolute;top:28px;width:4px;height:42px;border-radius:2px;background:#141414;transform-origin:50% 100%;transform:scaleY(' + s + ');left:' + (169 + 11 * i) + 'px'); e.setAttribute('aria-hidden', 'true'); TAC5.parentElement.append(e); sfO.push({ e, d: Math.abs(i - c) }); } };
    const via5 = () => { sfO.forEach((q) => q.e.remove()); sfO = []; };
    const sfVia = () => { fineC(); via5(); cancelAnimationFrame(sfR); sfT = 0; if (calmo.matches) return; sfT = performance.now(); tacche5(0);
      const giro = () => { if (!sfT) return; if (performance.now() - sfT > 1000) sfT = 0; sfuma(cl(EP.x)); if (sfT) sfR = requestAnimationFrame(giro); }; sfR = requestAnimationFrame(giro); };
    // i grammi grandi volano nel tasto
    const volo5 = () => { const a = X.hero.getBoundingClientRect(), b = GRA5.getBoundingClientRect(), c = qs[3].getBoundingClientRect(), z = k(), e = GRA5.cloneNode(true), n = e.querySelector('input'); n.removeAttribute('data-x'); n.value = X.num.value; e.setAttribute('aria-hidden', 'true'); e.inert = true;
      const m = el('span', 'position:absolute;visibility:hidden;white-space:nowrap;font-size:46px;font-weight:700;letter-spacing:-0.02em', X.num.value); GRA5.append(m); const w = m.offsetWidth; m.remove(); const B = b.width / z, H5 = b.height / z, x0 = B - 6 - (w + 20) / 2;
      Object.assign(e.style, { position: 'absolute', zIndex: 3, pointerEvents: 'none', boxSizing: 'border-box', width: B + 'px', left: (b.left - a.left) / z + 'px', top: (b.top - a.top) / z + 'px', transform: 'none', opacity: '', transformOrigin: x0 + 'px ' + H5 / 2 + 'px', willChange: 'transform' }); X.hero.append(e);
      return { e, dx: (c.left + c.width / 2 - b.left) / z - x0, dy: (c.top + c.height / 2 - b.top) / z - H5 / 2, giunto: false }; };
    const fineC = () => { if (!sfC) return; const c = sfC; sfC = null; cancelAnimationFrame(c.r); if (c.volo) { c.volo.e.remove(); qs[3].style.opacity = ''; } sfuma(cl(EP.x)); };
    const chiudi5 = (spinta) => { if (mA !== 2 || calmo.matches || EP.x < .15) return false; if (sfC) { sfC.v = 1; sfC.giu = false; return true; }
      const dito = spinta !== undefined; sfC = { q: 0, v: 1, dito, giu: false, volo: tasto === 3 ? volo5() : null, r: 0, t: performance.now() };
      const giro = (t) => { const c = sfC; if (!c) return; c.q += c.v * cl((t - c.t) / 1000, 0, .034); c.t = t; if (c.v > 0 && !c.giu && (c.dito || c.q >= .15)) { c.giu = true; EP.va(0, c.dito ? spinta : undefined); }
        if (c.volo) { const V = c.volo, f = cl(c.dito ? c.q / .2 : (c.q - .08) / .32), e = dolce5(f), s = 1 - .652 * e; V.e.style.transform = 'translate(' + V.dx * e + 'px,' + V.dy * e + 'px) scale(' + s + ')'; V.e.style.opacity = f < .94 ? 1 : 0; qs[3].style.opacity = f < .94 ? cl(1 - f * 6) : 1;
          if (f === 1 && !V.giunto && c.v > 0) { V.giunto = true; if (qs[3].animate) qs[3].animate([{ scale: 1 }, { scale: 1.09 }, { scale: 1 }], { duration: 260, easing: 'ease-out' }); } }
        if (c.v < 0 && c.q <= 0 || c.v > 0 && c.q > .42 && EP.x === 0) { fineC(); return; } sfuma(cl(EP.x)); c.r = requestAnimationFrame(giro); }; sfC.r = requestAnimationFrame(giro); return true; };
    const sfuma = (u) => { if (!u && performance.now() - sfT > 150) sfT = 0; const t = sfT ? (performance.now() - sfT) / 1000 : 9, mezzo = u > 0 && u < 1, via = !sfT && !sfC && !mezzo, c = Math.round(altra / 10), tempo = sfC && !sfC.dito, dito = chi && !tempo;
      const w = (a, b, a2, b2) => tempo ? 1 : dito ? cl((u - a2) / b2) : cl((u - a) / b), y = (d, D) => tempo ? 1 - dolce5(cl((sfC.q - d) / D)) : 1;
      const da = (e, x, f) => { e.style.opacity = via ? '' : cl(x * 1.4); e.style.transform = via ? '' : f(x); };
      if (!sfT && !sfC && !(chi && mezzo)) via5(); else if (!sfO.length && chi && u) tacche5(1); TAC5.style.opacity = sfO.length ? 0 : via ? '' : w(.2, .5, .2, .5);
      sfO.forEach((q) => { q.e.style.transform = 'scaleY(' + Math.max(0, Math.min(MO5(t - .1 - q.d * .016), w(.05, .4, .45 + .015 * q.d, .3), y((17 - q.d) * .009, .15))) + ')'; });
      da(TRI5, Math.min(MO5(t - .05), w(.1, .4, .42, .3), y(.17, .14)), (x) => 'translateY(' + (1 - x) * 12 + 'px) scale(' + Math.max(0, x) + ')');
      [...NUM5.children].forEach((e, i) => { const d = Math.abs(i * 5 - c); if (d > 20) { e.style.opacity = e.style.transform = ''; return; } da(e, Math.min(MO5(t - .17 - d * .016), w(.25, .5, .5 + .012 * d, .26), y((20 - d) * .007, .13)), (x) => 'translateY(' + (1 - x) * 12 + 'px)'); });
      if (sfC && sfC.volo) { GRA5.style.opacity = 0; } else if (dito && mezzo) { GRA5.style.opacity = cl(u * 3); GRA5.style.transform = 'translateY(' + -(1 - u) * hB + 'px)'; } else da(GRA5, Math.min(MO5(t - .26), w(.4, .5, 0, 1), y(.04, .15)), (x) => 'translateY(' + (1 - x) * 22 + 'px)');
      da(FAT5, Math.min(MO5(t - .35), w(.5, .45, .72, .28), y(0, .15)), (x) => 'scale(' + mix(.7, 1, x) + ')'); };
"""+J4[j7:]
r4("    const vesti = (on) => { if (on ?","    const vesti = (on) => { if (!on) chi = true; else if (EP.x <= .001) chi = false; if (on ?")
r4("if (subito) { EP.metti(on ? 1 : 0); frena(); } else { frena(); EP.va(on ? 1 : 0, spinta); } };","if (subito) { fineC(); EP.metti(on ? 1 : 0); frena(); } else { frena(); if (!on && chiudi5(spinta)) return; if (on && sfC) sfC.v = -1; EP.va(on ? 1 : 0, spinta); } };")
# --- 31/12 sera: la pagina progetto si chiude anche trascinandola giù (solo quando è in cima)
r4("let daP = null, mP = 1, qP = null;","let daP = null, mP = 1, mO = 1, qP = null;")
r4("mP = OPZ.prog || TURNO.prog; dopoP();","mP = mO = OPZ.prog || TURNO.prog; dopoP();")
r4("const chiudiP = (carta, v5) => { X.prog.inert = true;","const chiudiP = (carta, v5, giu) => { X.prog.inert = true; mP = giu ? 3 : mO;")
i7=J4.index("    let bP = null; const giuP = ");j7=J4.index("    X.prog.addEventListener('touchstart'")
J4=J4[:i7]+r"""    let bP = null; const giuP = (x, y) => { const bordo = (x - R.getBoundingClientRect().left) / k() < 32, cima = X.prog.scrollTop <= 0; bP = !X.prog.inert && (bordo || cima) ? { x, y, ux: x, uy: y, t: performance.now(), v: 0, via: '', bordo, cima } : null; };
    const muoviP = (x, y) => { if (!bP) return false; const dx = (x - bP.x) / k(), dy = (y - bP.y) / k();
      if (!bP.via) { const giu = bP.cima && dy > Math.abs(dx), lato = bP.bordo && dx > Math.abs(dy); if (!giu && !lato) { if (Math.max(Math.abs(dx), Math.abs(dy)) > 8) bP = null; return false; } if ((giu ? dy : dx) < 8) return true; bP.via = giu ? 'y' : 'x'; mP = giu ? 3 : mO; dopoP(); }
      const Y = bP.via === 'y', t = performance.now(); bP.v = .6 * bP.v + .4 * (Y ? y - bP.uy : x - bP.ux) / k() / Math.max(1, t - bP.t); bP.ux = x; bP.uy = y; bP.t = t;
      PP.metti(cl(1 - ((Y ? dy : dx) - 8) / (Y ? R.clientHeight : mP === 1 ? 402 : 320), .002, .999)); return true; };
    const fineP = (su) => { if (!bP) return; const b = bP; bP = null; if (!b.via) return; zitto = performance.now() + 350; const Y = b.via === 'y', v = performance.now() - b.t > 90 ? 0 : b.v, d = (Y ? b.uy - b.y : b.ux - b.x) / k(); if (su && v > -.2 && (d > (Y ? 130 : 80) || v > .4 && d > 20)) chiudiP(false, Y ? -v * 1000 / R.clientHeight : -v * 2.5, Y); else PP.va(1); };
"""+J4[j7:]
# --- 31/12 sera: la voce Palette del menu apre la sua pagina (pal/ospite.js)
r4("B.left = a.l + 'px'; B.transform = ''; luce(qui); };","B.left = a.l + 'px'; B.transform = ''; luce(qui); if (window.PAG) window.PAG(R, qui, { D, SCORTE, PROG }); };")
