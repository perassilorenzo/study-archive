using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using System.Text.RegularExpressions;

namespace _1213_esercizio_verifica_4
{
    internal class AnalizzatoreTesto
    {
        public static bool ValidaCodiceProdotto(string codice)
        {
            string pattern = "^[A-Z]{3}-[0-9]{4}-[A-Z]$";
            return Regex.IsMatch(codice, pattern);
        }

        public static bool ValidaIndirizzoIP(string ip)
        {
            string pattern = "^[0-9]{3}.[0-9]{3}.[0-9].[0-9]{2}$";
            return Regex.IsMatch(pattern, ip);
        }

        public static List<string> EstraiEmail(string testoLibero)
        {
            List<string> emails = new List<string>();

            return emails;
        }

        public static string OscuraNumeriCarta(string testo)
        {
            Regex.Replace(testo, "^{4}-{4}-{4}-{4}$", "****-****-****-****");
            return testo;
        }
    }
}
