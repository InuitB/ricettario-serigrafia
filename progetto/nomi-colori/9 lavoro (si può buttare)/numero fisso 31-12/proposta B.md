# Proposta B — numero fisso delle ricette (31/12/2026)

**In breve:** ogni ricetta diventa R1, R2, R3… Il numero lo dà lo script del foglio. Il Pantone resta dov'è, ma non è più la chiave. Pantone doppi e mancanti si permettono **per ultimi**, quando anche l'app corniciaio usa il numero.

`Code.gs` e `index.html` = ricettario-inuit; gli altri file = inuit-cornici, ramo `colori-ricettario-nuovo`.

## 1. Il numero
- **R + numero**: R14. «286» da solo sembra un Pantone, «15» un inchiostro. La ricerca accetta «R14» e «14».
- **Le 89 di oggi**: ordine delle righe del foglio (121 U = R1 … 540 U = R89), una volta sola.
- **Nuove, importate, esperimenti promossi**: numero al salvataggio, uno alla volta. È il più alto fra contatore e foglio, più uno: mai riusato. L'esperimento tiene la sua sigla.
- **Correggo un errore = stesso numero. Faccio una variante = numero nuovo.**

## 2. Colonne

| Foglio | Colonna nuova (in fondo) | Contenuto |
|---|---|---|
| Ricette | `Numero` | R14: chiave, protetta |
| Ricette | `Somiglianza` | uguale / simile / nessuno; vuota = da controllare |
| Ricette | `Codice_di_partenza` | Pantone del giorno della numerazione, mai più toccato |
| Ricette | `Nome_IT`, `Nome_EN` | vuote all'inizio |
| Ricette | `Archiviata` | data; vuota = attiva |
| Componenti, VerificaQC | `Numero` | chiave |
| Log | `Numero` | solo righe nuove |
| Sperimentazioni | `Numero_assegnato` | accanto a `Pantone_ID_assegnato` |

- Nessuna colonna rinominata o tolta. `Pantone_ID` resta: vuol dire «Pantone di riferimento».
- `VerificheTX` non cambia: usa il numero della formula Monday (Code.gs 898).
- Log vecchio senza numero: a luglio 1235 U e 137 U si sono scambiati, attribuirlo sarebbe indovinare.
- Stella, approvato, verificato e modifica oggi prendono la **prima** riga con quel Pantone (Code.gs 143-264, 340-355): passano al numero.

## 3. Pantone doppio o mancante
- **Codice uguale**: avviso, «286 U è già R49. Salvo come ricetta diversa?» (index.html 1659, 1807, 2915, 5774, 6120).
- **HEX uguale**: avviso; via gli HEX «vicini» inventati (1661, 1809, 2917, 6122-6131).
- **Formula uguale a una esistente**: blocco con «Apri R55», nello script. Oggi c'è solo nell'importazione (6132-6142). Ferma anche i doppi salvataggi. 2418 U e 2252 U restano come sono.
- **Pantone vuoto**: permesso. Oggi sparirebbe dalle cornici (Code.gs 36, frame-palette.js 84).
- «Un po' più scuro» va in `Note`.
- **Vecchi codici**: `Vecchio_Nome` non basta (336 U è «ex 3298», ma 3298 U esiste): serve `Codice_di_partenza`.
- «Elimina» diventa «Archivia». Se cambia la formula, la vecchia va nel Log: oggi si perde (Code.gs 407-422).
- **Prima di tutto**: se mancano i componenti l'app mostra **dosi inventate** (index.html 385-403, 409). Deve dire «Formula mancante».

## 4. App corniciaio
- `cornici.colori`: colonna `numero`, unica. Si collega una volta, con le 89 coppie controllate; poi si aggiorna per numero (cornici-db.ts 1067-1079). Oggi un Pantone cambiato diventa un colore nuovo **senza spunta**.
- **Spunte**: per `id` della riga, che esiste già, non per codice (1099-1104).
- **Preventivi**: `colore_numero` in `preventivo_righe` e `preventivo_articoli`; nome e codice salvati non si toccano.
- **Vecchi**: numero solo a quelli di serigrafia dopo il 14/7/2026 (ultimo cambio di codice nel Log). Gli altri tengono il codice.
- **Trappola**: tre letture si aspettano un solo colore per codice (304, 406, 435). Con due «286 U» l'elenco dei preventivi andrebbe in errore.
- **Massimo**: «**286 U · R49**» in grande, nome piccolo; senza Pantone «**R90**». Oggi è il contrario (FoglioLavoro.tsx 529-530, 691-692).
- **Cliente**: via il codice dall'ordine Shopify (Corniciaio.tsx 1778). Lo store riceve già solo nome, colore, famiglia e ordine.
- **Nomi unici**, anche rispetto a Farrow & Ball: cassa e selettore cercano per nome (vendite-cassa.ts 168-170, SelettoreColore.tsx 64). Un secondo «286 U» senza nome suo non si può spuntare.

## 5. Etichette, QR, barattoli
- **Già in giro**: niente da rifare. Il QR apre il vecchio ricettario, che è fermo.
- **Nuove**: «286 U» grande, «R49» accanto, QR `ricettario-inuit.vercel.app/?r=R49` (oggi punta al vecchio: index.html 493, 534). Serve il codice d'accesso.
- Se il vecchio indirizzo aprirà il nuovo, `?pantone=` si cerca in `Codice_di_partenza`.
- Barattoli: R49 a pennarello quando capitano in mano.

## 6. Ordine dei passaggi

| | Passo | Prova | Ritorno |
|---|---|---|---|
| 0 | Copia di foglio e database; via le dosi inventate | 89 ricette, 317 componenti | — |
| 1 | Script: accetta numero **o** codice, numera, lo manda alle cornici | `prove.mjs`, poi 89 numeri diversi | script versione 3 |
| 2 | App ricettario col numero; doppi ancora bloccati | cambio un Pantone: formula e stella restano | app di prima |
| 3 | Cornici: colonne, poi app, poi via il codice unico | stesse spunte, stesso elenco store | rimettere il codice unico, poi app di prima |
| 4 | Foglio di Massimo, ordine Shopify | un PDF guardato da Marco | app di prima |
| 5 | Doppi e mancanti permessi | sul finto: due «286 U» e uno vuoto | si rimette il blocco |

- Fra un passo e l'altro ci si può fermare.
- Numeri doppi o mancanti: `leggiColori` dà errore, le cornici tengono l'elenco di prima.
- **Dopo il primo doppione vero** non si torna a script e app vecchi: li confonderebbero.

## NON fare adesso
SeriTrap · rietichettare · rinominare `Pantone_ID` · decidere doppioni · scrivere i nomi · QR vecchi verso il nuovo · più progetti per ricetta (a parte, sul numero).

## Per Marco
Salva come sempre e legge «Salvata: R90». **Il numero dice quale ricetta, il Pantone a cosa somiglia.**

## Rischi veri
1. Passo 5 prima del 3: i colori delle cornici smettono di aggiornarsi.
2. In `index.html` il codice è insieme chiave e scritta, in decine di punti: il passo 2 è il più delicato.
3. Etichette stampate prima dei cambi di luglio possono già aprire la ricetta sbagliata (1235/137): a Bologna.

## Non verificato
Foglio e database veri (usata la fotografia del 30/12, senza VerificaQC e Sperimentazioni) · quanti preventivi hanno un codice · script e app online uguali ai file · etichette già stampate. Trovato leggendo: la mescola manda `pantone_id`, lo script legge `pantone` (index.html 3134, Code.gs 673): il riferimento resta vuoto.
