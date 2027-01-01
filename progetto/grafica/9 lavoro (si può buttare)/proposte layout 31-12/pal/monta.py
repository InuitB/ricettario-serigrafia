# uso: python3 -I monta.py A   → scrive pal/outA/index.html con A.js e A.css dentro la pagina vera
import sys,os
P=os.path.dirname(os.path.abspath(__file__))+'/';a=sys.argv[1];s=open(P+'base.html').read()
for e in('js','css'):s=s.replace(f'/*PAL_{e.upper()}*/',open(P+f'{a}.{e}').read())
os.makedirs(P+'out'+a,exist_ok=True);open(P+f'out{a}/index.html','w').write(s);print(len(s))
