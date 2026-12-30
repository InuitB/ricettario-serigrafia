import json,re,csv,collections,sys
S='/private/tmp/claude-501/s/415767189965/scratchpad/'
n=lambda x:' '.join(x.replace('\xa0',' ').split())
F=collections.defaultdict(dict)
for c in csv.DictReader(open(S+'Componenti.csv',encoding='utf8')):F[n(c['Pantone_ID'])][re.sub(r'\s','',c['Inchiostro'])]=float(c['Dose_40g (g)'].replace(',','.'))
R={n(r['Pantone_ID']):r for r in csv.DictReader(open(S+'Ricette.csv',encoding='utf8'))}
d=json.load(open(sys.argv[1]))
G=collections.OrderedDict()
def num(v):
    m=re.search(r'-?\d+(?:[.,]\d+)?',str(v or ''));return float(m.group(0).replace(',','.')) if m else None
def val(it,k):
    c=it.get('column_values') or it.get('columns') or {}
    if isinstance(c,list):c={x['id']:x.get('text',x.get('value')) for x in c}
    return c.get(k)
prog=collections.Counter()
for it in d['items']:
    g=it['group']['title']
    if g=='Inchiostri':continue
    a,b=num(val(it,'numeri')),num(val(it,'numeric8'))
    m=re.search(r'AS\s*(\d+)',it['name'])
    G.setdefault(g,[]).append((('AS'+m.group(1)) if m else it['name'],a,b,val(it,'file')))
P={}
for g,L in G.items():
    v={}
    for k,a,b,f in L:
        x=b if b is not None else (a/25 if a is not None else None)
        if x:v[k]=v.get(k,0)+x
    t=sum(v.values());P[g]=({k:x*40/t for k,x in v.items()} if t else {},t,sum(1 for x in L if x[1] is None and x[2] is None))
D=lambda a,b:sum(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b))/2
print('gruppi',len(P))
print('totale strano',[(g,round(p[1],1)) for g,p in P.items() if abs(p[1]-40)>.5])
used=collections.defaultdict(list)
for g,(v,t,x) in P.items():
    if not v:print('VUOTA',g,L);continue
    q=sorted((round(D(v,F[i]),2),i) for i in F)[:3]
    if q[0][0]<=.2:used[q[0][1]].append(g);tag='='
    else:tag='≠'
    print(tag,g,'→',[(b,a,'ex:'+n(R[b]['Vecchio_Nome'])[:34]) for a,b in (q if tag=='≠' else q[:1])],{k:round(z,2) for k,z in v.items()} if tag=='≠' else '')
print('più gruppi sulla stessa ricetta',{k:v for k,v in used.items() if len(v)>1})
print('ricette app senza gemella Monday',len([i for i in F if i not in used]),[(i,n(R[i]['Vecchio_Nome'])) for i in F if i not in used])
print('immagini colore',sum(1 for L in G.values() if any(x[3] for x in L)))
