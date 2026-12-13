using System;
using System.Collections.Generic;
using System.Linq;
using System.Security.Cryptography.X509Certificates;
using System.Text;
using System.Threading.Tasks;

namespace _1213_esercizio_verifica_2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            List<Veicolo> veicoli = new List<Veicolo>();

        }
        public static int ContaFurgoniIdonei(List<Veicolo> veicoli, int pesoDaTrasportare)
        {
            int count = 0;
            foreach (Veicolo veicolo in veicoli)
                if (veicolo is Furgone)
                {
                    Furgone f = veicolo as Furgone;
                    if (f.VerificaCarico(pesoDaTrasportare))
                        count++;
                }
            return count;
        }
    }
}
