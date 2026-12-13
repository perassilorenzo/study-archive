using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_5
{
    internal class SpedizioneStandard : Spedizione
    {
        private bool assicurata;
        public SpedizioneStandard(string codice, string destinatario) : base(codice, destinatario)
        {
            this.codiceTracking = codice;
            this.destinatario = destinatario;
        }

        public override double CalcoloCosto()
        {
            return assicurata ? base.CalcoloCosto() + 4.50 : base.CalcoloCosto();
        }

        public override string SchedaRiepilogo()
        {
            return assicurata ? base.SchedaRiepilogo() + "assicurata" : base.SchedaRiepilogo() + "non assicurata";
        }
    }
}
