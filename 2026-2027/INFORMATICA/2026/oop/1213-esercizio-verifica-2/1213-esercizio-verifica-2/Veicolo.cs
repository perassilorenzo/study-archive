using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_2
{
    internal class Veicolo
    {
        protected string targa;
        protected double tariffaBaseGiornaliera;
        public Veicolo(string targa, double tariffaBase)
        {
            this.targa = targa;
            this.tariffaBaseGiornaliera = tariffaBase;
        }

        public double CalcolaCostoNoleggio(int giorni)
        {
            return tariffaBaseGiornaliera * giorni;
        }
    }
}
