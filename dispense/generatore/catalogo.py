# -*- coding: utf-8 -*-
"""
Catalogo delle dispense per materia e anno.

Ogni voce contiene:
  anno, materia, materia_slug, argomenti
Ogni argomento:
  slug, titolo, sintesi, punti, codice, materiali, nota (opz.), tabella (opz.)
I percorsi sono relativi alla radice del repository.
"""

MATERIE = {
    "informatica": {"nome": "Informatica", "colore": "#2f6feb", "sigla": "INF"},
    "sistemi": {"nome": "Sistemi e Reti", "colore": "#0f9d76", "sigla": "SIS"},
    "tpsit": {"nome": "TPSIT", "colore": "#c2410c", "sigla": "TPS"},
    "telecomunicazioni": {"nome": "Telecomunicazioni", "colore": "#7c3aed",
                          "sigla": "TLC"},
}

ANNI = ["2024-2025", "2025-2026", "2026-2027"]


def A(slug, titolo, sintesi, punti, codice=None, materiali=None, nota=None,
      tabella=None):
    return {
        "slug": slug,
        "titolo": titolo,
        "sintesi": sintesi,
        "punti": punti,
        "codice": codice or [],
        "materiali": materiali or [],
        "nota": nota,
        "tabella": tabella,
    }


DISPENSE = [
    # =================================================================
    {
        "anno": "2024-2025",
        "materia": "Informatica",
        "materia_slug": "informatica",
        "argomenti": [
            A(
                "primi-programmi-c",
                "Primi programmi in C",
                "Il primo approccio al linguaggio C: struttura del programma, "
                "variabili, input e output, operatori aritmetici. Gli esercizi "
                "della cartella 2024_25 applicano queste basi al calcolo di una "
                "bolletta telefonica e alla risoluzione di un'equazione di "
                "secondo grado.",
                [
                    "Ogni programma parte da #include <stdio.h> e dalla funzione main.",
                    "Le variabili si dichiarano con un tipo (int, float, double, char).",
                    "printf e scanf usano i segnaposto %d, %f, %c per formattare i dati.",
                    "Le espressioni aritmetiche seguono le precedenze del linguaggio; per la radice quadrata si include math.h e si usa sqrt.",
                ],
                codice=[
                    "2024-2025/INFORMATICA/2024_25/02-EquazioneSecondoGrado.c",
                    "2024-2025/INFORMATICA/2024_25/01-BollettaTelefonica.c",
                ],
                materiali=["2024-2025/INFORMATICA/2024_25"],
            ),
            A(
                "selezione-cicli-c",
                "Selezione, confronti e cicli",
                "If/else, operatori relazionali e logici, cicli for e while. Gli "
                "esercizi servono a controllare il flusso del programma: "
                "confrontare due valori, ripetere un calcolo e accumulare un "
                "risultato (ad esempio una media).",
                [
                    "La condizione di un if è un'espressione booleana: in C 0 è falso, qualsiasi altro valore è vero.",
                    "Gli operatori ==, !=, <, >, <=, >= confrontano; && e || combinano condizioni.",
                    "Il ciclo for è adatto quando il numero di iterazioni è noto; while quando dipende da una condizione.",
                    "Un accumulatore (somma) e un contatore permettono di calcolare medie e totali.",
                ],
                codice=[
                    "2024-2025/INFORMATICA/2024_25/confronto.c",
                    "2024-2025/INFORMATICA/2024_25/for.c",
                ],
                materiali=["2024-2025/INFORMATICA/2024_25"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2025-2026",
        "materia": "Informatica",
        "materia_slug": "informatica",
        "argomenti": [
            A(
                "flowgorithm",
                "Flowgorithm e algoritmi",
                "Prima di scrivere codice gli algoritmi vengono modellati con "
                "diagrammi di flusso in Flowgorithm: sequenza, selezione, "
                "iterazione e variabili. Gli esercizi .fprg coprono bolletta, "
                "equazione di secondo grado, parcheggio, compleanno, gelato e "
                "conversione in numeri romani.",
                [
                    "Il diagramma di flusso rende visibili ingressi, uscite e decisioni prima della codifica.",
                    "Le variabili hanno un tipo e vanno inizializzate prima dell'uso.",
                    "Le strutture di controllo sono le stesse del codice: if, while, for.",
                    "Flowgorithm permette di eseguire il diagramma passo-passo per verificare la logica.",
                ],
                materiali=["2025-2026/INFORMATICA/FLOWGORITH"],
                nota="I file .fprg sono diagrammi salvati in formato XML: si aprono con Flowgorithm, non con un editor di testo.",
            ),
            A(
                "csharp-fondamentali",
                "C#: variabili, input e output",
                "Passaggio dagli algoritmi al linguaggio C#: tipi di dato, "
                "conversione tra stringhe e numeri, Console.ReadLine e "
                "Console.WriteLine, operatori e formattazione dell'output. La "
                "cartella C# raccoglie gli esercizi svolti sul libro di testo.",
                [
                    "Tipi comuni: int, double, bool, char, string; decimal per i valori monetari.",
                    "Console.ReadLine restituisce una stringa: va convertita con int.Parse, double.Parse o TryParse.",
                    "L'interpolazione $\"...{variabile}\" semplifica la composizione dei messaggi.",
                    "TryParse evita le eccezioni quando l'input dell'utente non è valido.",
                ],
                codice=["2025-2026/INFORMATICA/C#/20251202_es1pag115/050-es1pag115/Program.cs"],
                materiali=["2025-2026/INFORMATICA/C#/2026", "2025-2026/INFORMATICA/C#/TEORIA"],
            ),
            A(
                "csharp-selezione-cicli",
                "C#: selezione, cicli e funzioni",
                "If/else, switch, cicli for e while, metodi con parametri e "
                "valore di ritorno. Gli esercizi del libro applicano queste "
                "strutture a problemi di calcolo e validazione dei dati.",
                [
                    "switch è utile per menu e scelte multiple; ogni case termina con break.",
                    "for, while e do/while coprono i casi con iterazioni note o condizionate.",
                    "Un metodo dichiara tipo di ritorno, nome e parametri; void indica nessun valore restituito.",
                    "I parametri out permettono di restituire più valori.",
                ],
                codice=[
                    "2025-2026/INFORMATICA/C#/0603_modulo2/0603_modulo22/0603_modulo22/Calcolatore.cs",
                ],
                materiali=["2025-2026/INFORMATICA/C#"],
            ),
            A(
                "csharp-array-stringhe",
                "C#: array, stringhe e collezioni",
                "Gestione di sequenze di dati: array, stringhe e prime "
                "collezioni generiche. Gli esercizi richiedono ricerca, "
                "conteggio, ordinamento e manipolazione di testo.",
                [
                    "Un array ha dimensione fissa e indice da 0 a Length-1.",
                    "Le stringhe sono immutabili: i metodi restituiscono nuovi valori (Substring, Replace, Split).",
                    "List<T> è un array dinamico con Add, Remove, Contains e Sort.",
                    "foreach scorre gli elementi senza gestire esplicitamente l'indice.",
                ],
                codice=[
                    "2025-2026/INFORMATICA/C#/20251201_es31pag52/048-es31pag52/Program.cs",
                ],
                materiali=["2025-2026/INFORMATICA/C#"],
            ),
            A(
                "csharp-file",
                "C#: file, stream e persistenza",
                "Lettura e scrittura di file di testo, percorsi, stream e "
                "gestione delle eccezioni. La cartella percorsoFile raccoglie "
                "l'esercitazione dedicata alla persistenza dei dati.",
                [
                    "File.ReadAllLines e File.WriteAllLines semplificano i casi comuni.",
                    "StreamReader e StreamWriter servono per file grandi o lettura riga per riga.",
                    "using garantisce la chiusura delle risorse anche in caso di errore.",
                    "I percorsi si compongono con Path.Combine; Directory.CreateDirectory crea le cartelle mancanti.",
                ],
                codice=[
                    "2025-2026/INFORMATICA/C#/0520_percorsoFile/20260520_percorsoFile/Form1.cs",
                ],
                materiali=["2025-2026/INFORMATICA/C#/0520_percorsoFile"],
            ),
            A(
                "oop-basi",
                "OOP: classi, oggetti e incapsulamento",
                "Il Modulo 1 introduce la programmazione a oggetti in C#: "
                "classi, istanze, campi, proprietà, costruttori e diagrammi UML. "
                "L'esempio guida è la classe Persona, seguita da ContoBancario.",
                [
                    "La classe è il modello; l'oggetto è l'istanza creata con new.",
                    "I campi sono privati e si espongono tramite proprietà con get e set.",
                    "Il costruttore inizializza lo stato e può richiamare un altro costruttore con : this(...).",
                    "Il diagramma UML delle classi mostra nome, attributi, metodi e relazioni.",
                ],
                codice=[
                    "2025-2026/INFORMATICA/C#/0528_modulo1/0528_modulo13/0528_modulo13/Persona.cs",
                ],
                materiali=[
                    "2025-2026/INFORMATICA/C#/TEORIA/OOP",
                    "2025-2026/INFORMATICA/C#/0528_modulo1",
                    "2025-2026/INFORMATICA/C#/0603_modulo2",
                ],
            ),
            A(
                "windows-forms",
                "C#: Windows Forms ed eventi",
                "Interfacce desktop con Windows Forms: controlli, proprietà, "
                "eventi e più form. Gli esercizi della cartella C# usano Form1 "
                "e i controlli trascinati nel designer per costruire piccole "
                "applicazioni.",
                [
                    "Il designer genera il file Form1.Designer.cs; il codice degli eventi sta in Form1.cs.",
                    "Un evento si gestisce con un metodo collegato (es. Click, Load).",
                    "I controlli hanno proprietà (Text, Enabled, Visible) e metodi (Show, Close).",
                    "Le form secondarie si aprono con Show o ShowDialog (modale).",
                ],
                materiali=["2025-2026/INFORMATICA/C#"],
                nota="Nei progetti .NET Framework il file .csproj elenca i sorgenti: un nuovo file .cs va aggiunto al progetto per essere compilato.",
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2025-2026",
        "materia": "Sistemi e Reti",
        "materia_slug": "sistemi",
        "argomenti": [
            A(
                "sistemi-operativi",
                "Sistemi operativi: funzioni ed evoluzione",
                "Il sistema operativo è l'intermediario tra programmi e "
                "hardware: assegna risorse, controlla l'esecuzione, gestisce "
                "file system, I/O, processi e sicurezza. La teoria ripercorre "
                "anche le generazioni dei sistemi operativi.",
                [
                    "Funzioni principali: interfaccia utente, esecuzione programmi, I/O, file system, comunicazione tra processi, protezione.",
                    "La GUI e la CLI sono due modi di interagire con lo stesso sistema.",
                    "Il SO è assegnatore di risorse e programma di controllo.",
                    "L'evoluzione va dai primi sistemi batch ai sistemi multiprogrammati e multitasking.",
                ],
                materiali=["2025-2026/SISTEMI&RETI/TEORIA"],
            ),
            A(
                "processi-memoria",
                "Processi, scheduling e memoria",
                "Un processo è un programma in esecuzione con il proprio stato e "
                "spazio di indirizzamento. La teoria affronta scheduling della "
                "CPU, stati dei processi, gestione della memoria e file system.",
                [
                    "Stati tipici di un processo: new, ready, running, waiting, terminated.",
                    "Lo scheduler decide quale processo pronto usa la CPU.",
                    "La memoria virtuale separa gli indirizzi logici da quelli fisici.",
                    "Il file system organizza dati e metadati (cartelle, permessi, blocchi).",
                ],
                materiali=["2025-2026/SISTEMI&RETI/TEORIA"],
            ),
            A(
                "bash",
                "BASH: comandi e scripting",
                "La shell BASH per muoversi nel file system, gestire file e "
                "processi e scrivere script. Gli appunti e lo script main.sh "
                "raccolgono i comandi usati a lezione.",
                [
                    "Comandi base: ls, cd, pwd, cp, mv, rm, mkdir, cat, grep.",
                    "Variabili, quoting e sostituzione di comando con $(...).",
                    "if, for e while permettono di automatizzare sequenze di comandi.",
                    "Permessi e proprietà si gestiscono con chmod e chown.",
                ],
                codice=["2025-2026/SISTEMI&RETI/BASH/main.sh"],
                materiali=["2025-2026/SISTEMI&RETI/BASH"],
            ),
            A(
                "c-struct-file",
                "C: struct, funzioni e file",
                "Programmazione strutturata in C: struct per raggruppare dati "
                "collegati, funzioni con parametri e file per la persistenza. "
                "La simulazione di verifica mette insieme questi elementi.",
                [
                    "Una struct definisce un tipo con più campi, anche di tipo diverso.",
                    "Le funzioni ricevono valori o indirizzi (puntatori) e restituiscono un valore.",
                    "fopen, fscanf, fprintf e fclose gestiscono i file di testo.",
                    "Gli header .h dichiarano le funzioni condivise tra più file .c.",
                ],
                codice=[
                    "2025-2026/SISTEMI&RETI/C/0427_simulazioneVerifica.h",
                    "2025-2026/SISTEMI&RETI/C/source",
                ],
                materiali=["2025-2026/SISTEMI&RETI/C"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2025-2026",
        "materia": "TPSIT",
        "materia_slug": "tpsit",
        "argomenti": [
            A(
                "html",
                "HTML5: struttura e tag",
                "Le basi del linguaggio di markup: documento HTML, head e body, "
                "titoli, paragrafi, liste, link, immagini, tabelle e form. Le "
                "esercitazioni costruiscono pagine complete a partire da una "
                "traccia.",
                [
                    "DOCTYPE, html, head e body formano la struttura minima di una pagina.",
                    "I tag semantici (header, nav, main, section, footer) descrivono il ruolo dei contenuti.",
                    "Tabelle e form usano elementi specifici (table, tr, td, input, label, select).",
                    "Gli attributi aggiungono informazioni: href, src, alt, id, class.",
                ],
                codice=["2025-2026/TPSIT/HTML/20251010.html"],
                materiali=[
                    "2025-2026/TPSIT/HTML",
                    "2025-2026/TPSIT/20251003",
                    "2025-2026/TPSIT/20251017_esercizio",
                ],
            ),
            A(
                "css",
                "CSS: selettori, box model e tipografia",
                "Fogli di stile per controllare colori, caratteri, spaziature e "
                "bordi. Il box model spiega come margini, padding e bordi "
                "determinano la dimensione effettiva degli elementi.",
                [
                    "I selettori (elemento, .classe, #id) scelgono gli elementi da stilizzare.",
                    "Il box model è composto da content, padding, border e margin.",
                    "Colori, font, line-height e text-align controllano la leggibilità.",
                    "Le regole possono essere riutilizzate tramite classi e variabili CSS.",
                ],
                codice=["2025-2026/TPSIT/CSS/style.css"],
                materiali=[
                    "2025-2026/TPSIT/CSS",
                    "2025-2026/TPSIT/20251119_lezione1119",
                    "2025-2026/TPSIT/20260210_lezione2CSS",
                ],
            ),
            A(
                "layout-responsive",
                "Layout, flexbox e responsive design",
                "Impaginazione con display, position, flexbox e media query. Le "
                "esercitazioni mostrano come una pagina si adatta a schermi "
                "diversi e come si costruiscono navbar, griglie e card.",
                [
                    "display: block, inline, flex e grid cambiano il flusso degli elementi.",
                    "Flexbox allinea e distribuisce gli elementi lungo un asse.",
                    "position (static, relative, absolute, fixed, sticky) controlla il posizionamento.",
                    "Le media query applicano stili diversi in base alla larghezza dello schermo.",
                ],
                codice=["2025-2026/TPSIT/20251114_lezione14111/css"],
                materiali=[
                    "2025-2026/TPSIT/20251114_lezione14111",
                    "2025-2026/TPSIT/20251118_lezione1811",
                    "2025-2026/TPSIT/20260107_ripassoCss",
                    "2025-2026/TPSIT/20260224_LEZIONI-RIPASSO-CSS",
                ],
            ),
            A(
                "javascript",
                "JavaScript: basi del linguaggio",
                "Variabili, tipi, operatori, condizioni, cicli, funzioni e "
                "array. Il ripasso JS e gli esercizi introducono la sintassi "
                "moderna (let/const, arrow function, template literal).",
                [
                    "let e const sostituiscono var; const impedisce la riassegnazione del riferimento.",
                    "Le funzioni possono essere dichiarate o espresse con arrow function.",
                    "Array e oggetti sono strutture fondamentali; si accede con indici e proprietà.",
                    "Il DOM si modifica tramite document e gli eventi tramite addEventListener.",
                ],
                codice=["2025-2026/TPSIT/JAVASCRIPT/ripassoJS.js"],
                materiali=["2025-2026/TPSIT/JAVASCRIPT", "2025-2026/TPSIT/20260213_javascript"],
            ),
            A(
                "dom-eventi",
                "JavaScript: DOM ed eventi",
                "Selezione degli elementi, modifica di testo e attributi, "
                "creazione di nodi e gestione degli eventi. I progetti del "
                "registro, del memory e dei quiz usano queste tecniche.",
                [
                    "querySelector e getElementById selezionano gli elementi.",
                    "textContent, innerHTML, classList e style modificano la pagina.",
                    "createElement e appendChild aggiungono nuovi nodi.",
                    "addEventListener collega un evento (click, input, submit) a una funzione.",
                ],
                codice=["2026-2027/TPSIT/0914-introduzione/repo/index.js"],
                materiali=["2026-2027/TPSIT/0914-introduzione", "2025-2026/TPSIT/20251121_lezione1121"],
            ),
            A(
                "canvas-animazioni",
                "Canvas e animazioni",
                "Disegno su canvas con contesto 2D, forme, immagini e cicli di "
                "animazione. Gli esercizi includono cubo 3D, semaforo e piccoli "
                "giochi.",
                [
                    "Il contesto 2D si ottiene con canvas.getContext('2d').",
                    "fillRect, arc, lineTo e drawImage disegnano forme e immagini.",
                    "requestAnimationFrame sincronizza il ridisegno con lo schermo.",
                    "Il canvas va ridisegnato a ogni frame per ottenere il movimento.",
                ],
                codice=["2025-2026/TPSIT/20260302_cubo3d/index.html"],
                materiali=["2025-2026/TPSIT/20260302_cubo3d", "2025-2026/TPSIT/20260421_semaforo"],
            ),
            A(
                "temporizzazione-giochi",
                "Temporizzazione e giochi",
                "Timer, intervalli e gestione del tempo nei giochi: slot machine, "
                "briscola, tetris e sequence rush. Si usano setTimeout, "
                "setInterval e stati di gioco.",
                [
                    "setTimeout esegue una funzione una volta dopo un ritardo.",
                    "setInterval ripete l'esecuzione; clearInterval la interrompe.",
                    "Lo stato del gioco (punteggio, turno, tempo) va centralizzato in variabili.",
                    "La logica va separata dalla grafica per facilitare i test.",
                ],
                codice=[
                    "2025-2026/TPSIT/20260131_slotMachine/js/script.js",
                    "2025-2026/TPSIT/20260331_TEMPORIZZAZIONE/script.js",
                ],
                materiali=[
                    "2025-2026/TPSIT/20260131_slotMachine",
                    "2025-2026/TPSIT/20260304_briscola",
                    "2025-2026/TPSIT/20260526_tetris",
                    "2025-2026/TPSIT/20260529_gestioneTempo",
                ],
            ),
            A(
                "bootstrap",
                "Bootstrap: componenti e griglia",
                "Framework CSS per costruire rapidamente layout e componenti: "
                "griglia a 12 colonne, navbar, card, modali, tab e form. Le "
                "esercitazioni rifanno pagine già viste usando Bootstrap.",
                [
                    "La griglia usa container, row e col con classi responsive (col-md-6).",
                    "I componenti (navbar, card, modal, tabs) si attivano con classi e attributi data-bs-*.",
                    "Le utility (m-*, p-*, d-flex) riducono il CSS personalizzato.",
                    "Il JS di Bootstrap gestisce modali, dropdown e tab.",
                ],
                codice=["2025-2026/TPSIT/20260310_BOOTSTRAP/OLD/index.html"],
                materiali=["2025-2026/TPSIT/20260310_BOOTSTRAP", "2025-2026/TPSIT/20260505_bootstrap"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2025-2026",
        "materia": "Telecomunicazioni",
        "materia_slug": "telecomunicazioni",
        "argomenti": [
            A(
                "arduino-basi",
                "Arduino: basi e I/O digitale",
                "Primi sketch Arduino: struttura setup/loop, pin digitali, "
                "input e output, ritardi e lettura di pulsanti. Gli esercizi "
                "accendono LED e leggono sensori.",
                [
                    "setup() viene eseguito una volta; loop() si ripete continuamente.",
                    "pinMode imposta un pin come INPUT o OUTPUT; digitalWrite e digitalRead lo usano.",
                    "delay blocca il programma; per più attività si usa millis().",
                    "La scheda si collega via USB e si programma dall'IDE Arduino.",
                ],
                codice=["2025-2026/TELECOMUNICAZIONI/arduino/0206_sketch_feb6a/0206_sketch_feb6a.ino"],
                materiali=["2025-2026/TELECOMUNICAZIONI/arduino"],
            ),
            A(
                "arduino-semaforo",
                "Arduino: semaforo e controllo del traffico",
                "Gestione di più LED con una sequenza temporizzata per "
                "simulare un semaforo a due direzioni. L'esercizio introduce "
                "la macchina a stati e l'organizzazione dei tempi.",
                [
                    "Una sequenza di stati (verde, giallo, rosso) definisce il comportamento del semaforo.",
                    "I ritardi si possono gestire con delay oppure con millis per non bloccare la scheda.",
                    "Più semafori richiedono stati coordinati.",
                    "LED e resistenze vanno collegati rispettando polarità e limiti di corrente.",
                ],
                codice=["2025-2026/TELECOMUNICAZIONI/arduino/0123_semaforo2direzioni/sketch_jan23a/sketch_jan23a.ino"],
                materiali=["2025-2026/TELECOMUNICAZIONI/arduino"],
            ),
            A(
                "arduino-display-sensori",
                "Arduino: display 7 segmenti e sensori",
                "Display a 7 segmenti, sensore a infrarossi e contatore di "
                "passaggi: un esempio completo di sensore, conteggio e "
                "visualizzazione.",
                [
                    "Il display a 7 segmenti accende i segmenti tramite combinazioni di pin.",
                    "Il sensore IR rileva la presenza di un ostacolo e restituisce un livello logico.",
                    "Un contatore incrementa a ogni passaggio e aggiorna il display.",
                    "Il debounce evita conteggi multipli causati dai rimbalzi del sensore.",
                ],
                codice=["2025-2026/TELECOMUNICAZIONI/arduino/contatoreBarrieraIRdisplay7segmenti/contatoreBarrieraIRdisplay7segmenti.ino"],
                materiali=["2025-2026/TELECOMUNICAZIONI/arduino"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2026-2027",
        "materia": "Informatica",
        "materia_slug": "informatica",
        "argomenti": [
            A(
                "oop-classi-oggetti",
                "OOP: classi e oggetti",
                "Ripresa e consolidamento della programmazione a oggetti: "
                "classe come modello, istanza, campi, proprietà, costruttori e "
                "metodi. Gli esempi partono da Persona e Calcolatore.",
                [
                    "Una classe raccoglie stato (campi) e comportamento (metodi).",
                    "new crea l'istanza ed esegue il costruttore.",
                    "Le proprietà espongono i campi con get/set e possono validare i valori.",
                    "Ogni oggetto ha una propria copia dei campi di istanza.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/0921-oop/0921-oop/Persona.cs",
                    "2026-2027/INFORMATICA/2026/oop/0928_oop-modulo21/0928_oop-modulo21/Calcolatore.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "incapsulamento",
                "Incapsulamento e proprietà",
                "Campi privati, proprietà pubbliche, validazione e calcolo di "
                "valori derivati. L'incapsulamento protegge lo stato e rende "
                "possibile modificare l'implementazione senza rompere il "
                "codice chiamante.",
                [
                    "private, protected, internal e public definiscono la visibilità.",
                    "Il setter può rifiutare valori non validi sollevando un'eccezione.",
                    "Una proprietà può essere di sola lettura (solo get) o calcolata (=>).",
                    "I costruttori possono delegare con : this(...).",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/0928_oop-modulo2b/0928_oop-modulo2b/Prodotto.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "ereditarieta",
                "Ereditarietà",
                "Classi base e derivate, riuso del codice, protected, catena dei "
                "costruttori, override e new. Gli esempi Mostro/Mannaro e "
                "Data/DataOra mostrano anche la differenza tra nascondere e "
                "sovrascrivere.",
                [
                    "La derivata dichiara : Base e richiama il costruttore con : base(...).",
                    "I membri protected sono visibili nelle classi derivate.",
                    "override sostituisce un metodo virtual; new nasconde un membro.",
                    "Una classe può derivare da una sola classe base.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1104_oop2-ereditarietà/1104_oop2-ereditarietà/Mannaro.cs",
                    "2026-2027/INFORMATICA/2026/oop/1110_oop-3_data&orario/1110_oop-3_data&orario/Data.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "polimorfismo",
                "Polimorfismo",
                "Metodi virtual e override: la chiamata viene risolta a runtime "
                "in base all'oggetto reale. Gli esempi Uccello/Corvo/Oca "
                "mostrano una collezione eterogenea gestita tramite la classe "
                "base.",
                [
                    "virtual abilita l'override nelle classi derivate.",
                    "La variabile di tipo base può riferirsi a un oggetto derivato.",
                    "Il metodo eseguito dipende dal tipo reale (late binding).",
                    "base.Metodo() richiama l'implementazione della classe base.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1109_polimorfismo/1109_polimorfismo/Uccello.cs",
                    "2026-2027/INFORMATICA/2026/oop/1109_polimorfismo/1109_polimorfismo/Corvo.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "astratte-interfacce",
                "Classi astratte e interfacce",
                "Classi astratte con metodi da implementare e interfacce come "
                "contratti. Gli esempi pagamenti, notifiche e plugin mostrano "
                "il passaggio da gerarchie rigide a componenti sostituibili.",
                [
                    "Una classe astratta non si istanzia e può contenere metodi concreti.",
                    "Un'interfaccia elenca i membri che la classe deve implementare.",
                    "Una classe può implementare più interfacce.",
                    "Programmare verso un'interfaccia riduce l'accoppiamento e abilita la dependency injection.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1123_interface-pagamenti/1123_interface-pagamenti/IPagamento.cs",
                    "2026-2027/INFORMATICA/2026/oop/1130_interface-4/1130_interface-4/IPlugin.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "collezioni",
                "Collezioni: List e Dictionary",
                "List<T> per sequenze ordinate, Dictionary<K,V> per ricerche "
                "per chiave. Gli esercizi usano collezioni di oggetti e "
                "polimorfismo per gestire più tipi nella stessa struttura.",
                [
                    "List<T> offre Add, Remove, Contains, Find, Sort e Count.",
                    "Dictionary<K,V> associa chiavi univoche a valori e cerca in tempo medio costante.",
                    "TryGetValue evita l'eccezione quando la chiave non esiste.",
                    "Una List<Base> può contenere oggetti derivati.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1104_gestione-libreria/1104_gestione-libreria/Libreria.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "regex",
                "Espressioni regolari",
                "Regex in C#: IsMatch, Match, Matches, Replace e Split; "
                "metacaratteri, quantificatori, gruppi e validazione di email, "
                "targhe e date. Gli esercizi applicano le regex a input "
                "dell'utente.",
                [
                    "IsMatch verifica, Match estrae la prima occorrenza, Matches tutte.",
                    "Le stringhe verbatim @\"...\" evitano di raddoppiare i backslash.",
                    "I gruppi (?<nome>...) permettono di estrarre parti del testo.",
                    "Le opzioni IgnoreCase e Multiline cambiano il comportamento.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1116_oop-regex_esercizio1/1116_oop-regex_esercizio1/Materiale.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop"],
            ),
            A(
                "date-orari",
                "Date e orari",
                "DateTime e TimeSpan: componenti della data, formattazione, "
                "Parse/TryParse, differenze tra date e calcoli. L'esercizio "
                "Data/DataOra collega il tema all'ereditarietà.",
                [
                    "DateTime.Now, Today e UtcNow restituiscono istanti diversi.",
                    "ToString con formato personalizzato (dd/MM/yyyy) controlla l'output.",
                    "TryParse evita eccezioni sugli input non validi.",
                    "La differenza tra due DateTime è un TimeSpan.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/oop/1110_oop-3_data&orario/1110_oop-3_data&orario/DataOra.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/oop/1110_oop-3_data&orario"],
            ),
            A(
                "thread",
                "Thread e concorrenza",
                "Esecuzione concorrente in C#: Thread, Task, stato condiviso, "
                "race condition e sincronizzazione con lock. L'esercitazione "
                "1211 mette in pratica l'avvio di più thread.",
                [
                    "Un thread esegue un metodo in parallelo al thread principale.",
                    "L'accesso concorrente a una variabile condivisa può produrre risultati errati.",
                    "lock protegge una sezione critica.",
                    "Task e async/await semplificano l'uso dei thread nel codice moderno.",
                ],
                codice=[
                    "2026-2027/INFORMATICA/2026/Thread/1211-esercizio01/1211-esercizio01/Program.cs",
                ],
                materiali=["2026-2027/INFORMATICA/2026/Thread"],
            ),
            A(
                "office-automation",
                "Office Automation",
                "Generazione e modifica di documenti Office: formati OOXML e "
                "ODF, struttura zip/XML di un documento, automazione di Word, "
                "Excel e LibreOffice. Gli esercizi 1120, 1127 e 1202 mostrano "
                "casi d'uso diversi.",
                [
                    "Un file .docx/.xlsx/.odt è un archivio zip di file XML.",
                    "content.xml (ODF) e document.xml (OOXML) contengono il testo.",
                    "L'automazione può creare documenti da modelli o popolare tabelle.",
                    "Le librerie di interop richiedono l'applicazione installata; i formati aperti no.",
                ],
                materiali=["2026-2027/INFORMATICA/2026/OfficeAutomation"],
            ),
            A(
                "windows-form",
                "Windows Forms",
                "Applicazioni desktop con form, controlli ed eventi. Gli "
                "esercizi 0916-0923 introducono il designer, la gestione degli "
                "eventi e la navigazione tra form.",
                [
                    "Il designer genera il codice di inizializzazione dei controlli.",
                    "Gli eventi (Click, Load, TextChanged) collegano l'interfaccia alla logica.",
                    "Le proprietà dei controlli si possono impostare a design time o da codice.",
                    "ShowDialog apre una form modale e restituisce un risultato.",
                ],
                codice=["2026-2027/INFORMATICA/2026/windows-form/0918-esercizio02/0918-esercizio02/frmMain.cs"],
                materiali=["2026-2027/INFORMATICA/2026/windows-form"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2026-2027",
        "materia": "Sistemi e Reti",
        "materia_slug": "sistemi",
        "argomenti": [
            A(
                "reti-introduzione",
                "Reti: componenti e topologie",
                "Nodi, archi, host, switch e router; topologie a stella, ad "
                "albero e a maglia; reti LAN, WAN, intranet e Internet. La "
                "teoria usa grafi e formule per contare i collegamenti.",
                [
                    "Host e dispositivi intermedi hanno ruoli diversi nella rete.",
                    "Ogni host ha un indirizzo logico (IP) e uno fisico (MAC).",
                    "La topologia a maglia completa ha n(n-1)/2 collegamenti.",
                    "La topologia ad albero è una stella estesa e ha un punto singolo di guasto nella radice.",
                ],
                materiali=["2026-2027/SISTEMI&RETI/teoria"],
            ),
            A(
                "protocolli-sicurezza",
                "Protocolli, sicurezza e commutazione",
                "Protocolli come HTTP, DNS, IP, TCP e UDP; minacce interne ed "
                "esterne (malware, DoS, sniffing, spoofing) e tecniche di "
                "commutazione. La teoria collega sicurezza e funzionamento "
                "della rete.",
                [
                    "Un protocollo è un insieme di regole condivise tra dispositivi.",
                    "TCP è orientato alla connessione, UDP è senza connessione.",
                    "Virus, worm, spyware e trojan sono categorie diverse di malware.",
                    "DoS e DDoS puntano a rendere indisponibile un servizio.",
                ],
                materiali=["2026-2027/SISTEMI&RETI/teoria"],
            ),
            A(
                "livelli-tcp-ip",
                "Architettura a livelli",
                "Modello a strati: ogni livello offre servizi a quello superiore "
                "e usa quello inferiore. Vantaggi (astrazione, modularità, "
                "standard) e svantaggi (ridondanza, overhead) del layering.",
                [
                    "Ogni livello gestisce risorse, esegue azioni e offre servizi.",
                    "L'astrazione nasconde la complessità dei livelli inferiori.",
                    "La modularità permette di modificare un livello senza riscrivere gli altri.",
                    "La standardizzazione garantisce interoperabilità tra produttori.",
                ],
                materiali=["2026-2027/SISTEMI&RETI/teoria"],
            ),
            A(
                "c-puntatori",
                "C: puntatori e memoria dinamica",
                "Indirizzi, puntatori, malloc/free, array dinamici e passaggio "
                "per riferimento. La guida di ripasso collega ogni esercizio "
                "alla struttura dati corretta.",
                [
                    "Un puntatore contiene l'indirizzo di una variabile.",
                    "* accede al valore, & restituisce l'indirizzo.",
                    "malloc alloca memoria nell'heap e free la libera.",
                    "Gli array dinamici richiedono sizeof e controlli sugli indici.",
                ],
                codice=[
                    "2026-2027/SISTEMI&RETI/1105/main.c",
                    "2026-2027/SISTEMI&RETI/1112/main.c",
                ],
                materiali=[
                    "2026-2027/SISTEMI&RETI/1029",
                    "2026-2027/SISTEMI&RETI/1105",
                    "2026-2027/SISTEMI&RETI/1112",
                    "2026-2027/SISTEMI&RETI/PIANO_RIPASSO_C_DA_1029.md",
                ],
            ),
            A(
                "c-struct-file",
                "C: struct, file e menu",
                "Strutture per dati collegati, file di testo per la persistenza "
                "e menu per gestire più operazioni. Gli esercizi 1119, 1126 e "
                "le verifiche mettono insieme questi elementi.",
                [
                    "Una struct raggruppa campi e si passa per valore o per puntatore.",
                    "fopen/fclose aprono e chiudono un file; fscanf/fprintf leggono e scrivono.",
                    "Un menu con switch organizza le operazioni del programma.",
                    "Le verifiche richiedono ricerca, modifica e salvataggio dei dati.",
                ],
                codice=[
                    "2026-2027/SISTEMI&RETI/1119/Esercizio11/main.c",
                    "2026-2027/SISTEMI&RETI/verifiche/Perassi/Perassi/main.c",
                ],
                materiali=["2026-2027/SISTEMI&RETI/1119", "2026-2027/SISTEMI&RETI/1126",
                            "2026-2027/SISTEMI&RETI/verifiche"],
            ),
            A(
                "c-librerie",
                "C: funzioni e librerie",
                "Separazione tra dichiarazione (header .h) e implementazione "
                "(.cpp/.c), funzioni riutilizzabili e compilazione con più "
                "file. Gli esercizi 13 e 14 usano myLib.",
                [
                    "L'header contiene i prototipi e le guardie di inclusione.",
                    "Il file di implementazione include l'header e definisce le funzioni.",
                    "myLib.cpp e myLib.h mostrano la separazione dei moduli.",
                    "Il linker collega i file oggetto in un unico eseguibile.",
                ],
                codice=[
                    "2026-2027/SISTEMI&RETI/Esercizio14/myLib.h",
                    "2026-2027/SISTEMI&RETI/Esercizio14/myLib.cpp",
                ],
                materiali=["2026-2027/SISTEMI&RETI/Esercizio13", "2026-2027/SISTEMI&RETI/Esercizio14"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2026-2027",
        "materia": "TPSIT",
        "materia_slug": "tpsit",
        "argomenti": [
            A(
                "git-github",
                "Git e GitHub",
                "Versionamento del codice: repository, commit, branch, remote, "
                "push e pull. I progetti TPSIT sono spesso repository "
                "separati collegati come submodule.",
                [
                    "git status mostra lo stato, git add prepara, git commit registra.",
                    "Un branch isola lo sviluppo; il merge unisce le modifiche.",
                    "origin è il repository remoto; push e pull sincronizzano.",
                    "Un submodule è un repository annidato con un puntatore nel repository padre.",
                ],
                materiali=["2026-2027/TPSIT/0914-introduzione", "2026-2027/TPSIT/0922-indovinaChi"],
            ),
            A(
                "js-giochi-dom",
                "JavaScript: giochi e DOM",
                "Progetti come Indovina Chi, Memory e il registro di classe: "
                "gestione dello stato, creazione dinamica degli elementi, "
                "eventi e ricerca/filtro.",
                [
                    "Lo stato del gioco va tenuto in variabili o oggetti dedicati.",
                    "Il DOM si aggiorna ricreando o modificando gli elementi.",
                    "Gli eventi collegano i pulsanti alle funzioni di gioco.",
                    "La ricerca filtra i dati e ridisegna solo i risultati.",
                ],
                codice=[
                    "2026-2027/TPSIT/0928-memory/tpsit-0928-memory/index.js",
                    "2026-2027/TPSIT/0922-indovinaChi/repo/index.js",
                ],
                materiali=["2026-2027/TPSIT/0914-introduzione", "2026-2027/TPSIT/0922-indovinaChi",
                            "2026-2027/TPSIT/0928-memory", "2026-2027/TPSIT/1006-condivisioneInfo"],
            ),
            A(
                "jquery",
                "jQuery: basi e manipolazione DOM",
                "Selezione, creazione e modifica degli elementi con jQuery, "
                "gestione degli eventi, classi e stili. Un laboratorio "
                "introduttivo precede gli esercizi su JSON.",
                [
                    "$(selettore) seleziona gli elementi; i metodi si concatenano.",
                    "on collega eventi, text/html/attr modificano il contenuto.",
                    "append, prepend e remove gestiscono la struttura.",
                    "ready attende il caricamento del DOM.",
                ],
                codice=["2026-2027/TPSIT/1012-jquery/tpsit-1012-lab-jquery-1/lession-1/script.js"],
                materiali=["2026-2027/TPSIT/1012-jquery", "2026-2027/TPSIT/JQUERY"],
            ),
            A(
                "json",
                "JSON: formato e parsing",
                "Sintassi JSON (oggetti, array, tipi), differenza tra formato "
                "minificato e leggibile, JSONC/JSONL e accesso ai dati. La "
                "lettura avviene con JSON.parse e con le API di fetch.",
                [
                    "Un oggetto JSON è racchiuso tra graffe e usa coppie chiave-valore.",
                    "Gli array sono racchiusi tra quadre e mantengono l'ordine.",
                    "JSON non ammette commenti; JSONC e JSONL sono varianti.",
                    "JSON.parse trasforma il testo in oggetti JavaScript.",
                ],
                codice=[
                    "2026-2027/TPSIT/1102-tpsit-lab-jquery-json-parsing/js/parseJSON.js",
                ],
                materiali=["2026-2027/TPSIT/json", "2026-2027/TPSIT/1102-tpsit-lab-jquery-json-parsing"],
            ),
            A(
                "ajax-tabelle",
                "AJAX, fetch e tabelle dinamiche",
                "Caricamento di dati senza ricaricare la pagina, parsing del "
                "JSON e costruzione di tabelle e sottotabelle. Il laboratorio "
                "1102 guida la rappresentazione di campi semplici, array e "
                "oggetti annidati.",
                [
                    "fetch restituisce una Promise; la risposta si legge con response.json().",
                    "I dati si trasformano in righe e celle del DOM.",
                    "Array e oggetti annidati richiedono una rappresentazione ricorsiva.",
                    "Gli errori di rete vanno gestiti con try/catch o .catch().",
                ],
                codice=["2026-2027/TPSIT/1102-tpsit-lab-jquery-json-parsing/js/script.js"],
                materiali=["2026-2027/TPSIT/1102-tpsit-lab-jquery-json-parsing",
                            "2026-2027/TPSIT/1103/11034A_Transazioni"],
            ),
            A(
                "web-storage",
                "Web Storage: localStorage e sessionStorage",
                "Persistenza lato client: salvataggio e lettura di valori, "
                "differenza tra localStorage (persistente) e sessionStorage "
                "(limitato alla sessione), serializzazione JSON.",
                [
                    "setItem, getItem e removeItem gestiscono le coppie chiave-valore.",
                    "localStorage sopravvive alla chiusura del browser; sessionStorage no.",
                    "I valori sono stringhe: per oggetti e array si usa JSON.stringify/parse.",
                    "I dati restano sul dispositivo e non sono sincronizzati tra utenti.",
                ],
                codice=["2026-2027/TPSIT/1109-4A_Quiz_JSON/index.js"],
                materiali=["2026-2027/TPSIT/1109-4A_Quiz_JSON", "2026-2027/TPSIT/js-jquery-storage.txt"],
            ),
            A(
                "quiz-verifica",
                "Progetto quiz e verifica JSON",
                "Un quiz a risposte multiple con dati JSON, domande generate "
                "dinamicamente, punteggio e salvataggio dello stato. La "
                "verifica 1124 consolidata riprende gli stessi argomenti.",
                [
                    "Le domande si leggono da un file/struttura JSON.",
                    "La risposta scelta aggiorna punteggio e avanzamento.",
                    "La UI mostra una domanda alla volta e il risultato finale.",
                    "La verifica richiede anche la gestione di errori e validazione.",
                ],
                codice=[
                    "2026-2027/TPSIT/1109-4A_Quiz_JSON/database.js",
                    "2026-2027/TPSIT/1109-4A_Quiz_JSON/index.js",
                ],
                materiali=["2026-2027/TPSIT/1109-4A_Quiz_JSON", "2026-2027/TPSIT/1124-correzioneVerifica-ripasso"],
            ),
        ],
    },
    # =================================================================
    {
        "anno": "2026-2027",
        "materia": "Telecomunicazioni",
        "materia_slug": "telecomunicazioni",
        "argomenti": [
            A(
                "elettrotecnica",
                "Elettrotecnica: grandezze e leggi",
                "Corrente, tensione, resistenza, legge di Ohm, potenza e "
                "bilancio energetico; nodi, rami e maglie con le leggi di "
                "Kirchhoff. La verifica 1 raccoglie la teoria con esempi.",
                [
                    "V = R·I è la legge di Ohm per un resistore ideale.",
                    "La potenza dissipata è P = V·I = R·I² = V²/R.",
                    "La LKC somma le correnti entranti e uscenti da un nodo.",
                    "La LKV somma algebricamente le tensioni lungo una maglia chiusa.",
                ],
                materiali=["2026-2027/TELECOMUNICAZIONI/verifica1.md"],
            ),
            A(
                "frequenza-decadi",
                "Frequenza, decadi e risposta in frequenza",
                "Rappresentazione di frequenze e guadagni su scala logaritmica, "
                "decadi e diagrammi. I fogli di calcolo frequenza-decadi e "
                "dati-grafico raccolgono misure ed elaborazioni.",
                [
                    "Una decade è un intervallo di frequenza con rapporto 10.",
                    "La scala logaritmica comprime i grandi intervalli e rende visibili i trend.",
                    "I diagrammi di risposta mostrano come il guadagno cambia con la frequenza.",
                    "I dati sperimentali si tabulano e si rappresentano con un grafico.",
                ],
                materiali=["2026-2027/TELECOMUNICAZIONI"],
                nota="I file .ods e .xlsx si aprono con LibreOffice o Excel; i valori possono essere rielaborati per costruire i grafici.",
            ),
        ],
    },
]
