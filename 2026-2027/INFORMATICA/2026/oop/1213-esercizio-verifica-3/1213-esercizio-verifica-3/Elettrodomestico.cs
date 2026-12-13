using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal class Elettrodomestico : IDispositivoSmart
    {
        protected string nome;
        protected bool acceso;
        protected double potenzaNominale;

        public Elettrodomestico(string nome, double potenzaNominale)
        {

        }

        public double ConsumoAttualeWatt()
        {

        }

        public string Nome => throw new NotImplementedException();
    }
}
