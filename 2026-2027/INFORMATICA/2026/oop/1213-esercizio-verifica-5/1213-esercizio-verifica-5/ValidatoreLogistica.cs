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
            string pattern = @"^[A-Z]{2}\-\d{6}-\w{2}$";
            return Regex.IsMatch(codice, pattern);
        }
    }
}
