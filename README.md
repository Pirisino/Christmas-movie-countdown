# Christmas Movie Nights

Tracker personale dei grandi classici di Natale: un countdown al 25 dicembre e una lista di film, speciali TV ed episodi natalizi da spuntare. Le spunte ripartono ogni anno, perché gli **Essential** vanno visti almeno una volta l'anno.

Funziona su telefono e computer, si installa sulla schermata Home come un'app e funziona anche offline.

---

## Cosa fa

- **Countdown**: giorni, ore, minuti e secondi a Natale. Il 25 dicembre mostra "Buon Natale!"; dal 26 conta verso il Natale successivo.
- **137 titoli in due schede separate**:
  - *Film* (109), divisi per genere: Commedie per tutta la famiglia, Animazione, Romantici, Natale alternativo, Made in Italy, Classici intramontabili, Mondi magici (le saghe di Harry Potter, della Terra di Mezzo e di Star Wars).
  - *Serie TV & Speciali* (28): Speciali TV, Episodi natalizi di serie famose e Serie TV ambientate a Natale (miniserie o prima stagione).
- **Badge**:
  - `Essential`: va visto almeno una volta l'anno. Sono 24.
  - `bimbi`: adatto ai più piccoli.
- **Categorie richiudibili**: un tocco sul titolo di una categoria la chiude o la riapre. La scelta resta salvata.
- **Palline di Natale**: ogni titolo visto si accende come una pallina. Un filo unisce solo i titoli collegati: i film della stessa saga e i seguiti (es. i due *Mamma ho perso l'aereo*, i *Vacanze di Natale*, i remake come *Miracolo nella 34ª strada*).
- **Filtri**: *Essentials*, *Per bambini*, *Nascondi visti*. Si possono combinare.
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
- Spunte, storico e filtri sono salvati solo nel browser del dispositivo (`localStorage`, chiave `xmas-v1`; il tema scelto in `xmas-theme`).
- Le spunte non si sincronizzano tra dispositivi né tra browser diversi dello stesso telefono: usa sempre l'icona sulla Home.
- Cancellare i dati del browser cancella anche spunte e storico.

## Struttura del progetto

| File | A cosa serve |
|---|---|
| `index.html` | L'app intera: grafica, logica e lista dei titoli (inclusa nel tag `<script id="data">`) |
| `xmas-list.json` | La lista sorgente, leggibile e facile da modificare |
| `manifest.webmanifest` | Nome, colori e icone per l'installazione come app |
| `icons/` | `ticket-svg.svg` è l'icona dell'app (il biglietto): i PNG (192, 512, Apple touch icon) sono generati da lei; la maskable per Android usa lo stesso disegno ridotto all'80%. Lo stesso biglietto, senza sfondo, è disegnato nell'header di `index.html`. `comet-svg.svg` è l'icona del pulsante "Notte stellata"; `xmasball-svg.svg` è un'icona alternativa, al momento non usata |
| `sw.js` | Service worker: tiene una copia in cache per l'uso offline |

Non c'è nessuna build e nessuna dipendenza: sono file statici.

## Modificare la lista

Ogni titolo in `xmas-list.json` ha questa forma:

```json
{
  "id": "mamma-ho-perso-l-aereo",
  "title": "Mamma ho perso l'aereo",
  "original": "Home Alone",
  "year": 1990,
  "type": "film",
  "category": "Commedie per tutta la famiglia",
  "minutes": 103,
  "essential": true,
  "kids": true,
  "note": "Facoltativa, appare sotto il titolo."
}
```

| Campo | Valori |
|---|---|
| `id` | Identificativo univoco. **Non cambiarlo mai**: le spunte salvate sono legate a questo valore |
| `title`, `original` | Titolo italiano e titolo originale (facoltativo, appare in corsivo) |
| `year` | Anno di uscita |
| `type` | `film` (scheda Film) oppure `serie` (scheda Serie TV & Speciali) |
| `category` | Sezione in cui compare. Le sezioni seguono l'ordine della lista, e così i titoli al loro interno |
| `saga` | Facoltativo: raggruppa i film di una saga sotto un sottotitolo (usato in Mondi magici) e li unisce con il filo |
| `link` | Facoltativo: stesso valore per i seguiti da unire con il filo senza sottotitolo (es. `"vacanze-di-natale"`). I titoli collegati devono stare uno dopo l'altro nella lista |
| `minutes` | Durata. Per le saghe della Terra di Mezzo è la versione cinema; l'estesa è nella nota |
| `essential` | `true` se va visto almeno una volta l'anno |
| `kids` | `true` se è adatto ai bambini |
| `note` | Facoltativa, appare sotto il titolo |

In `config` ci sono il titolo, `seasonStartMonth` e `storageKey`. **Non cambiare `storageKey`**: con una chiave nuova tutte le spunte e lo storico andrebbero persi.

Dopo aver modificato `xmas-list.json`:
1. Copia tutto il contenuto del file.
2. In `index.html`, incollalo al posto del contenuto del tag `<script id="data" type="application/json">…</script>`.
3. Incrementa `VERSION` in `sw.js` (es. `xmas-v1` → `xmas-v2`), così chi ha già installato l'app riceve l'aggiornamento.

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
3. *Settings* → *Pages* → *Source*: "Deploy from a branch", branch `main`, cartella `/ (root)`. Salva.
4. Dopo 1-2 minuti il sito è su `https://TUOUTENTE.github.io/NOME-REPOSITORY/`.
5. Per avere l'anteprima del link nelle chat, aggiungi in `index.html`, vicino agli altri meta `og:`:
   ```html
   <meta property="og:url" content="https://TUOUTENTE.github.io/NOME-REPOSITORY/">
   <meta property="og:image" content="https://TUOUTENTE.github.io/NOME-REPOSITORY/icons/icon-512.png">
   ```

## Aggiornamenti

- A ogni modifica della lista o del codice, incrementa `VERSION` in `sw.js`.
- Non cambiare mai gli `id` delle voci né `storageKey`.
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

Progetto personale e non ufficiale. I nomi dei titoli appartengono ai rispettivi proprietari.
