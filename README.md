\# Protein Sequence Analysis Using Biopython



\## Project Overview

This project is a Python-based bioinformatics tool that analyzes protein sequences using the Biopython library.



It accepts protein sequences directly or reads multiple protein sequences from a FASTA file.



\## Features

\- Reads protein sequences from FASTA files.

\- Supports multiple protein sequences in one FASTA file.

\- Calculates protein sequence length.

\- Calculates molecular weight.

\- Calculates theoretical isoelectric point (pI).

\- Calculates aromaticity.

\- Calculates instability index.

\- Calculates GRAVY (Grand Average of Hydropathicity).

\- Displays amino acid counts and percentages.

\- Validates protein sequences and identifies invalid characters.

\- Provides a command-line interface.



\## Technologies Used

\- Python

\- Biopython

\- FASTA format



\## Requirements

\- Python 3

\- Biopython 1.87



\## Installation



Install the required library:



```bash

pip install -r requirements.txt

```



\## Usage



\### 1. Analyze a protein sequence directly



```bash

python protein\_analyzer.py MKWVTFISLLFLFSSAYS

```



\### 2. Analyze a FASTA file



```bash

python protein\_analyzer.py --fasta sample\_protein.fasta

```



The program supports multiple protein records in a single FASTA file.



\### 3. Display help



```bash

python protein\_analyzer.py --help

```



\## Output Parameters



| Parameter | Description |

|---|---|

| Sequence Length | Total number of amino acids |

| Molecular Weight | Estimated molecular mass in Daltons |

| Theoretical pI | Estimated isoelectric point |

| Aromaticity | Fraction of aromatic amino acids |

| Instability Index | Sequence-based estimate of protein stability |

| GRAVY | Average hydropathicity of the sequence |

| Amino Acid Composition | Count and percentage of each amino acid |



\## Project Structure



```text

protein-sequence-analysis/

│

├── protein\_analyzer.py

├── sample\_protein.fasta

├── requirements.txt

└── README.md

```



\## Scientific Note

The protein properties calculated by Biopython are theoretical estimates based on the input amino acid sequence. They do not replace experimental protein characterization or structural analysis.



\## Learning Outcomes

\- Working with protein FASTA files.

\- Using Biopython for protein sequence analysis.

\- Understanding basic physicochemical properties of proteins.

\- Calculating amino acid composition.

\- Building command-line bioinformatics applications in Python.



\## Author

Shanmukh



Aspiring Bioinformatics Professional



