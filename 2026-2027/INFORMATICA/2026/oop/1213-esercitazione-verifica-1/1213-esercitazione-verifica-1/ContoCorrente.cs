using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercitazione_verifica_1
{
    internal class ContoCorrente
    {
        private string iban;
        private string intestatario;
        private double saldo;

        private ContoCorrente(string iban, string intestatario, double saldo)
        {
            this.iban = iban;
            this.intestatario = intestatario;
            this.saldo = saldo;
        }
    }
}
