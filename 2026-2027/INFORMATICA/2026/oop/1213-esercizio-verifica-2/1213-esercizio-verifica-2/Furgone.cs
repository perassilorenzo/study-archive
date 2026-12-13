using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_2
{
    internal class Furgone : Veicolo
    {
        private int capacitaCaricoKg;
        public Furgone(string targa, double tariffaBase, int capacitaCaricoKg) : base(targa, tariffaBase)
        {
            this.capacitaCaricoKg = capacitaCaricoKg;
        }

        public double CalcoloCostoNoleggio(int giorni)
        {
            double costo = base.CalcolaCostoNoleggio(giorni);
            if (capacitaCaricoKg > 1000)
                costo += 15 * giorni;
            return costo;
        }

        public bool VerificaCarico(int pesoMerce)
        {
            return pesoMerce <= capacitaCaricoKg;
        }
    }
}
