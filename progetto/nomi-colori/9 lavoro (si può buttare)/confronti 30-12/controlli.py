import csv,re,colorsys,itertools,collections
S='/private/tmp/claude-501/s/415767189965/scratchpad/'
R=list(csv.DictReader(open(S+'Ricette.csv',encoding='utf8')));C=list(csv.DictReader(open(S+'Componenti.csv',encoding='utf8')))
s=open('index.html',encoding='utf8').read()
db={k:v for k,v in re.findall(r'"([^"]+)":"([0-9A-Fa-f]{6})"',s)}
n=lambda x:' '.join(x.replace('\xa0',' ').split())
F=collections.defaultdict(dict)
for c in C:
    try:F[n(c['Pantone_ID'])][n(c['Inchiostro'])]=float(c['Dose_40g (g)'].replace(',','.'))
    except Exception as e:print('dose illeggibile',c)
ids=[n(r['Pantone_ID']) for r in R]
print('ricette',len(R),'componenti',len(C),'codici doppi',[k for k,v in collections.Counter(ids).items() if v>1])
print('senza formula',[i for i in ids if i not in F],'| formule orfane',[i for i in F if i not in ids])
print('totale non 40:',[(i,round(sum(F[i].values()),2)) for i in ids if i in F and abs(sum(F[i].values())-40)>.3])
def d(a,b):
    ta,tb=sum(a.values()),sum(b.values());return sum(abs(a.get(k,0)/ta-b.get(k,0)/tb) for k in set(a)|set(b))*50
P=sorted((round(d(F[a],F[b]),1),a,b) for a,b in itertools.combinations([i for i in ids if i in F],2))
print('formule vicine (% inchiostro diverso)',[p for p in P if p[0]<=5])
rgb=lambda h:[int(h[i:i+2],16) for i in(0,2,4)]
def lab(h):
    v=[(x/255/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in rgb(h)]
    X=(.4124*v[0]+.3576*v[1]+.1805*v[2])/.9505;Y=.2126*v[0]+.7152*v[1]+.0722*v[2];Z=(.0193*v[0]+.1192*v[1]+.9505*v[2])/1.089
    f=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116
    return 116*f(Y)-16,500*(f(X)-f(Y)),200*(f(Y)-f(Z))
de=lambda a,b:sum((x-y)**2 for x,y in zip(lab(a),lab(b)))**.5
o=[];manca=[]
for r in R:
    i=n(r['Pantone_ID']);h=r['HEX'].strip().lstrip('#');k=i.replace('Pantone ','')
    if not re.fullmatch('[0-9A-Fa-f]{6}',h):print('HEX cattivo',i,h);continue
    if k in db:o.append((round(de(h,db[k])),i,h,db[k]))
    else:manca.append(i)
print('HEX foglio vs elenco app: uguali',sum(x[0]<2 for x in o),'| 2-10',sum(2<=x[0]<10 for x in o),'| >=10',sorted([x for x in o if x[0]>=10],reverse=True),'| senza',manca)
print('HEX doppi',{h:[n(r['Pantone_ID']) for r in R if r['HEX'].upper()==h] for h,v in collections.Counter(r['HEX'].upper() for r in R).items() if v>1})
print('categorie',collections.Counter(r['Categoria'].strip() for r in R));print('copertura',collections.Counter(r['Copertura'] for r in R))
print('Monday_ID',sum(bool(r['Monday_ID'].strip()) for r in R),'Vecchio_Nome',sum(bool(r['Vecchio_Nome'].strip()) for r in R),'Pagina',sum(bool(r['Pagina'].strip()) for r in R),'Approvato',sum(bool(r['Approvato'].strip()) for r in R))
print('note ⚠',sum('⚠' in r['Note'] for r in R))
print('\nid|hex|cat|H S L|vecchio|monday|note')
for r in R:
    h=r['HEX'].lstrip('#');q=[x/255 for x in rgb(h)];H,L,Sx=colorsys.rgb_to_hls(*q)
    print(n(r['Pantone_ID']),h,r['Categoria'],f'{H*360:.0f} {Sx*100:.0f} {L*100:.0f}',n(r['Vecchio_Nome']),r['Monday_ID'],r['Note'][:60],sep='|')
