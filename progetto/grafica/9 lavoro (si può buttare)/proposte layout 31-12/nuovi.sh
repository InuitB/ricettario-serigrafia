cd /private/tmp/claude-501/s/415767189965/scratchpad/tela
python3 -m http.server 8767 --bind 127.0.0.1 -d iphone >/dev/null 2>&1 & W=$!; sleep .4
lim(){ node nuovi.mjs 4 812 $1 > nu$1.log 2>&1 & P=$!; for i in $(seq 55); do sleep 1; kill -0 $P 2>/dev/null || return; done; echo "oltre 55 s" >> nu$1.log; kill $P; }
lim 1 & a=$!; lim 2 & b=$!; wait $a $b; cat nu?.log; kill $W
