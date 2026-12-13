using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercitazione_verifica_1
{
    internal class Program
    {
        static void Main(string[] args)
        {
            ContoCorrente c1 = new ContoCorrente("Mario", 100);
            ContoCorrente c2 = new ContoCorrente("Maria", 100);

            c1.Deposita(100);
            c2.Deposita(200);

            ContoCorrente.Trasferisci(c1, c2, 50);

            c1.OttieniDati(out string nome1, out double saldo1);
            Console.WriteLine($"{nome1}: {saldo1}€");

        }
    }
}
