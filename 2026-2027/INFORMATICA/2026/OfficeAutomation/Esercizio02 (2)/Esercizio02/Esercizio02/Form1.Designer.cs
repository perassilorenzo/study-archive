namespace Esercizio02
{
    partial class Form1
    {
        /// <summary>
        /// Variabile di progettazione necessaria.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Pulire le risorse in uso.
        /// </summary>
        /// <param name="disposing">ha valore true se le risorse gestite devono essere eliminate, false in caso contrario.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Codice generato da Progettazione Windows Form

        /// <summary>
        /// Metodo necessario per il supporto della finestra di progettazione. Non modificare
        /// il contenuto del metodo con l'editor di codice.
        /// </summary>
        private void InitializeComponent()
        {
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(Form1));
            this.btnCreaExcel = new System.Windows.Forms.Button();
            this.lstDatiExcel = new System.Windows.Forms.ListBox();
            this.btnLeggeExcel = new System.Windows.Forms.Button();
            this.SuspendLayout();
            // 
            // btnCreaExcel
            // 
            this.btnCreaExcel.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.btnCreaExcel.Location = new System.Drawing.Point(23, 31);
            this.btnCreaExcel.Name = "btnCreaExcel";
            this.btnCreaExcel.Size = new System.Drawing.Size(98, 49);
            this.btnCreaExcel.TabIndex = 0;
            this.btnCreaExcel.Text = "Crea EXCEL";
            this.btnCreaExcel.UseVisualStyleBackColor = true;
            this.btnCreaExcel.Click += new System.EventHandler(this.btnCreaExcel_Click);
            // 
            // lstDatiExcel
            // 
            this.lstDatiExcel.FormattingEnabled = true;
            this.lstDatiExcel.Location = new System.Drawing.Point(296, 31);
            this.lstDatiExcel.Name = "lstDatiExcel";
            this.lstDatiExcel.Size = new System.Drawing.Size(422, 134);
            this.lstDatiExcel.TabIndex = 2;
            // 
            // btnLeggeExcel
            // 
            this.btnLeggeExcel.Font = new System.Drawing.Font("Microsoft Sans Serif", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.btnLeggeExcel.Location = new System.Drawing.Point(156, 31);
            this.btnLeggeExcel.Name = "btnLeggeExcel";
            this.btnLeggeExcel.Size = new System.Drawing.Size(98, 49);
            this.btnLeggeExcel.TabIndex = 3;
            this.btnLeggeExcel.Text = "Legge EXCEL";
            this.btnLeggeExcel.UseVisualStyleBackColor = true;
            this.btnLeggeExcel.Click += new System.EventHandler(this.btnLeggeExcel_Click);
            // 
            // Form1
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(736, 182);
            this.Controls.Add(this.btnLeggeExcel);
            this.Controls.Add(this.lstDatiExcel);
            this.Controls.Add(this.btnCreaExcel);
            this.Icon = ((System.Drawing.Icon)(resources.GetObject("$this.Icon")));
            this.Name = "Form1";
            this.Text = "Esercizio 2 - Office Automation - EXCEL";
            this.ResumeLayout(false);

        }

        #endregion

        private System.Windows.Forms.Button btnCreaExcel;
        private System.Windows.Forms.ListBox lstDatiExcel;
        private System.Windows.Forms.Button btnLeggeExcel;
    }
}

