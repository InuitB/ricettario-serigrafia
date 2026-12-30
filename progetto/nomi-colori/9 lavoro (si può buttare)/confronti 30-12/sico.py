import csv,re,collections,json
n=lambda x:' '.join(x.replace('\xa0',' ').split())
F=collections.defaultdict(dict)
for c in csv.DictReader(open('Componenti.csv',encoding='utf8')):F[n(c['Pantone_ID'])][re.sub(r'\D','',c['Inchiostro'])]=float(c['Dose_40g (g)'].replace(',','.'))
T='''278 U:90 957.2 25 20.2 15 22.6
7546 U:90 784.5 100 154.9 25 20.2 15 40.4
5645 U:90 932.8 100 23.8 42 29.7 35 13.8
472 U:42 182.6 55 134.7 90 635.9
7744 U:42 484.6 90 496.5 25 17.6 100 1.6
BLACK 4 U:40 314.6 65 74.8 100 133.9 42 103.4 90 373.3
3506 U:25 158.3 15 156.1 100 11.6 90 577.8 75 96.2
2034 U:65 302.8 75 90 90 372 100 4.4 150 160.8 42 70
321 U:90 168.1 35 305.7 25 101.4 150 394.1 100 30.7
1235 U:65 7.8 55 84.6 90 363.1 42 544.5
658 U:90 962.9 75 12 25 13.7 15 11.4
115 U:90 629.1 56 2.6 42 368.3
487 U:100 1.94 65 45.24 42 29.43 90 621.98 150 301.41
395 U:40 89.08 35 .22 90 10.7
543 U:90 92.39 25 4.05 15 2.55 100 .5 40 .5
7458 U:90 90.98 25 4.13 15 1.84 100 .75 35 2.29'''
for l in T.split('\n'):
    a,b=l.split(':');w=b.split();v={w[i]:float(w[i+1]) for i in range(0,len(w),2)};t=sum(v.values())
    q=min((sum(abs(v.get(k,0)*40/t-f.get(k,0)) for k in set(v)|set(f))/2,i) for i,f in F.items())
    print(a,'tot',round(t,2),'→ app',q[1],'scarto g',round(q[0],2),'| stesso codice in app:',a in F)
d=json.load(open('/Users/marco/.claude/projects/-Users-marco-Claude-app-pantone-app/90ef994b-f8f2-40e7-9f51-ee18d8ac929c/tool-results/mcp-98d7150f-d1a1-4c14-91ba-ac206ecb7c10-get_board_items_page-byxgvblvqdhs.txt'))
print('gruppo 2419 su Monday, righe:',[i['name'] for i in d['items'] if i['group']['title'].startswith('2419')])
