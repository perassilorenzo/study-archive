# 1113 – Abbigliamento

Gestionale WinForms per un negozio di abbigliamento, scritto in C# con .NET Framework 4.7.2.

Il programma gestisce cinque tipi di indumenti – **Maglie**, **Pantaloni**, **Scarpe**, **Giacche** e **Borse** – con un'unica finestra a schede. Per ogni tipo è possibile inserire, modificare, eliminare, svuotare i campi ed esportare i dati in XML. I dati vengono salvati automaticamente in un file di testo diverso per ogni tipo.

Il progetto nasce come esercizio di programmazione a oggetti: l'obiettivo principale è usare una **classe base** e cinque **classi derivate**, con proprietà, costruttori, metodi `virtual`/`override` e metodi `static`.

---

## Indice

1. [Descrizione e obiettivi](#1-descrizione-e-obiettivi)
2. [Funzionalità](#2-funzionalità)
3. [Requisiti e avvio](#3-requisiti-e-avvio)
4. [Struttura del progetto](#4-struttura-del-progetto)
5. [Architettura](#5-architettura)
6. [Formato dei dati](#6-formato-dei-dati)
7. [Flusso dell'applicazione](#7-flusso-dellapplicazione)
8. [La parte tecnica spiegata](#8-la-parte-tecnica-spiegata)
9. [Scelte e limiti noti](#9-scelte-e-limiti-noti)
10. [Possibili miglioramenti](#10-possibili-miglioramenti)
11. [Domande frequenti](#11-domande-frequenti)
12. [Glossario](#12-glossario)
13. [Checklist consegna](#13-checklist-consegna)

---

## 1. Descrizione e obiettivi

La consegna chiedeva un programma con:

- una classe base e cinque classi derivate;
- proprietà per i dati;
- inserimento, modifica ed eliminazione degli elementi;
- un file di testo per ogni tipo di indumento;
- esportazione dei dati in XML.

Il programma realizza tutto questo in un'unica finestra con cinque schede. Ogni scheda contiene:

- una **griglia** che mostra gli elementi salvati;
- un **gruppo di campi** per inserire o modificare un elemento;
- i **pulsanti** Inserisci, Modifica, Elimina, Svuota ed Esporta.

La barra dei menu in alto permette di aprire una scheda, modificare, eliminare o esportare l'elemento della scheda attiva, e chiudere il programma.

---

## 2. Funzionalità

### Gestione dei dati

- Inserimento di un nuovo indumento, con controllo dei campi obbligatori.
- Modifica dell'elemento selezionato nella griglia.
- Eliminazione dell'elemento selezionato, con richiesta di conferma.
- Svuotamento dei campi (non cancella i dati salvati).
- Esportazione della lista della scheda corrente in un file XML.

### Interfaccia

- Cinque schede: Maglie, Pantaloni, Scarpe, Giacche, Borse.
- Griglia in sola lettura, con selezione dell'intera riga.
- Menu `Inserisci` con una voce per ogni tipo.
- Menu `Modifica`, `Elimina`, `Esporta` che agiscono sulla scheda aperta.
- Voce `?` con una breve guida.
- Voce `Esci`.

### Persistenza

- Un file `.txt` per ogni tipo, salvato automaticamente dopo ogni inserimento, modifica o eliminazione.
- Un file `.xml` per ogni tipo, creato solo quando si preme Esporta.
- All'avvio i file vengono letti e le liste vengono ricaricate.

---

## 3. Requisiti e avvio

### Requisiti

- Windows
- Visual Studio (con supporto a .NET Framework)
- .NET Framework 4.7.2

### Avvio

1. Aprire `1113_abbigliamento.slnx` con Visual Studio.
2. Premere **F5** oppure **Avvia**.

In alternativa si può aprire direttamente il file di progetto:

```
1113_abbigliamento/1113_abbigliamento.csproj
```

### Dove finiscono i file

I percorsi usati dal programma sono **relativi**, per esempio:

```csharp
Leggi("Maglie.txt");
Scrivi("Maglie.txt", righe);
EsportaXml("Maglie.xml", "Maglie", "Maglia", lista);
```

Quindi i file vengono creati nella **cartella di lavoro** del programma. Avviando da Visual Studio, la cartella è:

```
1113_abbigliamento/bin/Debug/
```

È lì che si trovano `Maglie.txt`, `Pantaloni.txt`, `Scarpe.txt`, `Giacche.txt`, `Borse.txt` e i relativi `.xml` dopo l'esecuzione.

> Se i file non esistono, il programma non va in errore: `Leggi` restituisce una lista vuota e le griglie partono vuote.

---

## 4. Struttura del progetto

```
1113_abbigliamento/
├── 1113_abbigliamento.csproj   configurazione del progetto
├── 1113_abbigliamento.slnx     soluzione
├── App.config                  versione di .NET
├── Program.cs                  punto di ingresso
│
├── Indumenti.cs                classe base
├── Maglie.cs                   classe derivata
├── Pantaloni.cs                classe derivata
├── Scarpe.cs                   classe derivata
├── Giacche.cs                  classe derivata
├── Borse.cs                    classe derivata
│
├── Form1.cs                    logica dell'interfaccia
├── Form1.Designer.cs           controlli e layout (generato dal Designer)
├── Form1.resx                  risorse della finestra
│
├── Properties/                 risorse e impostazioni
├── bin/                        eseguibili e file creati a runtime
└── obj/                        file intermedi di compilazione
```

### Ruolo dei file principali

| File | Contenuto |
|---|---|
| `Indumenti.cs` | proprietà comuni e metodi `ToRiga` / `ScriviXml` di base |
| `Maglie.cs` | proprietà specifiche delle maglie e metodi sovrascritti |
| `Pantaloni.cs` | proprietà specifiche dei pantaloni |
| `Scarpe.cs` | proprietà specifiche delle scarpe |
| `Giacche.cs` | proprietà specifiche delle giacche |
| `Borse.cs` | proprietà specifiche delle borse |
| `Form1.cs` | liste, gestione schede, bottoni, file di testo e XML |
| `Form1.Designer.cs` | controlli, posizioni, testi, eventi |
| `Program.cs` | avvia `Form1` |

---

## 5. Architettura

### Gerarchia delle classi

```
                        Indumenti
        ┌───────────────────────────────────┐
        │ Marca        : string             │
        │ Prezzo       : double             │
        │ Colore       : string             │
        │ Materiale    : string             │
        │ Genere       : string             │
        │                                   │
        │ ToRiga()     : virtual string     │
        │ ScriviXml()  : virtual void       │
        └───────────────────────────────────┘
                          ▲
        ┌──────────┬──────┴──────┬──────────┬──────────┐
        │          │             │          │          │
     Maglie    Pantaloni      Scarpe    Giacche     Borse
```

### Proprietà comuni

Tutte le classi derivate ereditano da `Indumenti`:

| Proprietà | Tipo | Significato |
|---|---|---|
| `Marca` | `string` | marca dell'indumento |
| `Prezzo` | `double` | prezzo in euro |
| `Colore` | `string` | colore principale |
| `Materiale` | `string` | materiale |
| `Genere` | `string` | Uomo / Donna / Bambino / Bambina |

### Proprietà specifiche

| Classe | Proprietà specifiche |
|---|---|
| `Maglie` | `Tipo` (string), `Taglia` (string), `Manica` (string), `Apertura` (string) |
| `Pantaloni` | `Tipo` (string), `Taglia` (int), `Lunghezza` (string), `Vestibilita` (string) |
| `Scarpe` | `Tipologia` (string), `Numero` (int), `Apertura` (string), `Suola` (string) |
| `Giacche` | `Tipologia` (string), `Taglia` (string), `Stagione` (string) |
| `Borse` | `Tipo` (string), `Taglia` (string), `Stagione` (string) |

### Perché una classe base

Senza ereditarietà bisognerebbe ripetere `Marca`, `Prezzo`, `Colore`, `Materiale` e `Genere` in tutte e cinque le classi, insieme al costruttore e alla serializzazione.

Con la classe base:

- i dati comuni sono scritti **una volta sola**;
- se serve una modifica comune, si fa in `Indumenti.cs`;
- le classi derivate aggiungono solo i propri campi.

---

## 6. Formato dei dati

### 6.1 File di testo

Ogni riga del file rappresenta un oggetto. I campi sono separati dal carattere `;`.

L'ordine dei campi è lo stesso usato da `ToRiga()` e da `DaRiga()`. **Se l'ordine cambia in un punto solo, la lettura produce dati sbagliati.**

#### Maglie – `Maglie.txt`

```
Marca;Prezzo;Colore;Materiale;Genere;Tipo;Taglia;Manica;Apertura
```

Esempio:

```
Nike;29,99;Nero;Cotone;Uomo;Felpa;M;Lunga;Zip
```

#### Pantaloni – `Pantaloni.txt`

```
Marca;Prezzo;Colore;Materiale;Genere;Tipo;Taglia;Lunghezza;Vestibilita
```

Esempio:

```
Levi's;59,90;Blu;Denim;Uomo;Jeans;48;Lunghi;Regular
```

#### Scarpe – `Scarpe.txt`

```
Marca;Prezzo;Colore;Materiale;Genere;Tipologia;Numero;Apertura;Suola
```

Esempio:

```
Adidas;89,90;Bianco;Pelle;Uomo;Da ginnastica;42;Lacci;Gomma
```

#### Giacche – `Giacche.txt`

```
Marca;Prezzo;Colore;Materiale;Genere;Tipologia;Taglia;Stagione
```

Esempio:

```
North Face;149,00;Nero;Nylon;Donna;Piumino;M;Invernale
```

#### Borse – `Borse.txt`

```
Marca;Prezzo;Colore;Materiale;Genere;Tipo;Taglia;Stagione
```

Esempio:

```
Guess;79,90;Marrone;Pelle;Donna;Tracolla;Media;Estivo
```

> Il prezzo viene scritto con la virgola perché il programma usa la cultura locale italiana. Su un computer con impostazioni diverse il separatore decimale potrebbe essere il punto.

### 6.2 File XML

L'esportazione crea un file con:

- un elemento radice (il tipo al plurale);
- un elemento per ogni oggetto (il tipo al singolare);
- un elemento per ogni campo.

Esempio di `Maglie.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<Maglie>
  <Maglia>
    <Marca>Nike</Marca>
    <Prezzo>29,99</Prezzo>
    <Colore>Nero</Colore>
    <Materiale>Cotone</Materiale>
    <Genere>Uomo</Genere>
    <Tipo>Felpa</Tipo>
    <Taglia>M</Taglia>
    <Manica>Lunga</Manica>
    <Apertura>Zip</Apertura>
  </Maglia>
</Maglie>
```

### 6.3 Corrispondenza file

| Classe | File di testo | File XML | Radice XML | Elemento XML |
|---|---|---|---|---|
| `Maglie` | `Maglie.txt` | `Maglie.xml` | `Maglie` | `Maglia` |
| `Pantaloni` | `Pantaloni.txt` | `Pantaloni.xml` | `Pantaloni` | `Pantalone` |
| `Scarpe` | `Scarpe.txt` | `Scarpe.xml` | `Scarpe` | `Scarpa` |
| `Giacche` | `Giacche.txt` | `Giacche.xml` | `Giacche` | `Giacca` |
| `Borse` | `Borse.txt` | `Borse.xml` | `Borse` | `Borsa` |

### 6.4 Valori delle tendine

I campi a scelta sono `ComboBox` con `DropDownStyle = DropDownList`, quindi si può scegliere solo un valore tra quelli proposti e non si può scrivere testo libero.

Valori comuni a tutte le schede:

| Campo | Valori |
|---|---|
| Colore | Arancione, Beige, Bianco, Blu, Giallo, Grigio, Marrone, Multicolore, Nero, Rosa, Rosso, Verde, Viola |
| Materiale | Cotone, Denim, Lana, Lino, Misto, Nylon, Pelle, Poliestere, Seta, Velluto |
| Genere | Uomo, Donna, Bambino, Bambina |

Valori specifici:

| Scheda | Campo | Valori |
|---|---|---|
| Maglie | Tipo | Felpa, T-shirt, Polo, Canotta |
| Maglie | Taglia | XS, S, M, L, XL, XXL, XXXL |
| Maglie | Manica | Lunga, Corta, MezzaManica, Smanicata |
| Maglie | Apertura | Zip, Bottoni, Velcro, Senza |
| Pantaloni | Tipo | Jeans, Felpati, Leggins, Classici |
| Pantaloni | Lunghezza | Lunghi, Corti, Pinocchietti |
| Pantaloni | Vestibilità | Slim, Regular, Skinny, Relaxed |
| Scarpe | Tipologia | Sandali, Da ginnastica, Mocassini, Stivali, Ciabatte |
| Scarpe | Apertura | Lacci, Velcro, Zip, Aperte |
| Scarpe | Suola | Cuoio, Gomma, Plastica, Legno |
| Giacche | Tipologia | Impermeabile, Piumino, Giacca, Kway, Giubbotto, Cappotto |
| Giacche | Taglia | XS, S, M, L, XL, XXL, XXXL |
| Giacche | Stagione | Invernale, Estivo, Primaverile |
| Borse | Tipo | Tracolla, Zainetto, Marsupio, Pochette |
| Borse | Taglia | Piccola, Media, Grande |
| Borse | Stagione | Invernale, Estivo |

I campi numerici usano `NumericUpDown`:

| Campo | Minimo | Massimo | Decimali |
|---|---|---|---|
| Prezzo (tutte le schede) | 0 | 100000 | 2 |
| Taglia Pantaloni | 44 | 60 | 0 |
| Numero Scarpe | 18 | 50 | 0 |

---

## 7. Flusso dell'applicazione

### 7.1 Avvio

```
Form1_Load
   │
   ├── CaricaMaglie      → Leggi("Maglie.txt")      → DaRiga → lista maglie
   ├── CaricaPantaloni   → Leggi("Pantaloni.txt")   → DaRiga → lista pantaloni
   ├── CaricaScarpe      → Leggi("Scarpe.txt")      → DaRiga → lista scarpe
   ├── CaricaGiacche     → Leggi("Giacche.txt")     → DaRiga → lista giacche
   └── CaricaBorse       → Leggi("Borse.txt")       → DaRiga → lista borse
                             │
                             ▼
                     Visualizza...
                             │
                             ▼
                        DataGridView
```

### 7.2 Inserimento

```
Click su "Inserisci"
   │
   ├── chkDati...()          controlla i campi
   │      └── se manca qualcosa → MessageBox + Focus + return
   │
   ├── Crea...()             legge i controlli e crea l'oggetto
   ├── lista.Add(oggetto)    aggiunge in memoria
   ├── Salva...()            riscrive il file .txt
   ├── Visualizza...()       ricostruisce la griglia
   ├── Svuota...()           pulisce i campi
   └── MessageBox            conferma
```

### 7.3 Modifica

```
Click su "Modifica"
   │
   ├── pos == -1 ? → "Seleziona una riga" e stop
   ├── chkDati...()          controlla i campi
   ├── lista[pos] = Crea...() sostituisce l'elemento
   ├── Salva...()
   ├── Visualizza...()       la riga modificata resta selezionata
   └── MessageBox
```

### 7.4 Eliminazione

```
Click su "Elimina"
   │
   ├── pos == -1 ? → "Seleziona una riga" e stop
   ├── MessageBox Yes/No     conferma
   ├── lista.RemoveAt(pos)
   ├── pos = -1
   ├── Salva...()
   ├── Visualizza...()
   ├── Svuota...()
   └── MessageBox
```

### 7.5 Esportazione

```
Click su "Esporta"
   │
   ├── crea List<Indumenti>
   ├── copia gli oggetti della lista specifica
   ├── EsportaXml("Tipo.xml", "Tipi", "Tipo", lista)
   └── MessageBox
```

L'esportazione **non salva** il file di testo: il `.txt` è già aggiornato dopo ogni operazione.

---

## 8. La parte tecnica spiegata

Questa sezione raccoglie i punti che all'inizio erano meno chiari: ereditarietà, `virtual`, `override`, metodi `static`, lettura/scrittura dei file, XML, griglia e menu.

### 8.1 Ereditarietà e `: base`

```csharp
public class Maglie : Indumenti
```

Significa: **`Maglie` è una `Indumenti`** e ne eredita proprietà e metodi.

Il costruttore della classe derivata richiama quello della base:

```csharp
public Maglie(string marca, double prezzo, string colore, string materiale,
              string genere, string tipo, string taglia, string manica,
              string apertura)
    : base(marca, prezzo, colore, materiale, genere)
{
    Tipo = tipo;
    Taglia = taglia;
    Manica = manica;
    Apertura = apertura;
}
```

`base(...)` esegue **prima** il costruttore di `Indumenti`, che assegna i cinque campi comuni. Poi il corpo del costruttore assegna i quattro campi specifici.

Senza `: base(...)` la classe derivata non saprebbe come inizializzare i campi ereditati.

### 8.2 `virtual`, `override` e `base.ToRiga()`

Nella classe base:

```csharp
public virtual string ToRiga()
{
    return $"{Marca};{Prezzo};{Colore};{Materiale};{Genere}";
}
```

`virtual` significa: **questa è la versione di default, ma una classe derivata può sostituirla**.

Nella classe derivata:

```csharp
public override string ToRiga()
{
    return $"{base.ToRiga()};{Tipo};{Taglia};{Manica};{Apertura}";
}
```

`override` significa: **sto sostituendo il metodo della base**.

`base.ToRiga()` chiama la versione della classe base, che restituisce i cinque campi comuni. Poi l'override aggiunge i quattro campi specifici.

Quindi la stringa finale contiene **prima i campi comuni, poi quelli specifici**. Questo spiega perché `DaRiga` legge i campi in quell'ordine.

Lo stesso schema vale per `ScriviXml`:

```csharp
public virtual void ScriviXml(XmlWriter w)
{
    w.WriteElementString("Marca", Marca);
    w.WriteElementString("Prezzo", Prezzo.ToString());
    ...
}
```

```csharp
public override void ScriviXml(XmlWriter w)
{
    base.ScriviXml(w);
    w.WriteElementString("Tipo", Tipo);
    ...
}
```

### 8.3 Proprietà invece di Get/Set

Nel progetto i dati sono esposti con le proprietà automatiche:

```csharp
public string Marca { get; set; }
public double Prezzo { get; set; }
```

Sono equivalenti a:

```csharp
private string marca;

public string GetMarca()
{
    return marca;
}

public void SetMarca(string valore)
{
    marca = valore;
}
```

Le proprietà sono più corte da leggere e da usare:

```csharp
m.Marca = "Nike";              // invece di m.SetMarca("Nike")
string marca = m.Marca;        // invece di m.GetMarca()
```

### 8.4 Metodi statici e `DaRiga`

`ToRiga` è un metodo **di istanza**: serve un oggetto su cui chiamarlo.

```csharp
Maglie m = new Maglie(...);
string riga = m.ToRiga();
```

`DaRiga` è un metodo **statico**: appartiene alla classe, non a un oggetto. Serve a creare un oggetto **partendo da una stringa**, quindi non può essere chiamato su un oggetto che non esiste ancora.

```csharp
public static Maglie DaRiga(string riga)
{
    string[] p = riga.Split(';');
    return new Maglie(
        p[0],
        Convert.ToDouble(p[1]),
        p[2], p[3], p[4], p[5], p[6], p[7], p[8]);
}
```

Si chiama così:

```csharp
Maglie m = Maglie.DaRiga("Nike;29,99;Nero;Cotone;Uomo;Felpa;M;Lunga;Zip");
```

Un metodo statico esiste anche se non è stata creata nessuna maglia, perché appartiene alla classe.

### 8.5 Il round-trip `ToRiga` → file → `DaRiga`

Il salvataggio e il caricamento sono due operazioni inverse:

```
oggetto Maglie
      │
      │ ToRiga()
      ▼
"Nike;29,99;Nero;Cotone;Uomo;Felpa;M;Lunga;Zip"
      │
      │ StreamWriter.WriteLine
      ▼
Maglie.txt
      │
      │ StreamReader.ReadLine
      ▼
"Nike;29,99;Nero;Cotone;Uomo;Felpa;M;Lunga;Zip"
      │
      │ DaRiga()
      ▼
nuovo oggetto Maglie
```

Perché funzioni, **l'ordine dei campi deve essere identico** nelle tre operazioni:

1. `ToRiga()` scrive i campi in un certo ordine;
2. il file conserva quell'ordine;
3. `DaRiga()` legge i pezzi con gli stessi indici.

Se si cambia l'ordine in `ToRiga` ma non in `DaRiga`, i valori finiscono nelle proprietà sbagliate (per esempio il colore nel materiale) senza alcun messaggio di errore.

`Split(';')` restituisce un array di stringhe:

```csharp
string[] p = "Nike;29,99;Nero".Split(';');
// p[0] = "Nike"
// p[1] = "29,99"
// p[2] = "Nero"
```

`Convert.ToDouble` e `Convert.ToInt32` trasformano il testo nel tipo numerico corretto:

```csharp
double prezzo = Convert.ToDouble(p[1]);
int taglia = Convert.ToInt32(p[6]);
```

### 8.6 Lettura e scrittura dei file

La lettura è in `Leggi`:

```csharp
private static List<string> Leggi(string nomeFile)
{
    List<string> righe = new List<string>();

    if (!File.Exists(nomeFile))
        return righe;

    using (StreamReader sr = new StreamReader(nomeFile))
        while (!sr.EndOfStream)
        {
            string riga = sr.ReadLine();

            if (riga != null && riga != "")
                righe.Add(riga);
        }

    return righe;
}
```

Punti importanti:

- `File.Exists` controlla se il file c'è. Se non c'è, restituisce una lista vuota invece di generare un errore.
- `StreamReader` legge il file una riga alla volta.
- `while (!sr.EndOfStream)` continua finché non si raggiunge la fine.
- `using` chiude e libera il file automaticamente alla fine del blocco, anche se si verifica un errore.
- Le righe vuote vengono saltate.

La scrittura è in `Scrivi`:

```csharp
private static void Scrivi(string nomeFile, List<string> righe)
{
    using (StreamWriter sw = new StreamWriter(nomeFile))
        foreach (string riga in righe)
            sw.WriteLine(riga);
}
```

`StreamWriter` **sovrascrive** il file: non aggiunge in fondo. Ogni salvataggio riscrive quindi tutti gli elementi della lista, nell'ordine in cui si trovano.

Questo è il motivo per cui, dopo ogni modifica, il file è sempre coerente con la lista in memoria.

### 8.7 Perché i metodi dei file sono dentro `Form1`

I tre metodi `Leggi`, `Scrivi` ed `EsportaXml` sono `private static` dentro `Form1`.

Servono a tutte e cinque le schede, quindi sarebbe scomodo ripeterli. Metterli in `Form1` evita di creare una classe di supporto separata e mantiene il progetto più compatto.

Sono `static` perché **non usano i dati di una singola finestra**: ricevono tutto quello che serve come parametro.

```csharp
private static List<string> Leggi(string nomeFile)
private static void Scrivi(string nomeFile, List<string> righe)
private static void EsportaXml(string nomeFile, string radice,
                               string elemento, List<Indumenti> lista)
```

### 8.8 XML con `XmlWriter`

```csharp
private static void EsportaXml(string nomeFile, string radice,
                               string elemento, List<Indumenti> lista)
{
    XmlWriterSettings impostazioni = new XmlWriterSettings();
    impostazioni.Indent = true;

    using (XmlWriter w = XmlWriter.Create(nomeFile, impostazioni))
    {
        w.WriteStartDocument();
        w.WriteStartElement(radice);

        foreach (Indumenti i in lista)
        {
            w.WriteStartElement(elemento);
            i.ScriviXml(w);
            w.WriteEndElement();
        }

        w.WriteEndElement();
        w.WriteEndDocument();
    }
}
```

Le istruzioni si aprono e si chiudono a coppie:

| Apertura | Chiusura |
|---|---|
| `WriteStartDocument()` | `WriteEndDocument()` |
| `WriteStartElement("Maglie")` | `WriteEndElement()` |
| `WriteStartElement("Maglia")` | `WriteEndElement()` |

`Indent = true` rende il file leggibile, con l'indentazione.

Il ciclo scorre una lista di `Indumenti`. Anche se gli oggetti sono `Maglie`, `Pantaloni`, ecc., il tipo dichiarato è la classe base. Grazie a `virtual`/`override`, la chiamata `i.ScriviXml(w)` esegue **il metodo della classe giusta** per ogni oggetto.

Questo si chiama **polimorfismo**: la stessa istruzione produce comportamenti diversi in base all'oggetto reale.

Un dettaglio: `List<Indumenti>` può contenere oggetti di classi derivate, perché ogni `Maglie` **è un** `Indumenti`.

### 8.9 DataGridView e liste

La griglia non è collegata direttamente alla lista. Viene **svuotata e ricostruita** a ogni visualizzazione:

```csharp
private void VisualizzaMaglie()
{
    dgvMaglie.Rows.Clear();
    dgvMaglie.ColumnCount = 9;

    string[] intestazioni = {
        "Marca", "Prezzo", "Colore", "Materiale", "Genere",
        "Tipo", "Taglia", "Manica", "Apertura"
    };

    for (int i = 0; i < intestazioni.Length; i++)
        dgvMaglie.Columns[i].HeaderText = intestazioni[i];

    foreach (Maglie m in maglie)
        dgvMaglie.Rows.Add(
            m.Marca,
            m.Prezzo.ToString("0.00"),
            m.Colore,
            m.Materiale,
            m.Genere,
            m.Tipo,
            m.Taglia,
            m.Manica,
            m.Apertura);

    dgvMaglie.ClearSelection();

    if (posMaglia >= 0 && posMaglia < maglie.Count)
        dgvMaglie.Rows[posMaglia].Selected = true;
}
```

La corrispondenza è **posizione nella griglia = posizione nella lista**:

```
maglie[0]  ↔  dgvMaglie.Rows[0]
maglie[1]  ↔  dgvMaglie.Rows[1]
maglie[2]  ↔  dgvMaglie.Rows[2]
```

Quando l'utente clicca una riga, `e.RowIndex` dice quale riga è stata selezionata:

```csharp
private void dgvMaglie_CellClick(object sender, DataGridViewCellEventArgs e)
{
    posMaglia = e.RowIndex;

    if (posMaglia < 0 || posMaglia >= maglie.Count)
        return;

    MostraMaglie(maglie[posMaglia]);
}
```

`e.RowIndex` può valere `-1` se si clicca sull'intestazione della colonna. Il controllo `posMaglia < 0` evita di usare un indice non valido.

La variabile `posMaglia` viene poi usata da Modifica ed Elimina per sapere quale elemento cambiare.

La griglia ha queste impostazioni nel Designer:

| Proprietà | Valore | Effetto |
|---|---|---|
| `ReadOnly` | `true` | le celle non si modificano |
| `AllowUserToAddRows` | `false` | niente riga vuota in fondo |
| `AllowUserToDeleteRows` | `false` | l'utente non cancella righe con la tastiera |
| `SelectionMode` | `FullRowSelect` | si seleziona tutta la riga |
| `MultiSelect` | `false` | una sola riga per volta |
| `RowHeadersVisible` | `false` | niente colonna grigia a sinistra |

### 8.10 `Clear()`, `ClearSelection()` e `Selected`

Sono tre cose diverse:

| Istruzione | Cosa fa |
|---|---|
| `lista.Clear()` | svuota la **lista in memoria** |
| `dgv.Rows.Clear()` | svuota le **righe della griglia** |
| `dgv.ClearSelection()` | toglie l'**evidenziazione** dalla riga |
| `riga.Selected = true` | **evidenzia** una riga |

`SvuotaMaglie()` pulisce i campi e azzera la selezione:

```csharp
private void SvuotaMaglie()
{
    txtMarcaMaglia.Clear();
    nudPrezzoMaglia.Value = 0;
    cmbColoreMaglia.SelectedIndex = -1;
    ...
    posMaglia = -1;
    dgvMaglie.ClearSelection();
}
```

`combo.SelectedIndex = -1` significa "nessuna voce selezionata".

Alla fine di `VisualizzaMaglie()`:

```csharp
dgvMaglie.ClearSelection();

if (posMaglia >= 0 && posMaglia < maglie.Count)
    dgvMaglie.Rows[posMaglia].Selected = true;
```

serve a rimettere in evidenza la riga modificata dopo che la griglia è stata ricostruita.

### 8.11 Menu unico con `SelectedIndex` e `PerformClick()`

Il menu è uno solo, ma le schede sono cinque. Il menu deve capire su quale scheda sta lavorando l'utente:

```csharp
private void eliminaToolStripMenuItem_Click(object sender, EventArgs e)
{
    switch (tabControl1.SelectedIndex)
    {
        case 0:
            btnEliminaMaglia.PerformClick();
            break;
        case 1:
            btnEliminaPantaloni.PerformClick();
            break;
        ...
    }
}
```

`tabControl1.SelectedIndex` è il numero della scheda aperta:

| Indice | Scheda |
|---|---|
| 0 | Maglie |
| 1 | Pantaloni |
| 2 | Scarpe |
| 3 | Giacche |
| 4 | Borse |

`PerformClick()` simula il click sul bottone. In questo modo la logica di eliminazione resta scritta **una volta sola** nell'handler del bottone, e il menu la riutilizza.

Lo stesso schema vale per `Modifica` ed `Esporta`.

La corrispondenza con i numeri dipende dall'ordine con cui le schede sono aggiunte nel Designer. Se le schede venissero riordinate, gli `switch` andrebbero aggiornati.

### 8.12 Validazione e `Focus()`

Ogni scheda ha un metodo `chkDati...` che restituisce `bool`:

```csharp
private bool chkDatiMaglie()
{
    if (txtMarcaMaglia.Text == "")
    {
        MessageBox.Show("Inserisci la marca", "Errore",
            MessageBoxButtons.OK, MessageBoxIcon.Error);
        txtMarcaMaglia.Focus();
        return false;
    }

    if (nudPrezzoMaglia.Value <= 0)
    {
        MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore",
            MessageBoxButtons.OK, MessageBoxIcon.Error);
        nudPrezzoMaglia.Focus();
        return false;
    }

    ...

    return true;
}
```

L'handler del bottone controlla il risultato:

```csharp
if (!chkDatiMaglie())
    return;
```

Se un campo non va bene:

1. compare il messaggio di errore;
2. `Focus()` porta il cursore su quel campo;
3. `return false` blocca l'operazione.

`Focus()` non modifica i dati: sposta solo l'attenzione della tastiera. Funziona solo su controlli visibili, abilitati e appartenenti alla scheda mostrata.

### 8.13 Salvataggio immediato

Non esiste un pulsante "Salva". Ogni operazione salva subito:

```csharp
maglie.Add(CreaMaglie());
SalvaMaglie();
VisualizzaMaglie();
```

Questo evita di perdere i dati se il programma viene chiuso. Lo svantaggio è che ogni modifica riscrive tutto il file.

### 8.14 Perché non ci sono database, ID o LINQ

Il progetto è didattico e usa solo gli strumenti affrontati a lezione:

- `List<T>` per i dati in memoria;
- `StreamReader` / `StreamWriter` per i file di testo;
- `XmlWriter` per l'XML;
- `DataGridView` per la visualizzazione.

Non ci sono database, Entity Framework, serializzatori automatici, `DataSource` o query LINQ. L'identificazione dell'elemento avviene tramite la **posizione nella lista**, non tramite un ID.

---

## 9. Scelte e limiti noti

Queste non sono funzionalità mancanti "per errore": sono conseguenze delle scelte fatte. È utile conoscerle.

| Limite | Cosa succede | Possibile soluzione |
|---|---|---|
| Ordinamento della griglia | cliccando l'intestazione di una colonna le righe si riordinano, ma la lista no: `pos` può puntare all'elemento sbagliato | rimettere `SortMode = NotSortable` oppure salvare l'oggetto in `Rows[...].Tag` |
| Nessun ID univoco | l'elemento è identificato dalla posizione nella lista | aggiungere una proprietà `Id` |
| `Carica...` senza `try/catch` | un file corrotto o un numero non valido blocca il programma all'avvio | rimettere il `try/catch` e mostrare un messaggio |
| Separatore `;` | un `;` dentro un campo di testo spezza la riga in più parti | evitare il carattere nei dati o usare un formato con escape |
| Cultura locale | il prezzo usa la virgola in italiano e il punto in altre lingue | usare `CultureInfo.InvariantCulture` |
| File nella cartella di lavoro | i dati finiscono in `bin/Debug` e possono essere persi con una pulizia della build | usare un percorso fisso, per esempio accanto all'eseguibile |
| Marca con soli spazi | `"   "` non è uguale a `""`, quindi viene accettata | usare `Trim()` prima del controllo |
| Nessun controllo duplicati | lo stesso indumento può essere inserito più volte | confrontare i campi prima di `Add` |
| Nessun salvataggio automatico alla chiusura | se un dato è stato digitato ma non inserito, viene perso | salvare su `FormClosing` (solo per dati già in lista) |
| Due istanze aperte | l'ultima che salva sovrascrive le modifiche dell'altra | usare un unico eseguibile o un file condiviso con controlli |

### Nota sull'ordinamento

Il programma collega la riga della griglia all'elemento della lista tramite l'indice:

```csharp
posMaglia = e.RowIndex;
Maglie m = maglie[posMaglia];
```

Se l'utente ordina la griglia cliccando un'intestazione, `Rows[2]` potrebbe non corrispondere più a `maglie[2]`. In quel caso Modifica ed Elimina potrebbero agire sull'elemento sbagliato.

Nell'uso normale (senza ordinare) il comportamento è corretto.

---

## 10. Possibili miglioramenti

Idee compatibili con il livello del progetto:

- impedire l'ordinamento delle colonne oppure usare `Tag` per collegare riga e oggetto;
- aggiungere un ID univoco;
- usare `Trim()` sui campi di testo;
- rimettere il `try/catch` nel caricamento;
- salvare i file in un percorso fisso;
- usare `CultureInfo.InvariantCulture` per prezzi e numeri;
- aggiungere una ricerca per marca;
- chiedere conferma prima di uscire;
- esportare anche in CSV;
- stampare la lista.

---

## 11. Domande frequenti

| Domanda | Risposta breve |
|---|---|
| Perché una classe base? | Per non ripetere i campi comuni in cinque classi. |
| Perché `virtual`? | Per permettere alle classi derivate di sostituire il metodo. |
| Perché `override`? | Per indicare che il metodo della derivata sostituisce quello della base. |
| Cosa fa `base.ToRiga()`? | Richiama la versione della classe base e restituisce i campi comuni. |
| Perché `DaRiga` è `static`? | Perché crea un oggetto e quindi non può essere chiamato su un oggetto già esistente. |
| Cosa succede se il file non esiste? | `Leggi` restituisce una lista vuota e la griglia parte vuota. |
| Perché `using`? | Per chiudere e liberare il file automaticamente. |
| `StreamWriter` aggiunge o sovrascrive? | Sovrascrive tutto il file. |
| Differenza tra `Clear()` e `ClearSelection()`? | `Clear()` svuota la lista; `ClearSelection()` toglie l'evidenziazione dalla griglia. |
| Perché `Selected = true`? | Per rimettere in evidenza la riga dopo aver ricostruito la griglia. |
| Perché `PerformClick()`? | Per riutilizzare il codice del bottone dal menu. |
| Perché `SelectedIndex`? | Per sapere quale scheda è aperta. |
| Perché `Focus()`? | Per portare il cursore sul campo da correggere. |
| Perché il prezzo è `double`? | Per memorizzare i centesimi; nella griglia viene mostrato con `ToString("0.00")`. |
| Perché non usi un database? | Scelta didattica: i file di testo bastano e sono più semplici. |
| Cosa contiene `List<Indumenti>`? | Oggetti di classi derivate, trattati tramite la classe base (polimorfismo). |

---

## 12. Glossario

| Termine | Significato |
|---|---|
| **Classe** | Modello che descrive dati e comportamenti. |
| **Oggetto / istanza** | Un elemento concreto creato da una classe con `new`. |
| **Classe base** | Classe da cui altre classi ereditano (`Indumenti`). |
| **Classe derivata** | Classe che eredita da un'altra (`Maglie`, `Pantaloni`, ...). |
| **Ereditarietà** | Possibilità di riutilizzare proprietà e metodi di un'altra classe. |
| **Costruttore** | Metodo con lo stesso nome della classe, eseguito alla creazione dell'oggetto. |
| **`: base(...)`** | Chiamata al costruttore della classe base. |
| **`virtual`** | Metodo che può essere sostituito da una classe derivata. |
| **`override`** | Sostituzione di un metodo virtuale nella classe derivata. |
| **`static`** | Membro che appartiene alla classe, non a un singolo oggetto. |
| **Proprietà** | Modo compatto per leggere e scrivere un campo (`Marca`, `Prezzo`, ...). |
| **Lista** | Collezione ordinata di elementi (`List<Maglie>`). |
| **Indice** | Posizione di un elemento in una lista o in una griglia, a partire da 0. |
| **Serializzazione** | Trasformazione di un oggetto in testo (`ToRiga`, `ScriviXml`). |
| **Parsing** | Lettura e conversione di testo in dati (`DaRiga`, `Convert.ToDouble`). |
| **CRUD** | Create, Read, Update, Delete: inserimento, lettura, modifica, eliminazione. |
| **XML** | Formato di testo strutturato con elementi annidati. |
| **Polimorfismo** | La stessa chiamata esegue il metodo della classe reale dell'oggetto. |

---

## 13. Checklist consegna

- [x] Classe base `Indumenti`
- [x] Cinque classi derivate: `Maglie`, `Pantaloni`, `Scarpe`, `Giacche`, `Borse`
- [x] Proprietà per tutti i dati
- [x] Inserimento
- [x] Modifica
- [x] Eliminazione
- [x] Un file di testo per ogni tipo
- [x] Esportazione XML per ogni tipo
- [x] Interfaccia con schede
- [x] Validazione dei campi
- [x] Progetto compilabile

---

## Nota finale

Il progetto è volutamente semplice: non usa database, framework esterni, LINQ, `DataSource`, serializzatori automatici o altri strumenti non affrontati a lezione.

L'obiettivo è mostrare in modo chiaro:

- l'ereditarietà tra `Indumenti` e le cinque classi derivate;
- il polimorfismo di `ToRiga` e `ScriviXml`;
- l'uso dei metodi statici per creare oggetti da testo;
- la lettura e la scrittura di file;
- la costruzione di un'interfaccia WinForms con griglia, campi e menu.
