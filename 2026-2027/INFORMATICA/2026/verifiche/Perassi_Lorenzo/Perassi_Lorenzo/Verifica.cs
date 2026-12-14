using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using System.Text.RegularExpressions;

namespace Perassi_Lorenzo
{
    internal static class Verifica
    {
        public static bool Codice(string input)
        {
            string pattern = @"^[A-Z]{2}[0-9]{3}";
            return Regex.IsMatch(input, pattern);
        }
    }
}
