using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Xml;

namespace _1113_abbigliamento
{
    public class Maglie : Indumenti
    {
        public string Tipo { get; set; }
        public string Taglia { get; set; }
        public string Manica { get; set; }
        public string Apertura { get; set; }

        // : base permette di eseguire prima il costrutture madre passandogli i suoi valori
        // Maglie eredita da Indumenti i suoi valori 
        public Maglie(string marca, double prezzo, string colore, string materiale, string genere, string tipo, string taglia, string manica, string apertura) : base(marca, prezzo, colore, materiale, genere)
        {
            Tipo = tipo;
            Taglia = taglia;
            Manica = manica;
            Apertura = apertura;
        }

        // deriva dal virtual della base, viene modificato con l'aggiunta di alcune variabili aggiunte
        public override string ToRiga()
        {
            return $"{base.ToRiga()};{Tipo};{Taglia};{Manica};{Apertura}";
        }

        public override void ScriviXml(XmlWriter w)
        {
            base.ScriviXml(w);
            w.WriteElementString("Tipo", Tipo);
            w.WriteElementString("Taglia", Taglia);
            w.WriteElementString("Manica", Manica);
            w.WriteElementString("Apertura", Apertura);
        }

        // metodo inverso di ToRiga, returna l'ogetto Maglie
        // static perché il metodo appartiene alla classe e non all'oggetto

        // chiarimento funzionamento static:

        // - un metodo normale lavora sui dati di un preciso oggetto: maglia.ToRiga()
        // - un metodo statico non appartiene a nessun oggetto: appartiene alla classe quindi esiste
        // anche se non è stata creata nemmeno una maglia: Maglie.DaRiga(riga)
        public static Maglie DaRiga(string riga)
        {
            string[] p = riga.Split(';');
            return new Maglie(p[0], Convert.ToDouble(p[1]), p[2], p[3], p[4], p[5], p[6], p[7], p[8]);
        }
    }
}
