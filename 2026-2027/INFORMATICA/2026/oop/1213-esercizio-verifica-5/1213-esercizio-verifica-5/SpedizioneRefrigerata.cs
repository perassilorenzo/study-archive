using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_5
{
    internal class SpedizioneRefrigerata : Spedizione
    {
        public SpedizioneRefrigerata(string codice, string destinatario) : base(codice, destinatario)
        {
        }
    }
}
