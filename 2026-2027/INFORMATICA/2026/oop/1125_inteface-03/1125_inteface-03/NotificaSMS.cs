using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1125_inteface_03
{
    internal class NotificaSMS : INotifica
    {
        private string providerAPI;
        private int creditiDisponibili;
        public NotificaSMS(string providerAPI = "SMSGateway", int creditiDisponibili = 100)
        {
            this.providerAPI = providerAPI;
            this.creditiDisponibili = creditiDisponibili;
        }

        public void InviaNotifica(string messaggio, string destinatario)
        {
            if (creditiDisponibili > 0)
            {
                Console.WriteLine("***** INVIO SMS *****");
                //

                creditiDisponibili--;
            }
            else
                Console.WriteLine("Errore credito insufficiente");
        }

        public bool VerificaDisponibilità()
        {
            if (creditiDisponibili > 0)
            {
                Console.WriteLine($"Crediti disponibili: {creditiDisponibili}");
                return true;
            }
            return false;
        }
    }
}
