/*
 Richimo tutte le #INCLUDE che usiamo solitamente nei nostri Progetti
*/

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
#include <time.h>

/*
Creo l'ELENCO delle Definizioni delle Funzioni / Procedure
*/

// Legge Stringa generica da Tastiera e l'Alloca Dinamicamente
char *strLeggi();

// Rialloca la Stringa ricevuta come Parametro (Copia)
char *strCopia(char *s);

// Inverte la Stringa ricevuta come Parametro Riallocandola Dinamicamente
char *strInverti(char *s);

// Concatena due Stringhe ricevute come Parametro in una Nuova Stringa Allocata Dinamicamente
char *strConcatena(char *s1, char *s2, char separa);

// Converte un Stringa ricevuta come Parametro in un Numero Intero
int str2Int(char *s);

// Converte un Numero Intero ricevuto come Parametro in una Nuova Stringa Allocata Dinamicamente
char *int2Str(int Num);

// Converte una Stringa ricevuta come Parametro tutta in MAIUSCOLO
void str2Maiuscolo(char *s);

// Converte una Stringa ricevuta come Parametro tutta in MINUSCOLO
void str2Minuscolo(char *s);

// Elimina i Caratteri "inutili" della Stringa ricevuta come Parametro
void strClean(char *s);

// Crea Casualità alla generazione Random
void inizGenera();

// Genera un Numero Casuale Intero tra a e b inclusi !!!
int genera(int a, int b);