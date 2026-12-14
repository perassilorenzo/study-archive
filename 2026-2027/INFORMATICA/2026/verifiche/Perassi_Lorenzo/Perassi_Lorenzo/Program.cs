using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace Perassi_Lorenzo
{
    internal class Program
    {
        static void Main(string[] args)
        {
            List<Articolo> articoli = new List<Articolo>();
            string codice = "";
            while (codice != "exit")
            {
                Console.WriteLine("Inserisci il codice");
                codice = Console.ReadLine();
                Console.WriteLine("Inserisci il prezzo");
                double prezzo = Convert.ToDouble(Console.ReadLine());

                Console.WriteLine("Inserisci lo sconto se presente");
                double percent;
                if (double.TryParse(Console.ReadLine(), out percent) && Verifica.Codice(codice))
                {
                    ArticoloScontato articolo = new ArticoloScontato(codice, prezzo, percent);
                    //Console.WriteLine("prova");
                }
                else if (Verifica.Codice(codice))
                {
                    Articolo articolo = new Articolo(codice, prezzo);
                    articoli.Add(articolo);
                }
                else
                    Console.WriteLine("Codice non valido");
                 

                foreach(Articolo a in articoli) {
                    Console.WriteLine(a.Visualizza(a));
            }


        }
    }
}
