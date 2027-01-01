cd /private/tmp/claude-501/s/415767189965/scratchpad/tela
python3 -m http.server 8767 --bind 127.0.0.1 -d iphone >/dev/null 2>&1 & W=$!; sleep .4
lim(){ node ${F:-gesti}.mjs $1 $2 > ge$1_$2.log 2>&1 & P=$!; for i in $(seq 55); do sleep 1; kill -0 $P 2>/dev/null || return; done; echo "oltre 55 s" >> ge$1_$2.log; kill $P; }
lim 2 812 & a=$!; lim 4 812 & b=$!; lim 4 700 & c=$!; wait $a $b $c; cat ge*_*.log; kill $W; pkill -f scratchpad/cpG
