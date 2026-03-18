# 🧬 NCBI Multi-Gene Analyzer

A Python-based bioinformatics pipeline that downloads gene sequences from the NCBI database and performs nucleotide composition analysis, including GC content computation and visualization.

---

## 🚀 Features

* 🔗 Fetch gene sequences directly from NCBI
* 🧬 Analyze nucleotide composition (A, T, G, C)
* 📊 Compute GC content for multiple genes
* 📈 Visualize GC content across genes
* 💾 Export results to CSV for further analysis

---

## 🧪 Technologies Used

* Python
* Biopython
* Pandas
* Matplotlib

---

## 📂 Project Structure

```
ncbi-gene-analyzer
│
├── src/
│   └── gene_analyzer.py
│
├── data/           # (ignored in GitHub)
├── results/
│   └── multi_gene_results.csv
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python src/gene_analyzer.py
```

---

## 📊 Example Output

The program generates:

* A CSV file containing:

  * Gene ID
  * Sequence length
  * GC content

* A bar chart comparing GC content across genes

---

## 🌐 Data Source

All gene sequences are retrieved from the NCBI nucleotide database.

---

## 👨‍🔬 Author

**Ayodele Ayotunde Paul**

* MSc Biotechnology & Molecular Biology
* Aspiring Computational Biochemist

---

## ⭐ Future Improvements

* Accept gene names instead of accession numbers
* Batch analysis of large gene datasets
* Advanced statistical visualization
* Command-line interface (CLI)

---

## 📌 Note

This project is part of a learning journey into bioinformatics and computational biology.
