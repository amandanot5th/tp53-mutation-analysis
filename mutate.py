from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

record = SeqIO.read("TP53_protein.fasta", "fasta")
seq = str(record.seq)

mutations = [("R175H", 175, "H"), ("R248Q", 248, "Q"), ("R273H", 273, "H")]
records = [record]
for name, pos, new in mutations:
    mutated = seq[:pos - 1] + new + seq[pos:]
    records.append(SeqRecord(Seq(mutated), id="TP53_" + name, description=name + " mutant"))

SeqIO.write(records, "TP53_all_versions.fasta", "fasta")
print("Saved", len(records), "sequences")