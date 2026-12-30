import re,io,contextlib
src=open('acb.py').read()
b=io.StringIO()
with contextlib.redirect_stdout(b):exec(src)
def pul(k):
    k=k.split('=')[-1] if k.startswith('$$$') else k
    return re.sub(r'^PANTONE\s*','',k.replace('^R',''),flags=re.I).strip().upper().removesuffix(' U')
L={pul(k):(c[0]/2.55,c[1]-128,c[2]-128) for k,c in A.items()}
def rgb(l):
    fy=(l[0]+16)/116;fx=fy+l[1]/500;fz=fy-l[2]/200;g=lambda t:t**3 if t**3>.008856 else (t-16/116)/7.787
    X,Y,Z=.96422*g(fx),g(fy),.82521*g(fz)
    v=[3.1338561*X-1.6168667*Y-.4906146*Z,-.9787684*X+1.9161415*Y+.0334540*Z,.0719453*X-.2289914*Y+1.4052427*Z]
    fuori=any(x<-.002 or x>1.002 for x in v);v=[min(1,max(0,x)) for x in v]
    return '#'+''.join('%02X'%round(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)) for x in v),fuori
out=[];no=[]
for r in csv.DictReader(open('Ricette.csv',encoding='utf8')):
    i=n(r['Pantone_ID']);k=i.replace('Pantone ','').upper().removesuffix(' U')
    if k not in L:no.append(i);continue
    h,f=rgb(L[k]);d=sum((a-c)**2 for a,c in zip(lab(r['HEX'].lstrip('#')),lab(h[1:])))**.5
    out.append((round(d,1),i,r['HEX'],'Adobe',h,'fuori schermo' if f else ''))
out.sort(reverse=True);print(len(out),'uguali <3:',sum(x[0]<3 for x in out),'3-5:',sum(3<=x[0]<5 for x in out),'>=5:',[x for x in out if x[0]>=5]);print(len(no),no);print([k for k in L if not k[0].isdigit()])
