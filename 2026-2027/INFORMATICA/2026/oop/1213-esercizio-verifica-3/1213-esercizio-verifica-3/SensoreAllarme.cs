using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal class SensoreAllarme : IDispositivoSmart
    {
        private string nome;
        private bool attivo;
        public SensoreAllarme(string nome)
        {
            this.nome = nome;
            this.attivo = false;
        }
        public string Nome => nome;

        public void Accendi()
        {
            attivo = true;
        }

        public double ConsumoAttualeWatt()
        {
            throw new NotImplementedException();
        }

        public void Spegni()
        {
            attivo = false;
        }
    }
}
