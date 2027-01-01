r=[tuple(map(float,l.split())) for l in open('fot.txt') if l[0].isdigit()]
g=[]
for t,m in r:
    if g and t-g[-1][-1][0]<.3: g[-1].append((t,m))
    else: g.append([(t,m)])
for s in g:
    if len(s)<3: print('isolato',s);continue
    d=[(round((b[0]-a[0])*1000),round(a[0]-s[0][0],2)) for a,b in zip(s,s[1:])]
    print(f"da {s[0][0]:.2f} dura {s[-1][0]-s[0][0]:.2f}s, {(len(s)-1)/(s[-1][0]-s[0][0]):.0f}/s, buchi (ms, a che punto) {sorted(d,reverse=True)[:4]}")
