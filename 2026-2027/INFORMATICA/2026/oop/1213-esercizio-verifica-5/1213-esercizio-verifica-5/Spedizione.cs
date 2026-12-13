using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_5
{
    internal abstract class Spedizione : ITracciabile
    {
        protected string codiceTracking;
        protected string destinatario;
        protected double pesoKg;
        protected string statoAttuale;
        
        public Spedizione(string codice, string destinatario)
        {
            this.codiceTracking = codice;
            this.destinatario = destinatario;
        }

        public Spedizione (string codice, string destinatario, double pesoKg)
        {
            this.codiceTracking = codice;
            this.destinatario = destinatario;
            this.pesoKg = pesoKg;
        }

        public string CodiceTracking => codiceTracking;

        public string StatoAttuale => statoAttuale;

        public void AggiornamentoStato(string nuovoStato)
        {
            statoAttuale = nuovoStato;
        }

        public virtual double CalcoloCosto()
        {
            return 5.0 + (pesoKg * 1.5);
        }

        public virtual string SchedaRiepilogo()
        {
            return $"{codiceTracking};{destinatario};{pesoKg};{statoAttuale};{CalcoloCosto()}";
        }
    }
}
