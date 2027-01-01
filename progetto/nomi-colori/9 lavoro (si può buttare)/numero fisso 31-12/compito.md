# Compito: schema del numero fisso delle ricette (31/12/2026)
Marco (non sviluppatore, serigrafo) ha detto «Sì, numero fisso»: ogni ricetta ha un numero suo, mai cambiato né riusato.
SOLA LETTURA: non modificare foglio Google, app, database, script; niente commit; nessuna richiesta di rete agli script. Si scrive solo il file della proposta.

## Già deciso da Marco (non ridiscutere)
- Ricettario Inuit è l'unico posto dove si scrivono i colori: foglio → app corniciaio → store.
- Il Pantone è solo un riferimento: può mancare, ripetersi su più ricette, essere solo «simile». Doppione = stessa formula, non stesso Pantone.
- Due nomi per colore, italiano e inglese, mai legati ad autore o opera. Il cliente vede solo il nome, mai codice né numero.
- Massimo (il corniciaio) vede il codice in grande col numero accanto e il nome in piccolo.
- Una ricetta può stare in più progetti. Niente cancellazioni: si archivia. SeriTrap rimandata.
- Le formule doppie/dubbie si chiudono a Bologna: lo schema non deve deciderle.

## Da decidere nella proposta
1. Forma del numero e chi lo assegna (89 ricette di partenza, in che ordine; ricette nuove; esperimenti promossi).
2. Dove sta: colonne esatte nel foglio, quali fogli lo usano come chiave (Ricette, Componenti, VerificaQC, Log, Sperimentazioni, Verifiche…).
3. Pantone doppio o mancante: cosa cambia nei blocchi dell'app; campo somiglianza; vecchi codici.
4. App corniciaio: chiave nel database, spunte di Marco, preventivi vecchi che hanno solo il codice salvato.
5. Etichette, QR e barattoli già in giro.
6. Ordine dei passaggi, perché nulla si rompa tra un passaggio e l'altro, come si torna indietro, come si prova.
Il lavoro più piccolo che regge è meglio di quello più completo: dì cosa NON fare adesso.

## Da leggere
- /Users/marco/Claude app/ricettario-inuit/ : CLAUDE.md, google/Code.gs, app/index.html (grande: usare grep), prova/dati/, prova/prove.mjs
- /Users/marco/Claude app/inuit-cornici/.claude/worktrees/colori-ricettario-nuovo/src/lib/ : frame-palette.js, colori-ricettario.ts, colori-store.ts, cornici-db.ts (righe 295-345, 400-440, 530-600, 1030-1145); src/components/pdf/FoglioLavoro.tsx
- piano: /Users/marco/Claude app/pantone-app/progetto/nomi-colori/9 lavoro (si può buttare)/piano di controllo ricette.md

## Forma della proposta
Italiano semplice, massimo 900 parole + una tabella delle colonne. Ogni affermazione sul codice con file e riga, verificata. In fondo: rischi veri e cosa non hai verificato. Non leggere altre proposte nella cartella.
