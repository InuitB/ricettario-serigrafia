# Numero fisso: schema scelto (31/12/2026) — passi 0 e 1 ONLINE dal 31/12; dal passo 2 serve un altro sì
Base: proposta A (scelta alla cieca da due giudici su due), con le correzioni sotto. Dove questo file e la proposta A dicono cose diverse, vale questo.
## Regole
- Numero «R14», senza zeri davanti; la ricerca accetta anche «14». Lo dà solo lo script: il più alto fra contatore salvato e fogli, più uno; mai riusato. Le 89: ordine del foglio, 121 U = R1 … 540 U = R89.
- Cambio di dosi: l'app chiede «Correggo un errore» (stesso numero) o «È un'altra ricetta» (numero nuovo). La formula di prima va nel Log.
- Codice in grande, numero accanto anche lui ben leggibile (su etichetta e foglio di Massimo), nome in piccolo. MAI al posto della parola «PANTONE»: lì esce a corpo 5,5-7.
- Niente «Elimina»: «Archivia». Archiviata = fuori da preventivi nuovi e store (`leggiColori` la esclude), resta nei preventivi vecchi.
- Barattoli in giro: numero a pennarello quando capitano, dopo aver confrontato la formula. Non torna, o è uno di 1235, 191, 359, 1895, 2339 U: «R?» e niente rabbocchi.
## Colonne: quelle della proposta A
`Codici_vecchi` all'inizio si riempie dal Log solo nei casi certi; 1235/137 «da controllare». QR `?pantone=` ambiguo: fa scegliere, mai aprire da solo.
## Correzioni dei giudici
1. App corniciaio: il codice è anche obbligatorio (`db/001_cornici_schema.sql` 270), non solo unico: vanno tolti tutti e due. Colonna `numero` con vuoti ammessi (righe spente).
2. Tornare indietro dal passo cornici: prima rimettere il codice unico, poi l'app di prima (`cornici-db.ts` 1069).
3. Le tre letture per codice (`cornici-db.ts` 304, 406, 435) corrette anche per gli articoli vecchi senza numero.
4. Il numero passa da tutti i punti che salvano un colore: Corniciaio, DalNegozio, ModificaCornice, cassa.
5. Spunte per `id` della riga.
6. Formula uguale: blocco nello script, ma solo per ricette nuove; non deve impedire di modificare 2418/2252, già identiche.
7. Nomi unici, anche con Farrow & Ball: cassa e selettore cercano per nome (`vendite-cassa.ts` 168-170).
8. Codice doppio mandato senza numero (pagina rimasta aperta): lo script rifiuta, sempre.
9. Preventivi vecchi: elenco dei soli aperti, conferma Marco. I chiusi non si toccano.
10. 32 ricette legate a Monday solo per codice (`index.html` 5207): scriverlo nel foglio prima dei codici doppi.
11. Mescola: il numero va in `Riferimento` (`index.html` 3134, `Code.gs` 673).
## Passaggi (ognuno: prova sul finto, poi sì di Marco per pubblicare)
| | Passo | Prova | Ritorno |
|---|---|---|---|
| 0 | Copia di foglio e database; via le dosi inventate (`index.html` 385-409) → «Formula mancante, non pesare» | 89 ricette, 317 componenti | app di prima |
| 1 | Script: accetta numero o codice, numera. Poi colonne nel foglio vero. MAI le colonne prima dello script (`Code.gs` 420, 843) | due volte di fila: 89 numeri diversi, nessun altro valore cambiato | script versione 3 |
| 2 | App ricettario col numero, etichetta nuova; codici doppi ancora bloccati | cambio un Pantone: formula e stella restano | app di prima |
| 3 | App corniciaio: colonne, poi app | 89 colori, 8 spunte, stesso elenco store, un preventivo vecchio e uno nuovo | vedi correzione 2 |
| 4 | Foglio di Massimo, codice via dall'ordine Shopify | PDF guardato da Marco | app di prima |
| 5 | Permessi codici doppi e mancanti | due ricette finte con lo stesso codice, fino al foglio di Massimo | dopo il primo doppione vero non si torna |
## Non ora
Rinominare `Pantone_ID`, decidere i doppioni, scrivere i nomi, SeriTrap, rietichettare tutto, più progetti per ricetta, QR vecchi verso il nuovo.
## Non verificato
Foglio e database veri di oggi; VerificaQC e Sperimentazioni; quanti preventivi aperti con colori nostri; misura del numero sull'etichetta stampata.
