CODON_TABLE = {
    "UUU": "Phe", "UUC": "Phe",
    "UUA": "Leu", "UUG": "Leu",
    "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
    "AUU": "Ile", "AUC": "Ile", "AUA": "Ile",
    "AUG": "Met",
    "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",

    "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
    "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
    "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",

    "UAU": "Tyr", "UAC": "Tyr",
    "UAA": "STOP", "UAG": "STOP",
    "CAU": "His", "CAC": "His",
    "CAA": "Gln", "CAG": "Gln",

    "AAU": "Asn", "AAC": "Asn",
    "AAA": "Lys", "AAG": "Lys",

    "GAU": "Asp", "GAC": "Asp",
    "GAA": "Glu", "GAG": "Glu",

    "UGU": "Cys", "UGC": "Cys",
    "UGA": "STOP",
    "UGG": "Trp",

    "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
    "AGU": "Ser", "AGC": "Ser",
    "AGA": "Arg", "AGG": "Arg",

    "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly"
}


print("🧬 DNA → PROTEIN TRANSLATOR")
print("=" * 40)

dna = input("Enter a DNA coding sequence: ").upper().replace(" ", "")

if not dna:
    print("❌ No DNA sequence entered.")

elif any(base not in "ATCG" for base in dna):
    print("❌ Invalid DNA sequence.")
    print("Only A, T, C and G are allowed.")

else:
    # DNA → mRNA
    mrna = dna.replace("T", "U")

    print("\n🧪 TRANSCRIPTION")
    print("-" * 40)
    print("DNA : ", dna)
    print("mRNA:", mrna)

    # Split mRNA into codons
    codons = [
        mrna[i:i + 3]
        for i in range(0, len(mrna) - 2, 3)
    ]

    print("\n🔬 CODONS")
    print("-" * 40)
    print(" ".join(codons))

    # Translate codons
    protein = []

    for codon in codons:
        amino_acid = CODON_TABLE[codon]

        if amino_acid == "STOP":
            protein.append("STOP")
            break

        protein.append(amino_acid)

    print("\n🧬 PROTEIN")
    print("-" * 40)
    print(" → ".join(protein))

    print("\n📊 RESULTS")
    print("-" * 40)
    print(f"DNA length: {len(dna)} bases")
    print(f"Codons translated: {len(protein)}")
    print(f"Amino acids produced: {len(protein) - ('STOP' in protein)}")

    if "STOP" in protein:
        print("🛑 Stop codon detected.")
    else:
        print("⚠️ No stop codon detected.")

    print("\n✅ Translation complete!")
