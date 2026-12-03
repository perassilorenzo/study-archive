using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Xml;

namespace _1113_abbigliamento
{
    public class Pantaloni : Indumenti
    {
        public string Tipo { get; set; }
        public int Taglia { get; set; }
        public string Lunghezza { get; set; }
        public string Vestibilita { get; set; }

        public Pantaloni(string marca, double prezzo, string colore, string materiale, string genere, string tipo, int taglia, string lunghezza, string vestibilita) : base(marca, prezzo, colore, materiale, genere)
        {
            Tipo = tipo;
            Taglia = taglia;
            Lunghezza = lunghezza;
            Vestibilita = vestibilita;
        }

        public override string ToRiga()
        {
            return $"{base.ToRiga()};{Tipo};{Taglia};{Lunghezza};{Vestibilita}";
        }

        public override void ScriviXml(XmlWriter w)
        {
            base.ScriviXml(w);
            w.WriteElementString("Tipo", Tipo);
            w.WriteElementString("Taglia", Taglia.ToString());
            w.WriteElementString("Lunghezza", Lunghezza);
            w.WriteElementString("Vestibilita", Vestibilita);
        }

        public static Pantaloni DaRiga(string riga)
        {
            string[] p = riga.Split(';');
            return new Pantaloni(p[0], Convert.ToDouble(p[1]), p[2], p[3], p[4], p[5], Convert.ToInt32(p[6]), p[7], p[8]);
        }
    }
}
