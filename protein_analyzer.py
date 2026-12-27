
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from Bio import SeqIO
from collections import Counter
import argparse
import sys


def analyze_protein(sequence, name="Protein"):
    sequence = str(sequence).strip().upper()

    valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWY")

    if not sequence:
        raise ValueError("Protein sequence cannot be empty.")

    invalid = set(sequence) - valid_amino_acids

    if invalid:
        raise ValueError(
            f"Invalid amino acid characters: {', '.join(sorted(invalid))}"
        )

    protein = ProteinAnalysis(sequence)

    print(f"\n========== PROTEIN ANALYSIS: {name} ==========")
    print("Sequence length:", len(sequence))
    print("Molecular weight:", round(protein.molecular_weight(), 2), "Da")
    print("Theoretical isoelectric point (pI):", round(protein.isoelectric_point(), 2))
    print("Aromaticity:", round(protein.aromaticity(), 4))
    print("Instability index:", round(protein.instability_index(), 2))
    print("GRAVY:", round(protein.gravy(), 4))

    print("\n========== AMINO ACID COMPOSITION ==========")

    counts = Counter(sequence)

    for amino_acid in sorted(valid_amino_acids):
        count = counts.get(amino_acid, 0)
        percentage = (count / len(sequence)) * 100
        print(f"{amino_acid}: {count} ({percentage:.2f}%)")

    print("\nAnalysis completed successfully!")


def analyze_fasta(filename):
    records = list(SeqIO.parse(filename, "fasta"))

    if not records:
        raise ValueError("No protein sequences found in the FASTA file.")

    print(f"Found {len(records)} protein sequence(s) in {filename}.")

    for record in records:
        analyze_protein(record.seq, record.id)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze protein sequences using Biopython."
    )

    parser.add_argument(
        "sequence",
        nargs="?",
        help="Protein sequence using standard amino acid letters."
    )

    parser.add_argument(
        "--fasta",
        help="Path to a protein FASTA file."
    )

    args = parser.parse_args()

    if bool(args.sequence) == bool(args.fasta):
        parser.error("Provide either a protein sequence or --fasta FILE.")

    try:
        if args.fasta:
            analyze_fasta(args.fasta)
        else:
            analyze_protein(args.sequence)

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

