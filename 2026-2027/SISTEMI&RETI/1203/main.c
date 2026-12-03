#include "myLib.cpp"

int main(){
    
    char **year;

    void setYear(char **year);
    void visualizeYear();
    
    printf("\n\nEsericizio 14: gestione mesi dell'anno");

    year = (char **)malloc(12 * sizeof(char *));

    // carico i mesi dell'anno;
    setYear(year);

    //visualizzo i mesi
    printf("\n\nElenco mesi dell'anno");
    visulizeYear(year);

    free(year);

    printf("\n\n");
    return 0;
}

void setYear(char **yearArray){
    for (int i = 0; i < 12; i++)
        yearArray[i] = (char *)malloc(10 * sizeof(char));

    for (int i = 0; i < 12; i++){
        printf("");
    }

    // precaricamento
    strcpy(yearArray[0], "gennaio");
    strcpy(yearArray[1], "febbraio");
    strcpy(yearArray[2], "marzo");
    strcpy(yearArray[3], "aprile");
    strcpy(yearArray[4], "maggio");
    strcpy(yearArray[5], "giugno");
    strcpy(yearArray[6], "luglio");
    strcpy(yearArray[7], "agosto");
    strcpy(yearArray[8], "settembre");
    strcpy(yearArray[9], "ottobre");
    strcpy(yearArray[10], "novembre");
    strcpy(yearArray[11], "dicembre");


}

void convertYear(char **yearArray){
    for (int i = 0; i < 12; i++)
        if (yearArray[i][0] >= 'a' && yearArray[i][0] <= 'z')
            yearArray[i][0] += ('A' - 'a');
}

void clearYear(char **yearArray){
    for (int i = 0; i < 12; i++)
        free(yearArray[i]);
}

