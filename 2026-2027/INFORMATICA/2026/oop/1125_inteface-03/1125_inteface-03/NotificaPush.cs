using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1125_inteface_03
{
    internal class NotificaPush : INotifica
    {
        private string piattaforma;
        private bool serverAttivo;
        public NotificaPush(string piattaforma = "Firebase", bool serverAttivo = true)
        {
            this.piattaforma = piattaforma;
            this.serverAttivo = serverAttivo;
        }

        public void InviaNotifica(string messaggio, string destinatario)
        {
            if (serverAttivo)
            {
                Console.WriteLine("***** Invio Notifica Push *****");
                //


            }
            else
                Console.WriteLine("Notifiche push non disponibili");
        }

        public bool VerificaDisponibilità()
        {
            Console.WriteLine($"Server {piattaforma}");
            return serverAttivo;
        }
    }
}
