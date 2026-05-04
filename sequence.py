
import matplotlib.pyplot as plt

class Sequence:
    def __init__(self, name, sequence):
        self.name = name
        self.sequence = sequence.upper()   # vždy uložíme velkými písmeny

    def length(self):
        return len(self.sequence)

    def __str__(self):
        return f"[{self.name}] délka={self.length()} nt, začátek: {self.sequence[:8]}..."

class DNASequence(Sequence):
    def __init__(self, name, sequence):
        super().__init__(name, sequence)

    def gc_content(self):
        gc = self.sequence.count("G") + self.sequence.count("C")
        return gc / len(self.sequence)

    def base_counts(self):
        dna_base = {"A":0,"C":0,"G":0,"T":0}

        dna_base["A"] = self.sequence.count("A")
        dna_base["C"] = self.sequence.count("C")
        dna_base["G"] = self.sequence.count("G")
        dna_base["T"] = self.sequence.count("T")

        return dna_base

    def plot_composition(self):
        counts = self.base_counts()
        bases = ["A", "C", "G", "T"]
        values = [counts[b] for b in bases]
        colors = ["tab:green", "tab:blue", "tab:orange", "tab:red"]

        plt.figure(figsize=(5, 3))
        plt.bar(bases, values, color=colors, edgecolor="black")
        plt.title(f"Složení bází: {self.name}")
        plt.ylabel("Počet")
        plt.tight_layout()
        plt.show()

    def is_valid(self):
        stat = ""
        for i in self.sequence:
            if i not in ("A", "C", "G", "T"):
                stat = "False"
                break
            else:
                stat = "True"
        return stat

    def to_rna(self):
        return RNASequence(self.name, self.sequence.replace("T", "U"))

class RNASequence(Sequence):
    def __init__(self, name, sequence):
        super().__init__(name, sequence)

    def is_valid(self):
        stat = ""
        for i in self.sequence:
            if i not in ("A", "C", "G", "U"):
                stat = "False"
                break
            else:
                stat = "True"
        return stat

    def codons(self):
        return [self.sequence[i:i + 3] for i in range(0, len(self.sequence) - 2, 3)]

    def find_start_codon(self):
        return self.sequence.find("AUG")

"""
rna = RNASequence("mini", "AUGGCUUAA")
print(rna.codons())   # ["AUG", "GCU", "UAA"]

rna2 = RNASequence("zbytek", "AUGGCUUA")
print(rna2.codons())  # ["AUG", "GCU"]   — poslední dvě písmena netvoří celý kodon

rna = RNASequence("gen", "CCAUGGCUUAA")
print(rna.find_start_codon())   # 2   — AUG začíná na indexu 2


seq = Sequence("testovací", "acgtagctagc")
print(seq)            # [testovací] délka=11 nt, začátek: ACGTAGCT...
print(seq.length())   # 11
print(seq.sequence)   # ACGTAGCTAGC – automaticky převedeno na velká písmena

dna1 = DNASequence("platná",   "ACGCTAGCTAGC")
print(f"Dna1 :{dna1.is_valid()}")    # True
dna2 = DNASequence("neplatná", "ACGCNTAGCTAGC")   # N = neznámá báze
print(f"Dna2 :{dna2.is_valid()}")   # False

dna = DNASequence("mini", "ACCTTTTGTCA")
print(dna.base_counts())   # {"A": 1, "C": 2, "G": 3, "T": 2}
print(dna.gc_content())
dna.plot_composition()
"""

dna1 = DNASequence("gen_01", "CCATGGCTTAA")

rna = dna1.to_rna()
print(rna)                          # __str__ zděděné ze Sequence
print(rna.is_valid())               # True
print(rna.find_start_codon())       # pozice prvního AUG
print(rna.codons())                 # seznam kodonů


dna2 = DNASequence("gen_02", "AAGTCTTTGTC")

rna = dna2.to_rna()
print(rna)                          # __str__ zděděné ze Sequence
print(rna.is_valid())               # True
print(rna.find_start_codon())       # pozice prvního AUG
print(rna.codons())                 # seznam kodonů