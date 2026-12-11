using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1113_abbigliamento
{
    public class Scarpe : Indumenti
    {
        public string Tipologia { get; set; }
        public int Numero { get; set; }
        public string Apertura { get; set; }
        public string Suola { get; set; }
        
        public Scarpe()
        {
        }

        public Scarpe(string marca, double prezzo, string colore, string materiale, string genere, string tipologia, int numero, string apertura, string suola) : base(marca, prezzo, colore, materiale, genere)
        {
            Tipologia = tipologia;
            Numero = numero;
            Apertura = apertura;
            Suola = suola;
        }

        public override string ToRiga()
        {
            return $"{base.ToRiga()};{Tipologia};{Numero};{Apertura};{Suola}";
        }

        public static Scarpe DaRiga(string riga)
        {
            string[] p = riga.Split(';');
            return new Scarpe(p[0], Convert.ToDouble(p[1]), p[2], p[3], p[4], p[5], Convert.ToInt32(p[6]), p[7], p[8]);
        }
    }
}
