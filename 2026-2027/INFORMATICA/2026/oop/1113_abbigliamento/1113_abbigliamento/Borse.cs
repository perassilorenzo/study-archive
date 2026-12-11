using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1113_abbigliamento
{
    public class Borse : Indumenti
    {
        public string Tipo { get; set; }
        public string Taglia { get; set; }
        public string Stagione { get; set; }

        public Borse()
        {
        }

        public Borse(string marca, double prezzo, string colore, string materiale, string genere, string tipo, string taglia, string stagione) : base(marca, prezzo, colore, materiale, genere)
        {
            Tipo = tipo;
            Taglia = taglia;
            Stagione = stagione;
        }

        public override string ToRiga()
        {
            return $"{base.ToRiga()};{Tipo};{Taglia};{Stagione}";
        }

        public static Borse DaRiga(string riga)
        {
            string[] p = riga.Split(';');
            return new Borse(p[0], Convert.ToDouble(p[1]), p[2], p[3], p[4], p[5], p[6], p[7]);
        }
    }
}
