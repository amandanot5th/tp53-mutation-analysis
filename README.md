# TP53 Hotspot Mutation Analysis

## Question
Where do common cancer-causing TP53 mutations fall on the p53 protein, and are those positions conserved across species?

## Background
TP53 is a tumour suppressor gene. It makes the p53 protein (393 amino acids), which pauses damaged cells so their DNA can be repaired, or triggers cell death if repair is not possible. TP53 is mutated in roughly half of all human cancers.

## Methods
- Downloaded human p53 (NP_000537) and TP53 mRNA (NM_000546) from NCBI
- Downloaded mouse (P02340) and zebrafish (P79734) p53 from UniProt
- Used Python and Biopython to check the three hotspot positions, create the mutant sequences (R175H, R248Q, R273H), and compare each mutant with normal p53
- Aligned human, mouse and zebrafish p53 with a global pairwise alignment (BLOSUM62)
- Drew the p53 domains and mutation positions as an SVG plot

## Results
- Each mutant differs from normal p53 at exactly one position (R175H, R248Q, R273H)
- Mouse p53 is 77.4% identical to human p53, and zebrafish p53 is 50.9% identical
- Arginine (R) is conserved at positions 175, 248 and 273 in human, mouse and zebrafish
- All three mutations fall inside the DNA-binding domain (positions 94-292)

![p53 domains and hotspot mutations](p53_plot.svg)

## Conclusion
The three hotspot mutations all sit in the DNA-binding domain, at arginines that have stayed the same in species that diverged hundreds of millions of years ago. Such strong conservation suggests these residues are important for p53's function, which fits with mutations at these positions causing loss of function and contributing to cancer.

## Limitations
- This is a sequence-level analysis only, and no protein structure or lab data was used
- Only three mutations and three species were compared

## Files
- Python scripts (main folder): check.py, mutate.py, align.py, compare.py, plot.py
- Data and results (main folder): FASTA files for human, mouse and zebrafish p53, and the plot (p53_plot.svg)
