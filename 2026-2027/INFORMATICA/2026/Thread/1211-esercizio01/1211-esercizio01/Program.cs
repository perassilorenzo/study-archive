using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using System.Threading;

namespace _1211_esercizio01
{
    internal class Program
    {
        // volatile: il primo che arriva alla risorsa la può utilizzare
        static volatile int buffer;
        static int nTime = 38928;
        
        static void Main(string[] args)
        {
            Thread tSum, tSub;
            buffer = 0;

            tSum = new Thread(Sum);
            tSub = new Thread(Sub);

            // avvio i thread
            tSum.Start();
            tSub.Start();

            // aspetto che i thread terminino
            tSum.Join();
            tSub.Join();

            Console.WriteLine($"buffer: {buffer}");

            Console.WriteLine(" ** END ** ");
            Console.ReadKey();

        }
        private static Test()
        {

        }

        private static void Sum()
        {
            for (int i = 0; i < nTime; i++)
                buffer++;
            Console.WriteLine("Thread Sum END");
        }

        private static void Sub()
        {
            for (int i = 0; i < nTime; i++)
                buffer--;
            Console.WriteLine("Thread Sub END");
        }
    }
}
