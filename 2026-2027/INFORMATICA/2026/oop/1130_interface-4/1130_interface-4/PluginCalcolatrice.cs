using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1130_interface_4
{
    internal class PluginCalcolatrice : IPlugin
    {
        public string Nome => "Calcolatrice";

        public string Versione => "1.0.0";

        public string Descrizione => "Esegue operazioni matematiche di base";

        public void Esegui()
        {
            Console.WriteLine($"\n===== {Nome} v{Versione} =====");
            Console.WriteLine($"{Descrizione}");
            Console.WriteLine($"\nInserisci operazione (es. 5 + 3");

        }
    }
}
