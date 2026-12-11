using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.Diagnostics;

using ClosedXML.Excel;

namespace Esercizio02
{
    public partial class Form1 : Form
    {

        const string nomeExcel = "Esempio.xlsx";

        public Form1()
        {
            InitializeComponent();
        }

        private void btnCreaExcel_Click(object sender, EventArgs e)
        {
            using (var workBook = new XLWorkbook())
            {

                // Aggiungo un Nuovo Foglio di Lavoro
                var workSheet = workBook.Worksheets.Add("Nuovo Foglio");

                // Scrivi

                workSheet.Cell(1, 1).Value = "Nome";
                workSheet.Cell(1, 2).Value = "Cognome";
                workSheet.Cell(1, 3).Value = "Anno";

                workSheet.Cell("A2").Value = "mio Nome";
                workSheet.Cell("B2").Value = "mio Cognome";
                workSheet.Cell("C2").Value = "2026";

                // Formattazione
                workSheet.Row(1).Style.Font.Bold = true;

                workBook.SaveAs(nomeExcel);

                Process.Start(nomeExcel);

            }
        }

        private void btnLeggeExcel_Click(object sender, EventArgs e)
        {
            using (var workBook = new XLWorkbook(nomeExcel))
            {
                var workSheet = workBook.Worksheet(1);

                // Recupero le Righe che contengono dei Dati
                //var Rows = workSheet.RangeUsed().RowsUsed();
                var Rows = workSheet.RangeUsed().RowsUsed().Skip(1);

            }
        }
    }
}
