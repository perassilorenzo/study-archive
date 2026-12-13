# -*- coding: utf-8 -*-
"""
Contenuto delle dispense OOP in C#.
Ogni blocco è una tupla (tipo, valore):
  h1/h2/h3  titolo
  p         paragrafo
  bullets   lista di voci
  code      blocco di codice
  note      testo (oppure (testo, titolo))
  sintesi   box introduttivo
  table     (righe, larghezze relative)
  space     punti di spazio
  pagebreak pagina nuova
"""

META = {
    "title": "Dispense di Programmazione OOP in C#",
    "subtitle": "Classi, oggetti, ereditarietà, polimorfismo, interfacce, collezioni, "
                "espressioni regolari e gestione di date",
    "revision": "Rev. 1.0  \u2014  dicembre 2026  \u2014  a.s. 2026/2027",
    "credits": [
        "Raccolta organizzata degli argomenti svolti nel modulo di Informatica (OOP) "
        "e degli esercizi presenti nel repository.",
        "Gli esempi di codice sono adattati dai progetti in "
        "2026-2027/INFORMATICA/2026/oop.",
    ],
}

BLOCKS = []
B = BLOCKS.append

# =====================================================================
B(("h1", "Introduzione alla programmazione a oggetti"))
B(("sintesi",
   "La programmazione orientata agli oggetti (OOP) organizza il software intorno a "
   "oggetti che uniscono dati e operazioni. In C# una classe descrive la struttura e il "
   "comportamento di un tipo di oggetto; da una classe si creano una o più istanze. "
   "I tre pilastri sono incapsulamento, ereditarietà e polimorfismo."))

B(("p",
   "Nella programmazione procedurale un programma è una sequenza di funzioni che "
   "agiscono su strutture dati separate. Con la programmazione a oggetti, invece, i dati "
   "e le operazioni che li riguardano sono raccolti nella stessa entità: l’oggetto. "
   "Questo rende il codice più vicino al modo in cui descriviamo la realtà e più facile "
   "da modificare, estendere e riutilizzare."))

B(("h2", "Classe e istanza"))
B(("p",
   "La classe è il modello (il progetto), l’istanza è l’oggetto concreto creato da quel "
   "modello. La classe definisce i campi (lo stato), i metodi (il comportamento), le "
   "proprietà (l’accesso controllato allo stato) e i costruttori (l’inizializzazione)."))
B(("p",
   "Una classe può essere vista come un tipo di dato definito dal programmatore: dopo "
   "averla dichiarata, si possono creare variabili di quel tipo, passarle come parametri "
   "e raccoglierle in collezioni."))

B(("bullets", [
    "Incapsulamento: lo stato interno è protetto e accessibile solo tramite un’interfaccia controllata.",
    "Ereditarietà: una classe può derivare da un’altra e riutilizzarne il comportamento.",
    "Polimorfismo: uno stesso metodo può comportarsi in modo diverso a seconda dell’oggetto reale.",
    "Riutilizzo: classi e componenti possono essere riutilizzati in progetti diversi.",
    "Manutenibilità: le modifiche restano localizzate nella classe interessata.",
]))

B(("h2", "Terminologia essenziale"))
B(("table", (
    [
        ["Termine", "Significato"],
        ["Classe", "Modello che definisce campi, proprietà, metodi e costruttori."],
        ["Oggetto / istanza", "Valore concreto creato da una classe con l’operatore new."],
        ["Campo", "Variabile interna che rappresenta una parte dello stato dell’oggetto."],
        ["Proprietà", "Membro che espone un campo tramite get e set, con eventuali controlli."],
        ["Metodo", "Operazione che l’oggetto sa eseguire; può ricevere parametri e restituire un valore."],
        ["Costruttore", "Metodo speciale con il nome della classe, eseguito alla creazione dell’oggetto."],
        ["Ereditarietà", "Relazione per cui una classe deriva da un’altra (classe base e classe derivata)."],
        ["Polimorfismo", "Capacità di usare oggetti di tipi diversi attraverso lo stesso tipo di riferimento."],
        ["Interfaccia", "Contratto che elenca i membri che una classe si impegna a implementare."],
    ],
    [0.22, 0.78],
)))

B(("h2", "Un primo esempio: la classe Persona"))
B(("p",
   "Il primo progetto del corso introduce una classe con tre campi privati, tre proprietà "
   "pubbliche e un costruttore. Le proprietà sono usate anche nel costruttore, così i "
   "controlli definiti nel set vengono applicati fin dalla creazione dell’oggetto."))
B(("code", r'''public class Persona
{
    private string nome;
    private string cognome;
    private int eta;

    public string Nome
    {
        get => nome;
        set => nome = value;
    }

    public string Cognome
    {
        get => cognome;
        set => cognome = value;
    }

    public int Eta
    {
        get => eta;
        set
        {
            if (value > 0)
                eta = value;
        }
    }

    public Persona(string nome, string cognome, int eta)
    {
        Nome = nome;
        Cognome = cognome;
        Eta = eta;
    }
}'''))
B(("p",
   "La classe Persona non contiene un metodo Main: è un componente riutilizzabile. "
   "Il programma che la usa crea gli oggetti e ne richiama i membri:"))
B(("code", r'''Persona p = new Persona("Lorenzo", "Perassi", 17);
Console.WriteLine($"{p.Nome} {p.Cognome}, anni {p.Eta}");'''))

B(("note",
   "Una classe è un tipo: può essere dichiarata in un file qualsiasi e più classi possono "
   "convivere nello stesso file. In Visual Studio, per convenzione, ogni classe ha il "
   "proprio file .cs con lo stesso nome. Nei progetti Windows Forms la classe della Form "
   "è divisa tra il file del designer e il file di codice."))

# =====================================================================
B(("h1", "Classi, oggetti e metodi"))
B(("sintesi",
   "In C# una classe si dichiara con la parola chiave class. I membri hanno un "
   "qualificatore di visibilità e un tipo; gli oggetti si creano con new. I metodi "
   "possono essere sovraccaricati (overload), cioè avere più versioni con parametri "
   "diversi, e possono usare parametri out e ref per restituire più valori."))

B(("h2", "Dichiarare una classe"))
B(("p",
   "La dichiarazione contiene il nome della classe, i membri e, facoltativamente, il "
   "namespace che la contiene. Il qualificatore internal rende la classe visibile solo "
   "all’interno dell’assembly corrente; public la rende visibile anche all’esterno."))
B(("code", r'''using System;

namespace EsempioOOP
{
    internal class Prodotto
    {
        private string nome;
        private double prezzo;

        public string Nome => nome;

        public double Prezzo
        {
            get => prezzo;
            set
            {
                if (value < 0)
                    throw new ArgumentOutOfRangeException(nameof(value),
                        "Il prezzo non può essere negativo");
                prezzo = value;
            }
        }

        public Prodotto(string nome, double prezzo)
        {
            this.nome = nome;
            Prezzo = prezzo;
        }

        public void AggiornaPrezzo(double nuovoPrezzo)
        {
            Prezzo = nuovoPrezzo;
        }
    }
}'''))

B(("h2", "Creare e usare gli oggetti"))
B(("p",
   "L’operatore new alloca l’oggetto, esegue il costruttore e restituisce un riferimento. "
   "La variabile non contiene l’oggetto, ma il riferimento all’oggetto in memoria: se due "
   "variabili puntano allo stesso oggetto, una modifica è visibile anche tramite l’altra."))
B(("code", r'''Prodotto p1 = new Prodotto("Quaderno", 2.50);
Prodotto p2 = p1;              // stesso oggetto, non una copia

p2.AggiornaPrezzo(3.00);
Console.WriteLine(p1.Prezzo);  // 3,00

p1 = null;                     // il riferimento viene rimosso
// Console.WriteLine(p1.Prezzo);  // NullReferenceException'''))

B(("h2", "Metodi, parametri e valori di ritorno"))
B(("p",
   "Un metodo può restituire un valore (tipo diverso da void), non restituire nulla "
   "(void) oppure restituire più valori tramite parametri out. I parametri ref, invece, "
   "devono essere già inizializzati e possono essere modificati dal metodo."))
B(("code", r'''public class Carta
{
    private int valore;
    private string seme;

    public Carta(int valore, string seme)
    {
        this.valore = valore;
        this.seme = seme;
    }

    public void Lettura(out int valore, out string seme)
    {
        valore = this.valore;
        seme = this.seme;
    }
}

// uso
var carta = new Carta(7, "denari");
carta.Lettura(out int v, out string s);
Console.WriteLine($"{v} di {s}");'''))

B(("h2", "Overload dei metodi"))
B(("p",
   "Due o più metodi possono avere lo stesso nome se cambiano numero o tipo dei "
   "parametri. Il compilatore sceglie la versione corretta in base agli argomenti. Il "
   "tipo di ritorno da solo non basta a distinguere due overload."))
B(("code", r'''public class Calcolatore
{
    public int Somma(int a, int b) => a + b;

    public double Somma(double a, double b) => a + b;

    public int Somma(int a, int b, int c) => a + b + c;
}

public class Prodotto
{
    // overload con numero di parametri diverso
    public void AggiornaPrezzo(double prezzo)
    {
        Prezzo = prezzo;
    }

    public void AggiornaPrezzo(double prezzo, double sconto)
    {
        Prezzo = Prezzo - prezzo * sconto;
    }
}'''))

B(("h2", "Costruttori"))
B(("p",
   "Il costruttore ha lo stesso nome della classe e non specifica un tipo di ritorno. "
   "Serve a inizializzare lo stato dell’oggetto. Se non viene scritto alcun costruttore, "
   "il compilatore genera un costruttore pubblico senza parametri; se invece si scrive "
   "almeno un costruttore, quello senza parametri non viene più creato automaticamente."))
B(("p",
   "Un costruttore può richiamarne un altro della stessa classe con : this(...), oppure "
   "il costruttore della classe base con : base(...). La chiamata deve essere la prima "
   "istruzione, subito dopo la dichiarazione."))
B(("code", r'''public class Mostro
{
    public string nome;

    public Mostro() : this("Mostro")
    {
    }

    public Mostro(string nome)
    {
        this.nome = nome;
    }

    public void Rivela()
    {
        Console.WriteLine(nome);
    }
}

public class Mannaro : Mostro
{
    public Mannaro() : base()
    {
    }

    public Mannaro(string nome) : base(nome)
    {
    }
}'''))

B(("note",
   "Il costruttore non può restituire un valore e nella dichiarazione non si scrive void. "
   "È buona norma inizializzare tutti i campi nel costruttore più completo e delegare a "
   "esso gli altri costruttori."))

# =====================================================================
B(("h1", "Incapsulamento, campi e proprietà"))
B(("sintesi",
   "L’incapsulamento protegge lo stato interno: i campi sono privati e l’accesso avviene "
   "tramite proprietà e metodi pubblici. Le proprietà permettono di validare i valori, "
   "rendere un membro di sola lettura o calcolato e mantenere compatibilità nel tempo."))

B(("h2", "Qualificatori di visibilità"))
B(("table", (
    [
        ["Qualificatore", "Visibilità"],
        ["private", "Solo all’interno della classe. È il valore predefinito per i membri di una classe."],
        ["protected", "Nella classe e nelle classi derivate."],
        ["internal", "In tutto l’assembly corrente, ma non all’esterno."],
        ["protected internal", "Nell’assembly corrente oppure nelle classi derivate."],
        ["private protected", "Nelle classi derivate che si trovano nello stesso assembly."],
        ["public", "Ovunque il tipo sia visibile."],
    ],
    [0.24, 0.76],
)))

B(("h2", "Campi, const e readonly"))
B(("p",
   "Un campo è una variabile che appartiene all’oggetto (campo di istanza) o alla classe "
   "(campo statico). Un campo readonly può essere assegnato solo nella dichiarazione o "
   "nel costruttore; una costante const deve essere inizializzata nella dichiarazione ed "
   "è implicitamente statica."))
B(("code", r'''public class Cerchio
{
    private const double PiGreco = 3.14159265358979;
    private readonly double raggio;

    public Cerchio(double raggio)
    {
        if (raggio <= 0)
            throw new ArgumentException("Raggio non valido", nameof(raggio));
        this.raggio = raggio;
    }

    public double Area => PiGreco * raggio * raggio;
}'''))

B(("h2", "Proprietà complete, automatiche e calcolate"))
B(("p",
   "Una proprietà completa contiene i blocchi get e set; una proprietà automatica "
   "({ get; set; }) fa generare al compilatore un campo nascosto; una proprietà "
   "espressione (=>) restituisce un valore calcolato. Si può limitare la visibilità di "
   "un accessor, per esempio public string Nome { get; private set; }."))
B(("code", r'''public class Studente
{
    // proprietà automatiche con setter privato
    public string Matricola { get; }
    public string Nome { get; private set; }
    public string Cognome { get; private set; }

    // proprietà calcolata
    public string NomeCompleto => $"{Nome} {Cognome}";

    public Studente(string matricola, string nome, string cognome)
    {
        Matricola = matricola;
        Nome = nome;
        Cognome = cognome;
    }

    public void CambiaCognome(string nuovoCognome)
    {
        if (string.IsNullOrWhiteSpace(nuovoCognome))
            throw new ArgumentException("Cognome non valido");
        Cognome = nuovoCognome;
    }
}'''))

B(("h2", "Validazione nelle proprietà"))
B(("p",
   "Il blocco set può controllare il valore ricevuto e sollevare un’eccezione se non è "
   "valido. La parola chiave value rappresenta il valore assegnato dal chiamante."))
B(("code", r'''public double Prezzo
{
    get => prezzo;
    set
    {
        if (value < 0)
            throw new ArgumentOutOfRangeException(nameof(value),
                "Il prezzo non può essere negativo");

        prezzo = value;
    }
}'''))

B(("note",
   "Se un campo e un parametro hanno lo stesso nome, il parametro nasconde il campo. "
   "Per riferirsi al campo si usa this.nome. È preferibile dichiarare i campi private e "
   "usare le proprietà pubbliche, così i controlli restano centralizzati."))

# =====================================================================
B(("h1", "Membri statici e pattern Singleton"))
B(("sintesi",
   "I membri statici appartengono alla classe, non alle singole istanze: esistono una "
   "sola volta e sono condivisi da tutti gli oggetti. Sono utili per contatori, costanti, "
   "metodi di utilità e per implementare il pattern Singleton."))

B(("h2", "Campi e metodi statici"))
B(("p",
   "Un campo statico è condiviso da tutte le istanze. Un metodo statico non può accedere "
   "direttamente ai membri di istanza, perché non riceve implicitamente this. Si richiama "
   "tramite il nome della classe, non tramite un oggetto."))
B(("code", r'''public class Contatore
{
    private static int creati;

    public static int Creati => creati;

    public Contatore()
    {
        creati++;
    }

    public static void Azzera()
    {
        creati = 0;
    }
}

var a = new Contatore();
var b = new Contatore();
Console.WriteLine(Contatore.Creati);  // 2
Contatore.Azzera();'''))

B(("h2", "Classi statiche"))
B(("p",
   "Una classe dichiarata static non può essere istanziata e può contenere solo membri "
   "statici. È il caso della classe Math, che raccoglie funzioni matematiche."))
B(("code", r'''double radice = Math.Sqrt(81);
double potenza = Math.Pow(2, 10);
double massimo = Math.Max(3, 7);
const double pi = Math.PI;'''))

B(("h2", "Il pattern Singleton"))
B(("p",
   "Il Singleton garantisce che esista una sola istanza di una classe e fornisce un punto "
   "di accesso globale. È utile per risorse condivise come un logger o una configurazione. "
   "L’implementazione deve gestire l’accesso concorrente se il programma è multi-thread."))
B(("code", r'''public sealed class Logger
{
    private static readonly Lazy<Logger> istanza =
        new Lazy<Logger>(() => new Logger());

    public static Logger Istanza => istanza.Value;

    private Logger()
    {
    }

    public void Scrivi(string messaggio)
    {
        Console.WriteLine($"[LOG] {messaggio}");
    }
}

Logger.Istanza.Scrivi("Avvio applicazione");'''))

B(("note",
   "Il costruttore privato impedisce la creazione dall’esterno. Il modificatore sealed "
   "impedisce l’ereditarietà. Non abusare dei Singleton: lo stato globale rende più "
   "difficili i test e può nascondere dipendenze tra classi."))

# =====================================================================
B(("h1", "Ereditarietà"))
B(("sintesi",
   "L’ereditarietà permette di definire una classe derivata che riutilizza i membri di "
   "una classe base, aggiungendo o specializzando comportamento. In C# una classe può "
   "avere una sola classe base, ma può implementare più interfacce."))

B(("h2", "Sintassi e relazione tra classi"))
B(("p",
   "La classe derivata si dichiara con i due punti seguiti dal nome della classe base. "
   "I membri public e protected sono ereditati; i membri private no. Il costruttore della "
   "base viene richiamato con : base(...)."))
B(("code", r'''public class Uccello
{
    public virtual void Verso()
    {
        Console.WriteLine("cip cip");
    }
}

public class Corvo : Uccello
{
    public override void Verso()
    {
        Console.WriteLine("cra cra");
    }
}

Uccello u = new Corvo();
u.Verso();                 // cra cra (polimorfismo)'''))

B(("h2", "protected e catena di costruttori"))
B(("p",
   "I membri protected sono visibili nelle classi derivate. La classe derivata deve "
   "sempre invocare un costruttore della base: se non lo fa esplicitamente, il compilatore "
   "chiama quello senza parametri, che deve esistere."))
B(("code", r'''public class Data
{
    protected int giorno, mese, anno;

    public Data() : this(1, 1, 1900)
    {
    }

    public Data(int g, int m, int a)
    {
        giorno = g;
        mese = m;
        anno = a;
    }

    public virtual string ToString()
    {
        return $"{giorno}/{mese}/{anno}";
    }
}

public class DataOra : Data
{
    private int ore, minuti, secondi;

    public DataOra(int g, int m, int a, int o, int min, int s)
        : base(g, m, a)
    {
        ore = o;
        minuti = min;
        secondi = s;
    }

    public override string ToString()
    {
        return base.ToString() + $" {ore}:{minuti}:{secondi}";
    }
}'''))

B(("h2", "override e new"))
B(("p",
   "override sostituisce un metodo virtual della base e permette il polimorfismo. new "
   "nasconde un membro con lo stesso nome e va usato solo se consapevole: il metodo "
   "scelto dipende dal tipo della variabile, non dall’oggetto reale."))
B(("code", r'''public class Mostro
{
    public string nome = "Mostro";

    public void Rivela()
    {
        Console.WriteLine(nome);
    }
}

public class Mannaro : Mostro
{
    new public string nome = "Mannaro";

    new public void Rivela()
    {
        Console.WriteLine(nome + " / " + base.nome);
    }
}

Mostro m = new Mannaro();
m.Rivela();                // Mostro   (nascondimento con new)
Mannaro x = new Mannaro();
x.Rivela();                // Mannaro / Mostro'''))

B(("table", (
    [
        ["Aspetto", "override", "new"],
        ["Metodo della base", "Deve essere virtual, abstract o override", "Può essere qualsiasi metodo"],
        ["Legame", "Dinamico (in base all’oggetto reale)", "Statico (in base al tipo della variabile)"],
        ["Polimorfismo", "Sì", "No"],
        ["Uso tipico", "Specializzare un comportamento", "Nascondere intenzionalmente un membro"],
    ],
    [0.24, 0.38, 0.38],
)))

B(("h2", "is, as e conversioni"))
B(("p",
   "L’operatore is verifica se un oggetto è compatibile con un tipo; as esegue una "
   "conversione sicura e restituisce null se non è possibile. Il cast esplicito, invece, "
   "solleva InvalidCastException se il tipo non è compatibile."))
B(("code", r'''List<Veicolo> veicoli = new List<Veicolo>();
veicoli.Add(new Furgone("AB123CD", 80, 1200));
veicoli.Add(new Auto("EF456GH", 50));

int idonei = 0;
foreach (Veicolo v in veicoli)
{
    if (v is Furgone)
    {
        Furgone f = v as Furgone;
        if (f != null && f.VerificaCarico(800))
            idonei++;
    }
}

// forma più compatta (pattern matching)
if (v is Furgone furgone)
    idonei += furgone.VerificaCarico(800) ? 1 : 0;'''))

B(("note",
   "Upcast (da derivata a base) è sempre implicito e sicuro. Downcast (da base a derivata) "
   "richiede un controllo con is o as. Preferire is/as al cast diretto quando il tipo non "
   "è garantito. Il modificatore sealed impedisce ulteriori derivazioni."))

# =====================================================================
B(("h1", "Polimorfismo"))
B(("sintesi",
   "Il polimorfismo permette di trattare oggetti di classi diverse attraverso un tipo "
   "comune e di eseguire il metodo corretto in base all’oggetto reale. In C# si ottiene "
   "con metodi virtual/override oppure con interfacce."))

B(("h2", "Metodi virtuali e override"))
B(("p",
   "Un metodo virtual può essere ridefinito nelle classi derivate. La chiamata viene "
   "risolta a runtime in base al tipo effettivo dell’oggetto (late binding). Anche la "
   "classe base può fornire un’implementazione predefinita, richiamabile con base.Metodo()."))
B(("code", r'''public class Uccello
{
    public virtual void Verso()
    {
        Console.WriteLine("cip cip");
    }
}

public class Corvo : Uccello
{
    public override void Verso()
    {
        Console.WriteLine("cra cra");
    }
}

public class Oca : Uccello
{
    public override void Verso()
    {
        base.Verso();
        Console.WriteLine("qua qua");
    }
}

List<Uccello> stormo = new List<Uccello>
{
    new Uccello(), new Corvo(), new Oca()
};

foreach (Uccello u in stormo)
    u.Verso();'''))

B(("h2", "Overload e override: non confonderli"))
B(("table", (
    [
        ["", "Overload", "Override"],
        ["Dove", "Stessa classe (o classe derivata)", "Classe derivata"],
        ["Firma", "Nome uguale, parametri diversi", "Firma identica al metodo base"],
        ["Scelta", "A tempo di compilazione", "A tempo di esecuzione"],
        ["Parole chiave", "Nessuna (eventualmente params)", "virtual/abstract + override"],
    ],
    [0.16, 0.42, 0.42],
)))

B(("h2", "Polimorfismo e classi astratte"))
B(("p",
   "Quando la classe base non può fornire un’implementazione sensata, il metodo si "
   "dichiara abstract. La classe diventa abstract e non può essere istanziata; le classi "
   "derivate concrete devono implementare tutti i membri astratti. Questo è il ponte "
   "verso interfacce e classi astratte, trattate nella sezione successiva."))
B(("code", r'''public abstract class Forma
{
    public abstract double Area();

    public virtual string Descrivi()
    {
        return $"Area = {Area():F2}";
    }
}

public class Cerchio : Forma
{
    public double Raggio { get; set; }

    public override double Area() => Math.PI * Raggio * Raggio;
}

// Forma f = new Forma();  // errore: classe astratta
Forma f = new Cerchio { Raggio = 2 };
Console.WriteLine(f.Descrivi());'''))

# =====================================================================
B(("h1", "Classi astratte e interfacce"))
B(("sintesi",
   "Classi astratte e interfacce definiscono contratti. Una classe astratta può contenere "
   "stato e implementazioni parziali; un’interfaccia descrive solo i membri richiesti e "
   "consente l’implementazione multipla. Le interfacce sono la base della dependency "
   "injection e dei sistemi a plugin."))

B(("h2", "Classi astratte"))
B(("p",
   "Una classe astratta può avere campi, costruttori, metodi concreti e metodi astratti. "
   "Serve quando più classi condividono stato e comportamento, ma alcune operazioni "
   "dipendono dal tipo concreto."))
B(("code", r'''public abstract class Materiale
{
    public string Titolo { get; }
    public string Codice { get; }

    protected Materiale(string titolo)
    {
        Titolo = titolo;
        Codice = Guid.NewGuid().ToString("N").Substring(0, 8).ToUpper();
    }

    public virtual string Descrivi()
    {
        return $"{Codice} - {Titolo}";
    }

    public abstract string Tipo();
}

public class Libro : Materiale
{
    public string Autore { get; }

    public Libro(string titolo, string autore) : base(titolo)
    {
        Autore = autore;
    }

    public override string Descrivi()
    {
        return base.Descrivi() + $" - {Autore}";
    }

    public override string Tipo() => "Libro";
}'''))

B(("h2", "Interfacce"))
B(("p",
   "Un’interfaccia dichiara proprietà, metodi ed eventi senza implementarli (nel C# "
   "classico usato con .NET Framework). Una classe può implementare più interfacce e deve "
   "fornire tutti i membri richiesti. Il nome inizia per convenzione con I."))
B(("code", r'''public interface IPagamento
{
    void EffettuaPagamento(decimal importo);
}

public class CartaDiCredito : IPagamento
{
    public void EffettuaPagamento(decimal importo)
    {
        Console.WriteLine($"Pagamento con carta di € {importo:F2}");
    }
}

public class PayPal : IPagamento
{
    public void EffettuaPagamento(decimal importo)
    {
        Console.WriteLine($"Pagamento PayPal di € {importo:F2}");
    }
}

List<IPagamento> pagamenti = new List<IPagamento>
{
    new CartaDiCredito(), new PayPal()
};

foreach (IPagamento p in pagamenti)
    p.EffettuaPagamento(49.90m);'''))

B(("h2", "Più interfacce e implementazione esplicita"))
B(("p",
   "Una classe può implementare più contratti. Se due interfacce dichiarano un membro con "
   "la stessa firma ma significati diversi, si può ricorrere all’implementazione esplicita, "
   "accessibile solo tramite il riferimento all’interfaccia."))
B(("code", r'''public interface IStampa
{
    void Esegui();
}

public interface IEsporta
{
    void Esegui();
}

public class Documento : IStampa, IEsporta
{
    void IStampa.Esegui()
    {
        Console.WriteLine("Stampa del documento");
    }

    void IEsporta.Esegui()
    {
        Console.WriteLine("Esportazione del documento");
    }
}

Documento d = new Documento();
((IStampa)d).Esegui();
((IEsporta)d).Esegui();'''))

B(("h2", "Interfaccia o classe astratta?"))
B(("table", (
    [
        ["Criterio", "Classe astratta", "Interfaccia"],
        ["Stato (campi)", "Può avere campi di istanza", "Non può avere stato di istanza"],
        ["Costruttori", "Sì", "No"],
        ["Implementazione", "Parziale o completa", "Solo contratto (C# classico)"],
        ["Ereditarietà", "Una sola classe base", "Più interfacce"],
        ["Uso tipico", "Base comune con codice condiviso", "Capacità trasversali e dependency injection"],
    ],
    [0.22, 0.39, 0.39],
)))

B(("h2", "Dependency injection e flessibilità"))
B(("p",
   "Se una classe dipende da un’interfaccia invece che da una classe concreta, si può "
   "sostituire l’implementazione senza modificare il codice chiamante. Questo è il "
   "principio alla base della dependency injection: le dipendenze vengono passate "
   "dall’esterno, tipicamente tramite il costruttore."))
B(("code", r'''public interface INotifica
{
    void InviaNotifica(string messaggio, string destinatario);
    bool VerificaDisponibilita();
}

public class NotificaSMS : INotifica
{
    private int crediti = 100;

    public bool VerificaDisponibilita() => crediti > 0;

    public void InviaNotifica(string messaggio, string destinatario)
    {
        if (!VerificaDisponibilita())
            throw new InvalidOperationException("Crediti esauriti");

        crediti--;
        Console.WriteLine($"SMS a {destinatario}: {messaggio}");
    }
}

public class GestoreNotifiche
{
    private readonly INotifica canale;

    public GestoreNotifiche(INotifica canale)
    {
        this.canale = canale;
    }

    public void Invia(string messaggio, string destinatario)
    {
        if (canale.VerificaDisponibilita())
            canale.InviaNotifica(messaggio, destinatario);
        else
            Console.WriteLine("Canale non disponibile");
    }
}

var gestore = new GestoreNotifiche(new NotificaSMS());
gestore.Invia("Benvenuto", "3331234567");'''))

B(("h2", "Sistemi a plugin"))
B(("p",
   "Un’interfaccia minima permette di aggiungere funzionalità senza ricompilare il nucleo "
   "del programma. Ogni plugin implementa IPlugin e si presenta con nome, versione, "
   "descrizione ed esecuzione."))
B(("code", r'''public interface IPlugin
{
    string Nome { get; }
    string Versione { get; }
    string Descrizione { get; }
    void Esegui();
}

public class PluginCalcolatrice : IPlugin
{
    public string Nome => "Calcolatrice";
    public string Versione => "1.0.0";
    public string Descrizione => "Operazioni matematiche di base";

    public void Esegui()
    {
        Console.WriteLine($"{Nome} v{Versione}: {Descrizione}");
    }
}

List<IPlugin> plugin = new List<IPlugin> { new PluginCalcolatrice() };
foreach (IPlugin p in plugin)
    p.Esegui();'''))

B(("note",
   "Le interfacce del C# classico non possono contenere implementazioni. Le versioni più "
   "recenti del linguaggio permettono membri con corpo predefinito, ma .NET Framework 4.x "
   "non le supporta: per i progetti del corso dichiarare solo firme. Se una classe non "
   "implementa un membro richiesto, il progetto non compila."))

# =====================================================================
B(("h1", "Collezioni di oggetti"))
B(("sintesi",
   "Le collezioni generiche permettono di gestire gruppi di oggetti con controllo dei "
   "tipi. List<T> è la scelta predefinita per sequenze ordinate; Dictionary<K,V> serve "
   "quando occorre cercare rapidamente un valore tramite una chiave."))

B(("h2", "List<T>"))
B(("p",
   "List<T> è un array dinamico: cresce automaticamente, conserva l’ordine di inserimento "
   "e offre metodi come Add, Remove, Contains, Find, Sort e ForEach. L’accesso per indice "
   "è O(1); l’inserimento o la rimozione in mezzo sono O(n)."))
B(("code", r'''List<Libro> libri = new List<Libro>();
libri.Add(new Libro("I Promessi Sposi", "A. Manzoni"));
libri.Add(new Libro("Il nome della rosa", "U. Eco"));

foreach (Libro l in libri)
    Console.WriteLine(l.Descrivi());

Libro trovato = libri.Find(l => l.Autore == "U. Eco");
libri.Remove(trovato);
Console.WriteLine($"Totale: {libri.Count}");'''))

B(("h2", "Dictionary<K,V>"))
B(("p",
   "Dictionary<K,V> associa una chiave univoca a un valore. La ricerca per chiave è "
   "mediamente O(1). Se la chiave esiste già, Add solleva un’eccezione; l’indicizzatore, "
   "invece, sovrascrive il valore. TryGetValue evita l’eccezione quando la chiave manca."))
B(("code", r'''Dictionary<string, Studente> perMatricola =
    new Dictionary<string, Studente>();

perMatricola.Add("S001", new Studente("S001", "Lorenzo", "Perassi"));
perMatricola["S002"] = new Studente("S002", "Mario", "Rossi");

if (perMatricola.TryGetValue("S001", out Studente s))
    Console.WriteLine(s.NomeCompleto);

foreach (KeyValuePair<string, Studente> voce in perMatricola)
    Console.WriteLine($"{voce.Key}: {voce.Value.NomeCompleto}");'''))

B(("h2", "Scegliere la collezione"))
B(("table", (
    [
        ["Collezione", "Quando usarla", "Accesso"],
        ["T[] array", "Dimensione fissa nota", "Indice O(1)"],
        ["List<T>", "Sequenza ordinata che cambia dimensione", "Indice O(1), ricerca O(n)"],
        ["Dictionary<K,V>", "Ricerca veloce tramite chiave univoca", "Chiave O(1) medio"],
        ["Queue<T>", "Coda FIFO", "Testa/coda O(1)"],
        ["Stack<T>", "Pila LIFO", "Cima O(1)"],
    ],
    [0.22, 0.50, 0.28],
)))

B(("h2", "Collezioni e polimorfismo"))
B(("p",
   "Una List<Base> può contenere oggetti di classi derivate. Il metodo richiamato dipende "
   "dal tipo reale dell’oggetto se il metodo è virtual/override; per accedere ai membri "
   "specifici della derivata serve un controllo con is/as."))
B(("code", r'''List<Veicolo> parco = new List<Veicolo>
{
    new Auto("AB123CD", 50),
    new Furgone("EF456GH", 80, 1200),
    new Furgone("IL789MN", 90, 700)
};

double totale = 0;
int furgoniIdonei = 0;

foreach (Veicolo v in parco)
{
    totale += v.CalcolaCostoNoleggio(3);

    if (v is Furgone f && f.VerificaCarico(800))
        furgoniIdonei++;
}

Console.WriteLine($"Totale noleggi: {totale:F2}");
Console.WriteLine($"Furgoni idonei: {furgoniIdonei}");'''))

# =====================================================================
B(("h1", "Espressioni regolari in C#"))
B(("sintesi",
   "Un’espressione regolare (regex) è un criterio di testo usato per cercare, validare ed "
   "estrarre parti di stringhe. In .NET si usa la classe Regex del namespace "
   "System.Text.RegularExpressions. I metacaratteri descrivono classi di caratteri, "
   "quantità e posizioni; i gruppi permettono di catturare sottostringhe."))

B(("h2", "La classe Regex"))
B(("p",
   "I metodi principali sono IsMatch (verifica), Match (prima corrispondenza), Matches "
   "(tutte le corrispondenze), Replace (sostituzione) e Split (divisione). Le espressioni "
   "si scrivono preferibilmente come stringhe verbatim (@\"...\") per non duplicare i "
   "backslash."))
B(("code", r'''using System.Text.RegularExpressions;

string testo = "Contatti: mario.rossi@example.com e info@scuola.it";

// verifica
bool trovata = Regex.IsMatch(testo, @"[\w\.-]+@[\w\.-]+\.\w+");

// prima corrispondenza
Match m = Regex.Match(testo, @"[\w\.-]+@[\w\.-]+\.\w+");
Console.WriteLine(m.Value);            // mario.rossi@example.com

// tutte le corrispondenze
foreach (Match item in Regex.Matches(testo, @"[\w\.-]+@[\w\.-]+\.\w+"))
    Console.WriteLine(item.Value);

// sostituzione
string oscurato = Regex.Replace(testo, @"[\w\.-]+@[\w\.-]+\.\w+", "[email]");

// divisione
string[] parti = Regex.Split("uno, due; tre", @"[,;]\s*");'''))

B(("h2", "Anatomia di un pattern"))
B(("table", (
    [
        ["Elemento", "Esempio", "Significato"],
        ["Carattere letterale", "abc", "La sequenza esatta abc"],
        ["Classe di caratteri", "[abc]", "Uno tra a, b, c"],
        ["Classe negata", "[^abc]", "Un carattere diverso da a, b, c"],
        ["Intervallo", "[a-z]", "Una lettera minuscola"],
        ["Scorciatoia", r"\d  \w  \s", "Cifra, carattere di parola, spazio"],
        ["Punto", ".", "Qualsiasi carattere tranne newline"],
        ["Ancora", "^  $", "Inizio e fine della stringa (o riga con Multiline)"],
        ["Alternanza", "x|y", "x oppure y"],
        ["Quantificatore", "*  +  ?  {n}", "Zero o più, uno o più, zero o uno, esattamente n"],
        ["Gruppo", "(abc)", "Raggruppa e cattura la sottostringa"],
        ["Gruppo non catturante", "(?:abc)", "Raggruppa senza catturare"],
        ["Backreference", r"\1", "Ripete il contenuto del primo gruppo"],
    ],
    [0.24, 0.22, 0.54],
)))

B(("h2", "Quantificatori e modalità"))
B(("p",
   "I quantificatori greedy cercano la corrispondenza più lunga possibile; aggiungendo ? "
   "diventano lazy e si fermano alla più corta. Il punto non attraversa il newline, a meno "
   "di usare RegexOptions.Singleline. La modalità Multiline fa sì che ^ e $ corrispondano "
   "all’inizio e alla fine di ogni riga."))
B(("code", r'''// greedy: cattura tutto fino all'ultima chiusura
Match g = Regex.Match("<b>ciao</b> <i>mondo</i>", "<.*>");

// lazy: cattura solo il primo tag
Match l = Regex.Match("<b>ciao</b> <i>mondo</i>", "<.*?>");

// opzioni
Regex r = new Regex(@"^[\w\.-]+@[\w\.-]+\.\w+$",
                    RegexOptions.IgnoreCase | RegexOptions.Compiled);'''))

B(("h2", "Gruppi e valori estratti"))
B(("p",
   "Le parentesi creano gruppi numerati; i gruppi con nome si dichiarano con (?<nome>...). "
   "I valori catturati si leggono da Groups. Questo è utile per estrarre parti di una "
   "stringa strutturata, come una data o un codice."))
B(("code", r'''string input = "Data di nascita: 18/04/2008";
string pattern = @"(?<giorno>\d{2})/(?<mese>\d{2})/(?<anno>\d{4})";

Match m = Regex.Match(input, pattern);
if (m.Success)
{
    string giorno = m.Groups["giorno"].Value;
    string mese = m.Groups["mese"].Value;
    string anno = m.Groups["anno"].Value;
    Console.WriteLine($"{anno}-{mese}-{giorno}");
}'''))

B(("h2", "Esempi di validazione"))
B(("table", (
    [
        ["Caso", "Pattern (semplificato)"],
        ["Email", r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"],
        ["Codice fiscale", r"^[A-Z]{6}\d{2}[A-EHLMPRST]\d{2}[A-Z]\d{3}[A-Z]$"],
        ["Targa italiana", r"^[A-Z]{2}\d{3}[A-Z]{2}$"],
        ["Data gg/mm/aaaa", r"^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}$"],
        ["Numero di telefono", r"^\+?\d{9,15}$"],
        ["Password robusta", r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$"],
        ["URL http/https", r"^https?://[^\s]+$"],
        ["Solo lettere e spazi", r"^[A-Za-zÀ-ù\s]+$"],
    ],
    [0.30, 0.70],
)))

B(("code", r'''public static bool EmailValida(string email)
{
    return Regex.IsMatch(email,
        @"^[\w\.-]+@[\w\.-]+\.\w{2,}$",
        RegexOptions.IgnoreCase);
}

public static bool TargaValida(string targa)
{
    return Regex.IsMatch(targa, @"^[A-Z]{2}\d{3}[A-Z]{2}$");
}

// sostituzione con gruppi: da aaaa-mm-gg a gg/mm/aaaa
string iso = "2026-12-13";
string italiana = Regex.Replace(iso, @"(\d{4})-(\d{2})-(\d{2})", "$3/$2/$1");'''))

B(("note",
   "Le regex vanno usate con giudizio: per validazioni molto complesse (codice fiscale "
   "reale, IBAN) servono controlli aggiuntivi. Attenzione ai pattern che possono causare "
   "catastrophic backtracking: meglio essere specifici e, se necessario, impostare un "
   "timeout nel costruttore di Regex. Con le stringhe verbatim i backslash non si "
   "raddoppiano; nelle stringhe normali invece sì (@\"\\d\" equivale a \"\\\\d\")."))

# =====================================================================
B(("h1", "Date e orario"))
B(("sintesi",
   "DateTime rappresenta un istante con data e ora; TimeSpan rappresenta un intervallo di "
   "tempo. .NET offre proprietà per leggere i componenti, metodi per sommare o sottrarre "
   "giorni, formattazione personalizzata e conversione da stringa con Parse e TryParse."))

B(("h2", "DateTime"))
B(("p",
   "DateTime è una struttura (tipo valore) con proprietà come Year, Month, Day, Hour, "
   "Minute, Second, DayOfWeek e DayOfYear. Now restituisce data e ora locali, Today solo "
   "la data, UtcNow l’ora UTC."))
B(("code", r'''DateTime adesso = DateTime.Now;
DateTime oggi = DateTime.Today;
DateTime natale = new DateTime(2026, 12, 25, 0, 0, 0);

Console.WriteLine(adesso.Year);
Console.WriteLine(adesso.ToString("dd/MM/yyyy"));
Console.WriteLine(adesso.DayOfWeek);

DateTime domani = oggi.AddDays(1);
DateTime traUnOra = adesso.AddHours(1);
int giorni = (natale - oggi).Days;'''))

B(("h2", "Formattazione"))
B(("table", (
    [
        ["Formato", "Esempio di output", "Significato"],
        ["d", "13/12/2026", "Data breve"],
        ["D", "domenica 13 dicembre 2026", "Data estesa"],
        ["t", "14:30", "Ora breve"],
        ["T", "14:30:45", "Ora estesa"],
        ["g", "13/12/2026 14:30", "Data e ora brevi"],
        ["dd/MM/yyyy", "13/12/2026", "Formato personalizzato"],
        ["yyyy-MM-dd HH:mm:ss", "2026-12-13 14:30:45", "Formato tecnico / ISO"],
        ["HH:mm", "14:30", "Ora e minuti (24h)"],
    ],
    [0.30, 0.38, 0.32],
)))

B(("h2", "Parse e TryParse"))
B(("p",
   "Parse converte una stringa in DateTime e solleva un’eccezione se il formato non è "
   "valido. TryParse restituisce false senza eccezioni ed è preferibile quando il dato "
   "proviene dall’utente. La cultura corrente influenza l’interpretazione di date e "
   "numeri."))
B(("code", r'''string input = "13/12/2026";

if (DateTime.TryParse(input, out DateTime data))
    Console.WriteLine(data.ToString("yyyy-MM-dd"));
else
    Console.WriteLine("Data non valida");

// con cultura specifica
var cultura = new System.Globalization.CultureInfo("it-IT");
DateTime d = DateTime.ParseExact("13/12/2026", "dd/MM/yyyy", cultura);'''))

B(("h2", "TimeSpan"))
B(("p",
   "La differenza tra due DateTime è un TimeSpan, che espone Days, Hours, Minutes, "
   "TotalSeconds e così via. Un TimeSpan può anche essere costruito direttamente."))
B(("code", r'''DateTime inizio = new DateTime(2026, 12, 13, 9, 0, 0);
DateTime fine = new DateTime(2026, 12, 13, 12, 30, 0);

TimeSpan durata = fine - inizio;
Console.WriteLine(durata);                    // 03:30:00
Console.WriteLine(durata.TotalMinutes);       // 210

TimeSpan pausa = TimeSpan.FromMinutes(15);
DateTime ripresa = fine + pausa;'''))

B(("h2", "Le classi Data e DataOra del corso"))
B(("p",
   "L’esercizio Data/DataOra riproduce una piccola classe di gestione della data per "
   "comprendere incapsulamento ed ereditarietà. Data contiene giorno, mese, anno, "
   "costruttori, Bisestile, Domani, Ieri e ToString; DataOra estende Data aggiungendo ore, "
   "minuti e secondi e riusa i metodi della base."))
B(("code", r'''public class Data
{
    protected int giorno, mese, anno;

    public Data() : this(1, 1, 1900) { }

    public Data(int g, int m, int a)
    {
        giorno = g; mese = m; anno = a;
    }

    public virtual bool Bisestile()
    {
        return anno % 400 == 0 || (anno % 4 == 0 && anno % 100 != 0);
    }

    public virtual void Domani()
    {
        giorno++;
        int giorniMese = DateTime.DaysInMonth(anno, mese);
        if (giorno > giorniMese)
        {
            giorno = 1;
            if (++mese > 12) { mese = 1; anno++; }
        }
    }

    public virtual string ToString() => $"{giorno}/{mese}/{anno}";
}

public class DataOra : Data
{
    private int ore, minuti, secondi;

    public DataOra(int g, int m, int a, int o, int min, int s)
        : base(g, m, a)
    {
        ore = o; minuti = min; secondi = s;
    }

    public override string ToString()
    {
        return base.ToString() + $" {ore}:{minuti}:{secondi}";
    }
}'''))

B(("note",
   "In .NET la struttura DateTime è immutabile: AddDays restituisce un nuovo valore e non "
   "modifica l’istanza originale. Questo evita effetti collaterali indesiderati. Per "
   "confrontare due date usare gli operatori <, >, == oppure DateTime.Compare."))

# =====================================================================
B(("h1", "Pattern e principi di progettazione"))
B(("sintesi",
   "I pattern sono soluzioni ricorrenti a problemi di progettazione. Nel percorso sono "
   "comparse factory, Singleton e dependency injection, insieme al principio di separare "
   "le interfacce dalle implementazioni e di preferire la composizione all’ereditarietà "
   "quando la relazione non è una vera specializzazione."))

B(("h2", "Factory Method"))
B(("p",
   "Un metodo factory incapsula la creazione degli oggetti: il chiamante indica cosa gli "
   "serve e riceve un’istanza già configurata, senza conoscere la classe concreta. Questo "
   "riduce l’accoppiamento e permette di cambiare la gerarchia in un solo punto."))
B(("code", r'''public interface IPagamento
{
    void EffettuaPagamento(decimal importo);
}

public static class PagamentoFactory
{
    public static IPagamento Crea(string metodo)
    {
        switch (metodo.ToLowerInvariant())
        {
            case "carta":   return new CartaDiCredito();
            case "paypal":  return new PayPal();
            case "bonifico": return new BonificoBancario();
            default:
                throw new ArgumentException("Metodo non supportato");
        }
    }
}

IPagamento p = PagamentoFactory.Crea("paypal");
p.EffettuaPagamento(19.90m);'''))

B(("h2", "Principi guida"))
B(("bullets", [
    "Programmare verso un’interfaccia, non verso un’implementazione.",
    "Una classe dovrebbe avere una sola responsabilità principale.",
    "Preferire la composizione all’ereditarietà se il rapporto non è un vero “è un”.",
    "Le dipendenze esterne (file, database, rete) vanno isolate dietro un’interfaccia.",
    "Validare gli input ai confini del sistema e lanciare eccezioni specifiche.",
    "Evitare lo stato globale non necessario: rende i test e la manutenzione più difficili.",
    "Scrivere metodi brevi con nomi che descrivono l’intenzione.",
]))

B(("h2", "Ereditarietà e composizione"))
B(("table", (
    [
        ["Relazione", "Esempio", "Modello"],
        ["È un", "Corvo è un Uccello", "Ereditarietà"],
        ["Ha un", "GestoreNotifiche ha un INotifica", "Composizione / dependency injection"],
        ["Usa un", "Documento usa IStampa", "Dipendenza su interfaccia"],
    ],
    [0.22, 0.44, 0.34],
)))

# =====================================================================
B(("h1", "Esempi applicativi del corso"))
B(("sintesi",
   "I progetti del repository applicano gli argomenti a contesti diversi: biblioteca, zoo, "
   "gioco di ruolo, carte, abbigliamento, pagamenti, notifiche, plugin e domotica. Per "
   "ogni esempio sono indicati il modello e i concetti principali, con un estratto del "
   "codice."))

B(("h2", "Biblioteca: Materiale, Libro e Rivista"))
B(("p",
   "La classe astratta Materiale raccoglie titolo, codice generato e il metodo virtuale "
   "Descrivi; Libro e Rivista aggiungono proprietà specifiche e sovrascrivono il "
   "comportamento. L’esercizio introduce anche le liste di materiali e il conteggio per "
   "tipo."))
B(("code", r'''public abstract class Materiale
{
    public string Titolo { get; }
    public string Codice { get; }

    protected Materiale(string titolo)
    {
        Titolo = titolo;
        Codice = Guid.NewGuid().ToString("N").Substring(0, 8).ToUpper();
    }

    public virtual string Descrivi() => $"{Codice} - {Titolo}";
}

public class Rivista : Materiale
{
    public int Numero { get; }

    public Rivista(string titolo, int numero) : base(titolo)
    {
        Numero = numero;
    }

    public override string Descrivi() => base.Descrivi() + $" n. {Numero}";
}'''))

B(("h2", "Zoo: Uccello, Corvo e Oca"))
B(("p",
   "È l’esempio classico del polimorfismo: una lista di Uccello contiene sottoclassi che "
   "ridefiniscono Verso. Il metodo chiamato dipende dal tipo reale dell’oggetto, non dal "
   "tipo della variabile."))

B(("h2", "GDR: Mostro e Mannaro"))
B(("p",
   "Mostro e Mannaro mostrano la differenza tra override e new: con new il metodo scelto "
   "dipende dal tipo statico della variabile, mentre con override dipende dall’istanza. "
   "L’esempio è utile per capire il late binding."))

B(("h2", "Scopa: Carta, Mazzo, Mano e Giocatore"))
B(("p",
   "Il progetto Scopa modella le carte con valore e seme, il mazzo come collezione, la "
   "mano del giocatore e le operazioni di gioco. È un buon esercizio di composizione: il "
   "Mazzo contiene Carte, il Giocatore possiede una Mano."))
B(("code", r'''public class Carta
{
    private int valore;
    private string seme;

    public Carta(int valore, string seme)
    {
        this.valore = valore;
        this.seme = seme;
    }

    public void Lettura(out int valore, out string seme)
    {
        valore = this.valore;
        seme = this.seme;
    }
}

public class Mano
{
    private List<Carta> carte = new List<Carta>();

    public void Aggiungi(Carta c) => carte.Add(c);
    public int NumeroCarte => carte.Count;
}'''))

B(("h2", "Abbigliamento: Indumenti e derivati"))
B(("p",
   "La gerarchia Indumenti comprende Borse, Giacche, Pantaloni e Scarpe. La classe base "
   "definisce i dati comuni (marca, prezzo, colore, materiale, genere) e le derivate "
   "aggiungono taglia, stagione e caratteristiche specifiche. L’esercizio affronta anche "
   "la validazione e la formattazione dell’output."))

B(("h2", "Pagamenti: IPagamento"))
B(("p",
   "CartaDiCredito, PayPal e BonificoBancario implementano la stessa interfaccia e "
   "forniscono messaggi diversi. Il codice chiamante può usare List<IPagamento> e invocare "
   "EffettuaPagamento senza conoscere i tipi concreti."))

B(("h2", "Notifiche: INotifica e GestioneNotifiche"))
B(("p",
   "Ogni canale (email, SMS, push) implementa InviaNotifica e VerificaDisponibilita. La "
   "classe GestioneNotifiche dipende dall’interfaccia, non dai singoli canali: è "
   "dependency injection applicata a un caso reale."))

B(("h2", "Plugin: IPlugin"))
B(("p",
   "Il sistema a plugin definisce un contratto minimo (nome, versione, descrizione, "
   "Esegui). Le implementazioni possono essere aggiunte senza modificare il codice che le "
   "esegue, a patto che rispettino l’interfaccia."))

B(("h2", "Domotica: IDispositivoSmart"))
B(("p",
   "La verifica sulla domotica combina interfacce, ereditarietà e composizione: "
   "Elettrodomestico implementa IDispositivoSmart, LampadinaDimmerabile estende "
   "Elettrodomestico aggiungendo l’intensità, SensoreAllarme implementa la stessa "
   "interfaccia e CentralinaDomotica raccoglie i dispositivi e calcola il consumo totale."))
B(("code", r'''public interface IDispositivoSmart
{
    string Nome { get; }
    void Accendi();
    void Spegni();
    double ConsumoAttualeWatt();
}

public class LampadinaDimmerabile : Elettrodomestico
{
    private int intensitaPercentuale;

    public LampadinaDimmerabile(string nome, double potenza)
        : base(nome, potenza)
    {
        intensitaPercentuale = 100;
    }

    public void ImpostaIntensita(int perc)
    {
        if (perc >= 0 && perc <= 100)
            intensitaPercentuale = perc;
    }

    public override double ConsumoAttualeWatt()
    {
        return acceso
            ? potenzaNominale * (intensitaPercentuale / 100.0)
            : 0;
    }
}'''))

# =====================================================================
B(("h1", "Esercizi e verifiche"))
B(("sintesi",
   "Gli esercizi del modulo consolidano interfacce, polimorfismo e progettazione. Le "
   "tracce seguono la progressione del corso: dai pagamenti ai plugin, fino alle verifiche "
   "su conto corrente, noleggio veicoli e domotica. Le soluzioni complete sono nei "
   "progetti del repository."))

B(("h2", "Esercizi sulle interfacce"))
B(("table", (
    [
        ["Esercizio", "Contratto", "Obiettivo"],
        ["1. Sistema di pagamenti", "IPagamento.EffettuaPagamento(decimal)", "Tre implementazioni con messaggi diversi"],
        ["2. Forme geometriche", "IFormaGeometrica con Area, Perimetro, Disegna", "Polimorfismo e somma delle aree"],
        ["3. Sistema di notifiche", "INotifica con invio e disponibilità", "Dependency injection nei canali"],
        ["4. Plugin system", "IPlugin con Nome, Versione, Descrizione, Esegui", "Estensibilità senza modificare il nucleo"],
    ],
    [0.24, 0.42, 0.34],
)))

B(("h2", "Traccia: conto corrente"))
B(("p",
   "La verifica 1 richiede una classe ContoCorrente con intestatario e saldo, costruttori "
   "sovraccaricati, deposito e prelievo con esito booleano, trasferimento tra due conti e "
   "lettura dei dati tramite parametri out. La classe Program crea due conti, esegue "
   "operazioni e stampa il risultato."))
B(("bullets", [
    "Deposita(importo) restituisce true solo se l’importo è positivo.",
    "Preleva(importo) restituisce true se c’è saldo sufficiente e aggiorna il saldo.",
    "Trasferisci è statico e usa Preleva/Deposita per mantenere i controlli.",
    "OttieniDati usa parametri out per restituire intestatario e saldo.",
]))

B(("h2", "Traccia: noleggio veicoli"))
B(("p",
   "La verifica 2 richiede una classe base Veicolo con targa e tariffa giornaliera, un "
   "metodo CalcolaCostoNoleggio e una classe Furgone che aggiunge la capacità di carico, "
   "verifica se può trasportare un certo peso e applica un supplemento ai furgoni oltre "
   "1.000 kg. Program conta i furgoni idonei in una lista di veicoli."))
B(("bullets", [
    "Veicolo espone tariffaBaseGiornaliera e il calcolo base tariffa × giorni.",
    "Furgone usa base.CalcolaCostoNoleggio e aggiunge 15 euro al giorno se la capacità supera 1.000 kg.",
    "VerificaCarico(peso) restituisce true se il peso rientra nella capacità.",
    "Il conteggio usa is/as o pattern matching per distinguere i furgoni dagli altri veicoli.",
]))

B(("h2", "Traccia: domotica"))
B(("p",
   "La verifica 3 chiede un’interfaccia IDispositivoSmart, una classe Elettrodomestico con "
   "nome, potenza e stato di accensione, una LampadinaDimmerabile con intensità "
   "percentuale e un SensoreAllarme. La CentralinaDomotica gestisce un elenco di "
   "dispositivi e calcola il consumo totale."))
B(("bullets", [
    "Accendi e Spegni modificano lo stato; ConsumoAttualeWatt restituisce 0 se il dispositivo è spento.",
    "La lampadina calcola il consumo in proporzione all’intensità impostata.",
    "La centralina somma i consumi di tutti i dispositivi della collezione.",
    "La progettazione parte dall’interfaccia, così la centralina non dipende dai tipi concreti.",
]))

# =====================================================================
B(("h1", "Buone pratiche e checklist"))
B(("sintesi",
   "Un progetto OOP è più leggibile quando i nomi sono chiari, le responsabilità sono "
   "separate e le dipendenze sono esplicite. Questa checklist riassume le verifiche da "
   "fare prima di consegnare un esercizio o un progetto."))

B(("h2", "Convenzioni di codice"))
B(("bullets", [
    "Classi, proprietà e metodi in PascalCase; campi privati in camelCase (oppure _camelCase).",
    "Interfacce con prefisso I (IPagamento, INotifica).",
    "Nomi dei metodi che descrivono l’azione (CalcolaArea, VerificaCarico).",
    "Evitare abbreviazioni oscure e commenti che ripetono il codice.",
    "Un file per classe, con namespace coerente con la cartella.",
]))

B(("h2", "Controlli prima della consegna"))
B(("table", (
    [
        ["Controllo", "Domanda"],
        ["Visibilità", "I campi sono private? Le proprietà hanno i controlli necessari?"],
        ["Costruttori", "Lo stato è inizializzato? La catena this/base è corretta?"],
        ["Ereditarietà", "La relazione è davvero “è un”? I metodi sono virtual/override dove serve?"],
        ["Interfacce", "Tutti i membri sono implementati? Le dipendenze sono su interfacce?"],
        ["Collezioni", "La struttura scelta è adatta all’accesso richiesto?"],
        ["Validazione", "Gli input esterni sono verificati? Le eccezioni sono specifiche?"],
        ["Formattazione", "L’output è leggibile (valuta, date, allineamenti)?"],
        ["Compilazione", "Il progetto compila senza warning? I file sono inclusi nel .csproj?"],
    ],
    [0.26, 0.74],
)))

B(("note",
   "Nei progetti Visual Studio controllare che i nuovi file .cs siano inclusi nel "
   ".csproj: un file presente nella cartella ma non nel progetto non viene compilato. "
   "Evitare di committare cartelle bin, obj e .vs: contengono artefatti di build e "
   "impostazioni locali."))

# =====================================================================
B(("h1", "Appendice A - Modificatori e parole chiave"))
B(("table", (
    [
        ["Modificatore", "Dove si usa", "Effetto"],
        ["public", "Tipi e membri", "Visibile ovunque"],
        ["private", "Membri", "Visibile solo nella classe"],
        ["protected", "Membri", "Visibile nella classe e nelle derivate"],
        ["internal", "Tipi e membri", "Visibile nell’assembly corrente"],
        ["static", "Membri e classi", "Appartiene alla classe, non all’istanza"],
        ["readonly", "Campi", "Assegnabile solo in dichiarazione o costruttore"],
        ["const", "Campi", "Costante di compilazione, implicitamente statica"],
        ["virtual", "Metodi e proprietà", "Può essere ridefinito con override"],
        ["override", "Metodi e proprietà", "Sostituisce un membro virtual della base"],
        ["abstract", "Classi e membri", "Nessuna implementazione; obbliga le derivate"],
        ["sealed", "Classi e override", "Impedisce ereditarietà o ulteriori override"],
        ["new", "Membri", "Nasconde un membro della base"],
        ["partial", "Classi", "Divide la definizione su più file"],
    ],
    [0.20, 0.30, 0.50],
)))

B(("h1", "Appendice B - Riferimento rapido regex"))
B(("table", (
    [
        ["Pattern", "Corrisponde a"],
        [r"\d", "Una cifra (0-9)"],
        [r"\D", "Un carattere diverso da una cifra"],
        [r"\w", "Lettera, cifra o underscore"],
        [r"\W", "Carattere diverso da \\w"],
        [r"\s", "Spazio, tab, newline"],
        [r"\S", "Carattere diverso da \\s"],
        ["^", "Inizio stringa/riga"],
        ["$", "Fine stringa/riga"],
        ["*", "Zero o più ripetizioni"],
        ["+", "Una o più ripetizioni"],
        ["?", "Zero o una ripetizione (o lazy se dopo un quantificatore)"],
        ["{n}", "Esattamente n ripetizioni"],
        ["{n,m}", "Da n a m ripetizioni"],
        ["[...]", "Classe di caratteri"],
        ["[^...]", "Classe negata"],
        ["(...)", "Gruppo catturante"],
        ["(?:...)", "Gruppo non catturante"],
        ["(?<nome>...)", "Gruppo con nome"],
        [r"\1", "Backreference al gruppo 1"],
        ["x|y", "Alternanza"],
    ],
    [0.30, 0.70],
)))

B(("p",
   "Riferimenti utili in .NET: Regex.IsMatch per una verifica booleana, Regex.Match per la "
   "prima occorrenza, Regex.Matches per tutte, Regex.Replace per sostituire, Regex.Split "
   "per dividere. Le opzioni più comuni sono IgnoreCase, Multiline, Singleline, Compiled e "
   "CultureInvariant."))
