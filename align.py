from Bio import SeqIO
from Bio import Align

records = list(SeqIO.parse("TP53_all_versions.fasta", "fasta"))
normal = records[0]

aligner = Align.PairwiseAligner()
aligner.mode = "global"

for mutant in records[1:]:
    score = aligner.score(normal.seq, mutant.seq)
    print("Comparing normal p53 with", mutant.id)
    print("  Alignment score:", score, "out of", len(normal.seq))
    for i in range(len(normal.seq)):
        if normal.seq[i] != mutant.seq[i]:
            print("  Difference at position", i + 1, ":", normal.seq[i], "->", mutant.seq[i])
    print()