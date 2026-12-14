using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Perassi_Lorenzo
{
    internal class Articolo
    {
        public string Codice {  get; set; }
        public double Prezzo { get; set; }
        public Articolo(string codice, double prezzo)
        {
            Codice = codice;
            Prezzo = prezzo;
        }

        //todo
        public void Ordina(/*out*/ List<Articolo> articoli)
        {
            //articoli = articoli.Sort();
        }

        public string Visualizza(Articolo articolo)
        {
            return $"{articolo.Codice} {articolo.Prezzo}";
        }
    }
}
