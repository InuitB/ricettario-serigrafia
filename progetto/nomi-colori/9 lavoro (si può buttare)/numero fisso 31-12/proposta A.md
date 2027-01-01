# Proposta A: il numero fisso visto dal barattolo
File citati: **G** = `ricettario-inuit/google/Code.gs` · **A** = `ricettario-inuit/app/index.html` · nell'app corniciaio (`…/colori-ricettario-nuovo/src/`): **D** = `lib/cornici-db.ts`, **F** = `components/pdf/FoglioLavoro.tsx`.

**In breve:** ogni ricetta è «R014». Il numero dice *quale formula*, il Pantone *a cosa somiglia*. Codici doppi solo alla fine, quando le due app usano il numero.

**Perché serve già oggi:** nel Log almeno 5 codici sono passati da una ricetta a un'altra ed esistono ancora: 1235, 191, 359, 1895, 2339 U. Un barattolo «1235 U» di prima dell'8 luglio può essere l'attuale 137 U.

## 1. Il numero
- **R + tre cifre** (dopo R999 viene R1000), salvato come testo. Senza la R, «189» a pennarello sembra il Pantone 189.
- **Le 89 di oggi**: ordine del foglio (121 U = R001 … 540 U = R089).
- **Lo assegna solo lo script**: il più alto fra Ricette, Componenti e Log, più uno, con un blocco contro due salvataggi insieme (oggi manca). L'app dice: «Scrivi R090 sul barattolo».
- **Esperimenti**: numero solo alla promozione; la sigla va nei codici vecchi.
- **Correzione o colore nuovo?** Se cambiano le dosi, l'app chiede: «Correggo un errore» (stesso numero) o «È un'altra ricetta» (numero nuovo). Altrimenti due barattoli R014 sarebbero diversi. Oggi il cambio di dosi non finisce nel Log (G 408-422): va scritta la formula di prima.

## 2. Le colonne (tutte in fondo ai fogli)

| Foglio | Colonna nuova | Contenuto |
|---|---|---|
| Ricette | `Numero` | R001… **chiave**, unica, mai vuota |
| Ricette | `Somiglianza` | uguale / simile / nessuno; vuota = da controllare |
| Ricette | `Codici_vecchi` | codici e sigle avuti prima, separati da « · » |
| Ricette | `Stato` | vuota = attiva; «archiviata» |
| Ricette | `Nome_IT`, `Nome_EN` | vuote, si riempiono nel lavoro sui nomi |
| Componenti | `Numero` | **chiave**; `Pantone_ID` resta come copia leggibile |
| VerificaQC | `Numero` | **chiave** |
| Log | `Numero` | sesta colonna; nuova voce «CREATA» |
| Sperimentazioni | `Numero_assegnato` | dopo la promozione |
| MovimentiMagazzino | nessuna | il numero va in `Riferimento` (oggi la mescola non scrive quale ricetta è: A 3134, G 673) |
| VerificheTX | nessuna | usa già il numero di Monday (G 903) |
| Magazzino, Barcode, Inchiostri, InventariStorico | nessuna | parlano di inchiostri |

`Pantone_ID` non cambia nome, ma può mancare o ripetersi. «Un po' più scuro» va in `Note`.

**Trappole**
- Riscrivendo una formula, lo script non guarda le colonne (G 420): il numero resterebbe vuoto.
- VerificaQC trasforma ogni colonna sconosciuta in 0 o 1 (G 843). **Prima lo script, poi le colonne**.
- Se una ricetta non trova i componenti, l'app mostra una **formula inventata** (A 385-409). Va tolta: «Formula mancante, non pesare».

**Nell'app**: `code` diventa il numero, il Pantone passa in un campo nuovo `sigla`. Un punto dimenticato mostrerebbe R014 al posto di 1235 U (si vede); al contrario aprirebbe la ricetta sbagliata in silenzio.

## 3. Pantone doppio o mancante
- **Codice uguale**: i 5 blocchi (A 1659, 1807, 2915, 5774, 6120) diventano l'avviso «1235 U è già usato da R041. Salvo lo stesso?».
- **HEX uguale**: avviso al posto dei blocchi (A 1661, 1809, 2917, 6126). Via gli HEX «vicini» (A 6127).
- **Formula uguale**: è il vero doppione. Il blocco c'è solo nell'importazione (A 6132-6140): va esteso a ricette nuove e promozioni.
- **Codice vuoto**: permesso, con somiglianza «nessuno». Oggi lo script ignora il codice svuotato (G 382) e `leggiColori` salta chi non l'ha (G 36).
- **Cambio di codice**: il vecchio va da solo in `Codici_vecchi`.
- **Elimina** (A 1909) diventa **Archivia**.
- **Monday**: 32 ricette sono collegate solo da un elenco per codice (A 5207): scriverlo nel foglio prima dei codici doppi.

## 4. App corniciaio
- Con due codici uguali oggi si fermerebbero l'aggiornamento dei colori (D 1068-1069) e la lettura degli articoli (D 304, 406, 435).
- `cornici.colori`: colonna `numero` unica, riempita una volta per codice. Le righe restano, **le 8 spunte non si muovono**. Poi aggiornamento e spunte (D 1100) vanno per numero e cade l'obbligo di codice unico e presente.
- Preventivi e articoli: colonna `colore_numero`, solo per i nuovi. **I vecchi non si riscrivono**: mostrano nome e codice salvati. Per quelli **aperti** Claude fa l'elenco e Marco conferma il numero.
- Foglio di Massimo (F 529-530): codice in grande, numero accanto, nome in piccolo; senza codice, numero in grande. Idem F 691-692, 916, 944, 1052 e modalità lavoro.
- Numero e codice mai nell'ordine Shopify (`Corniciaio.tsx` 1778) né nell'elenco per lo store.

## 5. Etichette, QR, barattoli
- **Etichetta nuova**: «R014» al posto della parola «PANTONE» (A 501, 539), più la **data della mescola**. Il QR apre il ricettario nuovo con `?r=R014`; oggi apre il vecchio (A 493, 534).
- **QR già stampati**: aprono ancora il vecchio, fermo. Nel nuovo `?pantone=` cerca fra codici attuali e vecchi; se ne trova più di uno fa scegliere.
- **Barattoli in giro**: si numerano quando si usano. Confrontare la formula scritta, poi R014 a pennarello. Se non torna, o è uno dei 5 codici cambiati: «R?» e niente rabbocchi.

## 6. Passaggi
Prima di tutto: copia del foglio e del database.
1. **Script** che accetta numero o codice (codice doppio = errore), dà il numero anche a `leggiColori` e sa numerare le sole righe vuote. *Prova:* foglio finto, due volte di fila: 89 numeri, 317 componenti collegati, nessun altro valore cambiato.
2. **Colonne e numeri** nel foglio vero.
3. **App ricettario** per numero, etichette nuove. I blocchi sui codici restano.
4. **App corniciaio**: prima le colonne, poi il codice. *Prova:* 89 colori, 8 spunte, stesso elenco per lo store, un preventivo vecchio e uno nuovo.
5. **Solo ora** si permettono codici doppi e vuoti. *Prova:* due ricette finte con lo stesso codice, fino al foglio di Massimo.

**Tornare indietro**: fino al passo 4 si rimette la versione precedente; le colonne restano, poi si rilancia la numerazione. Dopo il primo codice doppio vero non si torna più.

## Cosa NON fare adesso
Rinominare `Pantone_ID`, chiudere i doppioni, scrivere i nomi, SeriTrap, girare il vecchio link.

## Rischi veri
- Righe scritte a mano senza numero: l'app le segnala.
- Dopo Bologna i QR vecchi mostreranno formule vecchie: lì si decide il vecchio link.

## Non verificato
Foglio e database veri di oggi (usata la fotografia del 30/12, senza VerificaQC); quanti preventivi aperti con colori nostri; quante etichette in giro; se R014 ci sta sull'etichetta piccola; errori del punto 4 letti nel codice, non provati.

**Per Marco**: va bene la «R» davanti?
