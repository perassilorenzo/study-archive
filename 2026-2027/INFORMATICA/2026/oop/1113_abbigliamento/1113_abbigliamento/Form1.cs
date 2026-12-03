using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.Xml;

namespace _1113_abbigliamento
{
    public partial class Form1 : Form
    {
        // liste che contengono i dati, gli oggetti
        private List<Maglie> maglie = new List<Maglie>();
        private List<Pantaloni> pantaloni = new List<Pantaloni>();
        private List<Scarpe> scarpe = new List<Scarpe>();
        private List<Giacche> giacche = new List<Giacche>();
        private List<Borse> borse = new List<Borse>();

        // servono per quale riga è selezionata in ogni scheda
        private int posMaglia = -1;
        private int posPantaloni = -1;
        private int posScarpe = -1;
        private int posGiacche = -1;
        private int posBorse = -1;

        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {
            CaricaMaglie();
            CaricaPantaloni();
            CaricaScarpe();
            CaricaGiacche();
            CaricaBorse();
        }

        private void magliaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            tabControl1.SelectedTab = tabMaglie;
            txtMarcaMaglia.Focus();
        }

        private void pantaloneToolStripMenuItem_Click(object sender, EventArgs e)
        {
            tabControl1.SelectedTab = tabPantaloni;
            txtMarcaPantaloni.Focus();
        }

        private void scarpeToolStripMenuItem_Click(object sender, EventArgs e)
        {
            tabControl1.SelectedTab = tabScarpe;
            txtMarcaScarpe.Focus();
        }

        private void giaccaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            tabControl1.SelectedTab = tabGiacche;
            txtMarcaGiacche.Focus();
        }

        private void borsaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            tabControl1.SelectedTab = tabBorse;
            txtMarcaBorse.Focus();
        }

        private void eliminaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            switch (tabControl1.SelectedIndex)
            {
                case 0:
                    btnEliminaMaglia.PerformClick();
                    break;
                case 1:
                    btnEliminaPantaloni.PerformClick();
                    break;
                case 2:
                    btnEliminaScarpe.PerformClick();
                    break;
                case 3:
                    btnEliminaGiacche.PerformClick();
                    break;
                case 4:
                    btnEliminaBorse.PerformClick();
                    break;
            }
        }

        private void modificaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            switch (tabControl1.SelectedIndex)
            {
                case 0:
                    btnModificaMaglia.PerformClick();
                    break;
                case 1:
                    btnModificaPantaloni.PerformClick();
                    break;
                case 2:
                    btnModificaScarpe.PerformClick();
                    break;
                case 3:
                    btnModificaGiacche.PerformClick();
                    break;
                case 4:
                    btnModificaBorse.PerformClick();
                    break;
            }
        }

        private void esportaToolStripMenuItem_Click(object sender, EventArgs e)
        {
            switch (tabControl1.SelectedIndex)
            {
                case 0:
                    btnEsportaMaglia.PerformClick();
                    break;
                case 1:
                    btnEsportaPantaloni.PerformClick();
                    break;
                case 2:
                    btnEsportaScarpe.PerformClick();
                    break;
                case 3:
                    btnEsportaGiacche.PerformClick();
                    break;
                case 4:
                    btnEsportaBorse.PerformClick();
                    break;
            }
        }

        private void toolStripMenuItem1_Click(object sender, EventArgs e)
        {
            MessageBox.Show($"Scegli un indumento dal menu Inserisci, compila i campi e premi Inserisci.\nPer modificare o eliminare seleziona prima una riga dalla tabella.", "Informazioni", MessageBoxButtons.OK, MessageBoxIcon.Information);
        }

        private void esciToolStripMenuItem_Click(object sender, EventArgs e)
        {
            Close();
        }

        // ===== Maglie =====

        private Maglie CreaMaglie()
        {
            return new Maglie(txtMarcaMaglia.Text, (double)nudPrezzoMaglia.Value, cmbColoreMaglia.Text, cmbMaterialeMaglia.Text, cmbGenereMaglia.Text, cmbTipoMaglia.Text, cmbTagliaMaglia.Text, cmbManicaMaglia.Text, cmbAperturaMaglia.Text);
        }

        private void MostraMaglie(Maglie m)
        {
            txtMarcaMaglia.Text = m.Marca;
            nudPrezzoMaglia.Value = (decimal)m.Prezzo;
            cmbColoreMaglia.Text = m.Colore;
            cmbMaterialeMaglia.Text = m.Materiale;
            cmbGenereMaglia.Text = m.Genere;
            cmbTipoMaglia.Text = m.Tipo;
            cmbTagliaMaglia.Text = m.Taglia;
            cmbManicaMaglia.Text = m.Manica;
            cmbAperturaMaglia.Text = m.Apertura;
        }

        // check degli input
        private bool chkDatiMaglie()
        {
            if (txtMarcaMaglia.Text == "")
            {
                MessageBox.Show("Inserisci la marca", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                txtMarcaMaglia.Focus();
                return false;
            }
            if (nudPrezzoMaglia.Value <= 0)
            {
                MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                nudPrezzoMaglia.Focus();
                return false;
            }
            if (cmbColoreMaglia.Text == "")
            {
                MessageBox.Show("Seleziona il colore", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbColoreMaglia.Focus();
                return false;
            }
            if (cmbMaterialeMaglia.Text == "")
            {
                MessageBox.Show("Seleziona il materiale", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbMaterialeMaglia.Focus();
                return false;
            }
            if (cmbGenereMaglia.Text == "")
            {
                MessageBox.Show("Seleziona il genere", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbGenereMaglia.Focus();
                return false;
            }
            if (cmbTipoMaglia.Text == "")
            {
                MessageBox.Show("Seleziona il tipo", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTipoMaglia.Focus();
                return false;
            }
            if (cmbTagliaMaglia.Text == "")
            {
                MessageBox.Show("Seleziona la taglia", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTagliaMaglia.Focus();
                return false;
            }
            if (cmbManicaMaglia.Text == "")
            {
                MessageBox.Show("Seleziona il tipo di manica", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbManicaMaglia.Focus();
                return false;
            }
            if (cmbAperturaMaglia.Text == "")
            {
                MessageBox.Show("Seleziona l'apertura", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbAperturaMaglia.Focus();
                return false;
            }

            return true;
        }

        private void SvuotaMaglie()
        {
            txtMarcaMaglia.Clear();
            nudPrezzoMaglia.Value = 0;
            cmbColoreMaglia.SelectedIndex = -1;
            cmbMaterialeMaglia.SelectedIndex = -1;
            cmbGenereMaglia.SelectedIndex = -1;
            cmbTipoMaglia.SelectedIndex = -1;
            cmbTagliaMaglia.SelectedIndex = -1;
            cmbManicaMaglia.SelectedIndex = -1;
            cmbAperturaMaglia.SelectedIndex = -1;
            posMaglia = -1;
            dgvMaglie.ClearSelection();
        }

        private void VisualizzaMaglie()
        {
            dgvMaglie.Rows.Clear();
            dgvMaglie.ColumnCount = 9;
            string[] intestazioni = {"Marca", "Prezzo", "Colore", "Materiale", "Genere", "Tipo", "Taglia", "Manica", "Apertura"};

            for (int i = 0; i < intestazioni.Length; i++)
                dgvMaglie.Columns[i].HeaderText = intestazioni[i];

            foreach (Maglie m in maglie)
                dgvMaglie.Rows.Add(m.Marca, m.Prezzo.ToString("0.00"), m.Colore, m.Materiale, m.Genere, m.Tipo, m.Taglia, m.Manica, m.Apertura);

            dgvMaglie.ClearSelection();

            // se c'è un elemento selezionato rimette in evidenza la sua riga nella griglia
            if (posMaglia >= 0 && posMaglia < maglie.Count)
                dgvMaglie.Rows[posMaglia].Selected = true;
        }

        private void CaricaMaglie()
        {
            maglie.Clear();

            foreach (string riga in Leggi("Maglie.txt"))
                maglie.Add(Maglie.DaRiga(riga));

            VisualizzaMaglie();
        }

        private void SalvaMaglie()
        {
            List<string> righe = new List<string>();

            foreach (Maglie m in maglie)
                righe.Add(m.ToRiga());

            Scrivi("Maglie.txt", righe);
        }

        private void EsportaMaglie()
        {
            List<Indumenti> lista = new List<Indumenti>();

            foreach (Maglie m in maglie)
                lista.Add(m);

            EsportaXml("Maglie.xml", "Maglie", "Maglia", lista);
            MessageBox.Show("Esportato il file Maglie.xml");
        }

        private void btnInserisciMaglia_Click(object sender, EventArgs e)
        {
            if (!chkDatiMaglie())
                return;

            maglie.Add(CreaMaglie());
            SalvaMaglie();
            VisualizzaMaglie();
            SvuotaMaglie();
            MessageBox.Show("Elemento inserito correttamente");
        }

        private void btnModificaMaglia_Click(object sender, EventArgs e)
        {
            if (posMaglia == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Maglie");
                return;
            }

            if (!chkDatiMaglie())
                return;

            maglie[posMaglia] = CreaMaglie();
            SalvaMaglie();
            VisualizzaMaglie();
            MessageBox.Show("Elemento modificato correttamente");
        }

        private void btnEliminaMaglia_Click(object sender, EventArgs e)
        {
            if (posMaglia == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Maglie");
                return;
            }

            if (MessageBox.Show("Eliminare l'elemento selezionato?", "Conferma",
                MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
            {
                maglie.RemoveAt(posMaglia);
                posMaglia = -1;
                SalvaMaglie();
                VisualizzaMaglie();
                SvuotaMaglie();
                MessageBox.Show("Elemento eliminato correttamente");
            }
        }

        private void btnSvuotaMaglia_Click(object sender, EventArgs e)
        {
            SvuotaMaglie();
        }

        private void btnEsportaMaglia_Click(object sender, EventArgs e)
        {
            EsportaMaglie();
        }

        private void dgvMaglie_CellClick(object sender, DataGridViewCellEventArgs e)
        {
            posMaglia = e.RowIndex;

            if (posMaglia < 0 || posMaglia >= maglie.Count)
                return;

            MostraMaglie(maglie[posMaglia]);
        }

        // ===== Pantaloni =====

        private Pantaloni CreaPantaloni()
        {
            return new Pantaloni(txtMarcaPantaloni.Text, (double)nudPrezzoPantaloni.Value, cmbColorePantaloni.Text, cmbMaterialePantaloni.Text, cmbGenerePantaloni.Text, cmbTipoPantaloni.Text, (int)nudTagliaPantaloni.Value, cmbLunghezzaPantaloni.Text, cmbVestibilitaPantaloni.Text);
        }

        private void MostraPantaloni(Pantaloni m)
        {
            txtMarcaPantaloni.Text = m.Marca;
            nudPrezzoPantaloni.Value = (decimal)m.Prezzo;
            cmbColorePantaloni.Text = m.Colore;
            cmbMaterialePantaloni.Text = m.Materiale;
            cmbGenerePantaloni.Text = m.Genere;
            cmbTipoPantaloni.Text = m.Tipo;
            nudTagliaPantaloni.Value = m.Taglia;
            cmbLunghezzaPantaloni.Text = m.Lunghezza;
            cmbVestibilitaPantaloni.Text = m.Vestibilita;
        }

        private bool chkDatiPantaloni()
        {
            if (txtMarcaPantaloni.Text == "")
            {
                MessageBox.Show("Inserisci la marca", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                txtMarcaPantaloni.Focus();
                return false;
            }
            if (nudPrezzoPantaloni.Value <= 0)
            {
                MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                nudPrezzoPantaloni.Focus();
                return false;
            }
            if (cmbColorePantaloni.Text == "")
            {
                MessageBox.Show("Seleziona il colore", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbColorePantaloni.Focus();
                return false;
            }
            if (cmbMaterialePantaloni.Text == "")
            {
                MessageBox.Show("Seleziona il materiale", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbMaterialePantaloni.Focus();
                return false;
            }
            if (cmbGenerePantaloni.Text == "")
            {
                MessageBox.Show("Seleziona il genere", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbGenerePantaloni.Focus();
                return false;
            }
            if (cmbTipoPantaloni.Text == "")
            {
                MessageBox.Show("Seleziona il tipo", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTipoPantaloni.Focus();
                return false;
            }
            if (cmbLunghezzaPantaloni.Text == "")
            {
                MessageBox.Show("Seleziona la lunghezza", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbLunghezzaPantaloni.Focus();
                return false;
            }
            if (cmbVestibilitaPantaloni.Text == "")
            {
                MessageBox.Show("Seleziona la vestibilità", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbVestibilitaPantaloni.Focus();
                return false;
            }

            return true;
        }

        private void SvuotaPantaloni()
        {
            txtMarcaPantaloni.Clear();
            nudPrezzoPantaloni.Value = 0;
            cmbColorePantaloni.SelectedIndex = -1;
            cmbMaterialePantaloni.SelectedIndex = -1;
            cmbGenerePantaloni.SelectedIndex = -1;
            cmbTipoPantaloni.SelectedIndex = -1;
            nudTagliaPantaloni.Value = 44;
            cmbLunghezzaPantaloni.SelectedIndex = -1;
            cmbVestibilitaPantaloni.SelectedIndex = -1;
            posPantaloni = -1;
            dgvPantaloni.ClearSelection();
        }

        private void VisualizzaPantaloni()
        {
            dgvPantaloni.Rows.Clear();
            dgvPantaloni.ColumnCount = 9;
            string[] intestazioni = {"Marca", "Prezzo", "Colore", "Materiale", "Genere", "Tipo", "Taglia", "Lunghezza", "Vestibilità"};

            for (int i = 0; i < intestazioni.Length; i++)
                dgvPantaloni.Columns[i].HeaderText = intestazioni[i];

            foreach (Pantaloni m in pantaloni)
                dgvPantaloni.Rows.Add(m.Marca, m.Prezzo.ToString("0.00"), m.Colore, m.Materiale, m.Genere, m.Tipo, m.Taglia.ToString(), m.Lunghezza, m.Vestibilita);

            dgvPantaloni.ClearSelection();

            if (posPantaloni >= 0 && posPantaloni < pantaloni.Count)
                dgvPantaloni.Rows[posPantaloni].Selected = true;
        }

        private void CaricaPantaloni()
        {
            pantaloni.Clear();

            foreach (string riga in Leggi("Pantaloni.txt"))
                pantaloni.Add(Pantaloni.DaRiga(riga));

            VisualizzaPantaloni();
        }

        private void SalvaPantaloni()
        {
            List<string> righe = new List<string>();

            foreach (Pantaloni m in pantaloni)
                righe.Add(m.ToRiga());

            Scrivi("Pantaloni.txt", righe);
        }

        private void EsportaPantaloni()
        {
            List<Indumenti> lista = new List<Indumenti>();

            foreach (Pantaloni m in pantaloni)
                lista.Add(m);

            EsportaXml("Pantaloni.xml", "Pantaloni", "Pantalone", lista);
            MessageBox.Show("Esportato il file Pantaloni.xml");
        }

        private void btnInserisciPantaloni_Click(object sender, EventArgs e)
        {
            if (!chkDatiPantaloni())
                return;

            pantaloni.Add(CreaPantaloni());
            SalvaPantaloni();
            VisualizzaPantaloni();
            SvuotaPantaloni();
            MessageBox.Show("Elemento inserito correttamente");
        }

        private void btnModificaPantaloni_Click(object sender, EventArgs e)
        {
            if (posPantaloni == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Pantaloni");
                return;
            }

            if (!chkDatiPantaloni())
                return;

            pantaloni[posPantaloni] = CreaPantaloni();
            SalvaPantaloni();
            VisualizzaPantaloni();
            MessageBox.Show("Elemento modificato correttamente");
        }

        private void btnEliminaPantaloni_Click(object sender, EventArgs e)
        {
            if (posPantaloni == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Pantaloni");
                return;
            }

            if (MessageBox.Show("Eliminare l'elemento selezionato?", "Conferma",
                MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
            {
                pantaloni.RemoveAt(posPantaloni);
                posPantaloni = -1;
                SalvaPantaloni();
                VisualizzaPantaloni();
                SvuotaPantaloni();
                MessageBox.Show("Elemento eliminato correttamente");
            }
        }

        private void btnSvuotaPantaloni_Click(object sender, EventArgs e)
        {
            SvuotaPantaloni();
        }

        private void btnEsportaPantaloni_Click(object sender, EventArgs e)
        {
            EsportaPantaloni();
        }

        private void dgvPantaloni_CellClick(object sender, DataGridViewCellEventArgs e)
        {
            posPantaloni = e.RowIndex;

            if (posPantaloni < 0 || posPantaloni >= pantaloni.Count)
                return;

            MostraPantaloni(pantaloni[posPantaloni]);
        }

        // ==== Scarpe =====

        private Scarpe CreaScarpe()
        {
            return new Scarpe(txtMarcaScarpe.Text, (double)nudPrezzoScarpe.Value, cmbColoreScarpe.Text, cmbMaterialeScarpe.Text, cmbGenereScarpe.Text, cmbTipologiaScarpe.Text, (int)nudNumeroScarpe.Value, cmbAperturaScarpe.Text, cmbSuolaScarpe.Text);
        }

        private void MostraScarpe(Scarpe m)
        {
            txtMarcaScarpe.Text = m.Marca;
            nudPrezzoScarpe.Value = (decimal)m.Prezzo;
            cmbColoreScarpe.Text = m.Colore;
            cmbMaterialeScarpe.Text = m.Materiale;
            cmbGenereScarpe.Text = m.Genere;
            cmbTipologiaScarpe.Text = m.Tipologia;
            nudNumeroScarpe.Value = m.Numero;
            cmbAperturaScarpe.Text = m.Apertura;
            cmbSuolaScarpe.Text = m.Suola;
        }

        private bool chkDatiScarpe()
        {
            if (txtMarcaScarpe.Text == "")
            {
                MessageBox.Show("Inserisci la marca", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                txtMarcaScarpe.Focus();
                return false;
            }
            if (nudPrezzoScarpe.Value <= 0)
            {
                MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                nudPrezzoScarpe.Focus();
                return false;
            }
            if (cmbColoreScarpe.Text == "")
            {
                MessageBox.Show("Seleziona il colore", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbColoreScarpe.Focus();
                return false;
            }
            if (cmbMaterialeScarpe.Text == "")
            {
                MessageBox.Show("Seleziona il materiale", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbMaterialeScarpe.Focus();
                return false;
            }
            if (cmbGenereScarpe.Text == "")
            {
                MessageBox.Show("Seleziona il genere", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbGenereScarpe.Focus();
                return false;
            }
            if (cmbTipologiaScarpe.Text == "")
            {
                MessageBox.Show("Seleziona la tipologia", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTipologiaScarpe.Focus();
                return false;
            }
            if (cmbAperturaScarpe.Text == "")
            {
                MessageBox.Show("Seleziona l'apertura", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbAperturaScarpe.Focus();
                return false;
            }
            if (cmbSuolaScarpe.Text == "")
            {
                MessageBox.Show("Seleziona la suola", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbSuolaScarpe.Focus();
                return false;
            }

            return true;
        }

        private void SvuotaScarpe()
        {
            txtMarcaScarpe.Clear();
            nudPrezzoScarpe.Value = 0;
            cmbColoreScarpe.SelectedIndex = -1;
            cmbMaterialeScarpe.SelectedIndex = -1;
            cmbGenereScarpe.SelectedIndex = -1;
            cmbTipologiaScarpe.SelectedIndex = -1;
            nudNumeroScarpe.Value = 18;
            cmbAperturaScarpe.SelectedIndex = -1;
            cmbSuolaScarpe.SelectedIndex = -1;
            posScarpe = -1;
            dgvScarpe.ClearSelection();
        }

        private void VisualizzaScarpe()
        {
            dgvScarpe.Rows.Clear();
            dgvScarpe.ColumnCount = 9;
            string[] intestazioni = {"Marca", "Prezzo", "Colore", "Materiale", "Genere", "Tipologia", "Numero", "Apertura", "Suola"};

            for (int i = 0; i < intestazioni.Length; i++)
                dgvScarpe.Columns[i].HeaderText = intestazioni[i];

            foreach (Scarpe m in scarpe)
                dgvScarpe.Rows.Add(m.Marca, m.Prezzo.ToString("0.00"), m.Colore, m.Materiale, m.Genere, m.Tipologia, m.Numero.ToString(), m.Apertura, m.Suola);

            dgvScarpe.ClearSelection();

            if (posScarpe >= 0 && posScarpe < scarpe.Count)
                dgvScarpe.Rows[posScarpe].Selected = true;
        }

        private void CaricaScarpe()
        {
            scarpe.Clear();

            foreach (string riga in Leggi("Scarpe.txt"))
                scarpe.Add(Scarpe.DaRiga(riga));

            VisualizzaScarpe();
        }

        private void SalvaScarpe()
        {
            List<string> righe = new List<string>();

            foreach (Scarpe m in scarpe)
                righe.Add(m.ToRiga());

            Scrivi("Scarpe.txt", righe);
        }

        private void EsportaScarpe()
        {
            List<Indumenti> lista = new List<Indumenti>();

            foreach (Scarpe m in scarpe)
                lista.Add(m);

            EsportaXml("Scarpe.xml", "Scarpe", "Scarpa", lista);
            MessageBox.Show("Esportato il file Scarpe.xml");
        }

        private void btnInserisciScarpe_Click(object sender, EventArgs e)
        {
            if (!chkDatiScarpe())
                return;

            scarpe.Add(CreaScarpe());
            SalvaScarpe();
            VisualizzaScarpe();
            SvuotaScarpe();
            MessageBox.Show("Elemento inserito correttamente");
        }

        private void btnModificaScarpe_Click(object sender, EventArgs e)
        {
            if (posScarpe == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Scarpe");
                return;
            }

            if (!chkDatiScarpe())
                return;

            scarpe[posScarpe] = CreaScarpe();
            SalvaScarpe();
            VisualizzaScarpe();
            MessageBox.Show("Elemento modificato correttamente");
        }

        private void btnEliminaScarpe_Click(object sender, EventArgs e)
        {
            if (posScarpe == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Scarpe");
                return;
            }

            if (MessageBox.Show("Eliminare l'elemento selezionato?", "Conferma",
                MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
            {
                scarpe.RemoveAt(posScarpe);
                posScarpe = -1;
                SalvaScarpe();
                VisualizzaScarpe();
                SvuotaScarpe();
                MessageBox.Show("Elemento eliminato correttamente");
            }
        }

        private void btnSvuotaScarpe_Click(object sender, EventArgs e)
        {
            SvuotaScarpe();
        }

        private void btnEsportaScarpe_Click(object sender, EventArgs e)
        {
            EsportaScarpe();
        }

        private void dgvScarpe_CellClick(object sender, DataGridViewCellEventArgs e)
        {
            posScarpe = e.RowIndex;

            if (posScarpe < 0 || posScarpe >= scarpe.Count)
                return;

            MostraScarpe(scarpe[posScarpe]);
        }

        // ===== Giacche =====

        private Giacche CreaGiacche()
        {
            return new Giacche(txtMarcaGiacche.Text, (double)nudPrezzoGiacche.Value, cmbColoreGiacche.Text, cmbMaterialeGiacche.Text, cmbGenereGiacche.Text, cmbTipologiaGiacche.Text, cmbTagliaGiacche.Text, cmbStagioneGiacche.Text);
        }

        private void MostraGiacche(Giacche m)
        {
            txtMarcaGiacche.Text = m.Marca;
            nudPrezzoGiacche.Value = (decimal)m.Prezzo;
            cmbColoreGiacche.Text = m.Colore;
            cmbMaterialeGiacche.Text = m.Materiale;
            cmbGenereGiacche.Text = m.Genere;
            cmbTipologiaGiacche.Text = m.Tipologia;
            cmbTagliaGiacche.Text = m.Taglia;
            cmbStagioneGiacche.Text = m.Stagione;
        }

        private bool chkDatiGiacche()
        {
            if (txtMarcaGiacche.Text == "")
            {
                MessageBox.Show("Inserisci la marca", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                txtMarcaGiacche.Focus();
                return false;
            }
            if (nudPrezzoGiacche.Value <= 0)
            {
                MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                nudPrezzoGiacche.Focus();
                return false;
            }
            if (cmbColoreGiacche.Text == "")
            {
                MessageBox.Show("Seleziona il colore", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbColoreGiacche.Focus();
                return false;
            }
            if (cmbMaterialeGiacche.Text == "")
            {
                MessageBox.Show("Seleziona il materiale", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbMaterialeGiacche.Focus();
                return false;
            }
            if (cmbGenereGiacche.Text == "")
            {
                MessageBox.Show("Seleziona il genere", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbGenereGiacche.Focus();
                return false;
            }
            if (cmbTipologiaGiacche.Text == "")
            {
                MessageBox.Show("Seleziona la tipologia", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTipologiaGiacche.Focus();
                return false;
            }
            if (cmbTagliaGiacche.Text == "")
            {
                MessageBox.Show("Seleziona la taglia", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTagliaGiacche.Focus();
                return false;
            }
            if (cmbStagioneGiacche.Text == "")
            {
                MessageBox.Show("Seleziona la stagione", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbStagioneGiacche.Focus();
                return false;
            }

            return true;
        }

        private void SvuotaGiacche()
        {
            txtMarcaGiacche.Clear();
            nudPrezzoGiacche.Value = 0;
            cmbColoreGiacche.SelectedIndex = -1;
            cmbMaterialeGiacche.SelectedIndex = -1;
            cmbGenereGiacche.SelectedIndex = -1;
            cmbTipologiaGiacche.SelectedIndex = -1;
            cmbTagliaGiacche.SelectedIndex = -1;
            cmbStagioneGiacche.SelectedIndex = -1;
            posGiacche = -1;
            dgvGiacche.ClearSelection();
        }

        private void VisualizzaGiacche()
        {
            dgvGiacche.Rows.Clear();
            dgvGiacche.ColumnCount = 8;
            string[] intestazioni = {"Marca", "Prezzo", "Colore", "Materiale", "Genere", "Tipologia", "Taglia", "Stagione"};

            for (int i = 0; i < intestazioni.Length; i++)
                dgvGiacche.Columns[i].HeaderText = intestazioni[i];

            foreach (Giacche m in giacche)
                dgvGiacche.Rows.Add(m.Marca, m.Prezzo.ToString("0.00"), m.Colore, m.Materiale, m.Genere, m.Tipologia, m.Taglia, m.Stagione);

            dgvGiacche.ClearSelection();

            if (posGiacche >= 0 && posGiacche < giacche.Count)
                dgvGiacche.Rows[posGiacche].Selected = true;
        }

        private void CaricaGiacche()
        {
            giacche.Clear();

            foreach (string riga in Leggi("Giacche.txt"))
                giacche.Add(Giacche.DaRiga(riga));

            VisualizzaGiacche();
        }

        private void SalvaGiacche()
        {
            List<string> righe = new List<string>();

            foreach (Giacche m in giacche)
                righe.Add(m.ToRiga());

            Scrivi("Giacche.txt", righe);
        }

        private void EsportaGiacche()
        {
            List<Indumenti> lista = new List<Indumenti>();

            foreach (Giacche m in giacche)
                lista.Add(m);

            EsportaXml("Giacche.xml", "Giacche", "Giacca", lista);
            MessageBox.Show("Esportato il file Giacche.xml");
        }

        private void btnInserisciGiacche_Click(object sender, EventArgs e)
        {
            if (!chkDatiGiacche())
                return;

            giacche.Add(CreaGiacche());
            SalvaGiacche();
            VisualizzaGiacche();
            SvuotaGiacche();
            MessageBox.Show("Elemento inserito correttamente");
        }

        private void btnModificaGiacche_Click(object sender, EventArgs e)
        {
            if (posGiacche == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Giacche");
                return;
            }

            if (!chkDatiGiacche())
                return;

            giacche[posGiacche] = CreaGiacche();
            SalvaGiacche();
            VisualizzaGiacche();
            MessageBox.Show("Elemento modificato correttamente");
        }

        private void btnEliminaGiacche_Click(object sender, EventArgs e)
        {
            if (posGiacche == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Giacche");
                return;
            }

            if (MessageBox.Show("Eliminare l'elemento selezionato?", "Conferma",
                MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
            {
                giacche.RemoveAt(posGiacche);
                posGiacche = -1;
                SalvaGiacche();
                VisualizzaGiacche();
                SvuotaGiacche();
                MessageBox.Show("Elemento eliminato correttamente");
            }
        }

        private void btnSvuotaGiacche_Click(object sender, EventArgs e)
        {
            SvuotaGiacche();
        }

        private void btnEsportaGiacche_Click(object sender, EventArgs e)
        {
            EsportaGiacche();
        }

        private void dgvGiacche_CellClick(object sender, DataGridViewCellEventArgs e)
        {
            posGiacche = e.RowIndex;

            if (posGiacche < 0 || posGiacche >= giacche.Count)
                return;

            MostraGiacche(giacche[posGiacche]);
        }

        // ===== Borse =====

        private Borse CreaBorse()
        {
            return new Borse(txtMarcaBorse.Text, (double)nudPrezzoBorse.Value, cmbColoreBorse.Text, cmbMaterialeBorse.Text, cmbGenereBorse.Text, cmbTipoBorse.Text, cmbTagliaBorse.Text, cmbStagioneBorse.Text);
        }

        private void MostraBorse(Borse m)
        {
            txtMarcaBorse.Text = m.Marca;
            nudPrezzoBorse.Value = (decimal)m.Prezzo;
            cmbColoreBorse.Text = m.Colore;
            cmbMaterialeBorse.Text = m.Materiale;
            cmbGenereBorse.Text = m.Genere;
            cmbTipoBorse.Text = m.Tipo;
            cmbTagliaBorse.Text = m.Taglia;
            cmbStagioneBorse.Text = m.Stagione;
        }

        private bool chkDatiBorse()
        {
            if (txtMarcaBorse.Text == "")
            {
                MessageBox.Show("Inserisci la marca", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                txtMarcaBorse.Focus();
                return false;
            }
            if (nudPrezzoBorse.Value <= 0)
            {
                MessageBox.Show("Il prezzo deve essere maggiore di 0", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                nudPrezzoBorse.Focus();
                return false;
            }
            if (cmbColoreBorse.Text == "")
            {
                MessageBox.Show("Seleziona il colore", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbColoreBorse.Focus();
                return false;
            }
            if (cmbMaterialeBorse.Text == "")
            {
                MessageBox.Show("Seleziona il materiale", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbMaterialeBorse.Focus();
                return false;
            }
            if (cmbGenereBorse.Text == "")
            {
                MessageBox.Show("Seleziona il genere", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbGenereBorse.Focus();
                return false;
            }
            if (cmbTipoBorse.Text == "")
            {
                MessageBox.Show("Seleziona il tipo", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTipoBorse.Focus();
                return false;
            }
            if (cmbTagliaBorse.Text == "")
            {
                MessageBox.Show("Seleziona la taglia", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbTagliaBorse.Focus();
                return false;
            }
            if (cmbStagioneBorse.Text == "")
            {
                MessageBox.Show("Seleziona la stagione", "Errore", MessageBoxButtons.OK, MessageBoxIcon.Error);
                cmbStagioneBorse.Focus();
                return false;
            }

            return true;
        }

        private void SvuotaBorse()
        {
            txtMarcaBorse.Clear();
            nudPrezzoBorse.Value = 0;
            cmbColoreBorse.SelectedIndex = -1;
            cmbMaterialeBorse.SelectedIndex = -1;
            cmbGenereBorse.SelectedIndex = -1;
            cmbTipoBorse.SelectedIndex = -1;
            cmbTagliaBorse.SelectedIndex = -1;
            cmbStagioneBorse.SelectedIndex = -1;
            posBorse = -1;
            dgvBorse.ClearSelection();
        }

        private void VisualizzaBorse()
        {
            dgvBorse.Rows.Clear();
            dgvBorse.ColumnCount = 8;
            string[] intestazioni = {"Marca", "Prezzo", "Colore", "Materiale", "Genere", "Tipo", "Taglia", "Stagione"};

            for (int i = 0; i < intestazioni.Length; i++)
                dgvBorse.Columns[i].HeaderText = intestazioni[i];

            foreach (Borse m in borse)
                dgvBorse.Rows.Add(m.Marca, m.Prezzo.ToString("0.00"), m.Colore, m.Materiale, m.Genere, m.Tipo, m.Taglia, m.Stagione);

            dgvBorse.ClearSelection();

            if (posBorse >= 0 && posBorse < borse.Count)
                dgvBorse.Rows[posBorse].Selected = true;
        }

        private void CaricaBorse()
        {
            borse.Clear();

            foreach (string riga in Leggi("Borse.txt"))
                borse.Add(Borse.DaRiga(riga));

            VisualizzaBorse();
        }

        private void SalvaBorse()
        {
            List<string> righe = new List<string>();

            foreach (Borse m in borse)
                righe.Add(m.ToRiga());

            Scrivi("Borse.txt", righe);
        }

        private void EsportaBorse()
        {
            List<Indumenti> lista = new List<Indumenti>();

            foreach (Borse m in borse)
                lista.Add(m);

            EsportaXml("Borse.xml", "Borse", "Borsa", lista);
            MessageBox.Show("Esportato il file Borse.xml");
        }

        private void btnInserisciBorse_Click(object sender, EventArgs e)
        {
            if (!chkDatiBorse())
                return;

            borse.Add(CreaBorse());
            SalvaBorse();
            VisualizzaBorse();
            SvuotaBorse();
            MessageBox.Show("Elemento inserito correttamente");
        }

        private void btnModificaBorse_Click(object sender, EventArgs e)
        {
            if (posBorse == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Borse");
                return;
            }

            if (!chkDatiBorse())
                return;

            borse[posBorse] = CreaBorse();
            SalvaBorse();
            VisualizzaBorse();
            MessageBox.Show("Elemento modificato correttamente");
        }

        private void btnEliminaBorse_Click(object sender, EventArgs e)
        {
            if (posBorse == -1)
            {
                MessageBox.Show("Seleziona una riga dalla tabella Borse");
                return;
            }

            if (MessageBox.Show("Eliminare l'elemento selezionato?", "Conferma",
                MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
            {
                borse.RemoveAt(posBorse);
                posBorse = -1;
                SalvaBorse();
                VisualizzaBorse();
                SvuotaBorse();
                MessageBox.Show("Elemento eliminato correttamente");
            }
        }

        private void btnSvuotaBorse_Click(object sender, EventArgs e)
        {
            SvuotaBorse();
        }

        private void btnEsportaBorse_Click(object sender, EventArgs e)
        {
            EsportaBorse();
        }

        private void dgvBorse_CellClick(object sender, DataGridViewCellEventArgs e)
        {
            posBorse = e.RowIndex;

            if (posBorse < 0 || posBorse >= borse.Count)
                return;

            MostraBorse(borse[posBorse]);
        }

        // ===== GESTIONE FILE =====

        // legge tutte le righe del file e se non esiste returna una list vuota
        private static List<string> Leggi(string nomeFile)
        {
            List<string> righe = new List<string>();

            if (!File.Exists(nomeFile))
                return righe;

            using (StreamReader sr = new StreamReader(nomeFile))
                while (!sr.EndOfStream)
                {
                    string riga = sr.ReadLine();

                    if (riga != null && riga != "")
                        righe.Add(riga);
                }

            return righe;
        }

        // sovrascrive tutte le righe del file
        private static void Scrivi(string nomeFile, List<string> righe)
        {
            using (StreamWriter sw = new StreamWriter(nomeFile))
                foreach (string riga in righe)
                    sw.WriteLine(riga);
        }

        // esporta la lista di indumenti in un file XML
        // la scrittura dei campi è affidata al metodo ScriviXml della classe
        private static void EsportaXml(string nomeFile, string radice, string elemento, List<Indumenti> lista)
        {
            XmlWriterSettings impostazioni = new XmlWriterSettings();
            impostazioni.Indent = true;

            using (XmlWriter w = XmlWriter.Create(nomeFile, impostazioni))
            {
                w.WriteStartDocument();
                w.WriteStartElement(radice);

                foreach (Indumenti i in lista)
                {
                    w.WriteStartElement(elemento);
                    i.ScriviXml(w);
                    w.WriteEndElement();
                }

                w.WriteEndElement();
                w.WriteEndDocument();
            }
        }

    }
}
