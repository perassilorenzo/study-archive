using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal class CentralinaDomotica
    {
        private List<IDispositivoSmart> dispositivi = new List<IDispositivoSmart>();
        public void AggiungiDispositivo(IDispositivoSmart d)
        {
            if (d != null)
                dispositivi.Add(d);
        }
        public double CalcoloConsumoTotale()
        {
            double totaleWatt = 0;
            foreach (IDispositivoSmart d in dispositivi)
                totaleWatt += d.ConsumoAttualeWatt();
            return totaleWatt;
        }
    }
}
