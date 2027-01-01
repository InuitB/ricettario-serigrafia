import json,os,html
B='/private/tmp/claude-501/s/415767189965/scratchpad/'
D=json.load(open(B+'dati-tela.json'));R={r['c']:r for r in D['r']};M=D['m'];INK=D['ink']
FB='/_blob/d925e104ab3a65eed60fd5d2752c529e';FR='/_blob/98d1f07a6b6a417351842d888de68aff'
IT={'VIOLET':'Viola','YELLOW':'Giallo','GREEN':'Verde','BLUE':'Blu','ORANGE':'Arancio','BLACK':'Nero','WHITE':'Bianco','RED':'Rosso','MAGENTA':'Magenta','OCHRE':'Ocra','VERMILION':'Vermiglio','OPAQUE WHITE':'Bianco coprente','TRANSPARENT BASE':'Base trasparente','GOLD YELLOW FLUO':'Giallo oro fluo','BLACK QUADRI':'Nero quadricromia','BLUE QUADRI':'Blu quadricromia','YELLOW QUADRI':'Giallo quadricromia','GREEN FLUO':'Verde fluo','PINK FLUO':'Rosa fluo','RED FLUO':'Rosso fluo','ORANGE FLUO':'Arancio fluo','YELLOW FLUO':'Giallo fluo'}
def iname(c):
    n=INK.get(c,'').split(' - ')[-1].strip(); return IT.get(n,n.capitalize())
BG,SU,INKC,GR,HL,AC='#F2F2F0','#FFFFFF','#141414','#63625D','rgba(20,20,20,.10)','#1430FA'
def lum(h):
    f=lambda v:(v/12.92 if v<=.03928 else((v+.055)/1.055)**2.4);r,g,b=[f(int(h[i:i+2],16)/255) for i in(1,3,5)];return .2126*r+.7152*g+.0722*b
def fg(h): L=lum(h);return '#141414' if (L+.05)/.056>=(1.05)/(L+.05) else '#FFFFFF'
P={'back':'<path d="M14.5 5 8 12l6.5 7"/>','star':'<path d="m12 4 2.5 5.1 5.6.8-4 4 .9 5.6-5-2.7-5 2.7.9-5.6-4-4 5.6-.8z"/>','edit':'<path d="M5 19l1-4L16 5l3 3L9 18z"/>','plus':'<path d="M12 5v14M5 12h14"/>','search':'<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4"/>','filter':'<path d="M4 7h16M7 12h10M10 17h4"/>','print':'<path d="M7 9V4h10v5M7 17H4V9h16v8h-3M7 14h10v6H7z"/>','mix':'<path d="M4 11h16a8 8 0 0 1-16 0zM14 11l4-7"/>','flask':'<path d="M9 4h6M10 4v6l-5 8.5c-.6 1 .1 1.5 1 1.5h12c.9 0 1.600-.5 1-1.500L14 10V4"/>','pal':'<path d="M12 4a8 8 0 1 0 0 16c1.500 0 1.800-1 1.300-2-.6-1.300.2-2.500 1.700-2.500H17a3 3 0 0 0 3-3.200C20 7.500 16.500 4 12 4z"/><circle cx="8.500" cy="11" r=".6"/><circle cx="12" cy="8.500" r=".6"/><circle cx="15.500" cy="10.500" r=".6"/>','box':'<path d="m12 3.500 7.500 4.200v8.600L12 20.500l-7.500-4.200V7.700zM4.500 7.700 12 12l7.500-4.300M12 12v8.500"/>','scan':'<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M8 8v8M12 8v8M16 8v8"/>','check':'<path d="m5 12.500 4.500 4.500L19 7.500"/>','x':'<path d="M6 6l12 12M18 6 6 18"/>'}
def ic(n,s=22,w=2): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex: none; display: block">{P[n]}</svg>'
FF="font-family: Nebulica, 'Space Grotesk', system-ui, sans-serif"
def rnd(i,l,bg=SU,c=INKC,href=None,s=44):
    st=f'width: {s}px; height: {s}px; border-radius: var(--pill); border: 0; padding: 0; background: {bg}; color: {c}; display: flex; align-items: center; justify-content: center; flex: none; box-sizing: border-box'+('; box-shadow: var(--rilievo)' if bg==SU else '')
    return f'<a class="p" href="{href}" aria-label="{l}" style="{st}; text-decoration: none">{ic(i)}</a>' if href else f'<button class="p" type="button" aria-label="{l}" style="{st}">{ic(i)}</button>'
def pill(t,i=None,h=56,bg=INKC,c='#FFFFFF',fs=17,x='flex: 1 1 0'):
    if bg==SU: x+='; box-shadow: var(--rilievo)'
    return f'<button class="p" type="button" style="height: {h}px; border-radius: var(--pill); border: 0; padding: 0 20px; background: {bg}; color: {c}; {FF}; font-weight: 700; font-size: {fs}px; display: flex; align-items: center; justify-content: center; gap: 10px; white-space: nowrap; box-sizing: border-box; {x}">{ic(i) if i else ""}{t}</button>'
def cod(c,s,col):
    if len(c)>7 and s>60: s=60
    if len(c)>11 and s==26: s=21
    a,_,u=c.rpartition(' ');a=a.replace('Pantone ','').replace('Orange ','Orange ')
    return f'<span style="font-weight: 700; font-size: {s}px; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; color: {col}">{a}<span style="font-weight: 400"> {u}</span></span>'
def nome(r): return r['n']
def tab(D_,on,act=None):
    T=[('flask','Ricette',D_+'1-ricette'),('pal','Palette',None),('box','Magazzino',D_+'3-magazzino')]
    f=lambda p:p+'.dc.html' if p else '#'
    if D_=='A': f=lambda p:('Main.dc.html' if p=='A1-ricette' else p+'.dc.html') if p else '#'
    o=''
    for k,(i,l,h) in enumerate(T):
        a=k==on
        o+=f'<a href="{f(h)}" style="flex: 1 1 0; height: 56px; border-radius: var(--pill); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; text-decoration: none; font-size: 13px; line-height: 1; font-weight: 700; color: {AC if a else INKC}; background: {"rgba(20,48,250,.09)" if a else "transparent"}">{ic(i)}{l}</a>'
    if D_=='C':
        o+=f'<a class="p" href="{act[2]}" style="flex: 1 1 0; height: 56px; border-radius: var(--pill); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; text-decoration: none; font-size: 13px; line-height: 1; font-weight: 700; color: #FFFFFF; background: {INKC}">{ic(act[0])}{act[1]}</a>'
    bar=f'<nav style="flex: 1 1 0; height: 68px; border-radius: var(--pill); padding: 6px; box-sizing: border-box; background: #FFFFFF; box-shadow: 0 8px 24px rgba(20,20,20,.12), 0 1px 3px rgba(20,20,20,.08); display: flex; gap: 2px">{o}</nav>'
    ex=f'<a class="p" href="{act[2]}" aria-label="{act[1]}" style="width: 68px; height: 68px; border-radius: var(--pill); flex: none; background: {INKC}; color: #FFFFFF; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(20,20,20,.20)">{ic(act[0],26)}</a>' if D_=='B' else ''
    return f'<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 116px; z-index: 2; pointer-events: none; background: linear-gradient(to top, {BG} 34%, rgba(242,242,240,0))"></div><div style="position: absolute; left: 16px; right: 16px; bottom: 22px; z-index: 25; display: flex; gap: 10px">{bar}{ex}</div>'
def testa(t,b): return f'<header style="position: absolute; left: 0; right: 0; top: 0; z-index: 25; padding: 62px 16px 12px; background: {BG}; display: flex; align-items: center; gap: 8px"><h1 style="margin: 0; flex: 1 1 0; font-size: 32px; line-height: 44px; letter-spacing: -0.02em; font-weight: 700">{t}</h1>{b}</header>'
def seg(L,h=48,pre='s',bg='rgba(20,20,20,.07)'):
    n=len(L);b=''.join(f'<button type="button" onClick="{{{{{pre}{i}}}}}" style="position: relative; flex: 1 1 0; height: {h}px; margin: -4px 0; border: 0; padding: 0; border-radius: var(--pill); background: transparent; {FF}; font-size: 16px; font-weight: 700; color: {INKC}; white-space: nowrap">{t}</button>' for i,t in enumerate(L))
    return f'<div style="position: relative; height: {h}px; border-radius: var(--pill); padding: 4px; box-sizing: border-box; background: {bg}; display: flex; flex: none"><div style="position: absolute; left: 4px; right: 4px; top: 4px; bottom: 4px"><div class="seg" style="width: {100/n:.3f}%; height: 100%; border-radius: var(--pill); background: #FFFFFF; box-shadow: 0 2px 8px rgba(20,20,20,.14); transform: translateX({{{{{pre}pos}}}})"></div></div>{b}</div>'
def dosi(r,big=38,h=68,chk=False,nm=True,static=None,pad=0):
    if len(r['d'])>4 and h>60: big,h=min(big,34),66
    o='';tot=sum(d for _,d in r['d'])
    for i,(k,d) in enumerate(r['d']):
        g=f'{d/tot*static:.1f}'.replace('.',',') if static else f'{{{{g{i}}}}}'
        c=f'<button type="button" onClick="{{{{t{i}}}}}" aria-label="Pesato {k}" style="width: 44px; height: 44px; border-radius: var(--dentro); padding: 0; flex: none; border: 2px solid {INKC}; background: {{{{b{i}}}}}; color: {{{{c{i}}}}}; display: flex; align-items: center; justify-content: center">{ic("check",22,2.6)}</button>' if chk else ''
        o+=f'<div style="min-height: {h}px; display: flex; align-items: center; gap: 12px; padding: 0 {pad}px; border-top: {"0" if i==0 else "1px solid "+HL}">{c}<div style="flex: 1 1 0; min-width: 0"><div style="font-size: {19 if big>30 else 17}px; line-height: 1.2; font-weight: 700">{k}</div>{f"""<div style="font-size: 14px; line-height: 1.3; color: {GR}">{iname(k)}</div>""" if nm else ""}</div><div style="font-size: {big}px; line-height: 1; font-weight: 700; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; white-space: nowrap">{g}<span style="font-size: {max(15,big//2)}px; font-weight: 400; letter-spacing: 0"> g</span></div></div>'
    return o
def js_q(r,n0=1):
    tot=sum(d for _,d in r['d']);n=len(r['d'])
    return f'''state = {{ q: 0, done: {{}} }};
  renderVals() {{
    const Q = [100, 300, 500, 1000], d = {json.dumps([d/tot for _,d in r['d']])}, q = this.state.q, v = {{ spos: (q * 100) + '%' }};
    Q.forEach((_, i) => {{ v['s' + i] = () => this.setState({{ q: i, done: {{}} }}); }});
    let left = 0;
    d.forEach((x, i) => {{ const on = !!this.state.done[i]; if (!on) left++; v['g' + i] = (x * Q[q]).toFixed(1).replace('.', ','); v['b' + i] = on ? '#141414' : 'transparent'; v['c' + i] = on ? '#FFFFFF' : 'transparent'; v['t' + i] = () => this.setState({{ done: {{ ...this.state.done, [i]: !on }} }}); }});
    v.stato = left ? (left === 1 ? 'Ne manca 1' : 'Ne mancano ' + left) : 'Tutto pesato';
    return v;
  }}'''
JS_F='''state = { f: 0 };
  renderVals() { const f = this.state.f; return { spos: (f * 100) + '%', s0: () => this.setState({ f: 0 }), s1: () => this.setState({ f: 1 }), tutti: f === 0 }; }'''
JS_0='renderVals() { return {}; }'
FILES={}
def tav(path,title,body,js=JS_0,w=402,h=874,bg=BG,inter=True,fill=False):
    root=(f'width: {w}px; height: {h}px; ' if not fill else 'height: 100vh; min-height: 720px; ')+f'box-sizing: border-box; position: relative; overflow: hidden; background: {bg}; color: {INKC}; {FF}; font-feature-settings: \'calt\' 0, \'liga\' 0, \'dlig\' 0; -webkit-font-smoothing: antialiased'
    FILES[path]=dict(title=title,w=w,h=h,inter=inter,fill=fill,src=f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
@font-face{{font-family:Nebulica;src:url({FB});font-weight:700}}
@font-face{{font-family:Nebulica;src:url({FR});font-weight:400}}
:root{{--dentro:22px;--gap:14px;--fuori:calc(var(--dentro) + var(--gap));--foglio:calc(28px + 22px);--lato:calc(24px + var(--gap));--pill:999px;--rilievo:0 0 0 1px rgba(20,20,20,.12),0 1px 1px 1px rgba(20,20,20,.07),0 3px 8px -1px rgba(20,20,20,.12)}}
body{{margin:0}}
button,a{{cursor:pointer;-webkit-tap-highlight-color:transparent}}
.p{{transition:transform .58s cubic-bezier(.18,1.9,.35,1)}}
.p:active{{transform:scale(.965);transition:transform .12s cubic-bezier(.3,0,.35,1)}}
.seg{{transition:transform .42s cubic-bezier(.22,1.6,.36,1)}}
.s{{scrollbar-width:none}}.s::-webkit-scrollbar{{display:none}}
input::placeholder{{color:#63625D}}
@media (prefers-reduced-motion:reduce){{.p,.seg{{transition:none}}}}
</style>
</helmet>
<div style="{root}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  {js}
}}
</script>
</body>
</html>
''')
def scroll(b,top=118,x='',pb=124): return f'<main class="s" style="position: absolute; left: 0; right: 0; top: {top}px; bottom: 0; overflow-y: auto; padding: 4px 16px {pb}px; box-sizing: border-box; {x}">{b}</main>'
CARD=f'background: {SU}; border-radius: var(--fuori); box-shadow: 0 1px 2px rgba(20,20,20,.05), 0 8px 24px rgba(20,20,20,.05)'
import sys
SEL=sys.argv[1] if len(sys.argv)>1 else '286 U';r0=R[SEL]
lista=['121 U','137 U','Orange 021 U','200 U','486 U','190 U','2036 U','234 U','2091 U','2372 U','286 U','2925 U','283 U','3405 U','7487 U','336 U','2305 U','Black 6 U']
MM=sorted(M,key=lambda m:int(m['i'].split()[1]))
low=sorted([m for m in MM if m['g']<m['s']],key=lambda m:m['g']);ok=[m for m in MM if m['g']>=m['s']]
kg=lambda g:'0 g' if g==0 else (f'{g} g' if g<1000 else f'{g/1000:.2f}'.replace('.',',')+' kg')
def bar_(g): 
    n,x=divmod(g,1000); return 'Finito' if g==0 else (f'{n} {"pieno" if n==1 else "pieni"} + {x} g' if n else f'1 aperto')
TOT=f"{sum(m['g'] for m in M)/1000:.1f}".replace('.',',')
def tagl(m): return f'<span style="font-size: 14px; line-height: 1.3; color: {GR}">{bar_(m["g"])}</span>'
COLI={'Viola':'#6C4A9E','Giallo':'#FFD21F','Verde':'#1E9E5A','Blu':'#1F4FA8','Arancio':'#FF7A1F','Nero':'#1B1B1B','Bianco':'#FFFFFF','Rosso':'#D9303A','Magenta':'#D0267A','Ocra':'#B98A35','Vermiglio':'#E8472F','Bianco coprente':'#FFFFFF','Base trasparente':'#E9E9E6','Giallo oro fluo':'#FFC400','Nero quadricromia':'#1B1B1B','Blu quadricromia':'#0A8FD6','Giallo quadricromia':'#FFE100','Verde fluo':'#3BEA5B','Rosa fluo':'#FF5FB0','Rosso fluo':'#FF4A4A','Arancio fluo':'#FF8A2B','Giallo fluo':'#E8FF2B'}
dot=lambda m,s=44:f'<span aria-hidden="true" style="width: {s}px; height: {s}px; border-radius: var(--pill); flex: none; box-sizing: border-box; background: {COLI.get(iname(m["i"]),"#ccc")}; border: 1px solid rgba(20,20,20,.14)"></span>'
# ---------- campi nuova ricetta
def campo(l,v,x='',col=SU): return f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 14px; font-weight: 700; {x}">{l}<input type="text" value="{v}" style="height: 44px; border-radius: var(--pill); border: 1px solid rgba(20,20,20,.22); padding: 0 18px; box-sizing: border-box; width: 100%; background: {col}; color: {INKC}; {FF}; font-size: 17px; font-weight: 400"></label>'
def righe_ink(col=SU):
    return ''.join(f'<div style="display: flex; gap: 8px; align-items: center"><input type="text" aria-label="Inchiostro" value="{a}" style="flex: 1 1 0; min-width: 0; height: 44px; border-radius: var(--pill); border: 1px solid rgba(20,20,20,.22); padding: 0 18px; box-sizing: border-box; background: {col}; {FF}; font-size: 17px; font-weight: 700"><input type="text" aria-label="Grammi" value="{g}" style="width: 104px; height: 44px; border-radius: var(--pill); border: 1px solid rgba(20,20,20,.22); padding: 0 18px; box-sizing: border-box; text-align: right; background: {col}; {FF}; font-size: 17px; font-weight: 700">{rnd("x","Togli",bg="rgba(20,20,20,.07)")}</div>' for a,g in(('AS 25','20,0'),('AS 15','10,0'),('AS 90','10,0')))
tot40=f'<div style="display: flex; justify-content: space-between; align-items: center; font-size: 15px"><button type="button" style="height: 44px; border: 0; padding: 0 16px; border-radius: var(--dentro); background: rgba(20,48,250,.09); color: {AC}; {FF}; font-size: 16px; font-weight: 700; display: flex; align-items: center; gap: 6px">{ic("plus",18)}Inchiostro</button><span><b>40,0 g</b> su 40</span></div>'
# ========== A PILA
c=''
for i,k in enumerate(lista):
    r=R[k];f=fg(r['h'])
    c+=f'<a class="k" href="A2-scheda.dc.html" style="position: sticky; top: 0; display: block; height: 196px; margin-top: {0 if i==0 else -108}px; border-radius: var(--fuori); box-sizing: border-box; padding: 18px 22px; background: {r["h"]}; color: {f}; text-decoration: none; box-shadow: 0 -8px 14px -8px rgba(20,20,20,.22)"><span style="display: flex; align-items: center; justify-content: space-between; gap: 12px">{cod(k,34,f)}<span style="font-size: 15px; font-weight: 400; text-align: right">{nome(r)}</span></span></a>'
tav('Main','A · Ricette',testa('Ricette',rnd('search','Cerca')+rnd('filter','Filtra')+rnd('plus','Nuova ricetta',INKC,'#FFFFFF','A4-nuova.dc.html'))+scroll(c)+tab('A',0))
top=lambda h,x='',c=INKC,b=SU:f'<header style="position: absolute; left: 16px; right: 16px; top: 62px; z-index: 25; display: flex; align-items: center; gap: 8px">{rnd("back","Torna alle ricette",b,c,h)}<span style="flex: 1 1 0"></span>{rnd("star","Preferita",b,c)}{rnd("edit","Modifica",b,c)}</header>'
QL=['100 g','300 g','500 g','1 kg'];f0=fg(r0['h'])
sotto=f'<div style="position: absolute; left: 16px; right: 16px; bottom: 34px; z-index: 25; display: flex; gap: 10px">{pill("Etichetta","print",bg=SU,c=INKC)}{pill("Mescola","mix")}</div>'
tav('A2-scheda','A · Scheda',top('Main.dc.html')+scroll(f'<section style="{CARD}; padding: 14px; display: flex; flex-direction: column; gap: 14px"><div style="height: 148px; border-radius: var(--dentro); background: {r0["h"]}; color: {f0}; padding: 18px 20px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between">{cod(SEL,68,f0)}<div style="display: flex; justify-content: space-between; font-size: 17px"><span style="font-weight: 700">{nome(r0)}</span><span>pag. {int(float(r0["p"]))} · {r0["k"]}</span></div></div>{seg(QL,44)}<div style="padding: 0 6px">{dosi(r0,42,82)}</div></section>',118,pb=120)+sotto,js_q(r0))
def riga(m,h=76,last=False,lowtag=True):
    t=m['g']<m['s'];tag=f'<span style="font-size: 14px; font-weight: 700; color: #B3261E">{"Finito" if m["g"]==0 else "Da riordinare"}</span>' if t and lowtag else tagl(m)
    return f'<div style="min-height: {h}px; display: flex; align-items: center; gap: 14px; padding: 0 18px 0 14px; box-sizing: border-box; border-top: {"0" if last else "1px solid "+HL}">{dot(m)}<div style="flex: 1 1 0; min-width: 0"><div style="font-size: 19px; line-height: 1.2; font-weight: 700">{m["i"]}</div><div style="font-size: 14px; line-height: 1.3; color: {GR}">{iname(m["i"])}</div></div><div style="text-align: right"><div style="font-size: 24px; line-height: 1.1; font-weight: 700; letter-spacing: -0.02em; font-variant-numeric: tabular-nums">{kg(m["g"])}</div>{tag}</div></div>'
A3=''.join(f'<div style="{CARD}">{riga(m,72,True)}</div>' for m in low)
A3b=''.join(f'<div style="{CARD}">{riga(m,72,True)}</div>' for m in ok)
SEGM=seg([f'Tutti {len(M)}',f'Da riordinare {len(low)}'],48)
tav('A3-magazzino','A · Magazzino',testa('Magazzino',rnd('search','Cerca')+rnd('scan','Scansiona',INKC,'#FFFFFF'))+scroll(f'<div style="display: flex; flex-direction: column; gap: 10px">{SEGM}{A3}<sc-if value="{{{{tutti}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display: flex; flex-direction: column; gap: 10px">{A3b}</div></sc-if></div>')+tab('A',2),JS_F)
mini=''.join(f'<div style="height: 88px; border-radius: var(--fuori) var(--fuori) 0 0; margin-top: {0 if i==0 else -24}px; background: {R[k]["h"]}"></div>' for i,k in enumerate(lista[:12]))
FORM=lambda col:f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px">{campo("Pantone","286 U",col=col)}{campo("Colore (HEX)","3255A4",col=col)}{campo("Famiglia","Blu",col=col)}{campo("Pagina","128",col=col)}</div><div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 14px; font-weight: 700">Inchiostri, dose su 40 g</div>{righe_ink(col)}{tot40}</div>'
tav('A4-nuova','A · Nuova ricetta',f'<div style="position: absolute; inset: 118px 16px 0; ">{mini}</div><a href="Main.dc.html" aria-label="Chiudi" style="position: absolute; inset: 0; background: rgba(20,20,20,.42)"></a><section style="position: absolute; left: 10px; right: 10px; bottom: 10px; background: {SU}; border-radius: var(--foglio); padding: 22px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px"><div aria-hidden="true" style="position: absolute; top: 9px; left: calc(50% - 18px); width: 36px; height: 5px; border-radius: var(--pill); background: rgba(20,20,20,.20); align-self: center"></div><div style="display: flex; align-items: center; justify-content: space-between"><h1 style="margin: 0; font-size: 28px; line-height: 44px; letter-spacing: -0.02em">Nuova ricetta</h1>{rnd("x","Chiudi","rgba(20,20,20,.07)",INKC,"Main.dc.html")}</div>{FORM(SU)}<div style="display: flex">{pill("Salva ricetta")}</div></section>')
# ========== B ELENCO
fam=[('Gialli e arancioni',['121 U','137 U','Orange 021 U']),('Rossi e rosa',['200 U','486 U','190 U','2036 U']),('Viola e blu',['234 U','2091 U','2372 U','286 U','2925 U','283 U']),('Verdi e neri',['3405 U','7487 U','336 U','2305 U','Black 6 U'])]
def rb(k,first):
    r=R[k];return f'<a class="p" href="B2-scheda.dc.html" style="height: 72px; display: flex; align-items: center; gap: 14px; padding: 0 18px 0 14px; box-sizing: border-box; text-decoration: none; color: {INKC}; border-top: {"0" if first else "1px solid "+HL}"><span aria-hidden="true" style="width: 72px; height: 44px; border-radius: var(--dentro); background: {r["h"]}; flex: none"></span><span style="flex: 1 1 0; min-width: 0">{cod(k,24,INKC)}</span><span style="font-size: 15px; color: {GR}; text-align: right">{nome(r)}</span></a>'
b=''.join(f'<section><h2 style="position: sticky; top: 0; z-index: 2; margin: 0; padding: 10px 14px; background: {BG}; font-size: 16px; line-height: 20px; font-weight: 700">{n}</h2><div style="{CARD}">{"".join(rb(k,i==0) for i,k in enumerate(L))}</div></section>' for n,L in fam)
cerca=f'<div style="position: absolute; left: 16px; right: 16px; top: 118px; z-index: 25; display: flex; gap: 8px"><label style="flex: 1 1 0; height: 44px; border-radius: var(--dentro); background: {SU}; display: flex; align-items: center; gap: 8px; padding: 0 16px; box-sizing: border-box">{ic("search",20)}<input type="search" aria-label="Cerca" placeholder="Codice o nome" style="flex: 1 1 0; min-width: 0; border: 0; outline-offset: 4px; background: transparent; {FF}; font-size: 17px"></label>{rnd("filter","Filtra")}</div>'
tav('B1-ricette','B · Ricette',testa('Ricette','')+cerca+scroll(f'<div style="display: flex; flex-direction: column; gap: 10px">{b}</div>',174)+tab('B',0,('plus','Nuova ricetta','B4-nuova.dc.html')))
tav('B2-scheda','B · Scheda',f'<div style="position: absolute; left: 0; right: 0; top: 0; height: 330px; background: {r0["h"]}; color: {f0}; box-sizing: border-box; padding: 134px 24px 0"><div style="display: flex; flex-direction: column; gap: 14px">{cod(SEL,92,f0)}<div style="display: flex; justify-content: space-between; font-size: 18px"><span style="font-weight: 700">{nome(r0)}</span><span>pag. {int(float(r0["p"]))} · {r0["k"]}</span></div></div></div>'+top('B1-ricette.dc.html','')+f'<section style="position: absolute; left: 0; right: 0; top: 294px; bottom: 0; background: {SU}; border-radius: var(--fuori) var(--fuori) 0 0; padding: 14px; box-sizing: border-box; display: flex; flex-direction: column; gap: 10px">{seg(QL,44)}<div class="s" style="flex: 1 1 0; overflow-y: auto; padding: 0 10px 110px">{dosi(r0,46,92)}</div></section>'+sotto.replace(f'background: {SU}; color','background: #ECECE9; color'),js_q(r0))
g=lambda t,L:f'<section><h2 style="position: sticky; top: 0; z-index: 2; margin: 0; padding: 10px 14px; background: {BG}; font-size: 16px; line-height: 20px; font-weight: 700; display: flex; justify-content: space-between">{t}<span style="color: {GR}; font-weight: 400">{len(L)}</span></h2><div style="{CARD}">{"".join(riga(m,72,i==0,False) for i,m in enumerate(L))}</div></section>'
tav('B3-magazzino','B · Magazzino',testa('Magazzino',f'<span style="font-size: 17px; color: {GR}">{TOT} kg</span>')+cerca.replace('Codice o nome','Inchiostro')+scroll(f'<div style="display: flex; flex-direction: column; gap: 10px">{g("Da riordinare",low)}{g("A posto",ok)}</div>',174)+tab('B',2,('scan','Scansiona','#')))
tav('B4-nuova','B · Nuova ricetta',f'<header style="position: absolute; left: 0; right: 0; top: 0; padding: 62px 16px 12px; display: flex; align-items: center; gap: 12px">{rnd("back","Torna alle ricette",SU,INKC,"B1-ricette.dc.html")}<h1 style="margin: 0; flex: 1 1 0; font-size: 24px; line-height: 44px; letter-spacing: -0.02em">Nuova ricetta</h1>{pill("Salva",h=44,fs=16,x="flex: none")}</header>'+scroll(f'<div style="display: flex; flex-direction: column; gap: 12px"><section style="{CARD}; padding: 18px 14px 14px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px 10px">{campo("Pantone","286 U")}{campo("Colore (HEX)","3255A4")}{campo("Famiglia","Blu")}{campo("Pagina","128")}</section><section style="{CARD}; padding: 18px 14px 14px; display: flex; flex-direction: column; gap: 10px"><h2 style="margin: 0; padding: 0 6px; font-size: 16px">Inchiostri, dose su 40 g</h2>{righe_ink()}{tot40}</section><section style="{CARD}; padding: 18px 14px 14px">{campo("Note","")}</section></div>',pb=40))
# ========== C VETRINA
v=''
for i,k in enumerate(lista):
    r=R[k];f=fg(r['h'])
    v+=f'<a class="p" href="C2-scheda.dc.html" style="scroll-snap-align: start; scroll-margin-top: 4px; display: flex; flex-direction: column; justify-content: space-between; gap: 18px; min-height: 424px; border-radius: var(--fuori); box-sizing: border-box; padding: 14px; background: {r["h"]}; color: {f}; text-decoration: none"><span style="display: flex; flex-direction: column; gap: 10px; padding: 12px 8px 0">{cod(k,68 if len(k)<8 else 42,f)}<span style="font-size: 19px; font-weight: 700">{nome(r)}</span></span><span style="display: block; background: {SU}; color: {INKC}; border-radius: var(--dentro); padding: 4px 16px">{dosi(r,24,42,nm=False,static=100)}</span></a>'
fd=[('#F7D54A','Gialli'),('#FF9F37','Arancioni'),('#BD4F5C','Rossi'),('#FE87A3','Rosa'),('#674DA1','Viola'),('#3255A4','Blu'),('#00B27A','Verdi'),('#4C4E56','Neri')]
dots=f'<div style="position: absolute; left: 16px; right: 16px; top: 118px; z-index: 25; height: 52px; border-radius: var(--pill); background: {SU}; display: flex; justify-content: space-between; align-items: center; padding: 0 4px; box-sizing: border-box">'+''.join(f'<button class="p" type="button" aria-label="{n}" style="width: 44px; height: 44px; border: 0; padding: 0; background: transparent; display: flex; align-items: center; justify-content: center"><span style="width: 28px; height: 28px; border-radius: var(--pill); background: {h}"></span></button>' for h,n in fd)+'</div>'
tav('C1-ricette','C · Ricette',testa('Ricette',rnd('search','Cerca'))+dots+scroll(f'<div style="display: flex; flex-direction: column; gap: 12px">{v}</div>',178,'scroll-snap-type: y mandatory; scroll-padding-top: 4px')+tab('C',0,('plus','Nuova','C4-nuova.dc.html')))
tav('C2-scheda','C · Scheda, si pesa',top('C1-ricette.dc.html','',f0,'rgba(255,255,255,.20)' if f0=='#FFFFFF' else 'rgba(20,20,20,.10)')+f'<div style="position: absolute; left: 26px; right: 26px; top: 128px; display: flex; flex-direction: column; gap: 12px; color: {f0}">{cod(SEL,92,f0)}<div style="display: flex; justify-content: space-between; font-size: 18px"><span style="font-weight: 700">{nome(r0)}</span><span>pag. {int(float(r0["p"]))} · {r0["k"]}</span></div></div><section style="position: absolute; left: 10px; right: 10px; bottom: 10px; background: {SU}; border-radius: var(--foglio); padding: 22px; box-sizing: border-box; display: flex; flex-direction: column; gap: 14px">{seg(QL,56)}<div>{dosi(r0,50,96,True)}</div><div style="display: flex; align-items: center; justify-content: space-between; font-size: 17px; font-weight: 700"><span>{{{{stato}}}}</span></div><div style="display: flex; gap: 10px">{pill("Etichetta","print",bg="#ECECE9",c=INKC)}{pill("Mescola","mix")}</div></section>',js_q(r0),bg=r0['h'])
def tile(m):
    t=m['g']<m['s'];pc=min(100,m['g']/max(m['s']*3,1)*100)
    return f'<div style="{CARD}; padding: 14px; height: 156px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><div style="display: flex; align-items: flex-start; gap: 10px">{dot(m)}<div style="min-width: 0; padding-top: 4px"><div style="font-size: 18px; line-height: 1.2; font-weight: 700; white-space: nowrap">{m["i"]}</div><div style="font-size: 13px; line-height: 1.2; color: {GR}">{iname(m["i"])}</div></div></div><div style="padding: 0 6px 4px"><div style="font-size: 30px; line-height: 1.1; font-weight: 700; letter-spacing: -0.02em; font-variant-numeric: tabular-nums">{kg(m["g"])}</div><div style="font-size: 14px; line-height: 1.3; font-weight: {700 if t else 400}; color: {"#B3261E" if t else GR}">{("Finito" if m["g"]==0 else "Da riordinare") if t else bar_(m["g"])}</div></div></div>'
gr=lambda L:f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">{"".join(map(tile,L))}</div>'
tav('C3-magazzino','C · Magazzino',testa('Magazzino',rnd('search','Cerca'))+scroll(f'<div style="display: flex; flex-direction: column; gap: 10px">{SEGM}{gr(low)}<sc-if value="{{{{tutti}}}}" hint-placeholder-val="{{{{true}}}}"><div>{gr(ok)}</div></sc-if></div>')+tab('C',2,('scan','Scansiona','#')),JS_F)
tav('C4-nuova','C · Nuova ricetta',f'<header style="position: absolute; left: 16px; right: 16px; top: 62px; display: flex; gap: 8px">{rnd("x","Chiudi","rgba(255,255,255,.20)",f0,"C1-ricette.dc.html")}</header><div style="position: absolute; left: 26px; right: 26px; top: 122px; color: {f0}; display: flex; flex-direction: column; gap: 10px"><h1 style="margin: 0; font-size: 18px">Nuova ricetta</h1>{cod(SEL,76,f0)}</div><section style="position: absolute; left: 10px; right: 10px; bottom: 10px; background: {SU}; border-radius: var(--foglio); padding: 26px 22px 22px; box-sizing: border-box; display: flex; flex-direction: column; gap: 18px">{FORM(SU)}<div style="display: flex">{pill("Salva ricetta")}</div></section>',bg=r0['h'])
# ========== COMPUTER
def side(on=0):
    o=''.join(f'<a href="#" style="height: 48px; border-radius: var(--pill); padding: 0 16px; display: flex; align-items: center; gap: 12px; text-decoration: none; font-size: 17px; font-weight: 700; color: {AC if i==on else INKC}; background: {"rgba(20,48,250,.09)" if i==on else "transparent"}">{ic(a)}{l}</a>' for i,(a,l) in enumerate((('flask','Ricette'),('pal','Palette'),('box','Magazzino'))))
    return f'<nav style="flex: none; width: 212px; {CARD}; border-radius: var(--lato); padding: 14px; box-sizing: border-box; display: flex; flex-direction: column; gap: 4px"><h1 style="margin: 0; padding: 8px 16px 14px; font-size: 24px; letter-spacing: -0.02em">Ricettario</h1>{o}<span style="flex: 1 1 0"></span>{pill("Nuova ricetta",h=48,fs=16,x="flex: none; padding: 0 12px")}</nav>'
def det(big=56,x='flex: 1 1 420px',chk=False): return f'<section style="{x}; min-width: 0; {CARD}; padding: 14px; box-sizing: border-box; display: flex; flex-direction: column; gap: 14px; overflow: hidden"><div style="flex: 1 1 0; min-height: 170px; border-radius: var(--dentro); background: {r0["h"]}; color: {f0}; padding: 20px 22px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between"><div style="display: flex; justify-content: space-between; align-items: flex-start">{cod(SEL,96,f0)}<span style="display: flex; gap: 8px">{rnd("star","Preferita","rgba(255,255,255,.20)",f0)}{rnd("edit","Modifica","rgba(255,255,255,.20)",f0)}</span></div><div style="display: flex; justify-content: space-between; font-size: 18px"><span style="font-weight: 700">{nome(r0)}</span><span>pag. {int(float(r0["p"]))} · {r0["k"]}</span></div></div>{seg(QL,44)}<div style="padding: 0 8px">{dosi(r0,big,big+38,chk)}</div><div style="display: flex; gap: 10px">{pill("Etichetta","print",h=44,bg="#ECECE9",c=INKC,fs=16)}{pill("Mescola","mix",h=44,fs=16)}</div></section>'
wr=lambda b:f'<div style="height: 100%; box-sizing: border-box; padding: 20px; display: flex; gap: 20px">{b}</div>'
sr=f'<label style="flex: none; height: 48px; border-radius: var(--pill); background: {SU}; display: flex; align-items: center; gap: 8px; padding: 0 18px; box-sizing: border-box">{ic("search",20)}<input type="search" aria-label="Cerca" placeholder="Codice o nome" style="flex: 1 1 0; min-width: 0; border: 0; background: transparent; {FF}; font-size: 17px"></label>'
import re
tav('A5-computer','A · Computer',wr(side()+f'<div style="flex: 0 1 340px; min-width: 240px; display: flex; flex-direction: column; gap: 14px">{sr}<div class="s" style="flex: 1 1 0; overflow-y: auto; border-radius: var(--fuori)">{c.replace("A2-scheda.dc.html","#").replace("height: 196px","height: 176px")}</div></div>'+det()),js_q(r0),1280,800,fill=True)
tb=''.join(f'<a class="p" href="#" style="height: 72px; display: flex; align-items: center; gap: 16px; padding: 0 20px 0 14px; box-sizing: border-box; text-decoration: none; color: {INKC}; background: {"rgba(20,48,250,.07)" if k==SEL else "transparent"}; border-top: {"0" if i==0 else "1px solid "+HL}"><span aria-hidden="true" style="width: 72px; height: 44px; border-radius: var(--pill); background: {R[k]["h"]}; flex: none"></span><span style="flex: 1 1 0; min-width: 0">{cod(k,22,INKC)}</span><span style="flex: 1 1 0; font-size: 15px; color: {GR}">{nome(R[k])}</span></a>' for i,k in enumerate(lista))
tav('B5-computer','B · Computer',wr(side()+f'<div style="flex: 1 1 440px; min-width: 260px; display: flex; flex-direction: column; gap: 14px">{sr}<div class="s" style="flex: 1 1 0; overflow-y: auto; {CARD}">{tb}</div></div>'+det(50,'flex: 1 1 400px')),js_q(r0),1280,800,fill=True)
ti=''.join(f'<a class="p" href="#" style="height: 132px; border-radius: var(--fuori); box-sizing: border-box; padding: 16px 18px; background: {R[k]["h"]}; color: {fg(R[k]["h"])}; text-decoration: none; display: flex; flex-direction: column; justify-content: space-between">{cod(k,26,fg(R[k]["h"]))}<span style="font-size: 15px">{nome(R[k])}</span></a>' for k in lista)
tav('C5-computer','C · Computer',wr(side()+f'<div style="flex: 1 1 480px; min-width: 260px; display: flex; flex-direction: column; gap: 14px">{sr}<div class="s" style="flex: 1 1 0; overflow-y: auto; border-radius: var(--fuori)"><div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px">{ti}</div></div></div>'+det(50,'flex: 1 1 380px',True)),js_q(r0),1280,800,fill=True)
ORA=json.load(open(B+'tela/ora.json')) if os.path.exists(B+'tela/ora.json') else {}
for k,(tt,al) in {'a':('Ora · Ricette','Lista ricette di oggi'),'e':('Ora · Scheda','Scheda ricetta di oggi'),'c':('Ora · Magazzino','Magazzino di oggi'),'d':('Ora · Nuova ricetta','Nuova ricetta di oggi')}.items():
    if k in ORA: tav('Ora-'+k,tt,f'<img src="{ORA[k]}" alt="{al}" style="width: 402px; height: 874px; object-fit: cover; object-position: top; display: block">',inter=False)
# ---------- indice
boards={};order=[];notes={}
nomi={'0':tuple('Ora-'+k for k in 'aecd'),'A':('Main','A2-scheda','A3-magazzino','A4-nuova'),'B':('B1-ricette','B2-scheda','B3-magazzino','B4-nuova'),'C':('C1-ricette','C2-scheda','C3-magazzino','C4-nuova')}
tit={'0':'Ora','A':'A · Pila','B':'B · Elenco','C':'C · Vetrina'}
for ri,(k,L) in enumerate(nomi.items()):
    y=(ri-1)*1240
    notes['t'+k]=dict(x=0,y=y-240,text=tit[k],kind='title1',maxW=1840,page='tel')
    for ci,p in enumerate(L):
        F=FILES[p];boards[p+'.dc.html']=dict(x=ci*482,y=y,w=402,h=874,title=F['title'],page='tel',is_interactive=F['inter'],radius=50)
    if k=='0': continue
    p=k+'5-computer';boards[p+'.dc.html']=dict(x=0,y=(ri-1)*920,w=1280,h=800,title=FILES[p]['title'],page='mac',is_interactive=True,expand='fill')
order=list(boards)
idx=dict(v=3,createdOnFiles=dict(v=1,at='2026-12-31T00:10:00Z'),title='Ricettario: proposte di layout',launch=dict(view='canvas',page='tel'),pages=[dict(id='tel',name='Telefono'),dict(id='mac',name='Computer')],boards=boards,order=order,notes=notes,designSystems=[])
O=B+('tela/project/' if len(sys.argv)<2 else 'tela/sei/');os.makedirs(O,exist_ok=True)
json.dump(idx,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
for p,F in FILES.items(): open(O+p+'.dc.html','w').write(F['src'])
# ---------- anteprima locale
SH='''<script>
class DCLogic{constructor(){this.props={};this.state={}}setState(s){this.state={...this.state,...s};draw()}}
</script>'''
os.makedirs(B+'tela/vista',exist_ok=True)
for p,F in FILES.items():
    s=F['src'];cl=re.search(r'data-props=.*?>\n(.*?)</script>',s,re.S).group(1)
    s=re.sub(r'<script type="text/x-dc".*?</script>',lambda m:SH+'<script>'+cl+'''
const X=document.querySelector('x-dc'),T=X.innerHTML,co=new Component();
function draw(){const v=co.renderVals();let n=X.querySelectorAll('.s'),st=[...n].map(e=>e.scrollTop);X.innerHTML=T.replace(/onclick="\\{\\{(\\w+)\\}\\}"/gi,'data-k="$1"').replace(/<sc-if value="\\{\\{(\\w+)\\}\\}"/g,(m,k)=>'<sc-if style="display:'+(v[k]?'contents':'none')+'"').replace(/\\{\\{(\\w+)\\}\\}/g,(m,k)=>v[k]);X.querySelectorAll('[data-k]').forEach(e=>e.onclick=v[e.dataset.k]);X.querySelectorAll('.s').forEach((e,i)=>e.scrollTop=st[i]||0)}
draw();</script>''',s,flags=re.S)
    s=s.replace('<script src="./support.js"></script>','').replace('<helmet>','').replace('</helmet>','').replace(FB,'Nebulica-Bold.otf').replace(FR,'Nebulica-Regular.otf')
    open(B+f'tela/vista/{"6-" if len(sys.argv)>1 else ""}{p}.dc.html','w').write(s)
from collections import Counter
print('inchiostri per ricetta',sorted(Counter(len(r['d']) for r in D['r']).items()))
print(len(FILES),{p:len(F['src']) for p,F in FILES.items()},len(low))