using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal class LampadinaDimmerabile : Elettrodomestico
    {
        public LampadinaDimmerabile(string nome, double potenzaNominale) : base(nome, potenzaNominale)
        {
            intensitaPercentuale = 100;
        }

        public int intensitaPercentuale;

        public void ImpostaIntensita(int perc)
        {

        }

    }
}
