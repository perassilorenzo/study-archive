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
            ContoCorrente c1 = new ContoCorrente("IT001", "Mario");
            ContoCorrente c2 = new ContoCorrente("IT002", "Maria");

            c1.Deposita(100);
            c2.Deposita(200);

            c2.Trasferisci(c1, 50);

            
        }
    }
}
