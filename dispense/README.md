# Dispense

Raccolta delle dispense delle materie tecniche (Informatica, Sistemi e Reti,
TPSIT, Telecomunicazioni), organizzata per **anno scolastico**, **materia** e
**argomento**. Ogni argomento ha una dispensa autonoma; per ogni materia e
anno esiste anche una raccolta completa con indice cliccabile e segnalibri.

## Struttura

```
dispense/
├── index.html            elenco per anno / materia / argomento
├── materia.html          argomenti di una materia in un anno
├── viewer.html           lettore PDF con apri / scarica
├── style.css             stile del sito
├── app.js                rendering client-side
├── data.js               dati generati (non modificare a mano)
├── pdf/<anno>/<materia>/ raccolte complete e dispense per argomento
└── generatore/
    ├── engine.py         motore di impaginazione A4 (PyMuPDF)
    ├── catalogo.py       contenuti: sintesi, punti chiave, esempi, materiali
    └── build.py          generazione PDF + data.js
```

## Rigenerare

```bash
cd dispense/generatore
python3 build.py              # rigenera tutti i PDF e data.js
python3 build.py --data-only  # aggiorna solo data.js dai PDF esistenti
```

Dipendenze: Python 3 e PyMuPDF (`pip install pymupdf`). I font usati sono
DejaVu (presenti su Linux); il motore ripiega su di essi anche per il corsivo.

## Aggiungere un argomento

1. Aprire `generatore/catalogo.py` e aggiungere una voce `A(...)` con slug,
   titolo, sintesi, punti chiave, eventuali esempi di codice e materiali
   (percorsi relativi alla radice del repository).
2. Eseguire `python3 build.py` per creare il PDF dell'argomento, aggiornare
   la raccolta della materia e rigenerare `data.js`.
3. Committare catalogo, PDF e `data.js`.

## Sito in locale

```bash
cd dispense
python3 -m http.server 8080
# http://localhost:8080
```

Il sito è statico: può essere pubblicato così com'è (GitHub Pages, Netlify…).
