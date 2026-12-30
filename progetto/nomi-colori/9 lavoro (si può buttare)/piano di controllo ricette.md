# Piano di controllo delle ricette (bozza 30/12/2026, in discussione con Marco)
Letti il 30/12 in sola lettura: foglio (89 ricette), Monday di oggi (69 formule), spunte «Verifiche». Non letti: commenti e sotto-elementi di Monday, altre fonti.
- Monday → app: 65 su 69 hanno la formula uguale nell'app (scarto max 0,2 g su 40). Mancano 4: Nerino Tark, 706 U, 1406 RED PROTO V1, 12525 («2252?» c'è: le dosi per 1 kg sono quelle del 3405 U; la colonna «per 40 g» di Monday è sbagliata). Doppie su Monday: 577B = 366; 2036 custom = Rosa chiaro Berton. 472 U su Monday somma 38,1 g.
- Nell'app e non su Monday: 27 ricette (fonte da ritrovare: barattoli, quaderni?).
- Stessa sigla, ricetta diversa fra Monday e app: 543, 1235, 2036, 3298, 577, 2252.
- Doppioni: 2418 U = 2252 U (è «7480 GOOD» = verde medio dei Pini, barattolo «7480 B»). Stessi pigmenti, cambia solo bianco/trasparente: 1895/189, 2130/2132. Quasi: 7489/358.
- Totali: tutte le 89 fanno 40 g. HEX doppi: nessuno.
- HEX (corretto il 30/12 sera): confrontati con la libreria Adobe PANTONE+ Solid Uncoated 2010, 66 ricette su 89 presenti, 65 giuste, solo 121 U un po' diverso (foglio F7D54A, Adobe FFCD51). 23 codici più recenti non ci sono. Erano sbagliati i colori dell'elenco interno dell'app (index.html), non il foglio.
- Famiglie da guardare: Pink U, 233, 234 (viola, sono fucsia); 7606 (rosso, è rosa); 486 (rosso, è salmone); 7546 (azzurro, è grigio); 3125 (blu, è azzurro).
- Coprenza: scritta su 78, vuota su 11.
## Il Pantone è un riferimento, non l'identità (Marco, 30/12)
Marco: a volte il corrispettivo Pantone non c'è; più variazioni hanno lo stesso colore sulla mazzetta; il Pantone scelto a volte solo «gli somiglia» e può essere già di un'altra formula.
- Ogni ricetta: numero fisso (mai cambiato né riusato) · nome unico · Pantone di riferimento (può mancare, può ripetersi) · somiglianza (uguale / simile / nessuno) + nota («un po' più scuro») · HEX del campione stampato, non del Pantone · vecchi codici.
- Doppione = stessa formula, NON stesso Pantone. 189/1895 e 2130/2132 (stessi pigmenti, cambia bianco/trasparente) sono forse varianti vere, non errori.
- Oggi l'app lo impedisce: codice doppio bloccato (index.html 1678, 1826, 2934, 5791, 6137), HEX doppio bloccato (1680, 1828, 2936, 6144-6146: propone HEX «vicini» inventati). Da togliere o trasformare in avviso.
- Il codice è la chiave anche in Componenti, VerificaQC, inuit-cornici (frame-palette.js, cornici.colori) e seritrap (seritrap_core/ricettario.py): si cambiano insieme.
- Etichetta e foglio di Massimo: con codici ripetuti serve anche il numero della ricetta.
- Niente cancellazioni, si archivia; copia del foglio prima di toccare.
## Fonti lette il 30/12 (sì di Marco: «guardaci»)
- PDF SICO formule 2021: 16 formule; 15 identiche nell'app, manca BLACK 4 U (per 1 kg: AS 40 314,6 · AS 65 74,8 · AS 100 133,9 · AS 42 103,4 · AS 90 373,3). In 14 su 15 il codice nell'app non è quello di SICO: tenerlo come «codice SICO d'origine». 472 U: già nel PDF somma 953,2 g invece di 1000 → manca qualcosa nell'originale SICO (oggi 150 U, l'avviso ⚠ nasce da lì).
- Libreria Adobe .acb: vedi HEX sopra.
- Due tabelle Numbers del 3/6/2026: esportazione di Monday, stesse tabelle nei due file, stessi 69 nomi; niente di nuovo (dosi non riconfrontate una per una).
- Monday ha anche un gruppo vuoto: «2419 (pag. 183) SICO», senza formula.
## App: verifica del 30/12
Cartella giusta; index.html = GitHub = online; script Google risponde; 6 rami vecchi tutti già in main. Non verificati: Mac mini; script pubblicato uguale a Code.gs. Da sistemare: Codice.js è una copia vecchia (4/6) di Code.gs; sicurezza di doPost aperta.
Ordine: 0 copia e numero fisso · 1 formule (Monday, barattoli) · 2 doppioni · 3 codice con campione stampato e mazzetta · 4 HEX · 5 famiglie e nomi · 6 coprenza, stampata nello stesso campione del 3.
## Richieste di Marco prima del numero fisso (30/12)
- Capire i colori di Berton: raccolti in /Users/marco/Claude app/shopify-theme/progetto/bundle-cornici/colori-berton.md e «progetti trovati.py». 13 con uso trovato nei file di stampa: 3595, 7487, 2123, 286, 330, 2965, 1235, 1767, 1905, 2142, 2356, 2402, 204. Dubbi aperti: verde medio 2418/2252, blu e borgogna 2023, tre colori 2024, tre 2025.
- «ho condviso il link col mio tirocinante. tutte le modifiche che facciamo ora non vorrei che fossero viste»: proposta = copia di prova solo sul Mac (codice e dati copiati, nessuna scrittura sul foglio vero, niente invii a GitHub, il repo è pubblico). Il tirocinante oggi può anche modificare: serve il codice d'accesso (già deciso il 25/9).
- «possiamo rivedere la grafica dell'app»: da fare nella copia di prova, con la squadra. Visto su iPhone (375 px): 5-6 colori per schermata su 89, nome assente nella lista, spazio vuoto sotto la ricerca, icone in basso senza scritta. Versione Mac non ancora guardata bene.
## Barattoli dei Pini, dalle foto di Marco (30/12; copie in «foto barattoli/»)
- Verde medio «7480 B», 1 kg: 90 432,5 · 35 250 · 40 317,5 → identico a 2418 U e 2252 U. La ricetta è giusta; resta da scegliere quale dei due codici tenere, con la mazzetta.
- Verde scuro «3298 C», 1 kg: 90 250 · 100 100 · 25 75 · 40 275 · 35 300 → identico a 330 U.
- Blu «286 D»: si leggono gli inchiostri 15, 25, 90, NON i grammi. «286D» su Monday = 2388 U (15 10 · 25 10 · 90 20), non 286 U (15 10 · 25 20 · 90 10). Il file di stampa dice 286. DUBBIO APERTO: il blu Pini può essere 2388 U; vale anche per Risanamento 25. Serve la parte destra dell'etichetta.
## Secondo link (idea di Marco, 30/12: «possiamo creare un link differente e lasciare la vecchia app li (togliendo la possibilità di modifica?»)
- Vecchio link: resta, solo lettura, bloccato dentro lo script Google (doPost), non solo nei pulsanti. Vecchio foglio fermo; cornici e seritrap continuano a leggerlo (ma le stelle messe da seritrap non si salvano più).
- Nuovo link privato, con un foglio Google copiato e uno script suo con codice d'accesso; codice in un progetto GitHub privato. Magazzino e inventario si usano solo nel nuovo.
- Alla fine il vecchio indirizzo apre l'app nuova (i QR puntano lì); cornici e seritrap passano al foglio nuovo.
- Preparato il 30/12 in /Users/marco/Claude app/ricettario-inuit (vedi PASSI.md). Blu dei Pini: Marco non ha altre foto, si chiude a Bologna.
