#include "myLib.cpp"

int main()
{

    char *strCogn;
    char *strNome;
    char *strAnno;
    char *Nominativo;
    char *pStr;

    int Anno;
    int Numero;

    /*
    printf("\nInserisci il Cognome ==> ");
    fflush(stdin);
    strCogn = strLeggi();
    strClean(strCogn);

    printf("\nInserisci il Nome ==> ");
    fflush(stdin);
    strNome = strLeggi();
    strClean(strNome);

    printf("\nInserisci l' Anno di Nascita ==> ");
    fflush(stdin);
    strAnno = strLeggi();

    Anno = str2Int(strAnno);

    Nominativo = strConcatena(strCogn, strNome, 'Y');

    printf("\n\nCiao %s del %d", Nominativo, Anno);

    free(strCogn);
    free(strNome);
    free(strAnno);

    */

    /*
    printf("\nInserisci un Numero ==> ");
    fflush(stdin);
    scanf("%d", &Numero);

    pStr = int2Str(Numero);
    printf("\n\nNumero %d - Stringa \"%s\"", Numero, pStr);
    free(pStr);

    */

    // srand(ti); DA FINIRE
    Numero = genera(23, 28);
    printf("\n\nNumero %d", Numero);

    printf("\n\n");

    return 0;
}
