using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Perassi_Lorenzo
{
    internal class ArticoloScontato : Articolo
    {
        public double Percent {  get; set; }
        public ArticoloScontato(string codice, double prezzo, double percent) : base(codice, prezzo)
        {
            Percent = percent;
        }

        public string Visualizza(ArticoloScontato articolo)
        {
            return $"{articolo.Codice} {articolo.Prezzo} {articolo.Percent} {articolo.Prezzo + (articolo.Percent / 100)}";
        }
    }
}
