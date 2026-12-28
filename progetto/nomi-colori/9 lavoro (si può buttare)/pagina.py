import csv,json,re,sys,html,colorsys,collections
S='/private/tmp/claude-501/s/415767189965/scratchpad/'; sys.path.insert(0,S)
from progetti import P,PROG
t=open('/Users/marco/Claude app/pantone-app/index.html',encoding='utf8').read()
N=json.loads(re.search(r'const PANTONE_NAMES\s*=\s*(\{.*?\});',t,re.S).group(1))
O=set(re.findall(r"'([^']+)'",re.search(r'PANTONE_OFFICIAL\s*=\s*new Set\(\[(.*?)\]\)',t,re.S).group(1)))
R=list(csv.DictReader(open(S+'Ricette.csv')))
F={l.split('|')[0]:l.strip().split('|')[1:] for l in open(S+'squadra/finale.txt') if '|' in l}
CORN={'121 U','543 U','Black 6 U','1235 U','3125 U','2123 U','5507 U','286 U'}
WRONG={'3517 U','2339 U','2344 U','7606 U','2305 U','234 U','150 U','2925 U','190 U','2023 U','7649 U'}
cnt=collections.Counter(N.get(r['Pantone_ID']) for r in R)
FAM=['giallo','arancio','rosso','rosa','viola','blu','azzurro','verde','beige','neutro','nero']
def rgb(h): h=h.strip('#'); return [int(h[i:i+2],16)/255 for i in(0,2,4)]
def lum(h):
    v=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in rgb(h)]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def ink(h): L=lum(h); return '#000' if (L+.05)/.05>=1.05/(L+.05) else '#fff'
def key(r): H,l,s=colorsys.rgb_to_hls(*rgb(r['HEX'])); return (FAM.index(r['Categoria'].lower()),-l)
e=html.escape
cards=[];st=collections.Counter()
for r in sorted(R,key=key):
    c=r['Pantone_ID'];h=r['HEX'].upper();it,en,keep=F[c][0],F[c][1],F[c][2]
    n=N.get(c);tag=[]
    if not n: tag.append('manca')
    else:
        if c not in O: tag.append('generato')
        if cnt[n]>1: tag.append('doppio ×%d'%cnt[n])
        if c in WRONG: tag.append('non è il colore')
    for x in tag: st[x.split(' ×')[0]]+=1
    if keep: st[keep]+=1
    old=(e(n) if n else 'nessun nome')
    pills=''.join(f'<span class="pl">{x}</span>' for x in tag)+('<span class="pl ok">'+('nome tuo' if keep=='tuo' else 'senso tenuto')+'</span>' if keep else '')
    pr=''
    for s,lab in (('usato','In stampa'),('prova','Solo prova'),('dubbio','Da confermare')):
        xs=[x for x in P.get(c,[]) if x[1]==s]
        if xs: pr+=f'<div class="g"><b>{lab}</b>'+''.join(f'<p>{e(p)} <span>· {PROG[p][0]}, {PROG[p][1]}</span><small>{e(f)}</small></p>' for p,_,f in xs)+'</div>'
    if not pr: pr='<div class="g vuoto">Nessun progetto trovato</div>'
    cod=c.replace('Pantone ','')
    f=['tutti']+(['cornici'] if c in CORN else [])+(['stampa'] if any(x[1]=='usato' for x in P.get(c,[])) else [])+(['dubbi'] if any(x[1]=='dubbio' for x in P.get(c,[])) else [])+(['sistemare'] if tag else [])
    q=e(' '.join([c,it,en,n or '',r['Categoria']]+[p+' '+PROG[p][0]+' '+PROG[p][1] for p,_,_ in P.get(c,[])]).lower())
    cards.append(f'<article data-f="{" ".join(f)}" data-q="{q}"><div class="sw" style="background:{h};color:{ink(h)}"><strong>{e(it)}</strong><em lang="en">{e(en)}</em><i>Pantone {cod}</i></div><div class="tx"><div class="oggi"><span>Oggi: {old}</span>{pills}</div>{pr}</div></article>')
T=open(S+'modello.html').read()
usati=sum(any(x[1]=='usato' for x in P.get(r['Pantone_ID'],[])) for r in R)
for k,v in dict(CARDS='\n'.join(cards),USATI=usati,NIENTE=sum(r['Pantone_ID'] not in P for r in R),TENUTI=st['tenuto'],GEN=st['generato'],DOPPI=st['doppio'],UFF=sum(r['Pantone_ID'] in O for r in R)).items(): T=T.replace('{{%s}}'%k,str(v))
print(dict(st),usati); open(sys.argv[1],'w').write(T)
