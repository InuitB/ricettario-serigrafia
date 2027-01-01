# da iphone/index.html alla pagina per la Home: python3 -I online.py <cartella prova-…>
import sys
B='/private/tmp/claude-501/s/415767189965/scratchpad/tela/iphone/index.html'
t=open(B).read();i=t.index('<meta name="claude:search"');j=t.index('\n',i);t=t[:i]+t[j+1:]
a='<meta name="viewport" content="width=device-width, initial-scale=1">';assert t.count(a)==1
t=t.replace(a,'''<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#F2F2F0">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Ricettario prova">
<link rel="apple-touch-icon" sizes="180x180" href="icon-180.png">''')
open(sys.argv[1]+'/index.html','w').write(t)
