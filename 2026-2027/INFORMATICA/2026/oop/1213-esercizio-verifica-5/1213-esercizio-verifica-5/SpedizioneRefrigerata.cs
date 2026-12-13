using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_5
{
    internal class SpedizioneRefrigerata : Spedizione
    {
        private double temperaturaTarget;
        public SpedizioneRefrigerata(string codice, string destinatario) : base(codice, destinatario)
        {
        }
        public override double CalcoloCosto()
        {
            return base.CalcoloCosto() + 0.30 * base.CalcoloCosto();
        }

        public void VerificaAllarmeTemperatura(double tempRilevata, out bool inAllarme)
        {
            if (tempRilevata - temperaturaTarget == 3)
                inAllarme = true;
            else
                inAllarme = false;
        }
    }
}
