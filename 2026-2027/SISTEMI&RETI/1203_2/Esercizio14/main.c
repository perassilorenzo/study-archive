#include "myLib.cpp"

void caricaAnno(char **);
void visualizzaAnno(char **);
void convertiAnno(char **);
void pulisciAnno(char **);

int main()
{

    char **anno;

    printf("\n\nEsercizio 14: gestione Mesi dell'Anno");

    anno = (char **)malloc(12 * sizeof(char *));

    // Carico i Mesi dell'Anno
    caricaAnno(anno);

    // Visualizzo i Mesi dell'Anno
    printf("\n\nElenco Mesi dell'Anno [PRIMA]:");
    visualizzaAnno(anno);

    // Converto il 1° Carattere in MAIUSCOLO
    convertiAnno(anno);

    // Visualizzo i Mesi dell'Anno
    printf("\n\nElenco Mesi dell'Anno [DOPO]:");
    visualizzaAnno(anno);

    // Pulizia dei singoli Mesi
    pulisciAnno(anno);

    free(anno);

    printf("\n\n");

    return 0;
}

void caricaAnno(char **vAnno)
{
    
    // Alloco lo spazio in Memoria x ogni Singolo Mese
    for(int I=0; I<12; I++)
        vAnno[I] = (char *)malloc(10 * sizeof(char));
    
    // Caricamento Manuale (Input Utente)
    /*
    for(int I=0; I<12; I++)
    {
        printf("\nInserisci il %d Mese ==> ", I+1);
        fflush(stdin);
        vAnno[I] = strLeggi();
        strClean(vAnno[I]);
    }
    */
    // Pre-Caricamento
    strcpy(vAnno[0], "gennaio");
    strcpy(vAnno[1], "febbraio");
    strcpy(vAnno[2], "marzo");
    strcpy(vAnno[3], "aprile");
    strcpy(vAnno[4], "maggio");
    strcpy(vAnno[5], "giugno");
    strcpy(vAnno[6], "luglio");
    strcpy(vAnno[7], "agosto");
    strcpy(vAnno[8], "settembre");
    strcpy(vAnno[9], "ottobre");
    strcpy(vAnno[10], "novembre");
    strcpy(vAnno[11], "dicembre");

}

void visualizzaAnno(char **vAnno)
{
    for(int I=0; I<12; I++)
        printf("\n - \"%s\";", vAnno[I]);
}

void convertiAnno(char **vAnno)
{
    for(int I=0; I<12; I++)
        if (vAnno[I][0] >= 'a' && vAnno[I][0] <= 'z')
            vAnno[I][0] += ('A' -'a');
}

void pulisciAnno(char **vAnno)
{
    for(int I=0; I<12; I++)
        free(vAnno[I]);
}