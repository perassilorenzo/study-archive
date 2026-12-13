using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_5
{
    internal interface ITracciabile
    {
        string CodiceTracking { get; }
        string StatoAttuale { get; }
        void AggiornamentoStato(string nuovoStato);
    }
}
