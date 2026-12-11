using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace _1125_inteface_03
{
    internal class GestioneNotifiche
    {
        private List<INotifica> canaliNotifica;
        public GestioneNotifiche()
        {
            canaliNotifica = new List<INotifica>();
        }

        public void AggiungiCanale(INotifica canale)
        {
            canaliNotifica.Add(canale);
            Console.WriteLine($"Canale di notifica aggiunto: {canale.GetType().Name}");
        }
        /// <summary>
        /// 
        /// </summary>
        /// <param name="canale"></param>
        /// <param name="messaggio"></param>
        /// <param name="destinatario"></param>
        public void InviaNotifica(INotifica canale, string messaggio, string destinatario)
        {
            if (canale.VerificaDisponibilità())
                canale.InviaNotifica(messaggio, destinatario);
            else
                Console.WriteLine("Il canale di notifica non è disponibile");
        }

        /// <summary>
        /// 
        /// </summary>
        /// <param name="messaggio"></param>
        /// <param name="destinatario"></param>
        public void InviaNotificaATutti(string messaggio, string destinatario) {
            Console.WriteLine(">>> Invio notifica a tutti i canali <<<\n");

            foreach(var item in canaliNotifica)
                if (item.VerificaDisponibilità())
                    item.InviaNotifica(messaggio, destinatario);
            Console.WriteLine($"***** Invio terminato *****");
        }
}
