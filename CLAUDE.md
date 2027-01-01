# Ricettario Serigrafia — Contesto progetto per Claude Code

## Adesso (31/12/2026 · nomi dei colori: chat «Pantone: nomi dei colori e tag dei progetti»; inventario: chat «Ricettario: inventario inchiostri e riordino»)
- Fatto 30/12: «Ricettario Inuit» è online su https://ricettario-inuit.vercel.app col codice di 1Password; il vecchio (questo repo, il suo script e il suo foglio) è in **sola lettura**. **Da ora ricette e magazzino si cambiano solo nel nuovo**: `/Users/marco/Claude app/ricettario-inuit/PASSI.md`. Provato online: dati uguali al vecchio, stella messa e tolta; aggiungere e modificare ricette e chiudere l'inventario solo sul foglio finto.
- Deciso 30/12 (Marco: «sì, preparalo»): il link vecchio resta al tirocinante, solo per guardare. Ricette e grafica nuova si fanno solo nel nuovo.
- Deciso 30/12 (Marco: «voglio scriver ei colori in un solo posto, non in tre»): catena unica Ricettario Inuit → database dell'app corniciaio → store. **App corniciaio online dal 30/12 notte** (codice «solo colori» funzionante; 89 colori e 8 spunte uguali a prima, controllato). **Store: nel Main dal 31/12, controllato (33 colori uguali all'app)**, pagina cornici ancora non accesa su nessun prodotto: `/Users/marco/Claude app/shopify-theme/progetto/prodotto-nuovo/LEGGIMI.md`, in fondo. Dal ricettario arrivano colori e HEX, **non ancora i nomi** (dizionario nel codice dell'app corniciaio, `src/lib/frame-palette.js`): si collegano con le colonne dei nomi. Restano a parte: Farrow & Ball (solo nell'app corniciaio) e nomi nelle versioni Shopify «in cornice» (solo cassa). Da verificare alla prima modifica vera: un colore cambiato nel ricettario che arriva da solo ad app e store → Claude. Da fare → Claude: lista di riserva dello store aggiornata da sola, prima del primo cambio di colori. Tocca a te, Marco: un nome per «Black 6 U». **SeriTrap rimandata** (Marco 30/12: «la voglio gestire piu avanti»): intanto legge il foglio vecchio e le stelle messe da lì non si salvano, anche se dice «fatto».
- Deciso 31/12 (Marco: «Sì, numero fisso»): ogni ricetta ha un numero suo, mai cambiato né riusato; codice in grande col numero accanto, il cliente legge solo il nome.
- In prova 31/12 (Marco: «proviamo a applicare i principi di design dell'app gestionalone»): proposte grafiche sulla tela privata https://claude.ai/artifact/GMdYdsiB9iM1FbBCYGkYfh ; solo disegni, app non toccata. Deciso da Marco 31/12: scheda A, apertura 2 (si sfila dal mazzo) e ombra B (alone). Deciso 31/12: «Una davanti», grain, righello «Dal tasto» e progetti «Dal basso» di serie, le altre nelle Impostazioni. Pagina «Retro completo»: scorte, simili, progetti in pillole, segno «Manca»/«Basta per». **Prova per la Home dell'iPhone: online**, indirizzo in PASSI.md, parte E. Fatto: menu in basso con la goccia di Triage, grigia, blu Apple. Pulsanti bianchi con contorno e ombra leggera (Marco: «come in shopify»), uno solo nero, quello principale; col righello aperto si ritirano. Gesti e fluidità: fatti. Deciso 31/12: il pulsante nero resta «Mescola». Palette: in sospeso (Marco 31/12). Deciso 31/12: Magazzino «Con livello». Da fare → Claude: conteggio («Aggiorna»), computer. Dettagli, giudici e sorgenti: `progetto/grafica/NOTE - proposte di layout.md`.
- Tocca a te, Marco: dire sì all'ordine del piano; poi decidere le 5 formule che mancano nell'app (Nerino Tark, 706 U, 1406 Red Proto V1, 12525, Black 4 U).
- Fatto 31/12: numero fisso, passi 0 e 1 online (script Google versione 4, R1 = 121 U … R89 = 540 U; 5989 celle confrontate, nessuna cambiata). Per ora il numero sta solo nel foglio. L'app non mostra più progetti, note e dosi inventati (nel foglio il progetto è vuoto in tutte le 89). Copia di prima, ritorno e prove mancanti: `/Users/marco/Claude app/ricettario-inuit/PASSI.md`, parte D. **Tocca a te, Marco: dire sì al passo 2** (numero visibile nell'app e sull'etichetta). Schema: `progetto/nomi-colori/9 lavoro (si può buttare)/numero fisso 31-12/schema scelto.md`; piano: `piano di controllo ricette.md` accanto.
- Trovato 30/12: HEX del foglio giusti in 65 ricette su 66 confrontabili con la libreria Adobe 2010 (121 U un po' diverso; 23 codici assenti); sbagliato era l'elenco interno dell'app. 15 formule SICO 2021 su 16 e 65 di Monday su 69 sono nell'app. App nella cartella giusta, uguale a GitHub e online.
- Da fare: verificare se l'app c'è sul Mac mini → Claude.
- Trovato 30/12: i nomi di oggi non sono di Pantone (i colori numerati hanno solo il codice). 571 erano nel file caricato il 22/5/2026, fonte non scritta; 1136 generati da Claude il 4/6 col calcolo sul colore; «Golden Harvest» (2305 U) messo a mano da Claude il 4/6. Marco 30/12: «mi torna» sul perché cambiarli; prima però il piano di controllo.
- Detto da Marco 30/12: il Pantone è solo un riferimento. Può mancare, può ripetersi su più ricette, può essere solo «simile». Da qui il numero fisso.
- Deciso 28/12: due nomi per colore, italiano sul sito italiano e inglese su quello inglese; mai legati a un autore o a un'opera; il cliente non vede mai il codice; Massimo vede il codice in grande e il nome in piccolo.
- Da fare dopo il piano di controllo → Claude: colonne dei nomi nel foglio Ricette, lette dalle due app; `Progetti` con più progetti per colore; in inuit-cornici invertire codice e nome in `FoglioLavoro.tsx` e togliere il codice dall'ordine Shopify (`Corniciaio.tsx`, `coloreLabel`); poi i colori di Berton nell'app corniciaio.
- Da fare a Bologna, con Tark: sessioni sugli errori di formule e codici (2418 U e 2252 U hanno la stessa ricetta); blu del Risanamento 23: 286 U o AS 22; blu dei Pini: 286 U o 2388 U (il barattolo dice «286 D»).
- Tocca a te, Marco: decidere l'ordine Sico (con le scorte del foglio 29 ricette su 89 sono ferme, 23 per l'AS 42 finito; stima data in chat; prezzi al litro nella nota fornitori, riga SICO).
- Da fare (in futuro): tastiera del Mac per i grammi + tastierino accanto alla lista (sezione Magazzino).
- Da fare: verificare sulla pagina vera, dopo il ricaricamento di Marco, la somma degli aperti → Claude.

## Sicurezza (chiuso il 30/12/2026)
- CHIUSO il 30/12/2026: lo script vecchio rifiuta ogni modifica; nel nuovo ogni richiesta vuole il codice. **Il repo vecchio NON va reso privato** (si spengono GitHub Pages e i QR).

## 🎨 Laboratorio esperimenti + Famiglie colore (sessione 2026-07-12b)

### Famiglie colore — UNICA fonte di verità: `COLOR_FAMILIES`
- `const COLOR_FAMILIES` (vicino a ~riga 618) = array `{key,it,en,dot}`. 14 famiglie:
  rosso(RED) rosa(PNK) arancio(ORG) giallo(YEL) verde(GRN) azzurro(CYN) blu(BLU)
  viola(PUR) marrone(BRN) beige(BEI) grigio(GRY) neutro(NEU) nero(BLK) bianco(WHT).
  `key`=Categoria salvata (minuscolo IT, come nel foglio) · `en`=sigla ID · `dot`=pallino.
- `FAMILIES = ['tutti', ...COLOR_FAMILIES.map(f=>f.key)]` → **wallet filtro e creazione usano
  la STESSA lista** (richiesta esplicita utente). Rispetto a prima: **+Grigio, −Fluo**.
  Fluo NON è più una famiglia: è un **flag** (`Fluo`) che convive con la tinta (un fluo rosa
  resta PNK + flag). Ricette storiche con Categoria='fluo' restano in "tutti" ma senza chip.
- `FAM_BY_KEY`, `FAM_BY_EN` = lookup.
- **Filtri per attributo** (`ATTR_FILTERS` = tutti/fluo/pastel/chiaro/scuro · `matchColorAttr(hex,attr)`):
  dedotti dall'HEX al volo (NON salvati sulle ricette), **combinabili con la famiglia** in AND
  ("i chiari che sono rossi" = famiglia rosso + attributo Chiari). `FilterButton` (desktop, prop
  `attr`/`setAttr`) mostra una riga "ATTRIBUTO" sotto le famiglie; presenti in MasterMode/GalleryMode/
  WalletMode e nel foglio filtro mobile di `WalletProtoExtract` (`filterAttr`). Fluo NON è più una
  famiglia (è flag+filtro). Il foglio filtro mobile non si auto-chiude più al click famiglia, così
  puoi scegliere famiglia+attributo nella stessa passata.
- `guessFamily(hex)` **riscritto** su CROMA (c=max−min), non su s HSL (che esplode vicino a
  bianco/nero). Ora riconosce anche **grigio** e **marrone**. `hexHSLc()` ritorna {h,s,l,c}.
- Attributi catalogo dedotti da HEX (solo suggerimenti, l'utente conferma):
  `classifyTone`→chiaro/medio/scuro (L) · `classifyIntensity`→intenso/tenue (s+croma) ·
  `isFluoHex` · `isPastelHex`. Testati (33 casi) prima del wiring.

### Schema ID esperimenti: `SIGLA[n]-ddmmyy+LETTERA`
- **Lettera** (A,B,C…) = variazione dello STESSO colore/ricetta.
- **Contatore** (`RED`, `RED2`, `RED3`) = colori DIVERSI della stessa famiglia lo stesso giorno
  (il numero compare solo dal 2°). La data distingue i giorni; il contatore serve solo intra-giorno.
- Helper module-level (prima di `EsperimentiPage`): `parseSperimId`, `nextNewSperimId(famKey,list,dateBase)`,
  `nextVariationSperimId(parentId,list)`, `todayBase()`, `sperimAttrs(s)` (legge campi salvati con
  fallback: famiglia da HEX o da sigla dell'ID). ID storici senza sigla (`120726A`) → parse null, ignorati.
- **`EsperimentiPage`** riscritta: `sperimId` è **derivato** (useMemo) da `famiglia`/`variationParent`,
  non più stato. Nuovo colore → serve scegliere una famiglia (pillole, obbligatoria) per generare l'ID.
  Variazione (chaining dopo Salva, o "↳ Crea variazione" da archivio) → famiglia **ereditata**
  (read-only), `variationParent` guida l'ID alla lettera successiva. "+ Nuovo colore" = `resetColore()`.
- Composer: pillole famiglia (con pallino), campo HEX (swatch + auto-suggerimento attributi via
  useEffect[hex]), segmented Tono/Intensità, toggle ⚡Fluo/◐Pastel, campi Progetto+Artista.
  Archivio: pallino famiglia + chip attributi per card.

### Backend — `addSperimentazione` header-driven (Code.gs) — ⚠️ REDEPLOY NECESSARIO
- Riscritta per essere **guidata dall'intestazione**: garantisce le colonne
  `HEX,Famiglia,Tone,Intensity,Fluo,Pastel,Artista` (le aggiunge in coda se il foglio esiste già)
  e scrive per nome-colonna. Retro-compatibile.
- **Senza redeploy**: ID (famiglia via sigla), formula, progetto, note **persistono comunque**;
  solo i tag catalogo (HEX/Tone/Intensity/Fluo/Pastel/Artista) non sopravvivono al reload finché
  l'utente non fa Deploy → Nuova versione. `sperimAttrs` recupera famiglia dalla sigla dell'ID.
- **Promuovi a Pantone** (`SperimPromoSheet`, FATTO): bottone verde su ogni card archivio non-promossa →
  sheet con codice Pantone (blocco duplicati vs allRicette), HEX, Categoria (=famiglia), Copertura/Temperatura/
  Pagina, formula a 40 g. Conferma → `promuoviSperimentazione` (backend header-driven, aggiunge colonna
  `Artista` a Ricette; Artista+Progetto seguono la ricetta) + update ottimistico allRicette/allComponenti +
  `_bumpData`; l'esperimento resta in archivio come "promosso".
- **Confronta** (`SperimCompare`, FATTO): bottone "⧉ Confronta (N)" quando una linea colore ha >1 variazione
  (`lineKey`=sigla+contatore+data, senza lettera) → overlay con le formule delle varianti A/B/C affiancate
  in colonne (righe inchiostro allineate sull'unione ordinata), scroll orizzontale mobile.
- TODO Phase-2: estendere box disponibilità/qty40/QC al render mobile; codice inchiostro cliccabile.

## ⚙️ Pannello Trasferimento — architettura Monday_ID (sessione 2026-07-08)

Il pannello trasferimento NON usa più matching fuzzy (formule/nomi). Il collegamento
Monday ⇄ ricetta è **esplicito e memorizzato**:

- Ogni ricetta ha un campo **`Monday_ID`** (colonna nel foglio Ricette) = id della formula
  Monday da cui nasce. Scritto da `addRicetta` al momento dell'import.
- `getMondayId(r)` legge `Monday_ID` dal foglio; se assente usa `MONDAY_BACKFILL`
  (mappa hardcoded Pantone_ID→id per le 34 ricette storiche, ricostruita dai Vecchio_Nome).
- `transferredMap[mondayId] = ricetta`. È l'unica verità: "confermato" = esiste una ricetta
  con quel Monday_ID. Conteggio trasferimento = conteggio wallet **per costruzione**.
- Categorie pannello: **Fatti** (transferredMap) · **Da importare** (todo) · **Scartati**
  (`tx_discarded` in localStorage — formule Monday superate/non volute).
- Rimossi: `matchMap`, `conflictMap`, `done`/`markDone`, `orphanIds`, txFindMatch scoring per
  categorizzazione (le funzioni txCompare/txFindMatch restano ma sono codice morto).
- **3 regole di unicità** all'import (`handleImport`): Pantone_ID duplicato → blocco;
  formula identica al 100% (`txFormulaIdentica`, ε=0.15) → blocco; HEX duplicato → blocco
  + 3 HEX vicini liberi (`hexAlternativesVicine`).
- `Vecchio_Nome` è SOLO informazione, non serve più al matching.
- Code.gs: `addRicetta` crea la colonna Monday_ID se manca e la scrive; azione
  `backfillMondayIds({map})` scrive i 34 collegamenti storici nel foglio (bottone "⛓ COLLEGA
  FOGLIO" nell'header del pannello — una tantum, opzionale: l'app funziona già con la mappa).

### Stato operativo (fine sessione 2026-07-09)
- **Code.gs È GIÀ STATO DEPLOYATO dall'utente** (con `backfillMondayIds` + Monday_ID in addRicetta).
  `clasp` è rotto (`invalid_grant`): deploy manuale obbligatorio da script.google.com.
- **Base storica = 34 ricette** nel foglio, tutte da Monday, mappate in `MONDAY_BACKFILL`
  (35 chiavi: incluso alias `'Pantone Reflex Blue U':15` oltre a `'Pantone Reflex Blue':15`).
  `getMondayId` normalizza spazi/maiuscolo (`_txNormPid`) per tollerare doppi spazi/nbsp.
- **`confirmed` è ordinato come il wallet** (indice in `allRicette` = ordine di approvazione),
  non più per id Monday.
- **Regola chiave wallet vs trasferimento**: il wallet conta TUTTE le ricette; il trasferimento
  conta SOLO quelle con Monday_ID (nate da una formula Monday). Un colore aggiunto via "Nuova
  formula" (flussi righe ~1333 e ~2562 — NON passano Monday_ID) o senza origine Monday sta nel
  wallet ma NON nel trasferimento. **Wallet > trasferimento è NORMALE e CORRETTO.**
  (Es. sessione: wallet 49 vs trasferimento 47 = 2 colori non-Monday nel wallet.)
- **3 colori mancanti** che l'utente credeva salvati (37 attesi, 34 reali): **7606, 2418, 3305**
  — mai arrivati nel foglio (vecchio bug di persistenza). `2418`→Monday id 43, `3305`→id 50
  (entrambi in "DA IMPORTARE"); `7606` non ha formula Monday corrispondente.
- Se wallet e trasferimento divergono più del previsto: i colori "extra" nel wallet sono quelli
  che NON compaiono in "GIÀ IN APP / FATTO" → o sono non-Monday (ok) o doppioni dello stesso
  Monday_ID importato due volte (da cancellare).
- Bug residuo innocuo: `salvaVerifica` (Code.gs) azzera la colonna `Done` quando il POST non manda
  `done` — ma il concetto `done` è stato RIMOSSO dal frontend, quindi è ininfluente.

## 📦 Magazzino & Inventario — architettura (sessione 2026-07-12)

Sistema completo di magazzino inchiostri con scanner barcode, conteggio a sessione e storico datato.
Presente **identico su desktop (`MagazzinMode`) e mobile (`MagazzinoMobile`)** — parità piena.

### Primo inventario completo — 10/12/2026
- Fatto da Marco col lettore esterno sul Mac, in circa 10 minuti («ci sono voluti 10 minuti a farlo»).
  Chiuso (bozza vuota): 25 inchiostri nel foglio Magazzino, 54,8 kg; **AS 42 = 0 g, finito davvero**
  (confermato da Marco). I 22 inchiostri del catalogo mai contati (es. AS 10, AS 20…) = non presenti.
- **Inchiostri da riordinare** (lo può fare qualsiasi chat, senza aprire l'app): leggere
  `<Apps Script URL>?action=getInventario` (JSON pubblico) + catalogo `Inchiostri` (gviz CSV);
  da riordinare = grammi < soglia. `soglia` nel foglio è vuota → vale quella dell'app, **1000 g**
  (impostazione `alertThreshold`, salvata solo nel browser). **Eccezioni scritte nel foglio (Soglia_alert, 10/12):
  AS 90, AS 91, AS 150 = 3000 g** (Marco: «di bianco ce ne vuole di più»). Gli inchiostri **mai ordinati**
  (assenti dal Magazzino) **non vanno riordinati** (Marco, 10/12): contano solo quelli nel foglio Magazzino.
- Prezzi per stimare un ordine: NON in questo repo (è pubblico) → `condivisi/fornitori-materiali.md`, riga SICO.
- **Da fare in futuro** (Marco, 10/12): sul Mac poter scrivere i grammi della pesata con la tastiera
  del Mac (oggi solo tastierino su schermo); tastierino affiancato alla lista dell'inventario invece
  di una schermata a parte. Su iPhone/iPad il tastierino su schermo va bene così.

### Scanner (`ScannerOverlay`) — 3 scopi + sottomodalità
- **📦 Inventario**: conta in sessione. Sottomodalità **Sigillato +1kg** (scan → +1 barattolo = 1000g)
  e **⚖️ Pesa aperto** (scan → input peso lordo → netto = lordo − tara). Per lo stesso inchiostro si
  sommano (N×1000 + somma degli aperti). Salva = **SOSTITUISCE** lo stock (assoluto).
- **Più barattoli aperti dello stesso inchiostro si SOMMANO** (corretto il 10/12/2026: prima il 2° aperto
  sostituiva il 1°). Ogni voce del conteggio è `{jars, opens:[g,…], open:somma, ord}`; `normTallyEntry`
  converte le bozze vecchie (`open:N` → `opens:[N]`). Nella riga: «N aperti · Xg» + una pillola per barattolo
  (tocco = togli quel barattolo, con conferma). Il −/+ della riga vale solo per i sigillati.
- **➕ Nuovi barattoli**: solo sigillati; Salva = **AGGIUNGE** allo stock (`aggiungiCarico`).
- **⌗ Impara codici**: mappa i barcode→inchiostro **senza contare kg**, con registro live.
- **Mac/desktop (no touch → `navigator.maxTouchPoints===0`)**: SOLO lettore esterno (HID) + campo
  manuale, la fotocamera NON si attiva. iPhone/iPad: camera + HID.
- **Tara default = 107 g** (misurata: media di 10 barattoli vuoti = 106,7g). Slider 50–300g nei settings.
- Virgola e punto equivalenti in TUTTI gli input peso (`.replace(',','.')`). Magazzino salva **grammi
  interi** (`Math.round`) → nessun decimale ambiguo va al foglio.

### Sessione conteggio: Pausa vs Chiudi (multi-dispositivo)
- Lista live ordinata per **ultimo-scansionato in cima** (campo `ord` + `seqRef`). +/− per riga.
- **⏸ Pausa** (e la ✕): salva la bozza in `localStorage` (`mag_inv_session`) **e** sul server condiviso
  (`saveInvDraft` → ScriptProperties). NON tocca il magazzino. Riprendibile da qualsiasi dispositivo.
- **Chiudi inventario**: `chiudiInventario` = scrive stock assoluto + **fotografia datata** nel foglio
  `InventariStorico`. Fallback a `aggiornaStock` per-inchiostro se il backend non è aggiornato.
- All'apertura ripristina la bozza **più recente** tra locale e remota (confronto `ts`). Banner
  "⏸ Inventario in corso — Riprendi" in Magazzino (via `readInvSession`).
- **↺ Ricomincia** svuota; **⟲ Azzera** (`azzeraMagazzino`) azzera tutti gli inchiostri (per rifare
  da capo — lo storico resta).
- ⚠️ Regola d'oro: conta **ogni inchiostro tutto in una volta**; non spezzarlo tra due salvataggi in
  modalità Inventario (che sostituisce il totale di quell'inchiostro).

### Barcode → inchiostro (condiviso, multipiattaforma)
- Foglio **`Barcode`** (Barcode, Inchiostro, Timestamp). `mapBarcode`/`getBarcodeMap`. Global `allBarcodes`.
- **Un codice = UN inchiostro** (enforced: `mapBarcode` sovrascrive; i codici già noti non si richiedono).
  Due codici diversi → stesso inchiostro è OK e voluto (barattoli a doppio codice).
- La sigla "AS 40" si riconosce da sola dal foglio Inchiostri (non serve mapparla). Vale la pena mappare
  gli **EAN numerici** e i codici muti.
- **`CodiciManager` (⌗ Codici)**: vedi quali inchiostri hanno 0/1/2 codici, cerca un codice, **riassegna**
  (fix mis-scan). Badge **⌗N** per inchiostro nella lista + filtro **"Senza codice"**.

### Storico (`StoricoManager`, ⧗ Storico)
- Legge il foglio **`InventariStorico`** via **gviz** (`fetchSheet`) → **NESSUN redeploy** per leggerlo.
- Tab **Per data**: elenco inventari chiusi → dettaglio stock per inchiostro di quella sessione.
- Tab **Per inchiostro**: andamento nel tempo con **delta** (▼ calo=consumo, ▲ aumento=carico).
- `jarsLabel(g)`: 1kg=1 barattolo → "N pieni + Xg avviato". Presente su desktop e mobile.

### Fogli Google & ScriptProperties nuovi
- `Barcode`, `InventariStorico` (Timestamp, Sessione, Inchiostro, Grammi, Barattoli, Aperto_g, Note).
- ScriptProperties key `invDraft` (bozza inventario JSON).

### Code.gs — azioni aggiunte (file = 836 righe, **GIÀ DEPLOYATO dall'utente il 2026-07-12**)
`getBarcodeMap`, `mapBarcode`, `getInvDraft`, `saveInvDraft`, `clearInvDraft`, `chiudiInventario`,
`azzeraMagazzino`. Deploy confermato: dopo Azzera + reload lo stock resta a 0.
⚠️ Regola: lo Storico NON serve deploy (gviz); il resto sì. Dire all'utente esplicitamente quando
serve un redeploy (nuove azioni Code.gs), altrimenti no.

### Altre modifiche 2026-07-12
- **Sfondo bianco**: `THEME_BG` con `bianco` (#F7F6F3); terzo swatch in "Sfondo" (settings desktop+mobile).
- **DESK_DEFAULTS aggiornati**: theme `bianco`, bgTone `puro`, colorGlow `true`, masterAnim `morph`.
- **Palette Lab desktop**: aggiunto `ModeOrb` + `TransferBtn` (prima si restava bloccati, non riceveva
  mode/setMode).

### ⚠️ Backlog CORRETTO (verificato nel codice)
- **"Modificare inchiostri di una ricetta esistente" È GIÀ FATTO** — `EditSheet` (desktop+mobile) ha la
  sezione "FORMULA · dose a 40 g" con aggiungi/rimuovi/modifica inchiostri e dosi. Voce vecchia, ignorare.
- Restano davvero: codice inchiostro cliccabile dal dettaglio → scheda inchiostro; sheet filtro ricette
  (Categoria/Copertura/Temperatura); sezione "Da completare"; scelta layout etichetta PDF; fix overscroll
  iOS; **consumo per lavoro + stime** (feature grande, sensata solo con storico popolato).

## Panoramica

App web mobile-first per la gestione delle formule di inchiostri serigrafia (SICO · Pantone).
Ospitata su GitHub Pages, usa Google Sheets come database tramite Apps Script.

**App live:** https://inuitb.github.io/ricettario-serigrafia
**GitHub:** https://github.com/InuitB/ricettario-serigrafia
**Google Sheet:** https://docs.google.com/spreadsheets/d/1uIirqJTLIu74AQo5VeaDVRcFNykF1q0oVp4jTihaUtw
**Apps Script URL:** https://script.google.com/macros/s/AKfycbx1LQGufzvgcs66YUVc0em1iY7DRrugIKI9fcheXzmbpSl8RHmyEeJ2fF2Ma_XD5_A/exec

---

## Stack tecnico

- **Frontend:** Single HTML file (`index.html`) — **React 18 + Babel standalone** (`type="text/babel"`), no build step
- **Font:** Nebulica (Regular 400 + Bold 700) — embedded come base64 nel CSS
- **PDF:** jsPDF 2.5.1 (CDN cdnjs) — generazione etichette termiche lato client
- **Backend:** Google Apps Script (`Code.gs`) — esposto come Web App POST endpoint
- **Database:** Google Sheets (4 fogli: Ricette, Componenti, Inchiostri, Log + Sperimentazioni)
- **Deploy frontend:** GitHub Pages (branch `main`, file `index.html` nella root)
- **Deploy backend:** clasp — `clasp push && clasp deploy --deploymentId <ID> --description "..."` — credenziali in `~/.clasprc.json`, già funzionante nell'ambiente Claude Code web

> **⚠️ REGOLA DEPLOY — DA SEGUIRE SEMPRE:**
> La sessione Claude Code sviluppa su un branch separato (es. `claude/pantone-color-app-NZq5T`),
> ma GitHub Pages pubblica **solo `main`**. Dopo ogni push al branch di sviluppo, sincronizzare
> obbligatoriamente con:
> ```
> git push origin HEAD:main
> ```
> Senza questo passaggio le modifiche esistono nel repo ma **non sono visibili nell'app live**.

---

## Struttura Google Sheet

| Foglio | Colonne principali |
|--------|-------------------|
| `Ricette` | Pantone_ID, HEX, Categoria, Temperatura, Copertura, Note, Pagina, Progetti |
| `Componenti` | Pantone_ID, Inchiostro, Dose_40g (g) |
| `Inchiostri` | Codice, Nome_completo, Tipologia |
| `Log` | Timestamp, Pantone_ID, Campo, Valore_vecchio, Valore_nuovo |
| `Sperimentazioni` | Sperim_ID, Timestamp, Progetto, Note, Stato, Pantone_ID_assegnato, Inchiostro_1…6, Dose_reale_1…6, Dose_40g_1…6 |

**Nota campo dose:** il nome corretto è `'Dose_40g (g)'` (con spazio e parentesi). In JS va sempre scritto `c['Dose_40g (g)']`, mai `c.Dose_40g`.

---

## Struttura JS interna (index.html)

### Variabili globali principali
```js
const SCRIPT_URL = '...'       // Apps Script endpoint
let allRicette = []             // array oggetti dal foglio Ricette
let allComponenti = []          // array oggetti dal foglio Componenti
let allInchiostri = []          // array oggetti dal foglio Inchiostri
let allSperimentazioni = []     // array oggetti dal foglio Sperimentazioni
let activeId = null             // Pantone_ID della ricetta aperta
let activeSperimId = null       // Sperim_ID della sperimentazione aperta
let activeQty = 100             // quantità selezionata (g) per il calcolo dosi
let currentPanel = 'archivio'  // 'archivio' | 'sperim'
const PANTONE_NAMES = {...}     // dizionario 1707 nomi Pantone — 571 ufficiali + 1136 auto-generati via HSL
const PANTONE_OFFICIAL = new Set([...]) // 571 chiavi ufficiali — usato in transformData per appendere '*' ai nomi auto
const NEBULICA_B64 = '...'     // font Regular base64 per jsPDF
const NEBULICA_BOLD_B64 = '...' // font Bold base64 per jsPDF

// Wallet stack
const PEEK_H    = 76            // altezza visibile di una card in stack (px)
const ACTIVE_H  = 178           // altezza card a riposo (px)
const OPEN_DUR  = 560           // durata animazione apertura (ms)
const CLOSE_DUR = 320           // durata animazione chiusura (ms)
const OPEN_EASE  = 'cubic-bezier(.5,.05,.1,1.05)'
const CLOSE_EASE = 'cubic-bezier(.55,.06,.68,.19)'
let walletCards = []            // array ricette visualizzate nel wallet
let walletSelectedIdx = null    // indice card aperta (null = lista)
let walletClosing = false       // true durante animazione chiusura
let walletScrollOffset = 0      // offset scroll verticale dello stack
let walletStackTop = 0          // top px dello stack (sotto header)
let walletStackH = 0            // altezza disponibile per lo stack (px)
```

### Funzioni principali
```
loadData()                  → fetch Google Sheet (CSV pubblico), popola allRicette/Componenti/Inchiostri
loadSperimentazioni()       → fetch foglio Sperimentazioni
filterList()                → chiama walletSetupLayout() + renderWalletList() con ricette filtrate
showDetail(id)              → apre dettaglio ricetta (view-detail, usato dal vecchio flusso)
showList()                  → torna alla lista wallet (view-list)
switchPanel(panel)          → switcha Archivio ↔ Sperimentazione nel tab Nuova
openSperimSheet()           → apre sheet nuova sperimentazione
salvaSperimentazione()      → POST addSperimentazione → Apps Script
showSperimDetail(id)        → apre dettaglio sperimentazione
openPromuoviSheet()         → apre sheet promozione a ricetta Pantone
salvaPromozione()           → POST promuoviSperimentazione → Apps Script
stampaPDF()                 → genera PDF etichetta termica 57×25mm con jsPDF
openEditSheet()             → apre sheet modifica ricetta esistente
saveEdit()                  → POST editRicetta → Apps Script
salvaFormula()              → POST addRicetta → Apps Script

// Wallet stack
walletSetupLayout()         → calcola walletStackTop/H, posiziona sheet e hint
renderWalletList(filtered)  → genera HTML card + chiama walletApplyPositions()
walletApplyPositions(anim)  → applica transform a tutte le card (lista / fan-out / dettaglio)
selectWalletCard(idx)       → apre card: fan-out delle altre, sale color card, mostra formula sheet
walletClose()               → chiude con animazione, ripristina lista
walletResetToList()         → reset immediato senza animazione
walletShowRecipe(r)         → renderizza formula sheet per la ricetta r
walletSetQty(qty, el)       → aggiorna activeQty e ri-renderizza la formula sheet
walletFgColor(hex)          → restituisce '#0B0B0B' o '#ffffff' in base alla luminosità del colore
walletAttachScroll(stack)   → attacca eventi touch/wheel per scroll dello stack
walletUpdateScrollPositions() → aggiorna solo i top delle card (senza animazione, per scroll)
```

---

## Navigazione (view system)

L'app usa una navigazione a view: un solo `index.html`, le sezioni si mostrano/nascondono via `display`.

```
#view-list          → lista ricette WALLET (tab Ricette) — position:fixed, overflow:hidden
#view-detail        → dettaglio ricetta singola (usato ancora da showDetail)
#view-inks          → lista inchiostri
#view-ink-detail    → dettaglio inchiostro
#view-add           → tab Nuova Formula (contiene segmented control + panel-archivio-form / panel-sperim-form)
#view-progetti      → lista progetti
#view-proj-detail   → dettaglio progetto
#view-sperim-detail → dettaglio sperimentazione
```

`#view-list` non usa `hideAllViews()`: si mostra/nasconde con la classe `.active` (`display:block`).

### Navigazione bottom bar (3 tab)
- **Flask** (ricette) → `showList()`
- **Folder** (progetti) → `showProgetti()`
- **Pencil+circle** (nuova) → `showAdd()`

---

## Wallet Stack UI (view-list)

La lista ricette usa un sistema a "wallet" ispirato ad Apple Pay: card colorate impilate verticalmente, toccandone una le altre spariscono con fan-out a 4 angoli e compare la formula sheet.

### Struttura HTML
```
#view-list (position:fixed, background:#F4EFE2)
  #wallet-blob-bg          → sfondo blob animati (compare solo in dettaglio)
  #wallet-list-chrome      → header: count + search + categorie
  #wallet-stack            → contenitore card (position:absolute, scroll gestito via JS)
    .wallet-card × N       → singola card colorata (position:absolute, top gestito via JS)
  #wallet-recipe-sheet     → formula sheet (position:absolute, sale dal basso)
  #wallet-hint             → "↑ TOCCA UNA CARD"
  #wallet-detail-chrome    → header dettaglio (← Ricette + matita)
```

### Animazione card
- Le card sono `position:absolute` con `top` statico (mai animato — layout reflow).
- Il movimento usa esclusivamente `transform: translateY()` (GPU composited).
- **Lista:** tutte con `transform:none`, impilate con peek di 76px.
- **Dettaglio (card selezionata):** `translateY` calcolato per portarla a y=90px dal top viewport.
- **Fan-out (altre card):** 4 direzioni angolari, ciclo `(i - selectedIdx + 1000) % 4`.
- `will-change: transform, opacity` + `backface-visibility: hidden` per GPU layer promotion.
- **Importante iOS Safari:** usare `box-shadow` (non `filter: drop-shadow`) sulle card animate — `filter` disabilita il compositing GPU.

### Formula sheet (#wallet-recipe-sheet)
- `position:absolute`, `top` = 90 + 178 + 14 = **282px** dal top viewport.
- Nessun `max-height` né `overflow-y:scroll` — si allunga naturalmente con gli ingredienti.
- Appare con transizione `rising` (translateY 80px → 0, opacity 0 → 1).
- Contiene: selettore quantità (100g/300g/500g/1kg), righe formula con barre proporzionali, bottone Stampa etichetta.
- Le dosi si calcolano da `c['Dose_40g (g)']` (campo con spazio e parentesi — non `c.Dose_40g`).

### Blob background
- Tre `div.wallet-blob` con `filter:blur(70px)` del colore Pantone, visibili solo in modalità dettaglio.
- Il blob superiore parte da `top:22%` con animazione che non sale oltre -8px — per non sforare dietro la status bar iOS.

---

## Segmented control (Archivio / Sperimentazione)

Si trova nel **tab Nuova Formula** (`#view-add`).
- `switchPanel('archivio')` → mostra `#panel-archivio-form` (form aggiungi ricetta Pantone)
- `switchPanel('sperim')` → mostra `#panel-sperim-form` (lista + bottone nuova sperimentazione)

Il thumb `.seg-thumb` si anima con `transform: translateX(100%)` quando attivo su "Sperimentazione".

---

## Flusso Sperimentazione

```
[+ Nuova] → openSperimSheet()
  → ID generato automatico (es. "260526a" = ddmmyy + lettera progressiva)
  → inserisci inchiostri (2–6) con dosi REALI (es. 27.3g totali)
  → conversione live a 40g mostrata in tempo reale
  → salvaSperimentazione() → POST addSperimentazione

[lista sperimentazioni] → showSperimDetail(id)
  → mostra formula: dosi reali barrate + dosi convertite a 40g + barre proporzionali
  → [Promuovi a ricetta Pantone →] → openPromuoviSheet()
    → inserisci codice Pantone + HEX + categoria
    → salvaPromozione() → POST promuoviSperimentazione
      → aggiorna stato='Promossa' nel foglio Sperimentazioni
      → copia ricetta in foglio Ricette con dosi già a 40g
      → aggiunge componenti in foglio Componenti
```

---

## Etichetta termica PDF (stampaPDF)

- **Dimensioni:** 57×25mm (Zebra ZSB-12)
- **Layout:** codice Pantone grande (Nebulica Bold 21pt) + nome Pantone + pallini copertura + separatore + barre proporzionali con rx (stonate) + totale
- **Font:** Nebulica Regular + Bold embedded via `addFileToVFS` / `addFont` in jsPDF
- **Bordo:** `roundedRect` con inset 1mm, rx 2.5mm
- Il file si scarica come `etichetta_166_U.pdf`

---

## Apps Script (Code.gs) — azioni supportate

| action | funzione | descrizione |
|--------|----------|-------------|
| `addRicetta` | `addRicetta(data)` | aggiunge riga in Ricette + righe in Componenti |
| `editRicetta` | `editRicetta(data)` | aggiorna campi in Ricette, logga in Log |
| `deleteRicetta` | `deleteRicetta(data)` | elimina riga da Ricette e Componenti, logga in Log |
| `addSperimentazione` | `addSperimentazione(data)` | crea foglio Sperimentazioni se non esiste, aggiunge riga |
| `promuoviSperimentazione` | `promuoviSperimentazione(data)` | aggiorna stato in Sperimentazioni + copia in Ricette+Componenti |
| `togglePreferito` | `togglePreferito(data)` | toglie/mette 1 nella colonna Preferiti del foglio Ricette |

Le POST usano `mode: 'no-cors'` e `Content-Type: text/plain`.
Il `doGet?action=getFavoriti` è CORS-enabled e ritorna `{ favoriti: [id, ...] }` direttamente dal foglio (bypassa cache CSV).

**Convenzione nomi campo (CRITICO):** il frontend invia i campi in CamelCase esatto: `Pantone_ID`, `HEX`, `Categoria`, `Temperatura`, `Copertura`, `Note`, `Pagina`, `Progetti`. I componenti usano `Inchiostro` e `'Dose_40g (g)'`. `Code.gs` deve leggere i campi con questi nomi esatti — mai in minuscolo.

**toDose(v)** — helper in Code.gs che converte la dose in numero JS prima di scrivere nel foglio:
```js
function toDose(v) { const s = String(v || '').replace(',', '.'); const n = parseFloat(s); return isNaN(n) ? (v || '') : n; }
```
Usato in tutti e tre i punti dove si scrive `Dose_40g (g)` (addRicetta, editRicetta, promuoviSperimentazione).
Motivo: Google Sheets con locale italiano interpreta la stringa `"34.48"` come orario (34h 48m). Passando un numero JS, Sheets non può fraintenderlo. Accetta sia punto che virgola come separatore decimale.

**Deployment — clasp funziona dall'ambiente Claude Code web** (credenziali in `~/.clasprc.json`).
Deployment ID attivo: `AKfycbx1LQGufzvgcs66YUVc0em1iY7DRrugIKI9fcheXzmbpSl8RHmyEeJ2fF2Ma_XD5_A`
Script ID: `18aYhMDPjoAa7Rtf_B08YwejhTPXIqlbclEa9nWTnr1WND19c85hwuqiQ`

Procedura deploy da Claude Code:
```
clasp push && clasp deploy --deploymentId AKfycbx1LQGufzvgcs66YUVc0em1iY7DRrugIKI9fcheXzmbpSl8RHmyEeJ2fF2Ma_XD5_A --description "descrizione"
```

---

## Convenzioni CSS

- **Variabili:** `--font`, `--bg`, `--surface`, `--text`, `--text-2`, `--text-3`, `--border`, `--border-strong`, `--radius`
- **Font:** Nebulica per titoli/codici, Arial/system per testi minori
- **Colore sfondo app (wallet):** `#F4EFE2` (beige caldo)
- Le sheet (modifica, nuova, promuovi) salgono dal basso con `translateY(100%) → translateY(0)` + overlay blur
- Classi wallet con prefisso `wallet-` (card, stack, blob) e `wrs-` (wallet recipe sheet)

---

## App struttura React (index.html)

L'app rileva automaticamente mobile vs desktop. Su mobile (<768px o touch) usa `MobileApp` → `WalletProtoExtract`. Su desktop usa `DesktopApp` con 3 modalità (master, wallet, gallery).

### Architettura globali cross-component
- `window._bumpData()` → forza re-render dopo mutazione di allRicette/allComponenti
- `window._refreshData()` → ricarica dati da Google Sheet (delay 6s per attendere commit Apps Script)
- `window._selectCode(code)` → seleziona una ricetta nella MasterMode
- `newlySaved` (Set) → codici appena salvati, usati per animazione "new card"

### Componente MasterMode (desktop principale — ~riga 1240)
- **Header row** (h:88): Logo + SearchPill (w:600) + FilterButton + NuovaPill + spazio + ModeOrb
- **Detail column** (w:600): card con `borderRadius:34`, `margin:'0 10px'`, `position:'relative'`
- **Card header** (`position:'relative'`, `padding:'18px 34px 14px'`):
  - Bottoni ★ e ✏ → `position:'absolute', top:14, right:14` (nested-radius: card r=34, button r=20 → inset=14)
  - Name div → `paddingRight:100` per evitare overlap con i bottoni assoluti
- **Card body** (`padding:'18px 34px 22px'`): usa `bodyInnerRef.scrollHeight` per misura altezza
- **`useLayoutEffect`** deps: `[selected&&selected.code, anim, qty, theme.cardSurface, theme.display, theme.borders, theme.borderWidth]`

### iOS 26 nested-radius — principio applicato
- Card outer `borderRadius:34` → padding contenuto = 34px → nested element `borderRadius:20` → inset = 34-20 = **14px**
- Card ha `margin:'0 10px'` per "floating" visivo

### Componenti mobile principali
- `WalletProtoExtract` — lista card wallet + dettaglio formula. Props: `bg`, `accent`, `pillBorders`, `borderWidth`, `grain`, `blobAnim`, `blobShape`, `blobSpeed`, `onSettings`, `cardStyle`
- `MobileSettingsPanel` — pannello impostazioni che sale dal basso
- `MobileApp` — root mobile; gestisce settings state e passa `onSettings`

### Layout header mobile (valori correnti)
- Titolo "Ricettario": `top:48`
- TOP BAR (search + cerchi): `top: calc(env(safe-area-inset-top,44px) + 48px)`, `zIndex:1000`
- `L_TOP=170` (punto di partenza stack card)
- Cerchio impostazioni: `left:0` (esterno alla pill, a sinistra) — visibile solo in lista
- Cerchio stella ★ preferito: `right:46` — visibile solo in dettaglio, chiama `toggleFavorito(selected.code)`
- Cerchio filtro/modifica: `right:0` — filtro in lista, matita ✏ in dettaglio
- Pill di ricerca: `left:46` in lista, `left:0` in dettaglio (diventa "← Ricette"), sfondo = `bg`

### Z-index layering mobile
- TOP BAR: `zIndex:1000`
- NuovaSheet backdrop/panel: `zIndex:1010/1020` — sopra la top bar ✓
- EditSheet backdrop/panel: `zIndex:1010/1020` — sopra la top bar ✓
- MobileSettingsPanel (sale dal basso): `zIndex:900/910` — non interferisce con top bar

### transformData() — logica nomi
```js
const nameRaw = PANTONE_NAMES[code];
const name = nameRaw ? (PANTONE_OFFICIAL.has(code) ? nameRaw : nameRaw + '*') : code;
// '*' appeso ai 1136 nomi auto-generati (non ufficiali Pantone)
```

### EditSheet — ordine campi (riga ~791)
Pantone ID → HEX + Categoria → Pagina + Temperatura → Copertura → Formula (inchiostri/dosi) → Note + Progetti

---

## Cose da fare ancora (backlog)

- Sheet filtro (apre da cerchio filtro in alto, gruppi per Categoria / Copertura / Temperatura)
- Sezione "Da completare" (ricette con data al posto del Pantone ID, in cima alla lista)
- Fix overscroll iOS (colore body appare scrollando oltre il fondo del dettaglio)
- Inchiostri accessibili dal dettaglio toccando il codice inchiostro
- Scelta layout etichetta (E, F, G, H proposti) da implementare in stampaPDF
- Possibilità di modificare gli inchiostri di una ricetta esistente

## Ultime modifiche (sessione 2026-06-06)

### Magazzino inventory (desktop, 4ª modalità)
- Nuovo `MagazzinMode` — 4ª modalità desktop (icona scatola in ModeOrb)
- `CaricaSheet` — due modalità: **Pieni** (n barattoli × g standard) e **Pesati** (lordo − tara)
- `MescolaSheet` — conferma mescola, scala stock per inchiostro
- Pulsante "Mescola" nella card formula di MasterMode
- Sezione MAGAZZINO in SettingsPanel: slider tara (default 106g) e soglia alert (default 1000g)
- `DESK_DEFAULTS`: aggiunto `tare:106, alertThreshold:1000`
- `doLoad` chiama anche `loadInventario()` all'avvio

### Bug fix critici
- **Ricetta sparisce dopo salvataggio**: rimosso `_refreshData()` automatico 6s dopo save. Il cache gviz di Google non si aggiorna in tempo e sovrascriveva l'update ottimistico locale. L'aggiornamento locale (push in allRicette + allComponenti + transformData) è già completo e corretto.
- **POST ora leggibile**: sostituito `mode:'no-cors'` con helper `postGAS()` che legge la risposta JSON e mostra errori reali. Tutti i salvataggi critici (addRicetta ×2, editRicetta) usano `postGAS()`.
- **getInventario non crea più fogli**: `getInventario` in Code.gs restituisce `[]` se il foglio Magazzino non esiste, invece di crearlo. La creazione con side-effect su doGet stava bloccando l'autorizzazione Apps Script e impediva i salvataggi.

### Validazione duplicati
- Blocco salvataggio se Pantone ID già esiste in allRicette — messaggio: `⚠ "XXX U" esiste già — modifica la ricetta esistente o usa un codice diverso.`

### PANTONE_DB espanso
- Da 1882 a **1924 voci**: aggiunti 42 codici mancanti nella fascia 2381–2427 U
- Confermato 2418 U = #008759 (verde teal, fonte Google AI)

### Code.gs — stato attuale ⚠️
Il file `Code.gs` nel repository (468 righe) è aggiornato con:
- `postGAS()` helper pattern (no-cors rimosso)
- `getInventario` read-only (non crea fogli)
- Azioni magazzino: `aggiungiCarico`, `registraMescola`, `aggiornaStock`
- `doGet` gestisce `getInventario`
- Helper `jsonResp()`

**L'utente deve ancora incollare il Code.gs completo in Apps Script e fare Deploy → Nuova versione.**
Procedura: script.google.com → Cmd+A → incolla → Cmd+S → Deploy → Gestisci deployment → matita → Nuova versione → Distribuisci.
Il file ha 468 righe e inizia con `// ============================================================`.

### Apps Script (Code.gs) — azioni supportate (aggiornate)

| action | funzione | descrizione |
|--------|----------|-------------|
| `addRicetta` | `addRicetta(data)` | aggiunge riga in Ricette + righe in Componenti |
| `editRicetta` | `editRicetta(data)` | aggiorna campi in Ricette, logga in Log |
| `deleteRicetta` | `deleteRicetta(data)` | elimina riga da Ricette e Componenti, logga in Log |
| `addSperimentazione` | `addSperimentazione(data)` | crea foglio Sperimentazioni se non esiste, aggiunge riga |
| `promuoviSperimentazione` | `promuoviSperimentazione(data)` | aggiorna stato in Sperimentazioni + copia in Ricette+Componenti |
| `togglePreferito` | `togglePreferito(data)` | toglie/mette 1 nella colonna Preferiti del foglio Ricette |
| `aggiungiCarico` | `aggiungiCarico(data)` | aggiunge grammi a Magazzino + log in MovimentiMagazzino |
| `registraMescola` | `registraMescola(data)` | scala grammi da Magazzino per ogni inchiostro + log |
| `aggiornaStock` | `aggiornaStock(data)` | imposta valore assoluto grammi per un inchiostro |

doGet gestisce: `getFavoriti`, `getInventario`

**Nuovi fogli Google Sheet creati da Apps Script:**
- `Magazzino`: Inchiostro, Grammi_disponibili, Soglia_alert, Note
- `MovimentiMagazzino`: Timestamp, Tipo, Inchiostro, Grammi, Riferimento, Note

### POST helper (CRITICO — cambiamento architetturale)
```js
// NON usare più fetch con mode:'no-cors' per operazioni critiche
// Usare postGAS(payload) che legge la risposta e lancia errori visibili
async function postGAS(payload) {
  const resp = await fetch(SCRIPT_URL, {
    method: 'POST',
    headers: {'Content-Type': 'text/plain'},
    body: JSON.stringify(payload),
  });
  let d;
  try { d = await resp.json(); } catch(_) { return {ok:true}; }
  if (d && d.error) throw new Error(d.error);
  return d;
}
```
`togglePreferito` rimane fire-and-forget con `mode:'no-cors'` (non critico).

## Ultime modifiche (sessione 2026-06-05)

- **PANTONE_DB espanso** da 1707 a 1882 voci: aggiunti 175 codici mancanti nelle fasce 2125–2126, 2169–2304, 2306–2336, 2366–2371 U (sorgente: JSON PMS Uncoated da repo GitHub xzz2021/public). Il **2305 U = "Golden Harvest" #9BA747** rimane confermato dall'utente e NON è stato sovrascritto.
- **PANTONE_DB — nota qualità dati 2169–2336**: i codici in questa fascia sembrano mappare a colori già esistenti in altre serie (es. 2169 U = stesso RGB di 705 U). Probabilmente dati da un sistema Pantone-compatibile cinese, non lo standard internazionale. Usare con cautela.
- **InkSearchField — Enter avanza ai grammi**: premendo Invio sul campo inchiostro, se il dropdown è aperto seleziona il primo suggerimento e sposta il focus al campo dose; se chiuso, sposta direttamente il focus. Aggiunto prop `onConfirm` callback.
- **NuovaSheet — validazione 40g**: avviso morbido se il totale dose ≠ 40g (±0.15g). Prima pressione "Salva" mostra l'avviso; seconda pressione salva comunque.
- **Mobile scroll fluido — DOM diretto**: `WalletProtoExtract` aggiornato per bypassare React durante scroll/inerzia. Usa `scrollRef` (ref) + `cardRefs` (map idx→DOM) + `applyScrollDirect(sy)` che scrive `el.style.top/transform/opacity` direttamente. `setScrollY` (state) chiamato solo al termine del gesto (un solo re-render). `layoutClosed(i)` ora legge `scrollRef.current` invece di `scrollY` state. Inerzia: decay `0.92→0.97`, soglia stop `0.02→0.005` px/ms.

### WalletProtoExtract — scroll architecture (CRITICO)
```js
// Refs aggiunti per scroll ottimizzato:
const scrollRef = React.useRef(0);   // source of truth durante animazione
const cardRefs = React.useRef({});   // map i → DOM element delle card

// applyScrollDirect(sy): aggiorna top/transform/opacity direttamente sul DOM
// layoutClosed(i): legge scrollRef.current (non scrollY state)
// onAreaMove: aggiorna scrollRef.current + chiama applyScrollDirect (NO setScrollY)
// inertia step: aggiorna scrollRef.current + applyScrollDirect (NO setScrollY)
// fine gesto: setScrollY(scrollRef.current) → un solo re-render React
```

