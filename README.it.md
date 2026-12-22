<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="rebec-search-fidelity: sei termini diversi hanno restituito un'unica pagina identica byte per byte, di 69.877 byte; per dengue il database del registro ha 17 studi e la ricerca pubblica ne mostra 14." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Il 2026-08-25 la ricerca pubblica di ReBEC, un registro primario dell'OMS (ICTRP), ha risposto a sei interrogazioni diverse con la stessa pagina identica byte per byte e ha mostrato 14 dei 17 studi che l'endpoint dati del registro stesso restituisce per `dengue`. Questo repository conserva gli strumenti, le acquisizioni congelate e i numeri sigillati.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22102596.svg)](https://doi.org/10.5281/zenodo.22102596)
[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-blue)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-23_passing-brightgreen)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)](PROVENANCE.json)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18544/badge)](https://www.bestpractices.dev/projects/18544)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** Tre degli script di misura potevano riportare un verdetto che non avevano misurato (una ricerca bloccata letta come "riparata", qualunque errore del certificato letto come "non copre l'host"). I numeri pubblicati non cambiano; gli script corretti, il sigillo ricostruito e i punti aperti sono in [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Risultato, come osservazioni datate.** Il **2026-08-25** (UTC): **(1)** la casella di ricerca della home page del
> registro mandava il visitatore a un nome host che il certificato TLS presentato all'epoca non copriva, e la versione di
> Chrome utilizzata mostrava una pagina di avviso di sicurezza; **(2)** sei termini diversi hanno restituito HTTP 200 con un unico corpo identico
> byte per byte di **69.877 byte**, mentre l'endpoint dati del registro riportava 17, 1.452, 1, 0, 0 e 0
> record su 9.629 per essi; **(3)** per `dengue` l'endpoint dati ha restituito **17** studi (una nuova misura di settembre ne ha registrati 18) e la ricerca
> pubblica ne ha mostrati **14** (recall 14/17, un termine, relativo a quell'endpoint). Anche le acquisizioni
> dell'Internet Archive di tre interrogazioni diverse del **2025-09-23** sono identiche byte per byte, **336 giorni**
> prima: due punti misurati, non una serie continua.
>
> **Stato all'ultima misura (2026-09-04).** Il difetto 1 aveva una riparazione nota: la verifica del nome host di `www`
> ha avuto esito positivo il 2026-09-04, e il registro di trasparenza dei certificati elenca un certificato valido dal
> 2026-08-25 (i due registri non condividono un numero di serie). Il difetto 2 valeva ancora (sei termini, un corpo di 71.162
> byte). Il recall non è stato misurato di nuovo. Lo stato del registro al 2026-12-22 è nella nota qui sotto.

> [!NOTE]
> **Il registro al 2026-12-22 (osservato dopo questo rapporto; non ne fa parte).** Questo rapporto descrive ciò che è stato misurato il 2026-08-25 (e lo stato della riparazione al 2026-09-04); oggi il registro sta meglio di come il rapporto lo descrive. Visto in un browser reale il 2026-12-22, 18:06-18:07 (GMT-3): l'indirizzo misurato dal rapporto (`/search/query/simple`) risponde "404 Page Not Found"; una pagina nuova, `/busca`, filtra (`dengue` circa 35-36 risultati, `diabetes` circa 1.820, `Creutzfeldt` nessuno). Per `dengue` l'endpoint dei dati conteneva **18** studi (i 17 di agosto più RBR-10zsdjr9) e la pagina nuova ne ha trovati **17 su 18**; dei 17 di questo rapporto ne ha trovati 16 (la pagina vecchia ne trovava 14). Quello mancante, RBR-5vpyh4, è uno studio sul Covid-19 la cui pagina non contiene la parola "dengue"; cercando per codice compare. Un termine, un giorno, conteggi approssimativi (di Google). La copertura su altri termini non è stata misurata; questa nota non dice cosa sia cambiato, perché né quando, e non definisce riparato il difetto 2.

> [!NOTE]
> **Ordine dei fatti attorno al rapporto (UTC; registro dell'autore, non una misura).** Il 2026-08-25, alle 20:05, l'autore ha avvisato il registro e il Servizio di Informazione al Cittadino (SIC) della Fiocruz dei problemi, prima di pubblicare. Alle 22:54:08 è entrato in vigore il nuovo certificato, che copre l'host `www` (già registrato nel §5.1 del rapporto). Alle 23:29 il coordinamento del registro ha risposto, ringraziando per l'avviso e dicendo che, per precauzione, aveva tolto dalla pagina la ricerca di Google mentre il team tecnico indagava sul problema segnalato. Il 2026-09-04 la nuova misura ha trovato il certificato riparato e il vecchio indirizzo di ricerca ancora attivo; il 2026-12-22 il vecchio indirizzo risponde 404 e la nuova pagina `/busca` ha trovato 17 dei 18 studi su `dengue` (nota sopra). **Ciò che si può affermare:** per dichiarazione del registro stesso, il ritiro precauzionale è avvenuto a causa del problema segnalato, e il registro ha risposto in circa tre ore e mezza, il che merita riconoscimento. **Ciò che non si può affermare:** che il rapporto abbia causato il nuovo certificato o l'attuale pagina `/busca`; si conosce solo l'ordine delle date. Il messaggio è in possesso dell'autore e non è distribuito in questo pacchetto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="69.877 byte, la stessa pagina per tutti e sei i termini; 14/17 studi sulla dengue trovati dalla ricerca pubblica; 11 mesi tra i due punti misurati; 1 difetto su 3 con riparazione nota (al 2026-09-04)." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

## Il rapporto

- **[Inglese](docs/paper/MANUSCRIPT-en.md)**: versione di riferimento.
- **[Portoghese](docs/paper/MANUSCRITO-pt-BR.md)**: traduzione integrale, stesso deposito, stesso DOI.

Entrambi sono depositati insieme; dove divergono, vale l'inglese. Sono sigillati e, in alcuni punti, dicono più di
quanto mostri l'evidenza conservata: questa pagina offre un'interpretazione più restrittiva, e l'[ADR 0003](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) elenca le differenze (in inglese).

![Terminale: il controllo di integrità della catena sigillata e poi la suite di test](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminale: il controllo di integrità della catena sigillata e poi la suite di test](assets/demo/verify-dark.gif#gh-dark-mode-only)

## Come leggere questi numeri

| Osservazione | Che cos'è | Che cosa non è |
|---|---|---|
| Un corpo per sei termini | Sei richieste, una data, una configurazione del client; dimensione, MD5 e SHA-256 di ogni corpo sono registrati e uguali | Un'affermazione su ogni client, ogni interrogazione o ogni giorno. I corpi stessi non sono stati conservati |
| La pagina è un elemento Google Custom Search | Letto dall'HTML archiviato e dallo script del widget (`data/raw/cse.js`) | Evidenza su tutto ciò che fa il server: non è conservata alcuna traccia di rete, quindi da dove vengano i risultati mostrati non è stabilito |
| Recall 14/17 | Intersezione di due insiemi di identificatori per **un termine**, relativa a ciò che l'endpoint dati ha restituito | Rilevanza. Nessuno dei due insiemi costituisce uno standard di riferimento convalidato da valutatori; due risultati solo della ricerca pubblica (16 pubblici, 14 in comune) sono riportati a parte |
| Perché mancano 3 studi | Il manoscritto ne attribuisce due a guasti dell'indice e uno a un campo non mostrato | Un meccanismo stabilito: non sono conservate dati diagnostici sull'indice né elenchi di risultati |
| 336 giorni tra due acquisizioni | Due date misurate | Durata continua: non sono esclusi comportamento intermittente o incidenti separati |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Dimensione della pagina della ricerca pubblica per termine: 69.877 byte per tutti e sei i termini, mentre il database del registro ha 17, 1.452, 1, 0, 0 e 0 record per essi." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Contributi del lavoro

1. **Una domanda misurata con i numeri.** La pratica dei registri è stata studiata per aderenza e completezza. Qui la
   domanda è un'altra: la ricerca pubblica del registro restituisce ciò che il suo endpoint dati contiene? La risposta
   vale per un registro, due date e un termine per il recall.
2. **Un protocollo trasferibile.** Le misure accoppiano un termine di interesse con un **controllo positivo** e
   verificano se il corpo della risposta è **identico tra interrogazioni diverse**: due verifiche a basso costo che
   distinguono una risposta vuota da una risposta che ignora l'interrogazione. L'approccio si può applicare ad altri
   registri; il codice pubblicato punta a ReBEC.
3. **Un risultato fatto per scadere.** Gli strumenti terminano con codice diverso da zero quando le risposte smettono di
   essere identiche. Se ReBEC ripara la ricerca, la riparazione, e non questo rapporto, diventa il risultato di riferimento. Il
   difetto 1 ha già una riparazione registrata.

## In sintesi

| | |
|---|---|
| Oggetto | `ensaiosclinicos.gov.br`: ReBEC, registro primario dell'OMS (ICTRP) |
| Misurato | 2026-08-25 (dal vivo), 2025-09-23 (Internet Archive), 2026-09-04 (stato della riparazione) |
| Percorsi | 5: HTML servito, browser reale, DNS/TLS, configurazione pubblicata del widget, archivio di terzi |
| Recall | 14/17 per `dengue`, per insieme di identificatori, mai con la stima dell'interfaccia stessa |
| Non si afferma | intenzione, negligenza, colpa, né alcunché sui record del registro |

## Avvio rapido

```bash
python -m pip install -r requirements.txt
python run_all.py
```

```text
=== code/make_figure.py --lang en
=== code/make_figure.py --lang pt
=== code/quality_checks.py --offline
-> veredicto: PASS (0 falhas)
=== -m pytest tests -q
17 passed, 1 deselected
=== scripts/verify_chain.py
[PASS] artifact_root matches (f15de0a41060e01b...)
CHAIN INTACT

Replication complete: figures regenerated byte-identically, every published number
tied to the frozen data, provenance verified.
```

Senza rete, senza librerie grafiche, meno di un minuto. `run_all.py` esegue i `tests/` del rapporto; i test delle
immagini si eseguono con `python -m pytest assets/brand`.

## Risultati (2026-08-25)

| Termine | Ricerca pubblica: HTTP | Corpo (byte) | SHA-256 del corpo | Record nell'endpoint dati (su 9.629) |
|---|---|---|---|---|
| `dengue` | 200 | 69.877 | `bbf0281…f47946` | 17 |
| `diabetes` | 200 | 69.877 | `bbf0281…f47946` | 1.452 |
| `prion` | 200 | 69.877 | `bbf0281…f47946` | 1 |
| `Creutzfeldt` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `Jakob` | 200 | 69.877 | `bbf0281…f47946` | 0 |
| `priônica` | 200 | 69.877 | `bbf0281…f47946` | 0 |

Le tre colonne del corpo non variano; l'ultima sì. Questo contrasto è il difetto 2. Il difetto 1 è la catena di
cinque anelli misurati tra la casella di ricerca e l'avviso di sicurezza:

![I cinque anelli misurati tra la casella di ricerca del registro e un avviso di sicurezza del browser](output/figures/fig1-defect1-chain.svg)

## Che cosa si afferma e che cosa no

**Si afferma.** Tre proprietà osservabili di un sistema pubblico in date dichiarate, ciascuna misurata da uno
strumento pubblicato (l'enumerazione nel browser alla base del recall è stata fatta a mano), la maggior parte per due percorsi, e subordinate a un'osservazione: la pagina di ricerca pubblica
è un elemento di ricerca lato client che ha restituito la stessa pagina per interrogazioni diverse.

**Non si afferma.** Nessuna intenzione, negligenza o colpa. Non che i dati registrati in ReBEC siano incompleti: l'endpoint
dati ha risposto a ogni interrogazione. Non che la ricerca sia inutilizzabile: sull'host canonico, nella sessione
del browser misurata, funzionava. Non che non abbia mai funzionato: la data di inizio non è stata stabilita. Non come le
persone arrivino ai record di ReBEC: il portale ICTRP dell'OMS, che si dice contenga gli stessi record, non è stato misurato. Né da dove vengano i risultati
mostrati, né perché tre studi mancassero. Il difetto 1 non è generalizzato oltre l'attuale Chrome, e quale di due
meccanismi esegua il passaggio da `http` a `https` resta aperto.

**Non conservato.** I sei corpi di risposta di agosto (solo dimensioni e hash), la risposta grezza dell'API per
`dengue` e le esportazioni per singola esecuzione dell'enumerazione nel browser (solo gli insiemi consolidati di
identificatori), e i payload compressi originali di Wayback. Vedi [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) (in
inglese).

**Congelato.** Le acquisizioni in `data/raw/` e i JSON sigillati in `output/` sono evidenza, non funzioni.

## Integrità

```bash
python scripts/verify_chain.py     # uscita 0 = integra, uscita 1 = un byte sigillato è cambiato
```

```text
artifact_root = f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e
```

Una catena SHA-256 di Merkle per stadio, ripiegata da sinistra a destra, su codice, acquisizioni, risultati sigillati,
figure e manoscritti. La radice non dipende dall'ambiente, quindi ogni revisore ricalcola lo stesso valore; le figure
vi entrano e vengono rigenerate in forma identica, byte per byte ([lo garantisce un test](tests/test_determinism.py)). La catena è pubblica e
può essere rifatta dopo una modifica: mostra coerenza con una radice pubblicata, non assenza di alterazioni dall'acquisizione.

## Struttura

```text
code/            gli strumenti pubblicati e il controllo di qualità
scripts/         catena di provenienza: costruire, verificare, utilità di hash
tests/           ogni numero pubblicato come asserzione; determinismo delle figure
assets/brand/    le immagini di questa pagina, disegnate dai JSON sigillati, e i loro 6 test
assets/demo/     le registrazioni del terminale (script vhs e GIF)
data/raw/        acquisizioni congelate: cse.js, contratto dell'API, un riscontro dell'API, corpi di Wayback
data/derived/    insiemi consolidati di identificatori: registri di misura, non ricostruiti dalle acquisizioni
output/          JSON di misura sigillati e figures/
docs/paper/      le due edizioni, la calibrazione congelata prima del punteggio, l'audit
docs/evidence/   la sessione del browser, la cronologia dell'archivio, la prima impostazione superata
docs/adr/        registri delle decisioni architetturali
PROVENANCE.json  il sigillo
```

## Autore

**Carlos Ulisses Flores** — CTO e Ricercatore Capo, Codex Hash Research Laboratory;
studente di laurea magistrale (MSc) in Intelligenza Artificiale, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational)](http://lattes.cnpq.br/6905246706890561)

Nessun finanziamento. Nessun conflitto di interessi. Nessun rapporto di alcun tipo con ReBEC, Fiocruz o Google.

## Citazione

Citare il **DOI del concetto** [`10.5281/zenodo.22102596`](https://doi.org/10.5281/zenodo.22102596) per indicare il
lavoro in quanto tale, e il **DOI della versione** della pubblicazione effettivamente letta per indicare i byte esatti;
ogni versione ha il proprio, elencato nel record del concetto (la 1.0.0 è `10.5281/zenodo.22102597`). L'`artifact_root`
qui sopra copre i file sigillati di quella versione.

```bibtex
@misc{flores2026rebec,
  author = {Flores, Carlos Ulisses},
  title  = {When a trial registry outsources its own search: measured defects
            in the public search of {ReBEC}},
  year   = {2026},
  doi    = {10.5281/zenodo.22102596},
  note   = {Version 1.1.1. artifact\_root
            f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e}
}
```

Metadati leggibili dalle macchine: [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json). Come contribuire:
[`CONTRIBUTING.md`](CONTRIBUTING.md); condotta: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md); sicurezza:
[`SECURITY.md`](SECURITY.md).

## Licenza

Codice Apache-2.0 · articolo, figure e documentazione CC-BY-4.0 · vedi [`NOTICE`](NOTICE) per la ripartizione e per lo
stato delle acquisizioni di terzi ridistribuite come evidenza.
