from Bio import Entrez, SeqIO
import pandas as pd
import matplotlib.pyplot as plt

Entrez.email = "your_email@gmail.com"
Entrez.tool = "multi_gene_analyzer"

# Example gene accession numbers
genes = [
    "NM_000546",  # TP53
    "NM_001126112",  # BRCA1 transcript
    "NM_007294"  # BRCA1 variant
]

results = []

for accession in genes:
    print("Downloading:", accession)

    handle = Entrez.efetch(
        db="nucleotide",
        id=accession,
        rettype="fasta",
        retmode="text"
    )

    record = SeqIO.read(handle, "fasta")
    handle.close()

    # Save FASTA file
    SeqIO.write(record, "data/" + accession + ".fasta", "fasta")
    seq = record.seq

    a = seq.count("A")
    t = seq.count("T")
    g = seq.count("G")
    c = seq.count("C")

    gc_content = (g + c) / len(seq) * 100

    results.append({
        "Gene_ID": record.id,
        "Length": len(seq),
        "GC_Content (%)": round(gc_content, 2)
    })

df = pd.DataFrame(results)

print("\nGene Analysis Results:\n")
print(df)

df.to_csv("results/multi_gene_results.csv", index=False)

print("\nResults saved to results/multi_gene_results.csv")

# Plot GC content comparison
plt.bar(df["Gene_ID"], df["GC_Content (%)"])
plt.title("GC Content Comparison Across Genes")
plt.xlabel("Gene")
plt.ylabel("GC Content (%)")

plt.xticks(rotation=45)

plt.show()