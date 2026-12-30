import struct,csv,re
def leggi(p):
    b=open(p,'rb').read();o=8
    assert b[:4]==b'8BCB',b[:8]
    def s():
        nonlocal o
        n=struct.unpack('>I',b[o:o+4])[0];o+=4;t=b[o:o+2*n].decode('utf-16-be');o+=2*n;return t
    h=[s() for _ in range(4)];n,ps,po,cs=struct.unpack('>4H',b[o:o+8]);o+=8;out={}
    for _ in range(n):
        nm=s();o+=6;k=4 if cs==2 else 3;c=b[o:o+k];o+=k
        if nm.strip():out[nm.strip()]=c
    return h,n,cs,out
h,cn,cs,A=leggi('dl/u.acb')
print(h,cn,'spazio',cs,list(A)[:12])
n=lambda x:' '.join(x.replace('\xa0',' ').split())
def lab(hx):
    v=[int(hx[i:i+2],16)/255 for i in(0,2,4)];v=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v]
    X=.4360747*v[0]+.3850649*v[1]+.1430804*v[2];Y=.2225045*v[0]+.7168786*v[1]+.0606169*v[2];Z=.0139322*v[0]+.0971045*v[1]+.7141733*v[2]
    f=lambda t:t**(1/3) if t>.008856 else 7.787*t+16/116
    x,y,z=f(X/.96422),f(Y),f(Z/.82521);return 116*y-16,500*(x-y),200*(y-z)
key={re.sub(r'^PANTONE\s*','',k,flags=re.I).strip().upper().removesuffix(' U'):v for k,v in A.items()}
L={k:(c[0]/2.55,c[1]-128,c[2]-128) for k,c in key.items()}
ris=[];no=[]
for r in csv.DictReader(open('Ricette.csv',encoding='utf8')):
    i=n(r['Pantone_ID']);k=i.replace('Pantone ','').upper().removesuffix(' U')
    if k not in L:no.append(i);continue
    x=lab(r['HEX'].lstrip('#'));d=sum((a-b)**2 for a,b in zip(x,L[k]))**.5
    q=sorted((sum((a-b)**2 for a,b in zip(x,w))**.5,m) for m,w in L.items())[:1][0]
    ris.append((round(d,1),i,r['HEX'],tuple(round(z) for z in L[k]),'più vicino a schermo:',q[1],round(q[0],1)))
ris.sort(reverse=True)
print('trovati',len(ris),'assenti',no);print('<3',sum(x[0]<3 for x in ris),'3-10',sum(3<=x[0]<10 for x in ris),'>=10',sum(x[0]>=10 for x in ris))
for x in ris[:25]:print(*x)
