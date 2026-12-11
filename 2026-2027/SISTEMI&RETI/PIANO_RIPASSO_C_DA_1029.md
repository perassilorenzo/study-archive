# Guida C per la verifica: puntatori, indirizzi e istanze dinamiche

Questa guida concentra il ripasso sui puntatori e sulla dinamica della memoria, usando gli esercizi da `1029` in poi come riferimento.

L'obiettivo è riconoscere cosa è un valore, cosa è un indirizzo, dove si trova un dato e chi deve liberarlo.

---

## Parte 1: come leggere la traccia

Prima di scrivere C, sottolinea sulla traccia:

1. **Dati da inserire**.
2. **Dati da salvare**.
3. **Dati da visualizzare**.
4. **Dati da ricercare**.
5. **Dati da modificare**.
6. **Controlli richiesti**.
7. **Numero massimo di elementi**.
8. **Nome dei file**.

Poi classifica l'esercizio.

| Cosa contiene la traccia | Metodo da usare |
|---|---|
| Vettore di numeri | array + indici |
| Modifica di una variabile in una funzione | puntatore |
| Stringa da copiare o trasformare | `strlen`, `malloc`, `'\0'` |
| Una tabella con più caratteristiche | vettori paralleli o strutture |
| Due tabelle collegate da un codice | ricerca lineare con indice |
| Lettura/salvataggio dati | `FILE *`, `fopen`, `fscanf`, `fprintf` |
| Inserimento da tastiera e menu | `scanf` e `switch` |
| Mesi o elementi di una lista | array di puntatori `char **` |
| Espressione `numero-operatore-numero` | sottostringhe e conversione |

Gli esercizi da cui deriva questa guida sono:

- [biblioteca](1029/main1.c);
- [pazienti e visite](1029/main2.c);
- [vettori con puntatori](1105/main.c);
- [allocazione dinamica](1112/main.c);
- [copie dinamiche](1112_3/main.c);
- [vettori dinamici](1112_4/main.c);
- [parsing](1119/Esercizio11/main.c);
- [array di stringhe](Esercizio14/main.c);
- [menu e gestione file](verifiche/Perassi/Perassi/main.c).

---

## Parte 2: strutture principali del C

### 2.0 Istanza statica e istanza dinamica

Una **istanza statica** è una variabile o un array creato dal programma senza `malloc`.

```c
int numero = 10;
char testo[50];
int dati[100];
```

Lo spazio:

- è deciso dal tipo e, negli array, dalla dimensione;
- esiste finché dura la variabile;
- può essere modificato direttamente;
- può essere assegnato a una funzione tramite indirizzo.

Una **istanza dinamica** è un'area creata durante l'esecuzione nello heap.

```c
int *p = malloc(sizeof(int));

if (p == NULL)
    return 1;

*p = 10;
printf("%d", *p);
free(p);
p = NULL;
```

Qui sono create due cose:

1. `p`, che è una variabile puntatore alla memoria statica/stack;
2. `*p`, cioè un `int` creato dinamicamente nello heap.

### 2.1 Array

Un array memorizza elementi dello stesso tipo.

```c
int valori[100];
char nomi[100][50];
```

Per accedere a un elemento:

```c
valori[0] = 10;
printf("%d", valori[0]);
```

Gli indici partono da zero. L'ultimo elemento valido di `valori[100]` è `valori[99]`.

#### Uso in una funzione

```c
void stampaArray(int dati[], int numero)
{
    for (int i = 0; i < numero; i++)
        printf("%d ", dati[i]);
}
```

La dimensione va passata separatamente, perché dentro la funzione `sizeof(dati)` non restituisce la dimensione completa dell'array.

#### Quando usare vettori paralleli

Negli esercizi biblioteca e pazienti, ogni record è distribuito su più array.

```c
int codici[100];
char titoli[100][100];
char autori[100][100];
int pagine[100];
```

L'indice identifica lo stesso record in tutti gli array:

```c
codici[i] = 10;
strcpy(titoli[i], "1984");
pagine[i] = 328;
```

Questa soluzione è utile quando si conoscono tutti i campi e il numero massimo.

Esempi di riferimento:

- [main1.c](1029/main1.c): libri, generi e prestiti;
- [main2.c](1029/main2.c): pazienti e visite.

---

### 2.2 Funzioni

La struttura di una funzione è:

```c
tipo_restituito nome(tipo parametro1, tipo parametro2)
{
    // istruzioni
    return valore;
}
```

Esempio:

```c
int somma(int a, int b)
{
    return a + b;
}

int risultato = somma(10, 5);
```

Funzioni che eseguono operazioni senza restituire valore:

```c
void visualizzaMenu(void)
{
    printf("1) Inserimento\n");
    printf("2) Ricerca\n");
}
```

Quando una funzione deve cercare un elemento, può restituire:

- l'indice trovato;
- `-1` se l'elemento non esiste.

```c
int cercaCodice(int codici[], int numero, int codice)
{
    for (int i = 0; i < numero; i++)
        if (codici[i] == codice)
            return i;

    return -1;
}
```

L'indice permette poi di leggere o modificare tutti i dati collegati a quel record.

```c
int posizione = cercaCodice(codici, numero, codiceRicerca);

if (posizione >= 0)
    printf("%s", nomi[posizione]);
else
    printf("Elemento inesistente");
```

---

### 2.3 Puntatori

Una variabile contiene un valore.
Un puntatore contiene un indirizzo.

```c
int numero = 10;
int *p = &numero;
```

| Espressione | Significato |
|---|---|
| `numero` | valore della variabile |
| `&numero` | indirizzo della variabile |
| `p` | indirizzo contenuto nel puntatore |
| `*p` | valore presente all'indirizzo |

Esempio:

```c
*p = 25;
printf("%d", numero); // 25
```

#### Quando passare un puntatore

Si passa `&variabile` quando una funzione deve modificare il valore della variabile.

```c
void quadrato(int *valore)
{
    *valore = (*valore) * (*valore);
}

int main(void)
{
    int numero = 5;
    quadrato(&numero);
    printf("%d", numero);
    return 0;
}
```

Negli esercizi puntatori:

- [1105_2/main.c](1105_2/main.c): quadrato di un numero;
- [1105_3/main.c](1105_3/main.c): modifica di numeratore e denominatore;
- [1105/main.c](1105/main.c): caricamento e visualizzazione di un vettore.

#### Puntatore e array

Il nome di un array può essere usato come puntatore al primo elemento.

```c
int dati[5];
int *p = dati;
```

La funzione può accedere agli elementi in due modi equivalenti:

```c
dati[i]
*(p + i)
```

#### Passaggio di un puntatore a un puntatore

Usare `char **` o `int **` quando una funzione deve modificare il puntatore ricevuto.

```c
void creaIntero(int **p)
{
    *p = malloc(sizeof(int));

    if (*p != NULL)
        **p = 42;
}

int *numero = NULL;
creaIntero(&numero);

if (numero != NULL)
{
    printf("%d", *numero);
    free(numero);
}
```

Significato:

- `p` è un indirizzo a `int *`;
- `*p` è il puntatore da modificare;
- `**p` è il valore intero nell'area allocata;
- passare `&numero` permette alla funzione di cambiare `numero`.

#### Vettore di puntatori

Un vettore normale contiene valori:

```c
char testo[12][20];
```

Un vettore di puntatori contiene indirizzi:

```c
char *testo[12];
```

Ogni elemento può puntare a una diversa area allocata:

```c
for (int i = 0; i < 12; i++)
{
    testo[i] = malloc(20 * sizeof(char));

    if (testo[i] == NULL)
        return 1;
}

strcpy(testo[0], "gennaio");
printf("%s", testo[0]);

for (int i = 0; i < 12; i++)
    free(testo[i]);
```

Quando il numero di puntatori è scelto a runtime, si usa `char **`.

---

## Parte 3: allocazione dinamica

Nelle variabili normali la memoria viene decisa al momento della compilazione.
Con `malloc`, l'area viene allocata durante l'esecuzione.

### Allocare un valore

```c
int *p = malloc(sizeof(int));

if (p == NULL)
    return 1;

*p = 15;
printf("%d", *p);
free(p);
```

### Allocare un vettore

```c
int numeroElementi = 10;
int *v = malloc(numeroElementi * sizeof(int));

if (v == NULL)
    return 1;

for (int i = 0; i < numeroElementi; i++)
    v[i] = i * 2;

free(v);
v = NULL;
```

### `calloc`

`calloc(numero, sizeof(tipo))` alloca e inizializza tutti i byte a zero.

```c
int *v = calloc(10, sizeof(int));

if (v == NULL)
    return 1;

v[3] = 25;
free(v);
```

### `realloc`

`realloc` modifica la dimensione di un'area già allocata.

```c
int *v = malloc(5 * sizeof(int));

if (v == NULL)
    return 1;

int *nuovo = realloc(v, 10 * sizeof(int));

if (nuovo == NULL)
{
    free(v);
    return 1;
}

v = nuovo;

for (int i = 5; i < 10; i++)
    v[i] = i;

free(v);
```

Non usare il vecchio puntatore come destinatario di `realloc` finché non è stato controllato il risultato:

```c
int *nuovo = realloc(v, nuovaDimensione);
```

Se `nuovo == NULL`, l'area puntata da `v` non è stata liberata da `realloc`.

### Operazioni vietate

Non usare memoria dopo `free`.

```c
free(p);
printf("%d", *p); // ERRORE
```

Doppio `free`:

```c
free(p);
free(p); // ERRORE
```

### Allocare una stringa

Una stringa C termina con `'\0'`.

Per una stringa di `strlen(s)` caratteri servono:

```text
strlen(s) + 1
```

byte.

```c
char *copiaStringa(char s[])
{
    int lunghezza = strlen(s);
    char *copia = malloc((lunghezza + 1) * sizeof(char));

    if (copia == NULL)
        return NULL;

    strcpy(copia, s);
    return copia;
}
```

Da liberare con:

```c
free(copia);
```

Esempi da studiare:

- [1112/main.c](1112/main.c): allocazione semplice;
- [1112_2/main.c](1112_2/main.c): stringhe dinamiche;
- [1112_3/main.c](1112_3/main.c): copia dinamica;
- [1112_4/main.c](1112_4/main.c): vettore dinamico.

---

## Parte 4: stringhe

Includere:

```c
#include <string.h>
```

Funzioni principali:

| Funzione | Uso |
|---|---|
| `strlen(s)` | restituisce i caratteri senza `'\0'` |
| `strcpy(dest, sorgente)` | copia una stringa |
| `strcmp(a, b)` | confronta due stringhe |
| `strcat(dest, sorgente)` | concatena |
| `toupper(ch)` | trasforma in maiuscolo |

Confronto corretto:

```c
if (strcmp(a, b) == 0)
    printf("Stringhe uguali");
```

Non usare `a == b`, perché confronta gli indirizzi delle stringhe.

### Conversione carattere-maiuscolo

```c
if (s[0] >= 'a' && s[0] <= 'z')
    s[0] = s[0] - ('a' - 'A');
```

Oppure:

```c
s[0] = toupper(s[0]);
```

---

## Parte 5: parsing di una stringa

Il parsing significa separare una stringa in parti.
Un tipico esercizio contiene una stringa come `23+8`, `18/3` o `9*4`.

Procedimento:

1. Cercare l'operatore.
2. Salvare la sua posizione.
3. Estrarre i due numeri.
4. Convertire i caratteri in `int`.
5. Calcolare secondo l'operatore.
6. Gestire divisione per zero.
7. Liberare la memoria.

### Cercare l'operatore

```c
int trovato = 0;
int posizione = -1;
char operatore = '\0';

for (int i = 0; i < strlen(stringa) && !trovato; i++)
{
    if (stringa[i] == '+' ||
        stringa[i] == '-' ||
        stringa[i] == '*' ||
        stringa[i] == '/')
    {
        operatore = stringa[i];
        posizione = i;
        trovato = 1;
    }
}
```

### Estrarre una sottostringa

```c
char *sottostringa(int inizio, int fine, char stringa[])
{
    int lunghezza = fine - inizio;
    char *risultato = malloc((lunghezza + 1) * sizeof(char));

    if (risultato == NULL)
        return NULL;

    for (int i = 0; i < lunghezza; i++)
        risultato[i] = stringa[inizio + i];

    risultato[lunghezza] = '\0';
    return risultato;
}
```

Esempio:

```c
char *primo = sottostringa(0, posizione, stringa);
char *secondo = sottostringa(posizione + 1, strlen(stringa), stringa);
```

### Convertire una stringa in numero

```c
int stringaInIntero(char s[])
{
    int numero = 0;

    for (int i = 0; i < strlen(s); i++)
        numero = numero * 10 + (s[i] - '0');

    return numero;
}
```

### Calcolo

```c
double risultato;

switch (operatore)
{
    case '+':
        risultato = n1 + n2;
        break;
    case '-':
        risultato = n1 - n2;
        break;
    case '*':
        risultato = n1 * n2;
        break;
    case '/':
        if (n2 == 0)
            printf("Divisione per zero");
        else
            risultato = (double)n1 / n2;
        break;
}
```

Riferimento: [1119/Esercizio11/main.c](1119/Esercizio11/main.c).

---

## Parte 6: array dinamico di stringhe

Usare `char **` quando servono più stringhe allocate separatamente.

```c
char **nomi;

nomi = malloc(12 * sizeof(char *));

if (nomi == NULL)
    return 1;

for (int i = 0; i < 12; i++)
{
    nomi[i] = malloc(20 * sizeof(char));

    if (nomi[i] == NULL)
        return 1;
}
```

Lettura:

```c
strcpy(nomi[0], "gennaio");
printf("%s", nomi[0]);
```

Pulizia:

```c
for (int i = 0; i < 12; i++)
    free(nomi[i]);

free(nomi);
```

Ordine corretto:

1. liberare ogni stringa;
2. liberare il vettore di puntatori.

Riferimenti:

- [Esercizio14/main.c](Esercizio14/main.c);
- [1203/main.c](1203/main.c).

---

## Parte 7: lettura e scrittura nei file

### Dichiarazione e apertura

```c
FILE *file;
file = fopen("Dati.txt", "r");

if (file == NULL)
{
    printf("Errore nell'apertura del file");
    return 0;
}
```

Modalità principali:

| Modalità | Uso |
|---|---|
| `"r"` | lettura |
| `"w"` | scrittura, cancella il contenuto precedente |
| `"a"` | aggiunta alla fine |

### Lettura

```c
int codice;
char testo[100];

while (fscanf(file, "%d|%99[^|]\n", &codice, testo) == 2)
{
    // elaborazione
}
```

`%99[^|]` legge fino al carattere `|`, senza superare 99 caratteri.

### Scrittura

```c
fprintf(file, "%d|%s\n", codice, testo);
```

Alla fine:

```c
fclose(file);
```

### Ricetta per aggiungere un record

1. Caricare i dati dal file negli array.
2. Controllare che il numero sia minore di `MAX`.
3. Chiedere i nuovi dati.
4. Incrementare il numero di elementi.
5. Salvare tutti gli array nel file con `"w"`.

Esempio:

```c
if (numero == MAX)
{
    printf("Archivio pieno");
    return;
}

scanf("%d", &codici[numero]);
scanf(" %99[^\n]", nomi[numero]);

numero++;
```

Da usare con cautela:

```c
scanf(" %99[^\n]", testo);
```

Lo spazio prima della specifica serve a consumare gli eventuali spazi o invii precedenti.

Esempi:

- [1029/main1.c](1029/main1.c);
- [1029/main2.c](1029/main2.c);
- [verifiche/Perassi/Perassi/main.c](verifiche/Perassi/Perassi/main.c).

---

## Parte 8: gestione di menu e verifiche

Struttura base:

```c
int uscita = 0;
int scelta;

do
{
    printf("1) Inserimento\n");
    printf("2) Visualizzazione\n");
    printf("3) Ricerca\n");
    printf("4) Modifica\n");
    printf("0) Esci\n");

    printf("Scelta: ");
    scanf("%d", &scelta);

    switch (scelta)
    {
        case 1:
            inserimento();
            break;
        case 2:
            visualizzazione();
            break;
        case 3:
            ricerca();
            break;
        case 4:
            modifica();
            break;
        case 0:
            uscita = 1;
            break;
        default:
            printf("Scelta non valida");
    }
}
while (!uscita);
```

Ogni voce deve corrispondere a una funzione. Questo rende il programma leggibile e facilita la verifica.

### Schema di una funzione di inserimento

```c
void inserimento(void)
{
    // 1. Caricare i dati esistenti
    // 2. Controllare se l'archivio è pieno
    // 3. Assegnare il nuovo codice
    // 4. Leggere i campi
    // 5. Incrementare il numero di elementi
    // 6. Salvare il file
}
```

### Schema di una funzione di ricerca

```c
void ricerca(void)
{
    // 1. Caricare i dati
    // 2. Leggere il criterio
    // 3. Cercare negli array
    // 4. Stampare il risultato oppure un messaggio
}
```

### Schema di una funzione di modifica

```c
void modifica(void)
{
    // 1. Leggere il codice
    // 2. Cercare il record
    // 3. Se esiste, chiedere il nuovo valore
    // 4. Aggiornare l'array
    // 5. Salvare il file
}
```

---

## Parte 9: ricette per i controlli

### Controllo codice esistente

```c
int posizione = cercaCodice(codici, numero, codice);

if (posizione >= 0)
    printf("Codice gia esistente");
else
    printf("Codice disponibile");
```

### Nuovo codice

```c
int massimo = 0;

for (int i = 0; i < numero; i++)
    if (codici[i] > massimo)
        massimo = codici[i];

int nuovo = massimo + 1;
```

### Controllo archivio pieno

```c
if (numero >= MAX)
{
    printf("Archivio pieno");
    return;
}
```

### Controllo numero letto

```c
int letto = scanf("%d", &numero);

if (letto != 1)
    printf("Inserire un numero");
```

### Controllo divisione

```c
if (denominatore == 0)
    printf("Impossibile dividere");
else
    risultato = (double)numeratore / denominatore;
```

### Validazione di una data `gg/mm/aaaa`

Controlli richiesti:

1. lunghezza uguale a 10;
2. `/` nelle posizioni 2 e 5;
3. restanti caratteri numerici;
4. mese da 1 a 12;
5. anno valido;
6. giorni corretti nel mese;
7. anno bisestile.

Esempio di verifica mese-bisestile:

```c
int bisestile =
    (anno % 4 == 0 && anno % 100 != 0) || anno % 400 == 0;
```

Negli esercizi 1029 questa logica serve a validare date di prestiti e visite.

---

## Parte 10: metodo completo da usare in verifica

### Passo 1: scrivere i dati

Esempio dalla traccia:

```text
Libro:
- codice
- titolo
- autore
- genere
- pagine
```

Traduzione:

```c
#define MAX 100

int codici[MAX];
char titoli[MAX][100];
char autori[MAX][100];
int generi[MAX];
int pagine[MAX];
int numeroLibri;
```

### Passo 2: definire i prototipi

```c
int caricaLibri(...);
int salvaLibri(...);
int cercaCodice(...);
void inserimento(void);
void modifica(void);
void visualizza(void);
```

### Passo 3: implementare caricamento

```c
int carica(...)
{
    FILE *file = fopen("Dati.txt", "r");
    int numero = 0;

    if (file == NULL)
        return 0;

    // fscanf fino al numero massimo
    fclose(file);
    return numero;
}
```

### Passo 4: implementare salvataggio

```c
int salva(...)
{
    FILE *file = fopen("Dati.txt", "w");

    if (file == NULL)
        return 0;

    // fprintf per tutti i record
    fclose(file);
    return 1;
}
```

### Passo 5: implementare una funzione alla volta

Ordine consigliato:

1. prototipi;
2. caricamento;
3. salvataggio;
4. visualizzazione;
5. ricerca;
6. inserimento;
7. modifica;
8. menu;
9. controlli finali.

### Passo 6: controllare il programma

Test da eseguire:

- [ ] il programma parte;
- [ ] il menu stampa tutte le voci;
- [ ] un'operazione viene eseguita;
- [ ] il file viene creato;
- [ ] i dati vengono salvati;
- [ ] i dati vengono ricaricati;
- [ ] elemento esistente viene trovato;
- [ ] elemento inesistente viene gestito;
- [ ] archivio pieno viene gestito;
- [ ] file mancante non causa crash;
- [ ] divisione per zero viene gestita;
- [ ] memoria dinamica viene liberata.

---

## Parte 11: sintassi da avere davanti durante la verifica

### Compilatore e librerie

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
```

### Allocazione

```c
char *p = malloc(n * sizeof(char));

if (p == NULL)
    return 1;

free(p);
p = NULL;
```

### Puntatore

```c
int *p;
p = &numero;
*p = 20;
```

### Array

```c
for (int i = 0; i < numero; i++)
    printf("%d", dati[i]);
```

### Ricerca

```c
int cerca(int dati[], int numero, int valore)
{
    for (int i = 0; i < numero; i++)
        if (dati[i] == valore)
            return i;

    return -1;
}
```

### File

```c
FILE *file = fopen("Dati.txt", "r");

if (file == NULL)
    return 0;

// fscanf o fprintf

fclose(file);
```

### Switch

```c
switch (scelta)
{
    case 1:
        funzione1();
        break;
    case 2:
        funzione2();
        break;
    default:
        printf("Scelta errata");
}
```

---

## Parte 12: piano di allenamento prima della verifica

### Sessione dedicata ai puntatori: 45 minuti

Scrivere tre programmi senza guardare gli esempi:

1. cambiare un intero dentro una funzione;
2. cambiare numeratore e denominatore dentro una funzione;
3. far ottenere un puntatore allocato da una funzione tramite `int **`.

Verificare per ogni programma:

- dove si usa `&`;
- dove si usa `*`;
- quale valore viene modificato;
- quale puntatore viene liberato.

### Sessione dedicata alla memoria dinamica: 45 minuti

Scrivere:

1. allocazione di un `int`;
2. allocazione di un vettore;
3. allocazione di una stringa;
4. copia di una stringa;
5. array dinamico di stringhe;
6. pulizia completa.

Regola finale:

```text
malloc/calloc/realloc -> memoria
strcpy/scanf -> contenuto
free -> rilascio
```

### Sessione 1: 60 minuti

- ripasso puntatori;
- esercizi quadrato con puntatore;
- esercizio vettore tramite puntatore.

Usa:

- [1105_2/main.c](1105_2/main.c);
- [1105_3/main.c](1105_3/main.c);
- [1105/main.c](1105/main.c).

### Sessione 2: 60 minuti

- malloc e free;
- stringa dinamica;
- vettore dinamico;
- array di stringhe.

Usa:

- [1112/main.c](1112/main.c);
- [1112_3/main.c](1112_3/main.c);
- [1112_4/main.c](1112_4/main.c);
- [Esercizio14/main.c](Esercizio14/main.c).

### Sessione 3: 60 minuti

- `subString`;
- ricerca dell'operatore;
- conversione stringa-intero;
- divisione per zero.

Usa: [1119/Esercizio11/main.c](1119/Esercizio11/main.c).

### Sessione 4: 90 minuti

Rifai da solo:

- un menu;
- tre tabelle;
- lettura e salvataggio file;
- ricerca;
- modifica;
- inserimento.

Usa:

- [1029/main1.c](1029/main1.c);
- [1029/main2.c](1029/main2.c).

### Sessione 5: simulazione completa

Scrivi un programma completo con tempo massimo di un'ora.

Deve includere:

- almeno una struttura dati;
- almeno due operazioni del menu;
- almeno un file;
- una ricerca;
- inserimento;
- visualizzazione;
- controlli.

Riferimento finale: [verifica](verifiche/Perassi/Perassi/main.c).
