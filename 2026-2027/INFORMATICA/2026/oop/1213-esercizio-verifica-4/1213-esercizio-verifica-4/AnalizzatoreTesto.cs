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
            string pattern = @"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$";
            return Regex.IsMatch(ip, pattern);
        }

        public static List<string> EstraiEmail(string testoLibero)
        {
            List<string> emails = new List<string>();
            string pattern = @"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}";
            Match m = Regex.Match(testoLibero, pattern);
            while (m.Success)
            {
                emails.Add(m.Value);
                m = m.NextMatch();
            }
            return emails;
        }

        public static string OscuraNumeriCarta(string testo)
        {
            Regex.Replace(testo, "^{4}-{4}-{4}-{4}$", "****-****-****-****");
            return testo;
        }
    }
}
