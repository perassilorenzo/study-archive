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

        public ContoCorrente() :this("Anonimo", 0)
        {
        }

        public bool Deposita(double importo)
        {
            if (importo > 0)
            {
                saldo += importo;
                return true;
            }
            return false;
        }

        public bool Preleva(double importo)
        {
            if (importo > 0 && importo <= saldo)
            {
                saldo -= importo;
                return true;
            }
            return false;
        }

        public void OttieniDati(out string intestatario, out double saldo)
        {
            intestatario = this.intestatario;
            saldo = this.saldo;
        }

        public static void Trasferisci(ContoCorrente mittente, ContoCorrente destinatario, double importo)
        {
            if (mittente.Preleva(importo))
                destinatario.Deposita(importo);
        }
    }
}
