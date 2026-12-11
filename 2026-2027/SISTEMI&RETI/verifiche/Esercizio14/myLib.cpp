#include "myLib.h"

#define MAX_str 100

// Legge Stringa generica da Tastiera e l'Alloca Dinamicamente
char *strLeggi()
{

    char s[MAX_str];
    fgets(s, MAX_str, stdin);
    unsigned int lun = strlen(s);
    unsigned int I;

    char *pStr = (char *)malloc((lun + 1) * sizeof(char));

    for(I = 0; I < lun; I++)
        pStr[I] = s[I];
    pStr[I] = '\0';

    return pStr;
}

// Rialloca la Stringa ricevuta come Parametro (Copia)
char *strCopia(char *s)
{
    unsigned int lun = strlen(s);
    unsigned int I;

    char *pStr = (char *)malloc((lun + 1) * sizeof(char));

    for(I = 0; I < lun; I++)
        pStr[I] = s[I];
    pStr[I] = '\0';

    return pStr;
}

// Inverte la Stringa ricevuta come Parametro Riallocandola Dinamicamente
char *strInverti(char *s)
{

    unsigned int lun = strlen(s);
    unsigned int I;

    char *pStr = (char *)malloc((lun + 1) * sizeof(char));

    for(I = 0; I < lun; I++)
        pStr[I] = s[lun-I-1];
    pStr[I] = '\0';

    return pStr;
}

// Concatena due Stringhe ricevute come Parametro in una Nuova Stringa Allocata Dinamicamente
char *strConcatena(char *s1, char *s2, char separa)
{
    unsigned int lun1 = strlen(s1);
    unsigned int lun2 = strlen(s2);
    unsigned int I, J;
    int aggCarattere = 1;

    if (separa == 'Y' || separa == 'y')
        aggCarattere++;

    char *pStr = (char *)malloc((lun1 + lun2 + aggCarattere) * sizeof(char));

    // Copio S1
    for(I = 0; I < lun1; I++)
        pStr[I] = s1[I];

    if (separa == 'Y' || separa == 'y')
    {
        pStr[I] = ' ';
        I++;
    }

    // Copio S2
    for(J = 0; J < lun2; J++, I++)
        pStr[I] = s2[J];
    
    pStr[I] = '\0';

    return pStr;
}

// Converte un Stringa ricevuta come Parametro in un Numero Intero
int str2Int(char *s)
{
    unsigned int lun = strlen(s);
    unsigned int I = 0;
    int Ris = 0;

    while (I < lun && isdigit(s[I]))
    {
        Ris = (Ris * 10) + (s[I] - '0');
        I++;
    }
    
    return Ris;

}

// Converte un Numero Intero ricevuto come Parametro in una Nuova Stringa Allocata Dinamicamente
char *int2Str(int Num)
{

    unsigned int I, nCifre = 0;
    int savNum = Num;
    char *pStr;

    // Conto il Numero delle Cifre del Numero in Input
    while(savNum > 0) {
        savNum /= 10;
        nCifre++;
    }

    pStr = (char *)malloc((nCifre  + 1) * sizeof(char));

    for (I = 0; I < nCifre; I++)   
    {
        pStr[nCifre - I - 1] = (Num % 10) + '0';
        Num /= 10;
    }
    pStr[nCifre] = '\0';

    return pStr;
}

// Converte una Stringa ricevuta come Parametro tutta in MAIUSCOLO
void str2Maiuscolo(char *s)
{
    unsigned int lun = strlen(s);

    for(int I = 0; I < lun; I++)
        if (s[I] >= 'a' && s[I] <= 'z')
            s[I] += ('A' - 'a');
}

// Converte una Stringa ricevuta come Parametro tutta in MINUSCOLO
void str2Minuscolo(char *s)
{

    unsigned int lun = strlen(s);

    for(int I = 0; I < lun; I++)
        if (s[I] >= 'A' && s[I] <= 'Z')
            s[I] -= ('A' - 'a');

}
// Elimina i Caratteri "inutili" della Stringa ricevuta come Parametro
void strClean(char *s)
{
    unsigned int lun = strlen(s);
    *(s + lun - 1) = '\0';
}

// Crea Casualità alla generazione Random
void inizGenera()
{
    srand((unsigned int)time(NULL));
}

// Genera un Numero Casuale Intero tra a e b inclusi !!!
int genera(int a, int b)
{
    return a + rand() % (b - a + 1);
}