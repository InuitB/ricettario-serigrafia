exec(open('/private/tmp/claude-501/s/415767189965/scratchpad/tela/giro2.py').read())
J=JS
def r3(a,b):
    global J
    assert J.count(a)==1,(J.count(a),a); J=J.replace(a,b)
# --- ombre
i=J.index("R.querySelectorAll('.b1,.b2')");j=J.index("righe.forEach((e, j) => { const d = r.d[j]")
J=J[:i]+r'''const [b1, b2] = [R.querySelector('.b1'), R.querySelector('.b2')], O = {
        A: ['left:-100px;top:131px;width:380px;height:380px;border-radius:var(--pill);filter:blur(70px);opacity:.55;background:' + r.h, 'right:-80px;bottom:-87px;width:357px;height:357px;border-radius:var(--pill);filter:blur(70px);opacity:.65;background:' + r.h, '0 8px 32px rgba(0,0,0,.14)'],
        B: ['display:none', 'display:none', '0 0 64px 4px ' + al(.5) + ', 0 10px 26px -8px ' + al(.3)],
        C: ['inset:0;animation:none;background:' + al(.24), 'display:none', '0 10px 30px -10px rgba(20,20,20,.16)'],
        D: ['inset:0;animation:none;background:linear-gradient(to bottom,' + al(.8) + ',' + al(.42) + ' 26%,' + al(.12) + ' 48%,' + al(0) + ' 64%)', 'display:none', '0 10px 30px -10px rgba(20,20,20,.16)'],
        E: ['display:none', 'display:none', '0 36px 40px -24px ' + al(.8) + ', 0 4px 14px -6px rgba(20,20,20,.10)'] }['@OMBRA@'];
      b1.style.cssText = 'position:absolute;' + O[0]; b2.style.cssText = 'position:absolute;' + O[1]; X.hero.style.boxShadow = O[2];
      '''+J[j:]
# --- animazioni
i=J.index("const disegna = () => {");j=J.index("const chiuso = () =>")
J=J[:i]+r'''const V = @V@, ease = (x) => (x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), apre = (x) => 1 + 1.7 * Math.pow(x - 1, 3) + .7 * Math.pow(x - 1, 2);
    const disegna = () => {
      let a = p, b = p, y1 = da.y, h1 = da.h, sw = 0;
      if (V === 2) { a = ease(cl(p / .52)); b = p <= .5 ? 0 : apre(cl((p - .5) / .5)); y1 = 190; h1 = 196; sw = .5; }
      if (V === 3) { a = b = apre(cl(p)); }
      if (V === 4) { a = ease(cl(p / .52)); b = p <= .46 ? 0 : apre(cl((p - .46) / .54)); y1 = 118; h1 = 196; }
      const fine = fermo && meta, due = V === 2 || V === 4, S = X.hero.style, B = X.blk.style, c = cl(b), t = cl(a), i = 14 * c;
      const y0 = due ? mix(da.y, y1, a) : da.y, h0 = due ? mix(V === 2 ? 196 : da.h, h1, a) : da.h, libero = V === 2 ? 1 : cl((due ? a : b) * 5);
      const prima = V === 2 && p < sw && cur >= 0;
      S.opacity = prima ? 0 : 1;
      S.transform = 'translate3d(0,' + mix(y0, su, b) + 'px,0)' + (V === 3 && !fine ? ' scale(' + (1 + .05 * Math.sin(Math.PI * cl(p))) + ')' : '');
      S.height = fine ? 'auto' : Math.max(40, mix(h0, H, b)) + 'px';
      S.borderBottomLeftRadius = S.borderBottomRightRadius = 'calc(var(--fuori) * ' + libero + ')';
      B.left = B.right = B.top = i + 'px'; B.height = mix(h0, 148, b) + 'px';
      B.borderRadius = 'calc(var(--fuori) - ' + i + 'px)';
      if (libero < 1) B.borderBottomLeftRadius = B.borderBottomRightRadius = 'calc(var(--fuori) * ' + libero + ')';
      X.cod.style.transform = 'translate(' + mix(22, 20, b) + 'px,18px) scale(' + mix(s0, 1, b) + ')';
      X.ln.style.opacity = cl(1 - c * 4); X.met.style.opacity = cl((c - .45) / .4);
      X.rest.style.opacity = cl((c - .25) / .5); X.rest.style.transform = 'translateY(' + (1 - c) * 36 + 'px)';
      const M = X.main.style; M.opacity = V === 3 ? cl(1 - p * 1.5) : 1; M.transform = V === 3 ? 'scale(' + (1 - .12 * cl(p)) + ')' : ''; M.transformOrigin = '50% ' + (da.y - 174) + 'px';
      cards.forEach((e, j) => { const n = j - cur, Z = e.style;
        if (cur < 0) { Z.transform = Z.visibility = Z.boxShadow = ''; return; }
        if (!n) { if (prima) { Z.visibility = 'visible'; Z.transform = 'translate3d(0,' + (y0 - da.y) + 'px,0)'; } else Z.visibility = 'hidden'; return; }
        let d = 0;
        if (V === 1) d = n < 0 ? -p * (da.y + 24) : p * (890 - da.sotto + 34 * Math.min(8, n - 1));
        if (V === 2) { const q = pos[j], k2 = cl(j - primoVis, 0, 7), arrivo = 752 + k2 * 11; d = q > 900 ? mix(0, arrivo - q, t) : mix(0, arrivo - q, t); d += 190 * ease(c); }
        if (V === 4) { d = mix(0, 76 - pos[j], t); Z.visibility = t > .995 ? 'hidden' : ''; }
        Z.transform = d ? 'translate3d(0,' + d + 'px,0)' : ''; });
      const u = V === 2 ? t : due ? t : c;
      X.lh.style.opacity = cl(1 - u * 2.4); X.lh.style.transform = 'translateY(' + -18 * u + 'px)'; X.lh.style.pointerEvents = u > .1 ? 'none' : 'auto';
      X.nav.style.transform = 'translateY(' + 130 * u + 'px)'; X.act.style.transform = 'translateY(' + 130 * (1 - b) + 'px)';
      X.dh.style.opacity = cl((c - .35) / .5); X.dh.style.transform = 'translateY(' + -14 * (1 - c) + 'px)';
      X.glow.style.opacity = c;
    };
    '''+J[j:]
r3("let p = 0, v = 0,","let pos = [], primoVis = 0, piano = 1, p = 0, v = 0,")
r3("for (let n = 0; n < N; n++)","if (V > 1) { const D2 = [0, 0, .92, .5, .78][V] * (meta ? 1 : .8); p = cl(p + (meta ? 1 : -1) * dt * piano / D2); v = 0; } else for (let n = 0; n < N; n++)")
J=J.replace("* dt / N; p += v * dt / N;","* dt * piano / N; p += v * dt * piano / N;")
r3("cur = i; su = 118;","cur = i; su = 118; pos = cards.map((e) => (e.getBoundingClientRect().top - r0.top) / q); primoVis = Math.max(0, cards.findIndex((e, j) => e.style.display !== 'none' && (pos[j + 1] === undefined || pos[j + 1] > pos[j] + 4)));")
r3("cl(1 - dy / 460, .2, 1)","cl(1 - dy / 460, .02, 1)")
r3("    let tira = null;","    if (X.lento) X.lento.addEventListener('click', () => { piano = piano === 1 ? .18 : 1; X.lento.setAttribute('aria-pressed', piano !== 1); X.lento.style.background = piano === 1 ? '#FFFFFF' : '#1430FA'; X.lento.style.color = piano === 1 ? '#141414' : '#FFFFFF'; txt(X.lento, piano === 1 ? 'Al rallentatore' : 'Velocità normale'); });\n    let tira = null;")
r3("if (START !== 'lista') apri(10, true);","if (START !== 'lista') apri(@IND@, true);")
LENTO=f'<div style="position: absolute; left: 0; right: 0; top: 10px; z-index: 40; display: flex; justify-content: center"><button class="p" data-x="lento" type="button" aria-pressed="false" style="height: 44px; border-radius: var(--pill); border: 0; padding: 0 20px; background: {SU}; box-shadow: var(--rilievo); color: {INKC}; {FF}; font-size: 15px; font-weight: 700">Al rallentatore</button></div>'
def pagina(p,tt,v,o,st,ind,lento):
    js=J.replace('@DATI@',json.dumps(DD,ensure_ascii=False,separators=(',',':'))).replace('@START@',st).replace('@V@',str(v)).replace('@OMBRA@',o).replace('@IND@',str(ind))
    assert not re.search(r'@[A-Z]+@',js)
    tav(p,tt,corpo+(LENTO if lento else ''),js)
    s=FILES[p]['src'].replace('</style>',CSS2+'\n</style>',1).replace('<div style="width: 402px; height: 874px;','<div ref="{{root}}" style="width: 402px; height: 874px;',1)
    open(B+'tela/project/'+p+'.dc.html','w').write(s)
    cls=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    loc=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:'<script>class DCLogic{constructor(){this.props={};this.state={}}}\n'+cls+'\nconst co=new Component();co.root.current=document.querySelector("[ref]");co.componentDidMount()</script>',s,flags=re.S)
    loc=loc.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+'tela/vista/'+p+'.dc.html','w').write(loc)
ANIM=[('Il mazzo si divide (quella di ora)','La card sale al suo posto e si allarga.','quelle sopra escono in alto, quelle sotto escono in basso.'),('Si sfila dal mazzo e si apre','Prima il mazzo scende e la card resta libera, intera. Poi si apre.','si raccolgono in un mazzetto in fondo allo schermo, poi escono in basso.'),('Viene avanti','La card si stacca verso di te e si apre.','restano al loro posto, si allontanano e svaniscono tutte insieme.'),('Il mazzo si chiude dietro','Le card si richiudono una sull’altra dietro quella scelta. Poi si apre.','si nascondono dietro la card scelta.')]
OMB=[('A','come nell’app originale'),('B','alone attorno alla scheda'),('C','fondo tinto'),('D','luce dall’alto'),('E','ombra solo sotto')]
stri=json.load(open(B+'tela/strisce.json')) if os.path.exists(B+'tela/strisce.json') else {}
bd=idx['boards'];nt=idx['notes']
for n,(a,b_,c_) in enumerate(ANIM,1):
    k=f'G3-anim{n}';pagina(k,f'{n} · {a}',n,'E','lista',10,True)
    bd[k+'.dc.html']=dict(x=0,y=(n-1)*1000,w=402,h=874,title=f'{n} · {a}',page='anim',is_interactive=True,radius=50)
    if str(n) in stri:
        f=k+'-passi';tav(f,f'{n} · Fotogrammi',f'<div style="padding: 0 0 0 8px; display: flex; flex-direction: column; gap: 14px"><h1 style="margin: 0; font-size: 40px; line-height: 1.15; letter-spacing: -0.02em">{n} · {a}</h1><p style="margin: 0; font-size: 24px; line-height: 1.35">{b_}<br><b>Le altre card:</b> {c_}</p><img src="{stri[str(n)]}" alt="Cinque momenti dell’animazione, da sinistra a destra" style="display: block; width: 1500px; height: 646px; margin-top: 14px; margin-left: -8px"></div>',w=1500,h=874,inter=False)
        open(B+'tela/project/'+f+'.dc.html','w').write(FILES[f]['src'])
        bd[f+'.dc.html']=dict(x=482,y=(n-1)*1000,w=1500,h=874,title=f'{n} · Fotogrammi',page='anim')
for m,(l,d) in enumerate(OMB):
    for q,(ind,nn) in enumerate(((10,'blu'),(0,'giallo'))):
        k=f'G3-ombra{l}-{nn}';pagina(k,f'{l} · {d}',1,l,'scheda',ind,False)
        bd[k+'.dc.html']=dict(x=m*482,y=q*1000,w=402,h=874,title=f'{l} · {d}',page='ombre',is_interactive=True,radius=50)
idx['pages']=[dict(id='anim',name='Animazioni'),dict(id='ombre',name='Ombre')]+idx['pages']
idx['launch']=dict(view='canvas',page='anim');idx['order']=list(bd)
json.dump(idx,open(B+'tela/project/canvas.json','w'),ensure_ascii=False,indent=1)
open(B+'tela/vista/strip.html','w').write('''<!doctype html><meta charset="utf-8"><style>body{margin:0;width:1500px;height:646px;overflow:hidden;background:#F2F2F0}div{position:absolute;top:0;width:284px;height:618px;overflow:hidden;border-radius:calc(50px * .7065);box-shadow:0 0 0 1.5px rgba(20,20,20,.16)}iframe{border:0;width:402px;height:874px;transform:scale(.7065);transform-origin:0 0}</style><script>
const n=new URLSearchParams(location.search).get('n'),T=[1,.75,.5,.25,0],PP={1:[0,.3,.6,.85,1],2:[0,.25,.48,.68,1],3:[0,.12,.28,.5,1],4:[0,.22,.42,.65,1]}[n];
PP.forEach((p,i)=>{document.write('<div style="left:'+(4+i*301.5)+'px"><iframe data-p="'+p+'" src="G3-anim'+n+'.dc.html"></iframe></div>')});
onload=async()=>{for(const f of document.querySelectorAll('iframe')){const d=f.contentDocument,w=f.contentWindow,q=x=>d.querySelector('[data-x='+x+']'),p=+f.dataset.p;q('lento').parentElement.style.display='none';if(!p)continue;d.querySelectorAll('.k')[3].click();const b=q('blk');b.setPointerCapture=()=>{};const e=(t,y)=>b.dispatchEvent(new w.PointerEvent(t,{clientY:y,clientX:200,pointerId:1,bubbles:true}));e('pointerdown',0);e('pointermove',10);e('pointermove',p==1?.01+6:(1-p)*460)}document.title='pronto'}
</script>''')
print(len(bd),{k:len(FILES[k]['src']) for k in FILES if k.startswith('G3')})
