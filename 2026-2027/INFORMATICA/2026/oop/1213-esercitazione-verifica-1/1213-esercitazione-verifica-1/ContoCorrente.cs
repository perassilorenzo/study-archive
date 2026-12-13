using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercitazione_verifica_1
{
    internal class ContoCorrente
    {
        private string intestatario;
        private double saldo;

        public ContoCorrente(string intestatario, double saldo)
        {
            this.intestatario = intestatario;
            this.saldo = saldo;
        }

        public ContoCorrente()
        {
            intestatario = "Anonimo";
            saldo = 0;
        }

        public ContoCorrente()
        {
            this.iban = "IT000";
            this.intestatario = "Anonimo";
            this.saldo = 0;
        }

        public void Deposita(double importo)
        {
            if (importo < 0)
                saldo += importo;
        }

        public bool Preleva(double importo)
        {
            if (importo > 0 && importo < saldo)
            {
                saldo -= importo;
                return true;
            }
            return false;
        }

        public void GetDati(out string iban, out string intestatario, out double saldo)
        {
            
        }

        public void Trasferisci(ContoCorrente destinazione, double importo)
        {
            saldo -= importo;
            destinazione.saldo += importo;
        }
    }
}
