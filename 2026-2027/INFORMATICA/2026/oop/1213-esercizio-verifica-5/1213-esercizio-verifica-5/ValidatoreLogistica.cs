using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using System.Text.RegularExpressions;

namespace _1213_esercizio_verifica_5
{
    internal static class ValidatoreLogistica
    {
        public static bool ValidaCodiceTracking(string codice)
        {
            string pattern = @"^[A-Z]{2}-\d{6}-\w{2}$";
            return Regex.IsMatch(codice, pattern);
        }

        public static bool ValidaCAP(string cap)
        {
            return Regex.IsMatch(cap, @"^\d{5}$");
        }

        public static List<string> EstraiCodiciDaReport(string testoReport)
        {
            List<string> trackingCodes = new List<string>();
            string pattern = @"\b[A-Z]{2}-\d{6}-[A-Z0-9]{2}\b";

            Match m = Regex.Match(testoReport, pattern);
            while (m.Success)
            {
                trackingCodes.Add(m.Value);
                m = m.NextMatch();
            }

            return trackingCodes;
        }

        public static string CensuraTelefoni(string noteConsegna)
        {
            return Regex.Replace(noteConsegna, @"\b\d{9,10}\b", "[NUMERO NASCOSTO]");
        }
    }
}
