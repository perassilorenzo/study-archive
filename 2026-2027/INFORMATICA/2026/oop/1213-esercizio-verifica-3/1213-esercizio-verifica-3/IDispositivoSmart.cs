using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal interface IDispositivoSmart
    {
        string Nome { get; }
        public void Accendi()
        {

        }
        public void Spegni()
        {

        }

        public virtual double ConsumoAttualeWatt()
        {

        }
    }
}
