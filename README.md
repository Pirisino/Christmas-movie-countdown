# Christmas Movie Nights

Tracker personale dei grandi classici di Natale: un countdown al 25 dicembre e una lista di film, speciali TV ed episodi natalizi da spuntare. Le spunte ripartono ogni anno, perché gli **Essential** vanno visti almeno una volta l'anno.

Funziona su telefono e computer, si installa sulla schermata Home come un'app e funziona anche offline.

---

## Cosa fa

- **Countdown**: giorni, ore, minuti e secondi a Natale. Il 25 dicembre mostra "Buon Natale!"; dal 26 conta verso il Natale successivo.
- **Titoli selezionati, in due schede separate**:

  - *Film*, divisi per genere: Commedie per tutta la famiglia, Animazione, Romantici, Natale alternativo, Made in Italy, Classici intramontabili, Mondi magici (le saghe di Harry Potter, della Terra di Mezzo e di Star Wars).
  - *Serie TV & Speciali*: Speciali TV, Episodi natalizi di serie famose e Serie TV ambientate a Natale (miniserie o prima stagione).
- **Badge**:

  - `Essential`: i preferiti di sempre, da vedere almeno una volta l'anno.
  - `bimbi`: adatto ai più piccoli.
- **Categorie richiudibili**: un tocco sul titolo di una categoria la chiude o la riapre. La scelta resta salvata.
- **Palline di Natale**: ogni titolo visto si accende come una pallina. Un filo unisce solo i titoli collegati: i film della stessa saga e i seguiti (es. i due *Mamma ho perso l'aereo*, i *Vacanze di Natale*, i remake come *Miracolo nella 34ª strada*).
- **Filtri**: *Essentials*, *Per bambini*, *Nascondi visti*. Si possono combinare.
- **Dove vederlo**: sotto ogni titolo, e nel consiglio di oggi, una riga di testo dice dove vederlo in Italia. Per esempio: *In abbonamento su Netflix e Prime Video · gratis su RaiPlay · a noleggio o in acquisto su Apple TV, Rakuten TV e altre 2*. I dati sono di JustWatch e si aggiornano da soli (vedi [Disponibilità streaming](#disponibilità-streaming)).
- **Riquadro *Dove vederlo***: sta sotto la barra e si apre con un tocco. Filtra lista, conteggi e consiglio di oggi per tipo (abbonamento, gratis, noleggio, acquisto) e per piattaforma. Le scelte restano salvate, così funziona come "le mie piattaforme", e le piattaforme scelte compaiono in oro nelle righe.
- **Ce la fai entro Natale?**: calcola quanti minuti al giorno servono per vedere tutti gli Essential che mancano entro la Vigilia. Compare dal 1° novembre al 24 dicembre.
- **Il consiglio di oggi**: un titolo non ancora visto della scheda aperta, prima tra gli Essential e poi tra gli altri. Resta lo stesso per tutta la giornata; *Un altro* passa al successivo, *Segna come visto* lo spunta.
- **Celebrazioni** quando completi una categoria, una saga o tutti gli Essential.
- **Stagioni passate**: in fondo alla pagina, quanti titoli ed Essential hai visto negli anni precedenti.
- **Condividi**: su telefono apre il menu di condivisione; su computer copia il link negli appunti.
- **Due temi**, da cambiare con il pulsante accanto a *Condividi*:

  - *Cinema vintage* (predefinito): verde abete e oro, con luci calde sfocate (arancio, rame e rosso) che si accendono e si spengono lentamente.
  - *Notte stellata*: blu notte con la neve che cade.

  La scelta resta salvata sul dispositivo (chiave `xmas-theme`). I colori dei due temi sono le variabili in cima al `<style>` di `index.html`.

## Le stagioni

Ogni stagione va dal **1° novembre al 31 ottobre** dell'anno dopo e prende il nome dell'anno del suo Natale.

- Il 1° novembre parte una stagione nuova: la lista riparte da zero e le spunte dell'anno prima passano nello storico.
- Da gennaio a ottobre resta visibile la stagione appena finita, così puoi ancora rivederla e correggerla.
- *Azzera le spunte di quest'anno* cancella solo la stagione in corso. Lo storico resta.

Il mese di inizio è `seasonStartMonth` in `config` (11 = novembre).

## Installarla sul telefono

**iPhone (Safari)**

1. Apri il link in Safari.
2. Tocca Condividi.
3. Scegli *Aggiungi alla schermata Home*.

**Android (Chrome)**

1. Apri il link in Chrome.
2. Tocca il menu ⋮ in alto a destra.
3. Scegli *Aggiungi a schermata Home* → *Installa*.

Da quel momento si apre a schermo intero, come un'app, e funziona anche senza connessione.

### Aggiornare l'app installata

Non serve reinstallarla: l'app scarica da sola l'ultima versione ogni volta che si apre con la connessione attiva.

1. Chiudi del tutto l'app, anche dal selettore delle app aperte.
2. Riaprila con internet attivo.
3. Se vedi ancora la versione vecchia, aspetta qualche minuto e riprova: GitHub Pages può impiegare fino a una decina di minuti ad aggiornare il sito.

Le spunte restano: sono legate agli `id` dei titoli, che non cambiano con gli aggiornamenti.

> **Attenzione su iPhone:** non eliminare l'icona dalla Home per "reinstallare". L'app installata ha uno spazio dati separato da Safari, e togliendo l'icona le spunte vengono cancellate.

## Privacy e dati

- Nessun account, nessun server, nessun tracciamento.
- Spunte, storico e filtri, comprese le scelte di *Dove vederlo*, sono salvati solo nel browser del dispositivo (`localStorage`, chiave `xmas-v1`; il tema scelto in `xmas-theme`).
- La disponibilità streaming arriva da `availability.json`, pubblicato insieme al sito: il telefono non contatta né TMDB né JustWatch.
- Le spunte non si sincronizzano tra dispositivi né tra browser diversi dello stesso telefono: usa sempre l'icona sulla Home.
- Cancellare i dati del browser cancella anche spunte e storico.

## Struttura del progetto

| File                     | A cosa serve                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `index.html`           | L'app intera: grafica, logica e lista dei titoli (inclusa nel tag `<script id="data">`)                                                                                                                                                                                                                                                                                                    |
| `xmas-list.json`       | La lista sorgente, leggibile e facile da modificare                                                                                                                                                                                                                                                                                                                                          |
| `manifest.webmanifest` | Nome, colori e icone per l'installazione come app                                                                                                                                                                                                                                                                                                                                            |
| `icons/`               | `ticket-svg.svg` è l'icona dell'app (il biglietto): i PNG (192, 512, Apple touch icon) sono generati da lei; la maskable per Android usa lo stesso disegno ridotto all'80%. Lo stesso biglietto, senza sfondo, è disegnato nell'header di `index.html`. `comet-svg.svg` è l'icona del pulsante "Notte stellata"; `xmasball-svg.svg` è un'icona alternativa, al momento non usata. `tmdb.svg` è il logo ufficiale di TMDB, per i crediti nel footer |
| `sw.js`                | Service worker: tiene una copia in cache per l'uso offline                                                                                                                                                                                                                                                                                                                                   |
| `availability.json`    | Dove vedere ogni titolo. È generato da `scripts/availability.py` e aggiornato dal bot: non modificarlo a mano |
| `scripts/`             | `availability.py` interroga TMDB: aggiorna la disponibilità e trova gli ID dei titoli. `availability-config.json` è la configurazione della ricerca |
| `.github/workflows/`   | `deploy.yml` pubblica il sito; `availability.yml` aggiorna la disponibilità |
| `.gitignore`           | Tiene fuori dal repository il file `.env` con il token TMDB |

Il sito non ha build né dipendenze: sono file statici. Lo script in `scripts/` usa solo Python 3, senza librerie da installare.

## Modificare la lista

Ogni titolo in `xmas-list.json` ha questa forma:

```json
{
  "id": "mamma-ho-perso-l-aereo",
  "title": "Mamma ho perso l'aereo",
  "original": "Home Alone",
  "year": 1990,
  "tmdb": "movie/771",
  "type": "film",
  "category": "Commedie per tutta la famiglia",
  "minutes": 103,
  "essential": true,
  "kids": true,
  "note": "Facoltativa, appare sotto il titolo."
}
```

| Campo                   | Valori                                                                                                                                                                      |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                  | Identificativo univoco. **Non cambiarlo mai**: le spunte salvate sono legate a questo valore                                                                          |
| `title`, `original` | Titolo italiano e titolo originale (facoltativo, appare in corsivo)                                                                                                         |
| `year`                | Anno di uscita                                                                                                                                                              |
| `type`                | `film` (scheda Film) oppure `serie` (scheda Serie TV & Speciali)                                                                                                        |
| `category`            | Sezione in cui compare. Le sezioni seguono l'ordine della lista, e così i titoli al loro interno                                                                           |
| `saga`                | Facoltativo: raggruppa i film di una saga sotto un sottotitolo (usato in Mondi magici) e li unisce con il filo                                                              |
| `link`                | Facoltativo: stesso valore per i seguiti da unire con il filo senza sottotitolo (es. `"vacanze-di-natale"`). I titoli collegati devono stare uno dopo l'altro nella lista |
| `minutes`             | Durata. Per le saghe della Terra di Mezzo è la versione cinema; l'estesa è nella nota                                                                                     |
| `essential`           | `true` se va visto almeno una volta l'anno                                                                                                                                |
| `kids`                | `true` se è adatto ai bambini                                                                                                                                            |
| `note`                | Facoltativa, appare sotto il titolo                                                                                                                                         |
| `tmdb`                | Facoltativo: la scheda del titolo su TMDB, da cui arriva la disponibilità streaming. È il percorso dell'indirizzo della scheda su themoviedb.org: `movie/771` per i film, `tv/1668` per le serie. Gli episodi natalizi puntano alla serie. Una volta scritto, lo script usa sempre quella scheda e non cerca più per titolo, così omonimi e remake non si confondono. Per trovarlo: `python scripts/availability.py match --write` |

In `config` ci sono il titolo, `seasonStartMonth` e `storageKey`. **Non cambiare `storageKey`**: con una chiave nuova tutte le spunte e lo storico andrebbero persi.

Dopo aver modificato `xmas-list.json`:

1. Copia tutto il contenuto del file.
2. In `index.html`, incollalo al posto del contenuto del tag `<script id="data" type="application/json">…</script>`.
3. Incrementa `VERSION` in `sw.js` (es. `xmas-v1` → `xmas-v2`), così chi ha già installato l'app riceve l'aggiornamento.

## Disponibilità streaming

Sotto ogni titolo l'app scrive dove vederlo in Italia. I dati sono di JustWatch e arrivano dalle API di TMDB, gratuite per uso personale e non commerciale.

**Come funziona**

- `scripts/availability.py update` chiede a TMDB dove si vede ogni titolo che ha il campo `tmdb` e scrive `availability.json`, un titolo per riga. Se non è cambiato niente, non tocca il file.
- La GitHub Action *Aggiorna disponibilità* (`.github/workflows/availability.yml`) lo lancia ogni giorno a novembre e dicembre e ogni lunedì negli altri mesi. Se il file cambia, fa il commit come `github-actions[bot]`, con le variazioni nel messaggio, e ripubblica il sito.
- Per aggiornarla subito: *Actions* → *Aggiorna disponibilità* → *Run workflow*.
- L'app scarica `availability.json` dal sito a ogni apertura e, offline, usa l'ultima copia. Se il file manca, la riga e il riquadro non compaiono e il resto funziona come prima.

> **Prima di ogni push fai un pull.** Il bot fa commit su `main`. Tocca solo `availability.json`, quindi non ci sono conflitti, e la "Sincronizza" di VS Code fa pull e push insieme. Non modificare `availability.json` a mano.

**Configurazione** (`scripts/availability-config.json`)

| Campo       | A cosa serve |
| ----------- | ------------ |
| `country`   | Il paese, con il codice ISO (`IT`) |
| `language`  | La lingua dei titoli nelle ricerche di `match` |
| `types`     | I tipi da tenere: `flatrate` (abbonamento), `free` (gratis, anche con pubblicità), `rent` (noleggio), `buy` (acquisto) |
| `providers` | Le piattaforme da mostrare: il nome che compare nell'app e gli ID TMDB che lo usano. Più ID sullo stesso nome uniscono le varianti, come "Netflix basic with Ads" o il negozio e l'abbonamento della stessa piattaforma. L'ordine dell'elenco è l'ordine nella riga |
| `others`    | `hide` scarta le piattaforme non elencate e le segnala nel riepilogo; `show` le mostra con il nome di TMDB |

`python scripts/availability.py providers` elenca le piattaforme di TMDB per il paese, con i loro ID e, accanto, il nome usato nella configurazione.

**Impostazione iniziale** (una volta sola)

1. Crea un account su [themoviedb.org](https://www.themoviedb.org/), poi da *Impostazioni* → *API* chiedi una chiave per uso personale e copia l'*API Read Access Token*.
2. Su GitHub, *Settings* → *Secrets and variables* → *Actions* → *New repository secret*: nome `TMDB_TOKEN`, valore il token.
3. *Settings* → *Pages* → *Source*: "GitHub Actions" (vedi [Pubblicazione su GitHub Pages](#pubblicazione-su-github-pages)).

**Usarla in locale**

1. Crea nella cartella del progetto il file `.env` con una sola riga: `TMDB_TOKEN=<token>`. Il `.gitignore` lo tiene fuori dal repository: il repository è pubblico, e un token finito in un commit va rigenerato.
2. `python scripts/availability.py update` aggiorna `availability.json`; con `--dry-run` mostra le variazioni senza scrivere.
3. Per un titolo nuovo, `python scripts/availability.py match` propone l'ID TMDB e con `--write` scrive in `xmas-list.json` gli abbinamenti sicuri. Gli altri si aggiungono a mano, dopo aver controllato la scheda su TMDB. Poi copia la lista in `index.html`, come dopo ogni modifica. Anche senza il campo `tmdb`, l'Action abbina da sola i titoli sicuri e segnala gli altri nel riepilogo.

**Limiti e manutenzione**

- TMDB non ha quote giornaliere, solo un tetto di circa 40 richieste al secondo. Ogni aggiornamento fa una richiesta per titolo.
- GitHub sospende le Action programmate dopo 60 giorni senza attività nel repository. I commit del bot la tengono attiva; se la trovi sospesa, riattivala da *Actions* → *Aggiorna disponibilità* → *Enable workflow*.
- TMDB non fornisce prezzi né link diretti alle piattaforme.

## Provarla in locale

Apri un terminale nella cartella del progetto e avvia un server statico, per esempio:

```bash
python -m http.server 8000
```

Poi vai su http://localhost:8000. In locale il service worker non si attiva (serve HTTPS), quindi vedi sempre l'ultima versione dei file.

Per provare come si comporta l'app in un altro giorno, aggiungi `?now=` all'indirizzo. Funziona solo in locale, mai sul sito pubblicato:

- http://localhost:8000/?now=2026-12-25: il giorno di Natale.
- http://localhost:8000/?now=2026-12-24: la Vigilia.
- http://localhost:8000/?now=2027-11-02: inizio della stagione 2027, con il 2026 nello storico.

Le spunte messe in queste prove restano salvate nel browser come quelle vere.

## Pubblicazione su GitHub Pages

1. Crea un repository pubblico su github.com.
2. *Add file* → *Upload files*: carica tutti i file e la cartella `icons/` nella radice.
3. *Settings* → *Pages* → *Source*: "GitHub Actions". Il workflow `.github/workflows/deploy.yml` pubblica il sito a ogni push su `main` e dopo ogni aggiornamento della disponibilità. Con "Deploy from a branch" i commit del bot non verrebbero pubblicati.
4. Dopo 1-2 minuti il sito è su `https://TUOUTENTE.github.io/NOME-REPOSITORY/`.
5. L'anteprima del link nelle chat usa `og:url` e `og:image` in `index.html`, già impostati su `https://pirisino.github.io/christmas-countdown/`. Se il sito cambia indirizzo, aggiornali.

## Aggiornamenti

- A ogni modifica della lista o del codice, incrementa `VERSION` in `sw.js`.
- Non cambiare mai gli `id` delle voci né `storageKey`.
- Prima di ogni push fai un pull: il bot aggiorna `availability.json` su `main`.
- Gli aggiornamenti di `availability.json` non richiedono di incrementare `VERSION`: l'app scarica il file sempre prima dalla rete.
- Per gli episodi di How I Met Your Mother, The Big Bang Theory, Modern Family e Community non è stato trovato un titolo italiano confermato: sono indicati con il titolo originale.

## Proposte da implementare

### Calendario dell'Avvento

Una pagina animata in stile calendario dell'Avvento: 25 caselle, dal 1° al 25 dicembre. Dietro ogni casella c'è un Essential da vedere quel giorno.

**Come funziona**

- Ogni casella si apre solo dal suo giorno in poi. I giorni passati restano apribili; quelli futuri sono chiusi e, se li tocchi, tremano appena.
- Dentro la casella aperta compaiono titolo, anno, durata, badge e nota, con il pulsante "Visto". La spunta è la stessa della lista: segnarlo qui lo segna anche lì, nella stagione corrente.
- Le caselle già aperte restano aperte dopo un reload. Si salvano per stagione nello stato esistente, per esempio `advent: {"2026": [1, 2, 3]}` dentro `xmas-v1`, senza cambiare `storageKey`.
- La data viene dalla stessa logica del countdown, quindi `?now=2026-12-05` funziona anche qui per le prove in locale.
- Fuori da dicembre la pagina mostra il calendario chiuso con il conto alla rovescia al 1° dicembre. A gennaio mostra quello della stagione appena finita.

**Quale Essential in quale giorno**

- L'abbinamento è fisso per tutta la stagione e si ricava dall'anno con lo stesso hash del Film del giorno. Ogni anno l'ordine cambia, ma resta lo stesso per tutto il mese.
- Alcuni vincoli da rispettare:
  - *Una poltrona per due* il 24, perché la Vigilia passa su Italia 1;
  - i film più lunghi, sopra le 2 ore, nei weekend;
  - gli speciali brevi, come *Charlie Brown* e *Il pupazzo di neve*, nei giorni feriali.
- **Da decidere:** gli Essential oggi sono 24, le caselle 25. Le strade possibili sono tre: promuovere un altro titolo a Essential; riempire la casella mancante con un titolo non Essential scelto a caso; fare del 25 una casella speciale, con "Buon Natale!" e il riepilogo della stagione.

**Grafica e animazioni**

- Griglia irregolare, con caselle di dimensioni diverse come nei calendari di carta. Il 24 e il 25 sono più grandi.
- I numeri sono nel font display dell'app. La carta e i colori seguono il tema: carta avorio e oro con le luci calde in *Cinema vintage*, blu notte con la neve in *Notte stellata*.
- Apertura con uno sportello in 3D, che ruota sul cardine con `perspective` e `rotateY`, un'ombra che si allunga e le scintille della celebrazione già esistente.
- La casella di oggi brilla piano per farsi trovare. Quelle aperte e già viste mostrano la pallina accesa.
- Con `prefers-reduced-motion` lo sportello non ruota: la casella si apre con una dissolvenza.
- Ogni casella è un pulsante con `aria-label`, per esempio "5 dicembre, chiusa fino a sabato", ed è navigabile da tastiera.

**Dove metterla**

- Ci sono due strade:
  - una schermata a tutto schermo dentro `index.html`, aperta da un pulsante nell'header: resta un file unico e funziona offline senza altro;
  - una pagina separata `avvento.html`: in questo caso la lista va spostata in un file condiviso, e la pagina va aggiunta alla `SHELL` di `sw.js`.
- In entrambi i casi va incrementata `VERSION` in `sw.js`.

---

L'icona della pallina di Natale è `christmas-ball` di [Tabler Icons](https://tabler.io/icons), © Paweł Kuna, licenza MIT.

I dati sulla disponibilità sono di [JustWatch](https://www.justwatch.com/it) e arrivano dalle API di [TMDB](https://www.themoviedb.org/). Questo sito usa TMDB e le API di TMDB ma non è approvato, certificato o comunque autorizzato da TMDB.

Progetto personale e non ufficiale. I nomi dei titoli appartengono ai rispettivi proprietari.
