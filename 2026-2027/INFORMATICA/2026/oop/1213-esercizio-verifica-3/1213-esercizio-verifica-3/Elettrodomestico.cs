using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_3
{
    internal abstract class Elettrodomestico : IDispositivoSmart
    {
        protected string nome;
        protected bool acceso;
        protected double potenzaNominale;

        public Elettrodomestico(string nome, double potenzaNominale)
        {
            this.nome = nome;
            this.acceso = false;
            this.potenzaNominale = potenzaNominale;
        }

        public void Accendi()
        {
            acceso = true;
        }

        public void Spegni()
        {
            acceso = false;
        }

        public virtual double ConsumoAttualeWatt()
        {
            if (acceso)
                return potenzaNominale;
            return 0;

        }
        public string Nome => throw new NotImplementedException();
    }
}
