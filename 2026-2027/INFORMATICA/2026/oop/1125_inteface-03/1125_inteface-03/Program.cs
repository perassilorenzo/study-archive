using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1125_inteface_03
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine($"***************************" +
                              $"***** SISTEMA DI NOTIFICHE *****" +
                              $"***************************");

            INotifica email = new NotificaEmail();
        }
    }
}