using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using System.Threading;
using System.IO;

namespace Esercizio01
{
    internal class Program
    {

        // volatile = il primo che arriva alla Risorsa la può utilizzare
        static  int buffer;
        static int nVolte = 100000;
        static SemaphoreSlim semaforo = new SemaphoreSlim(1); // 1 Solo Thread
        static string nomeFile = "buffer.txt";

        static void Main(string[] args)
        {

            
            buffer = 0;

            /**********/
            /* STEP 1 */
            /**********/

            /*
            for (int i = 0; i < nVolte; i++)
                buffer++;

            for (int i = 0; i < nVolte; i++)
                buffer--;
            */

            /**********/
            /* STEP 2 */
            /**********/
            //for(int i =1; i <= 100; i++)
            //    Test();

            /**********/
            /* STEP 3 */
            /**********/


            Console.WriteLine("Elaborazione in corso...");
            
                
            //for (int i = 1; i <= 100; i++)
                Test();

            Console.WriteLine($"Buffer : {buffer}");
            Console.WriteLine(" ** FINE **");
            Console.ReadKey();



        }

        private static void Test()
        {
            Thread tSomma, tSottrai;

            // Creao i Thread
            tSomma = new Thread(Somma);
            tSottrai = new Thread(Sottrai);

            // Avvio i Thread
            tSomma.Start();
            tSottrai.Start();

            // Aspetto che i Thread terminino
            tSomma.Join();
            tSottrai.Join();
        }

        private static void Somma()
        {
            DateTime dt;
            for (int i = 0; i < nVolte; i++)
            {
                // Sezione Critica
                semaforo.Wait();
                dt = DateTime.Now;
                buffer++;
                StreamWriter sw = new StreamWriter(nomeFile, true);
                sw.WriteLine($"SOMMA {i} : {buffer} [{dt.Hour}:{dt.Minute}:{dt.Second}:{dt.Millisecond}]");
                sw.Close();
                semaforo.Release();
                
                //Console.WriteLine($"SOMMA {i} : {buffer}");
            }
                
            //{
            //    buffer++;
            //    Console.WriteLine($"SOMMA : {buffer}");
            //}

            //Console.WriteLine("Thread SOMMA terminato !!!");
        }

        private static void Sottrai()
        {
            DateTime dt;
            for (int i = 0; i < nVolte; i++)
            {
                // Sezione Critica
                semaforo.Wait();
                dt = DateTime.Now;
                buffer--;
                StreamWriter sw = new StreamWriter(nomeFile, true);
                sw.WriteLine($"SOTTRAI {i} : {buffer} [{dt.Hour}:{dt.Minute}:{dt.Second}:{dt.Millisecond}]");
                sw.Close();
                semaforo.Release();

                //Console.WriteLine($"SOTTRAI {i} : {buffer}");
            }
                
            //{
            //    buffer--;
            //    Console.WriteLine($"SOTTRAI : {buffer}");
            //}

            //Console.WriteLine("Thread SOTTRAI terminato !!!");
        }

    }
}
