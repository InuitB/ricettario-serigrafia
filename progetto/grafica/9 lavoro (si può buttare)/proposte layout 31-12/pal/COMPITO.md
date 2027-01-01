# Compito: una proposta per la pagina «Palette» del Ricettario (inchiostri da serigrafia)
Cartella: /private/tmp/claude-501/s/415767189965/scratchpad/tela/pal/ . Scrivi SOLO `X.js`, `X.css` (X = la tua lettera) e file di prova che cominciano con la tua lettera. Non aprire i file dell'altra lettera. Niente git, niente internet, niente pubblicazioni, niente cancellazioni (`rm` è bloccato).

## Chi la usa
Uno stampatore serigrafo, iPhone in mano (402×~812), spesso dalla Home. Ha 89 ricette di colore già pronte. Vuole decidere quali colori stampare insieme. Una stampa ha di solito 2-6 colori.
La Palette di oggi: scegli atmosfera (Pastello, Rilassato, Tropicale, Pop, Contrastato, Notturno) e 3-6 colori, blocchi quelli buoni, «Rigenera». Difetti: non si salva; dal colore non si apre la ricetta; non dice se manca un inchiostro; ogni posto pesca fra 3 soli candidati e si ripete subito.
Vecchio codice: /Users/marco/Claude app/ricettario-inuit/app/index.html righe 213-285 (calcolo) e 3984-4095 (pagina), SOLA LETTURA.

## Cosa deve fare comunque
- Partenza secondo la tua proposta (A o B, sotto); numero di colori scelto; tenere fermo un colore; chiedere altre proposte (varie davvero: evita di ripetere le ultime; preferenza ai colori mescolabili oggi, senza escludere gli altri); aprire la ricetta di un colore (`api.apri(d.c)`); segno «Manca AS 42» quando `api.manca(d)` non è vuoto; salvare la palette e ritrovarla (`api.salvate()/api.salva(lista)`, formato `{id,nome,c:[codici]}`; togliere una palette salvata chiede conferma o si può annullare).
- Gli accostamenti devono essere belli per una stampa: ragiona in OKLCH (tinta, chiarezza, intensità), con contrasto di chiarezza fra i colori e non solo giochi di tinta. Neutri e scuri contano. Mai due quasi uguali nella stessa palette.
- Colori, codici, nomi e scorte solo dai dati veri di `api`. Niente ricette inventate. Mostrare `d.c`+`d.u` in grande, il nome `d.n` più piccolo; `d.h` colore, `d.f` colore del testo sopra.

## Contratto
`PALETTE[1]` per A, `PALETTE[2]` per B: `PALETTE[n]={monta(el,api){ …; return ()=>{…smonta timer/ascoltatori} }}`. `el` è la `<section class="pal s">` (già con imbottitura 62/16/124, scorre in verticale; cambiala pure in CSS). Leggi `ospite.js` e `ospite.css`. `el` è scalato con transform: dividi i px dello schermo per `api.scala()`. Il menu in basso (68px, a 22px dal fondo) sta SOPRA la sezione: niente di toccabile dietro. In alto i 50 px fuori schermo sono già compresi nei 62. In alto a destra metti il tondo Impostazioni 44×44 (`api.impostazioni()`), a sinistra il titolo «Palette» 32px (come «Ricette» nella lista).
Classi/variabili pronte: `.carta` (grana della carta: dalle a ogni superficie colorata), `.p` (pressione elastica), `var(--rilievo)`, `--dentro` 22px, `--gap` 14px, `--fuori` 36px, `--pill`. CSS sempre prefissato `.pal[data-pal="1"]` (o 2); nomi JS dentro la tua funzione.
Per vedere: `python3 -I monta.py X` scrive `outX/index.html`; servilo con `python3 -m http.server` (A: 8781, B: 8782, `--bind 127.0.0.1 -d outX`), apri e tocca «Palette» nel menu. `telaio.mjs` è l'inizio di uno script Chrome senza finestra (tocchi, trascinamenti, foto): copialo, cambia porta server e P (A: 9581, B: 9582); per aprire la pagina `document.querySelector('.voce[aria-label=Palette]')` vuole pointerdown+pointerup sul dock (coordinate vere). Prove brevi (<60 s), ferma server e Chrome tuoi per PID. GUARDA le tue foto e correggi finché è bella.

## Regole di chi decide (Marco), testuali
- «Angoli sempre concentrici»: raggio interno = raggio esterno − distanza dal bordo; pillole 999px. Misurali.
- «Mai bordi colorati a lato o sopra i riquadri».
- Pulsanti bianchi: «leggera linea di contorno e un po di ombra, come in shopify» (= `--rilievo`). UN SOLO pulsante nero per schermata, quello principale. Blu Apple `#0088FF` solo per la voce scelta. Fondo grigio chiaro #F2F2F0.
- Poco disordine, scritte corte, italiano semplice, niente emoji, niente maiuscoletto tecnico, niente gergo («armonia split» no). Testo ≥13px, contrasto ≥4,5:1, bersagli ≥44px.
- Gesti fluidi, che seguono il dito e a molla (stile Apple Wallet); animazioni solo con transform/opacity. In Safari iPhone i gesti si fanno con touchstart/touchmove (`{passive:false}` + preventDefault), mouse a parte; lo scorrimento verticale non deve rompersi. Ogni gesto ha anche un pulsante. Un elemento toccato non va tolto dal DOM durante il gesto. Rispetta «riduci movimento».
- Lo stile è quello della pagina vera: guardala prima (lista, scheda aperta, retro).

## Consegna
Rispondi in massimo 12 righe: com'è fatta, cosa hai provato davvero, cosa non hai provato, dubbi. Lascia `X1.jpg`…`X4.jpg` (402×812: apertura, colore bloccato/scelto, dopo altre proposte, salvate).
