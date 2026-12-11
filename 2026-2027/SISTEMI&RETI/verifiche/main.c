#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *subString(int pIni, int pFin, char *pStringa);
int power(int base, int esponente);
int str2Int(char *pStringa);

int main()
{

    char *pStr;
    char *pStr2;

    char *pStrN1;
    char *pStrN2;

    char operazione;
    int I = 0, trovato = 0, pos = 0, lun;
    int N1 = 0, N2 = 0;
    double risultato = 0.0;
    char errore = 'N';

    // 23+8 ==> 31
    // 9*4  ==> 36
    // 18/3 ==> 6
    // 18/0 ==> Error
    printf("\n\nEsercizio 11: arsing di una Stringa con le 4 Operazioni");

    pStr = (char *)malloc(20* sizeof(char));
    pStr2 = (char *)malloc(20* sizeof(char));

    // Input della Stringa
    printf("\nInserisci una Stringa (nnnOnnn) ==> ");
    fflush(stdin);
    gets(pStr);
    strcpy(pStr2, pStr);

    // Cerco nella Stringa il Tipo di Operazione [+ - * /]
    lun = strlen(pStr);
    while(trovato == 0 && lun > I) {
        if (pStr[I] == '+' || pStr[I] == '-' || pStr[I] == '*' || pStr[I] == '/' ) {
            trovato = 1;
            operazione = pStr[I];
            pos = I;
        }
        else
            I++;
    }

    // Identifico i due Numeri
    pStrN1 = pStr;
    pStrN2 = pStr2;

    strcpy(pStrN1, subString(0, pos, pStr));
    strcpy(pStrN2, subString(pos + 1, strlen(pStr2), pStr2));

    strcpy(pStr2, pStrN2);

    N1 = str2Int(pStr);
    N2 = str2Int(pStr2);

    printf("\n %d ",N1);

    // Calcolo
    switch (operazione)
    {
        case '+': 
            risultato = N1 + N2;
            break;
        
        case '-': 
            risultato = N1 - N2;
            break;

        case '*': 
            risultato = N1 * N2;
            break;

        case '/': 
            if (N2 != 0)
                risultato = (double)N1 / (double)N2;
            else
            {
                printf("\n\nImpossibile eseguire il calcolo !!!");
                errore = 'Y';
            }
            break;

    }

    if (errore == 'N')
        printf("\n\n\nRisultato di %d %c %d = %f", N1, operazione, N2, risultato);

    free(pStr);
    free(pStr2);

    printf("\n\n");

    return 0;
}

char *subString(int pIni, int pFin, char *pStringa)
{

    char *strApp;

    strApp = (char *)malloc((pFin - pIni + 1) * sizeof(char));

    for(int I = pIni; I < pFin; I++)
        strApp[I - pIni] = pStringa[I];

    strApp[pFin - pIni] = '\0';

    return strApp;
}

int power(int base, int esponente)
{
    int Num = 1;

    for(int I=0; I<esponente; I++)
        Num *= base;

    return Num;
}

int str2Int(char *pStringa)
{
    int Num = 0;
    int lun = strlen(pStringa);

    //   3 => 1
    // 183 => 3

    for(int I=0; I<lun; I++)
        Num += ( (pStringa[I] - '0') * power(10, lun - I - 1) );

    return Num;
}