using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_2
{
    internal class Furgone : Veicolo()
    {
        private int capacitaCaricoKg;
        public Furgone(string targa, double tariffaBase, int capacitaCaricoKg) : base(targa, tariffaBase)
        {
            this.targa = targa;
            this.tariffaBaseGiornaliera = tariffaBase;
        }

        public double CalcoloCostoNoleggio(int giorni)
        {
            if (VerificaCarico)
                tariffaBaseGiornaliera += 15;
        }

        public bool VerificaCarico(int pesoMerce)
        {
            if (capacitaCaricoKg < 1000)
                return true;
        }
    }
}
