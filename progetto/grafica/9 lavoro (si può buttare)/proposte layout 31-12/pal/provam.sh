cd /private/tmp/claude-501/s/415767189965/scratchpad/tela
python3 -I - <<'E'
import re,json
s=open('project/A3-magazzino.dc.html').read()
m=re.findall(r'background: (#[0-9A-F]{6}); border: 1px[^>]*></span><div[^>]*><div[^>]*>(AS \d+)</div><div[^>]*>([^<]*)</div>',s)
d={c:[n,h] for h,c,n in m};assert len(d)==25,len(d)
open('pal/M.js','w').write(open('pal/M.src.js').read().replace('/*INCH*/',json.dumps(d,ensure_ascii=False),1))
open('pal/ospite.js','w').write(open('pal/ospite2.js').read())
p='giro7.py';s=open(p).read();open(p,'w').write(s.replace("for a_ in 'AB':","for a_ in 'ABM':"))
s=open('pal/fine.mjs').read().replace('9586','9587');i=s.index("await voce('Palette');vedi('si apre la prima'")
open('pal/mag.mjs','w').write(s[:i]+open('pal/mag.coda.mjs').read())
open('pal/mag5.mjs','w').write(s[:i].replace('9587','9588')+open('pal/mag5.coda.mjs').read())
E
python3 -I giro7.py >/dev/null || exit 1
python3 -m http.server 8767 --bind 127.0.0.1 -d iphone >/dev/null 2>&1 & W=$!; sleep .7
t(){ perl -e 'alarm 55;exec @ARGV' node pal/$1.mjs 4 812 1 > zq_$1.log 2>&1; echo "$1 ok $(grep -c '^ok' zq_$1.log)"; grep -v '^ok' zq_$1.log | cut -c1-260; }
t mag & X=$!; t mag5 & Y=$!; wait $X $Y; kill $W; pkill -f 'user-data-dir=/private/tmp/claude-501/s/415767189965.*958[78]'
python3 -c "
from PIL import Image
for n,g in (('V',['v1','v2','v3','v4','v5']),('V6',['v6','b6','m6','v2','v5']),('Vb',['b1','b2','b3','b4','b5']),('Vm',['m2','m3','m4','m5','a4'])):
    o=Image.new('RGB',(2042,812),'white')
    for i,f in enumerate(g):o.paste(Image.open(f'pal/{f}.jpg'),(410*i,0))
    o.save(f'pal/{n}.png')"
