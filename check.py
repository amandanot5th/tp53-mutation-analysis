from Bio import SeqIO

record = SeqIO.read("TP53_protein.fasta", "fasta")
seq = str(record.seq)

print("Length:", len(seq))
for name, pos in [("R175H", 175), ("R248Q", 248), ("R273H", 273)]:
    print(name, "-> position", pos, "is", seq[pos - 1])