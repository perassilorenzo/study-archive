using System;
using System.Collections.Generic;
using System.Linq;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal class LampadinaDimmerabile : Elettrodomestico
    {
        private int intensitaPercentuale;

        public LampadinaDimmerabile(string nome, double potenzaNominale) : base(nome, potenzaNominale)
        {
            intensitaPercentuale = 100;
        }

        public void ImpostaIntensita(int perc)
        {
            if (perc >= 0 && perc <= 100)
                intensitaPercentuale = perc;
        }

        public override double ConsumoAttualeWatt()
        {
            if (acceso)
                return potenzaNominale * (intensitaPercentuale / 100.0);
            return 0;
        }

    }
}
