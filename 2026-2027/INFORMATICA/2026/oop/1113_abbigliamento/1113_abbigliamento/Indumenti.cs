using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1113_abbigliamento
{
    public class Indumenti
    {
        public string Marca { get; set; }
        public double Prezzo { get; set; }
        public string Colore { get; set; }
        public string Materiale { get; set; }
        public string Genere { get; set; }

        public Indumenti()
        {
        }

        public Indumenti(string marca, double prezzo, string colore, string materiale, string genere)
        {
            Marca = marca;
            Prezzo = prezzo;
            Colore = colore;
            Materiale = materiale;
            Genere = genere;
        }

        // virtual permette di indicare questo comportamento come di default ma le classi derivate possono modificarlo
        public virtual string ToRiga()
        {
            return $"{Marca};{Prezzo};{Colore};{Materiale};{Genere}";
        }
    }
}
