from Bio import SeqIO, Align
from Bio.Align import substitution_matrices

human = SeqIO.read("TP53_protein.fasta", "fasta")
others = [
    ("Mouse", SeqIO.read("mouse_p53.fasta", "fasta")),
    ("Zebrafish", SeqIO.read("zebrafish_p53.fasta", "fasta")),
]

aligner = Align.PairwiseAligner()
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
aligner.mode = "global"

hotspots = [175, 248, 273]

for name, rec in others:
    aln = aligner.align(human.seq, rec.seq)[0]
    h_row = aln[0]
    o_row = aln[1]
    matches = sum(1 for a, b in zip(h_row, o_row) if a == b)
    print(name, "p53 is", round(100 * matches / len(human.seq), 1), "% identical to human")
    pos = 0
    for a, b in zip(h_row, o_row):
        if a != "-":
            pos += 1
            if pos in hotspots:
                print("  Human position", pos, ":", a, "-> in", name, ":", b)
    print()