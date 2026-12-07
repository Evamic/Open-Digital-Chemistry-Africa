"""Build the 6 educational Jupyter notebooks for Open-Digital-Chemistry-Africa."""

from pathlib import Path
import nbformat as nbf

REPO_DIR = Path(__file__).resolve().parent.parent
NB_DIR = REPO_DIR / "notebooks"
NB_DIR.mkdir(parents=True, exist_ok=True)


def md(text: str):
    return nbf.v4.new_markdown_cell(text.strip() + "\n")


def code(src: str):
    return nbf.v4.new_code_cell(src.strip() + "\n")


def save_nb(cells, filename: str) -> None:
    nb = nbf.v4.new_notebook()
    nb["cells"] = cells
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "version": "3.12",
        },
    }
    out_path = NB_DIR / filename
    with open(out_path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Wrote {out_path}")


# ---------------------------------------------------------------------------
# MODULE 1: Introduction to Python for Chemists
# ---------------------------------------------------------------------------
def build_nb1() -> None:
    cells = [
        md("""
# Module 1: Introduction to Python for Chemists

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)  
**Target Environment:** Google Colab / Jupyter Notebook (Python 3.10+)

## Learning Objectives
By completing this notebook, you will be able to:
1. Store and manipulate chemical quantities using Python variables and core data types (`int`, `float`, `str`, `bool`).
2. Organise molecular and experimental records using lists and dictionaries.
3. Write reusable Python functions for routine chemical calculations (molarity, dilution, Beer-Lambert concentration, and percent yield).
4. Import standard scientific libraries (`math`, `csv`, `numpy`, `pandas`).
5. Read an experimental reagent inventory from a CSV file, compute solution concentrations, and export a processed CSV report.
"""),
        md("""
## 0. Environment Setup (Google Colab & Local Jupyter)
The cell below works in both **Google Colab** and a **local Jupyter** installation. It imports core packages and resolves the path to `datasets/sample_reagents_inventory.csv` (with a built-in fallback copy if you run this notebook standalone in Colab before cloning the repository).
"""),
        code("""
import sys
import math
from pathlib import Path
import numpy as np
import pandas as pd

print(f"Python version: {sys.version.split()[0]}")
print(f"NumPy version : {np.__version__}")
print(f"Pandas version: {pd.__version__}")

# Locate the dataset locally or create a standalone copy in Colab
DATA_CANDIDATES = [
    Path("../datasets/sample_reagents_inventory.csv"),
    Path("datasets/sample_reagents_inventory.csv"),
    Path("sample_reagents_inventory.csv"),
]
DATA_PATH = next((p for p in DATA_CANDIDATES if p.exists()), None)

if DATA_PATH is None:
    DATA_PATH = Path("sample_reagents_inventory.csv")
    fallback_csv = \"\"\"reagent_name,formula,molar_mass_g_mol,weighed_mass_g,purity_pct,hazard_class,target_volume_L
Sodium chloride,NaCl,58.44,29.22,99.5,Non-hazardous,0.50
Potassium hydroxide,KOH,56.11,11.22,85.0,Corrosive,0.25
Copper(II) sulfate pentahydrate,CuSO4.5H2O,249.68,12.48,98.5,Irritant/Env,0.50
L-Ascorbic acid,C6H8O6,176.12,1.76,99.0,Non-hazardous,0.10
Potassium permanganate,KMnO4,158.03,1.58,99.0,Oxidizer,1.00
\"\"\"
    DATA_PATH.write_text(fallback_csv, encoding="utf-8")
    print(f"Standalone fallback dataset written to: {DATA_PATH.resolve()}")
else:
    print(f"Loaded repository dataset from: {DATA_PATH.resolve()}")
"""),
        md("""
## 1. Variables, Data Types, and Stoichiometric Arithmetic
In Python, variables bind names to values without needing manual type declarations. Core types include:
- `str` (text): chemical names, formulas, SMILES strings
- `float` (decimal numbers): molar mass, absorbance, pH, mass in grams
- `int` (whole numbers): atomic number, carbon count, replicate index
- `bool` (logical flags): `True` / `False` for hazard or quality-control checks
"""),
        code("""
# Chemical variables for L-ascorbic acid (Vitamin C)
compound_name = "L-Ascorbic acid"      # str
molecular_formula = "C6H8O6"           # str
carbon_atoms = 6                       # int
molar_mass_g_mol = 176.12              # float (g/mol)
weighed_mass_g = 0.8806                # float (g)
solution_volume_L = 0.250              # float (L)
is_water_soluble = True                # bool

# Stoichiometric calculations
moles = weighed_mass_g / molar_mass_g_mol
molarity_M = moles / solution_volume_L

print(f"Compound: {compound_name} ({molecular_formula})")
print(f"Moles of solute: {moles:.5f} mol")
print(f"Molarity (M)   : {molarity_M:.4f} mol/L")
"""),
        md("""
## 2. Lists and Dictionaries for Chemical Data
- A **list** stores an ordered sequence (for example, triplicate titration volumes in mL).
- A **dictionary** maps keys to values (for example, element symbols to atomic weights, or compound names to molecular properties).
"""),
        code("""
# List of replicate titre values (mL) from an acid-base titration
titre_volumes_mL = [24.85, 24.90, 24.80, 24.95]

mean_titre = sum(titre_volumes_mL) / len(titre_volumes_mL)
print("Replicate titres (mL):", titre_volumes_mL)
print(f"Mean titre: {mean_titre:.2f} mL (n = {len(titre_volumes_mL)})")

# Dictionary mapping elements to standard atomic weights (g/mol)
atomic_weights = {
    "H": 1.008,
    "C": 12.011,
    "N": 14.007,
    "O": 15.999,
    "Na": 22.990,
    "Cl": 35.453,
}

# Compute molar mass of aspirin (C9H8O4) from dictionary lookup
aspirin_mw = 9 * atomic_weights["C"] + 8 * atomic_weights["H"] + 4 * atomic_weights["O"]
print(f"Calculated molar mass of Aspirin (C9H8O4): {aspirin_mw:.3f} g/mol")
"""),
        md("""
## 3. Writing Reusable Chemistry Functions
Functions let you package equations once and reuse them across dozens of samples without copy-paste errors. Notice how we include docstrings and input validation (`if volume_L <= 0: raise ValueError(...)`).
"""),
        code("""
def calculate_molarity(mass_g: float, molar_mass_g_mol: float, volume_L: float, purity_pct: float = 100.0) -> float:
    \"\"\"Return molarity (mol/L) accounting for reagent purity (% w/w).\"\"\"
    if molar_mass_g_mol <= 0 or volume_L <= 0:
        raise ValueError("Molar mass and volume must be strictly positive.")
    effective_mass_g = mass_g * (purity_pct / 100.0)
    moles = effective_mass_g / molar_mass_g_mol
    return moles / volume_L


def calculate_dilution_volume(c1_M: float, c2_M: float, v2_mL: float) -> float:
    \"\"\"Return stock volume V1 (mL) required via C1 * V1 = C2 * V2.\"\"\"
    if c1_M <= 0:
        raise ValueError("Stock concentration C1 must be positive.")
    return (c2_M * v2_mL) / c1_M


def beer_lambert_concentration(absorbance: float, epsilon_L_mol_cm: float, path_length_cm: float = 1.0) -> float:
    \"\"\"Compute analyte concentration (mol/L) from Beer-Lambert law A = epsilon * b * c.\"\"\"
    return absorbance / (epsilon_L_mol_cm * path_length_cm)


# Example usage
stock_M = calculate_molarity(mass_g=11.22, molar_mass_g_mol=56.11, volume_L=0.25, purity_pct=85.0)
v1_mL = calculate_dilution_volume(c1_M=stock_M, c2_M=0.10, v2_mL=100.0)
conc_dye = beer_lambert_concentration(absorbance=0.452, epsilon_L_mol_cm=1.85e4, path_length_cm=1.0)

print(f"KOH stock molarity (85% purity): {stock_M:.4f} M")
print(f"Volume of stock needed for 100 mL of 0.10 M KOH: {v1_mL:.2f} mL")
print(f"Dye concentration via Beer-Lambert: {conc_dye:.3e} M")
"""),
        md("""
## 4. Reading and Writing CSV Files with Pandas
Laboratory instruments and reagent logs commonly export Comma-Separated Values (`.csv`) files. Below, we load `sample_reagents_inventory.csv`, calculate the purity-corrected molarity for every reagent, filter hazardous entries, and save a new CSV file.
"""),
        code("""
reagents_df = pd.read_csv(DATA_PATH)

# Vectorised calculation across all rows
reagents_df["effective_mass_g"] = (
    reagents_df["weighed_mass_g"] * (reagents_df["purity_pct"] / 100.0)
).round(3)

reagents_df["molarity_mol_L"] = (
    (reagents_df["effective_mass_g"] / reagents_df["molar_mass_g_mol"])
    / reagents_df["target_volume_L"]
).round(4)

print("Processed Reagent Inventory:")
display(reagents_df[["reagent_name", "formula", "purity_pct", "target_volume_L", "molarity_mol_L", "hazard_class"]])

# Export summary CSV
out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)
out_csv = out_dir / "reagent_molarity_summary.csv"
reagents_df.to_csv(out_csv, index=False)
print(f"Saved summary to: {out_csv.resolve()}")
"""),
        md("""
## 5. Practice Exercises
Complete the exercises below directly in the next code cell:
1. **Percent Yield:** Write a function `percent_yield(actual_g, theoretical_g)` and test it for an aspirin synthesis where `actual_g = 1.92` and `theoretical_g = 2.45`.
2. **Buffer pH:** Using `math.log10`, write a function implementing the Henderson-Hasselbalch equation $\\text{pH} = \\text{p}K_a + \\log_{10}([\\text{A}^-]/[\\text{HA}])$ for an acetate buffer ($\\text{p}K_a = 4.76$, $[\\text{A}^-] = 0.15\\text{ M}$, $[\\text{HA}] = 0.10\\text{ M}$).
3. **CSV Filtering:** Filter `reagents_df` to display only reagents whose `molarity_mol_L` is greater than `0.15` M.

*Expected outputs are shown below so you can verify your solution.*
"""),
        code("""
# Worked solution check for Exercises 1-3
def percent_yield(actual_g: float, theoretical_g: float) -> float:
    return (actual_g / theoretical_g) * 100.0

def henderson_hasselbalch(pka: float, base_M: float, acid_M: float) -> float:
    return pka + math.log10(base_M / acid_M)

print(f"Exercise 1 - Aspirin percent yield: {percent_yield(1.92, 2.45):.2f}%")
print(f"Exercise 2 - Acetate buffer pH    : {henderson_hasselbalch(4.76, 0.15, 0.10):.2f}")

high_molarity = reagents_df[reagents_df["molarity_mol_L"] > 0.15]
print(f"Exercise 3 - Reagents > 0.15 M    : {len(high_molarity)} found")
display(high_molarity[["reagent_name", "molarity_mol_L"]])
"""),
        md("""
## 6. Troubleshooting Guidance
- **`FileNotFoundError` when reading CSVs:** Check your working directory with `Path.cwd()`. In Google Colab, uploaded files live in `/content/`.
- **`NameError`:** Ensure you executed earlier cells in top-to-bottom order (`Runtime -> Run before` in Colab).
- **`ZeroDivisionError`:** Check that `volume_L` or `molar_mass_g_mol` is not zero before dividing.

## References
1. Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2
2. McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61. https://doi.org/10.25080/Majora-92bf1922-00a
3. Weiss, C. J. (2021). A Creative Commons Textbook for Teaching Scientific Computing to Chemistry Students with Python and Jupyter Notebooks. *Journal of Chemical Education*, 98(2), 489–494. https://doi.org/10.1021/acs.jchemed.0c01071
"""),
    ]
    save_nb(cells, "01_Python_for_Chemists.ipynb")


# ---------------------------------------------------------------------------
# MODULE 2: Introduction to Cheminformatics Using RDKit
# ---------------------------------------------------------------------------
def build_nb2() -> None:
    cells = [
        md("""
# Module 2: Introduction to Cheminformatics Using RDKit

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)  
**Target Environment:** Google Colab / Jupyter Notebook (Python 3.10+, RDKit)

## Learning Objectives
By completing this notebook, you will be able to:
1. Explain how chemical structures are encoded as machine-readable **SMILES** strings (Weininger, 1988).
2. Parse, validate, and canonicalise SMILES strings using **RDKit**.
3. Generate 2D molecular structure depictions directly inside a Python notebook.
4. Calculate key physicochemical descriptors—molecular formula, molecular weight (`MW`), hydrogen-bond donors (`HBD`), hydrogen-bond acceptors (`HBA`), Wildman–Crippen $\\log P$ (`cLogP`), and Topological Polar Surface Area (`TPSA`)—and interpret their chemical and pharmaceutical significance.
5. Compute **Morgan (circular) fingerprints** and evaluate structural similarity using the **Tanimoto coefficient**.
"""),
        md("""
## 0. Colab-Ready Installation & Imports
Google Colab does not pre-install RDKit by default. The cell below checks whether `rdkit` is installed and runs `pip install -q rdkit` automatically if needed.
"""),
        code("""
import importlib.util
import subprocess
import sys

if importlib.util.find_spec("rdkit") is None:
    print("Installing RDKit for Google Colab...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "rdkit"])

import rdkit
from rdkit import Chem, DataStructs
from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors, Draw, rdFingerprintGenerator
import pandas as pd
import numpy as np
from IPython.display import display

print(f"RDKit version: {rdkit.__version__}")
"""),
        md("""
## 1. SMILES Notation and Molecular Parsing
**SMILES** (Simplified Molecular-Input Line-Entry System) represents 2D molecular graphs as compact ASCII text strings:
- Atoms are written by element symbol (`C`, `N`, `O`; aromatic atoms in lowercase `c`, `n`).
- Branches are enclosed in parentheses, e.g., `CC(=O)O` for acetic acid.
- Ring closures use matching digits, e.g., `c1ccccc1` for benzene.

In RDKit, `Chem.MolFromSmiles()` converts a SMILES string into a molecular graph object and returns `None` if the valence or syntax is invalid.
"""),
        code("""
# Authentic reference molecules (including the 5 required core molecules + 2 additional examples)
molecules_data = [
    ("Aspirin", "CC(=O)Oc1ccccc1C(=O)O"),
    ("Paracetamol", "CC(=O)Nc1ccc(O)cc1"),
    ("Caffeine", "Cn1cnc2c1c(=O)n(C)c(=O)n2C"),
    ("D-Glucose", "OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"),
    ("Ibuprofen", "CC(C)Cc1ccc(C(C)C(=O)O)cc1"),
    ("L-Ascorbic Acid", "O[C@@H]([C@H]1OC(=O)C(O)=C1O)CO"),
    ("Artemisinin", "C[C@@H]1CC[C@H]2[C@@H](C)C(=O)O[C@@H]3O[C@@]4(C)CC[C@@H]1[C@@]23OO4"),
]

mols = []
for name, smi in molecules_data:
    mol = Chem.MolFromSmiles(smi)
    assert mol is not None, f"Failed to parse {name}"
    canon = Chem.MolToSmiles(mol, isomericSmiles=True)
    mols.append((name, mol, canon))
    print(f"{name:16s} -> Canonical SMILES: {canon}")

# Demonstrate invalid SMILES detection (pentavalent carbon)
bad_smiles = "C(C)(C)(C)(C)C"
print("\\nTesting invalid SMILES 'C(C)(C)(C)(C)C':", Chem.MolFromSmiles(bad_smiles))
"""),
        md("""
## 2. 2D Molecular Visualisation
RDKit renders clean 2D chemical structures directly in notebooks via `Draw.MolsToGridImage`.
"""),
        code("""
img = Draw.MolsToGridImage(
    [m for _, m, _ in mols],
    molsPerRow=4,
    subImgSize=(260, 220),
    legends=[name for name, _, _ in mols],
)
display(img)
"""),
        md("""
## 3. Physicochemical Descriptors and Their Chemical Significance
Let us compute six foundational descriptors for each molecule:
1. **Molecular Formula (`CalcMolFormula`)**: Atomic composition; confirms stoichiometry and identity.
2. **Molecular Weight (`MW`, g/mol)**: Influences diffusion, membrane permeation, and volatility. Lipinski's Rule of 5 sets `MW <= 500` Da as a typical oral drug-likeness threshold (Lipinski et al., 2001).
3. **Hydrogen-Bond Donors (`HBD`)**: Count of `-OH` and `-NH` groups capable of donating protons in hydrogen bonding (`<= 5` in Lipinski's rule). Higher HBD increases aqueous solvation energy and lowers passive membrane permeability.
4. **Hydrogen-Bond Acceptors (`HBA`)**: Count of nitrogen and oxygen atoms with lone pairs (`<= 10` in Lipinski's rule). Governs polar interactions with solvents and biological targets.
5. **Wildman–Crippen $\\log P$ (`cLogP`)**: Estimated octanol–water partition coefficient ($\\log_{10}(C_{\\text{octanol}}/C_{\\text{water}})$). Negative values indicate hydrophilicity (e.g., D-glucose, L-ascorbic acid); positive values indicate lipophilicity (e.g., ibuprofen).
6. **Topological Polar Surface Area (`TPSA`, $\\text{\\AA}^2$)**: Sum of surface contributions from polar atoms (N, O, and attached H; Ertl et al., 2000). Values $< 140\\text{ \\AA}^2$ generally favour oral absorption, and $< 90\\text{ \\AA}^2$ favour blood–brain barrier penetration.
"""),
        code("""
records = []
for name, mol, canon in mols:
    formula = rdMolDescriptors.CalcMolFormula(mol)
    mw = round(Descriptors.MolWt(mol), 2)
    hbd = Lipinski.NumHDonors(mol)
    hba = Lipinski.NumHAcceptors(mol)
    clogp = round(Descriptors.MolLogP(mol), 2)
    tpsa = round(rdMolDescriptors.CalcTPSA(mol), 2)
    ro5_violations = sum([mw > 500, hbd > 5, hba > 10, clogp > 5])
    records.append({
        "Compound": name,
        "Formula": formula,
        "MW (g/mol)": mw,
        "HBD": hbd,
        "HBA": hba,
        "cLogP": clogp,
        "TPSA (A^2)": tpsa,
        "Ro5 Violations": ro5_violations,
    })

desc_df = pd.DataFrame(records)
display(desc_df)
"""),
        md("""
## 4. Molecular Fingerprints and Tanimoto Similarity
To compare chemical structures quantitatively or feed them into machine learning models, RDKit encodes circular atom neighbourhoods into binary bit vectors called **Morgan fingerprints** (analogous to ECFP4 when `radius=2`; Rogers & Hahn, 2010).

The **Tanimoto similarity** $T(A, B) = \\frac{|A \\cap B|}{|A \\cup B|}$ ranges from `0.0` (no shared fingerprint bits) to `1.0` (identical bit sets). Notice below that **Aspirin** and **Paracetamol** (both small para/ortho-substituted benzene analgesics) share higher structural similarity with each other than with **D-Glucose** (a polar pyranose sugar).
"""),
        code("""
# Modern RDKit Morgan fingerprint generator (radius=2 corresponds to ECFP4)
mfpgen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
fps = {name: mfpgen.GetFingerprint(mol) for name, mol, _ in mols}

names = [name for name, _, _ in mols]
sim_matrix = pd.DataFrame(index=names, columns=names, dtype=float)
for n1 in names:
    for n2 in names:
        sim_matrix.loc[n1, n2] = round(DataStructs.TanimotoSimilarity(fps[n1], fps[n2]), 3)

print("Pairwise Tanimoto Similarity Matrix (Morgan radius=2, 2048 bits):")
display(sim_matrix)
"""),
        md("""
## 5. Practice Exercises
1. Parse **vanillin** (`COc1cc(C=O)ccc1O`) and **vanillic acid** (`COc1cc(C(=O)O)ccc1O`) in RDKit. Compute their `MW`, `cLogP`, `TPSA`, and pairwise Tanimoto similarity.
2. Explain chemically why oxidising vanillin's aldehyde group (`-CHO`) to vanillic acid's carboxylic acid (`-COOH`) increases `TPSA` and `HBD` while decreasing `cLogP`.
"""),
        code("""
vanillin = Chem.MolFromSmiles("COc1cc(C=O)ccc1O")
vanillic_acid = Chem.MolFromSmiles("COc1cc(C(=O)O)ccc1O")

for label, m in [("Vanillin", vanillin), ("Vanillic acid", vanillic_acid)]:
    print(
        f"{label:14s} | Formula: {rdMolDescriptors.CalcMolFormula(m):8s} | "
        f"MW: {Descriptors.MolWt(m):.2f} | HBD: {Lipinski.NumHDonors(m)} | "
        f"cLogP: {Descriptors.MolLogP(m):.2f} | TPSA: {rdMolDescriptors.CalcTPSA(m):.2f} A^2"
    )

sim_van = DataStructs.TanimotoSimilarity(mfpgen.GetFingerprint(vanillin), mfpgen.GetFingerprint(vanillic_acid))
print(f"Tanimoto similarity (Vanillin vs Vanillic acid): {sim_van:.3f}")
"""),
        md("""
## 6. Troubleshooting Guidance
- **`RDKit` returns `None` from `MolFromSmiles`:** Check ring-closure digit pairs, unclosed parentheses, or aromatic lowercase atoms without valid Kekule assignment.
- **Deprecation warning on `AllChem.GetMorganFingerprintAsBitVect`:** RDKit 2024+ prefers `rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)`.

## References
1. Landrum, G., et al. (2026). *RDKit: Open-source cheminformatics*. https://doi.org/10.5281/zenodo.591637
2. Weininger, D. (1988). SMILES, a chemical language and information system. *J. Chem. Inf. Comput. Sci.*, 28(1), 31–36. https://doi.org/10.1021/ci00057a005
3. Lipinski, C. A., et al. (2001). Experimental and computational approaches to estimate solubility and permeability. *Adv. Drug Deliv. Rev.*, 46(1–3), 3–26. https://doi.org/10.1016/S0169-409X(00)00129-0
4. Ertl, P., Rohde, B., & Selzer, P. (2000). Fast calculation of molecular polar surface area. *J. Med. Chem.*, 43(20), 3714–3717. https://doi.org/10.1021/jm000942e
5. Rogers, D., & Hahn, M. (2010). Extended-Connectivity Fingerprints. *J. Chem. Inf. Model.*, 50(5), 742–754. https://doi.org/10.1021/ci100050t
"""),
    ]
    save_nb(cells, "02_Introduction_to_RDKit.ipynb")


# ---------------------------------------------------------------------------
# MODULE 3: Chemical Data Analysis Using Pandas and NumPy
# ---------------------------------------------------------------------------
def build_nb3() -> None:
    cells = [
        md("""
# Module 3: Chemical Data Analysis Using Pandas and NumPy

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)  
**Dataset Provenance Notice:** This module uses `synthetic_analytical_water_quality.csv`, a **SYNTHETIC illustrative dataset** created solely for teaching chemical data cleaning, descriptive statistics, normalisation, and outlier detection. It does not represent real environmental measurements.

## Learning Objectives
1. Load and audit an analytical chemistry dataset in Pandas.
2. Identify and handle duplicate rows, physically impossible sensor artifacts, and missing values (`NaN`) using transparent, scoped rules.
3. Compute summary statistics—mean, standard deviation (`SD`), median, interquartile range (`IQR`), and percent relative standard deviation (`%RSD`)—across sampling zones.
4. Perform **Z-score standardisation** and **Min-Max normalisation** with NumPy and Pandas.
5. Detect statistical outliers using both the **IQR fence** and **Z-score** methods, and export the cleaned dataset.
"""),
        code("""
from pathlib import Path
import numpy as np
import pandas as pd

CANDIDATES = [
    Path("../datasets/synthetic_analytical_water_quality.csv"),
    Path("datasets/synthetic_analytical_water_quality.csv"),
]
DATA_PATH = next((p for p in CANDIDATES if p.exists()), None)

if DATA_PATH is None:
    # Standalone Colab fallback generator (identical deterministic seed=42)
    rng = np.random.default_rng(42)
    zones = ["Zone_A_Industrial", "Zone_B_Periurban", "Zone_C_Reference"]
    rows, idx = [], 1
    for z in zones:
        for _ in range(15):
            if z == "Zone_A_Industrial":
                ph, cond, do, turb, as_val = rng.normal(6.35, 0.45), rng.normal(780, 110), rng.normal(4.6, 0.7), rng.normal(14.5, 3.2), rng.normal(18.5, 4.2)
            elif z == "Zone_B_Periurban":
                ph, cond, do, turb, as_val = rng.normal(6.95, 0.30), rng.normal(420, 65), rng.normal(6.1, 0.6), rng.normal(7.8, 2.0), rng.normal(7.2, 2.1)
            else:
                ph, cond, do, turb, as_val = rng.normal(7.20, 0.20), rng.normal(210, 35), rng.normal(7.6, 0.4), rng.normal(2.9, 0.8), rng.normal(2.1, 0.8)
            rows.append({"sample_id": f"SYN-WQ-{idx:03d}", "sampling_zone": z, "pH": round(float(ph), 2), "conductivity_uS_cm": round(float(max(cond, 50.0)), 1), "tds_mg_L": round(float(max(cond * rng.uniform(0.62, 0.67), 30.0)), 1), "dissolved_oxygen_mg_L": round(float(np.clip(do, 1.5, 10.5)), 2), "turbidity_NTU": round(float(max(turb, 0.4)), 2), "simulated_arsenic_ug_L": round(float(max(as_val, 0.2)), 2), "data_origin": "SYNTHETIC_DEMO"})
            idx += 1
    raw_df = pd.DataFrame(rows)
    raw_df.loc[3, "pH"] = np.nan; raw_df.loc[18, "dissolved_oxygen_mg_L"] = np.nan; raw_df.loc[31, "turbidity_NTU"] = np.nan
    raw_df.loc[7, "simulated_arsenic_ug_L"] = 98.5; raw_df.loc[24, "conductivity_uS_cm"] = -45.0
    raw_df = pd.concat([raw_df, raw_df.iloc[[5, 22]]], ignore_index=True)
else:
    raw_df = pd.read_csv(DATA_PATH)

print(f"Raw dataset shape: {raw_df.shape}")
print("\\nMissing values per column:")
print(raw_df.isna().sum())
print(f"\\nExact duplicate rows: {raw_df.duplicated().sum()}")
display(raw_df.head())
"""),
        md("""
## 1. Data Cleaning: Deduplication, Physical Bounds, and Scoped Imputation
Before running statistics, an analytical chemist checks three things:
1. **Duplicate records:** Remove exact duplicate log rows (`drop_duplicates`).
2. **Physical validity:** Conductivity cannot be negative (`-45.0 uS/cm` is a sensor artifact and should be replaced with `NaN` rather than silently kept).
3. **Missing values (`NaN`):** Rather than blindly calling `df.dropna()` (which discards valid measurements in other columns), we impute missing numeric values using the **zone-specific median** and preserve an audit flag column.
"""),
        code("""
df = raw_df.drop_duplicates().copy()
print(f"Rows after removing duplicates: {len(df)} (removed {len(raw_df) - len(df)})")

# Flag and replace physically invalid negative conductivity
invalid_cond_mask = df["conductivity_uS_cm"] < 0
print("Invalid negative conductivity rows found:", invalid_cond_mask.sum())
df.loc[invalid_cond_mask, "conductivity_uS_cm"] = np.nan

# Track which rows had any imputed value for transparency
numeric_cols = ["pH", "conductivity_uS_cm", "tds_mg_L", "dissolved_oxygen_mg_L", "turbidity_NTU", "simulated_arsenic_ug_L"]
df["had_missing_or_invalid"] = df[numeric_cols].isna().any(axis=1)

# Zone-wise median imputation
for col in numeric_cols:
    df[col] = df[col].fillna(df.groupby("sampling_zone")[col].transform("median"))

print("Remaining missing values after zone-wise median imputation:", df[numeric_cols].isna().sum().sum())
"""),
        md("""
## 2. Outlier Detection (IQR Fence & Z-Score)
Analytical datasets often contain anomalous spikes caused by sample contamination or instrument noise. Two complementary checks:
- **IQR rule:** Values outside $[Q_1 - 1.5 \\times \\text{IQR},\\; Q_3 + 1.5 \\times \\text{IQR}]$.
- **Z-score rule:** Values with $|z| = |x - \\bar{x}| / s > 3.0$.

Notice how we inspect the flagged sample (`SYN-WQ-008`, simulated As = 98.5 $\\mu$g/L) rather than deleting it blindly—in real monitoring, an extreme reading could indicate either a genuine contamination event or an analytical error requiring re-analysis!
"""),
        code("""
as_vals = df["simulated_arsenic_ug_L"]
q1, q3 = as_vals.quantile([0.25, 0.75])
iqr = q3 - q1
upper_fence = q3 + 1.5 * iqr
lower_fence = q1 - 1.5 * iqr

z_scores = (as_vals - as_vals.mean()) / as_vals.std(ddof=1)
df["arsenic_zscore"] = z_scores.round(2)
df["arsenic_outlier_flag"] = (as_vals > upper_fence) | (as_vals < lower_fence) | (z_scores.abs() > 3.0)

print(f"IQR Upper Fence for simulated As: {upper_fence:.2f} ug/L")
outliers = df[df["arsenic_outlier_flag"]]
print(f"Flagged outlier rows: {len(outliers)}")
display(outliers[["sample_id", "sampling_zone", "simulated_arsenic_ug_L", "arsenic_zscore"]])
"""),
        md("""
## 3. Descriptive Statistics (%RSD) and Data Normalisation
In analytical chemistry, precision is commonly expressed as **percent relative standard deviation**:
$$\\%\\text{RSD} = \\frac{s}{\\bar{x}} \\times 100$$
Below we compute group statistics by zone (excluding the flagged spike in a sensitivity check) and apply both **Z-score standardisation** and **Min-Max scaling** (`[0, 1]`).
"""),
        code("""
clean_no_spike = df[~df["arsenic_outlier_flag"]].copy()

summary = clean_no_spike.groupby("sampling_zone")[["pH", "conductivity_uS_cm", "dissolved_oxygen_mg_L", "simulated_arsenic_ug_L"]].agg(
    ["count", "mean", "std"]
).round(2)

# Compute %RSD for simulated arsenic
as_stats = clean_no_spike.groupby("sampling_zone")["simulated_arsenic_ug_L"].agg(["mean", "std"])
as_stats["RSD_pct"] = ((as_stats["std"] / as_stats["mean"]) * 100).round(2)
print("Zone-wise Simulated Arsenic Summary (excluding flagged spike):")
display(as_stats)

# Normalisation examples using NumPy
cond_arr = clean_no_spike["conductivity_uS_cm"].to_numpy()
cond_z = (cond_arr - np.mean(cond_arr)) / np.std(cond_arr, ddof=1)
cond_minmax = (cond_arr - np.min(cond_arr)) / (np.max(cond_arr) - np.min(cond_arr))

clean_no_spike["cond_zscore"] = np.round(cond_z, 3)
clean_no_spike["cond_minmax"] = np.round(cond_minmax, 3)

out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)
clean_path = out_dir / "cleaned_water_quality.csv"
clean_no_spike.to_csv(clean_path, index=False)
print(f"Exported cleaned dataset ({len(clean_no_spike)} rows) to: {clean_path.resolve()}")
"""),
        md("""
## 4. Practice Exercises
1. Calculate the mean, SD, and `%RSD` of `turbidity_NTU` across the three synthetic sampling zones.
2. Identify how many samples in `clean_no_spike` exceed the WHO provisional drinking-water guideline value of `10 ug/L` for arsenic.
"""),
        code("""
turb_stats = clean_no_spike.groupby("sampling_zone")["turbidity_NTU"].agg(["mean", "std"])
turb_stats["RSD_pct"] = ((turb_stats["std"] / turb_stats["mean"]) * 100).round(2)
display(turb_stats)

exceed_who = clean_no_spike[clean_no_spike["simulated_arsenic_ug_L"] > 10.0]
print(f"Synthetic samples exceeding 10 ug/L reference threshold: {len(exceed_who)} / {len(clean_no_spike)}")
"""),
        md("""
## 5. Troubleshooting Guidance
- **`SettingWithCopyWarning`:** Always call `.copy()` when creating filtered DataFrames before adding new columns.
- **`ddof=1` vs `ddof=0`:** Pandas `.std()` defaults to sample standard deviation (`ddof=1`), whereas NumPy `np.std()` defaults to population (`ddof=0`). Always specify `ddof=1` for analytical replicate statistics.

## References
1. Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2
2. McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proc. 9th Python in Science Conf.*, 56–61. https://doi.org/10.25080/Majora-92bf1922-00a
3. Menke, E. J. (2020). Series of Jupyter Notebooks Using Python for an Analytical Chemistry Course. *J. Chem. Educ.*, 97(10), 3899–3903. https://doi.org/10.1021/acs.jchemed.9b01131
"""),
    ]
    save_nb(cells, "03_Chemical_Data_Analysis.ipynb")


# ---------------------------------------------------------------------------
# MODULE 4: Scientific Visualisation
# ---------------------------------------------------------------------------
def build_nb4() -> None:
    cells = [
        md("""
# Module 4: Scientific Visualisation for Chemists

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)  
**Dataset Provenance Notice:** All calibration standards, UV-Vis spectra, square-wave stripping voltammograms (SWSV), and water-quality tables visualised in this notebook are **SYNTHETIC demonstration datasets** generated solely for teaching analytical data visualisation. They do not represent experimental laboratory measurements.

## Learning Objectives
1. Plot an analytical **calibration curve** with error bars, linear regression equation, $R^2$, and estimated Limit of Detection (`LOD`) / Limit of Quantification (`LOQ`).
2. Inspect regression residuals in a **concentration-response residual plot**.
3. Visualise **UV-Visible absorption spectra** and annotate $\\lambda_{\\max}$ maxima.
4. Plot **electrochemical voltammograms** (simulated SWSV) and extract peak currents vs. concentration.
5. Create **histograms**, **Seaborn correlation heatmaps**, and **comparative analytical performance box plots** at publication resolution (300 DPI).
"""),
        code("""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.size": 10,
})

def load_or_generate():
    base = Path("../datasets") if Path("../datasets/synthetic_calibration_uvvis.csv").exists() else Path("datasets")
    if (base / "synthetic_calibration_uvvis.csv").exists():
        cal = pd.read_csv(base / "synthetic_calibration_uvvis.csv")
        uv = pd.read_csv(base / "synthetic_uvvis_spectra.csv")
        swv = pd.read_csv(base / "synthetic_swv_voltammogram.csv")
        wq = pd.read_csv(base / "synthetic_analytical_water_quality.csv").drop_duplicates()
        wq = wq[wq["conductivity_uS_cm"] > 0].dropna()
        return cal, uv, swv, wq
    raise FileNotFoundError("Ensure repository datasets/ folder is accessible.")

cal_df, uv_df, swv_df, wq_df = load_or_generate()
out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)
print("Loaded synthetic demonstration datasets:", len(cal_df), "cal levels,", len(uv_df), "UV points,", len(swv_df), "SWV points.")
"""),
        md("""
## 1. Calibration Curve, Residual Plot, and Analytical Figures of Merit
We compute the mean and standard deviation across the three synthetic replicate absorbances at 265 nm, fit an ordinary least-squares (OLS) calibration line, and report $\\text{LOD} = 3.3 \\sigma_{\\text{blank}} / S$ and $\\text{LOQ} = 10 \\sigma_{\\text{blank}} / S$.
"""),
        code("""
rep_cols = ["abs_rep1", "abs_rep2", "abs_rep3"]
cal_df["abs_mean"] = cal_df[rep_cols].mean(axis=1)
cal_df["abs_sd"] = cal_df[rep_cols].std(axis=1, ddof=1)

x = cal_df["concentration_mg_L"].to_numpy()
y = cal_df["abs_mean"].to_numpy()
reg = stats.linregress(x, y)
y_pred = reg.slope * x + reg.intercept
residuals = y - y_pred

sd_blank = cal_df.loc[cal_df["concentration_mg_L"] == 0.0, rep_cols].to_numpy().std(ddof=1)
lod = (3.3 * sd_blank) / reg.slope
loq = (10.0 * sd_blank) / reg.slope

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)

# Panel A: Calibration curve
ax1.errorbar(x, y, yerr=cal_df["abs_sd"], fmt="o", color="#1b4f72", capsize=4, label="Synthetic standards (mean +/- SD, n=3)")
x_line = np.linspace(0, x.max(), 100)
ax1.plot(x_line, reg.slope * x_line + reg.intercept, color="#c0392b", lw=2, label=f"Fit: y = {reg.slope:.4f}x + {reg.intercept:.4f}\\nR^2 = {reg.rvalue**2:.5f}")
ax1.set_xlabel("Concentration (mg/L)")
ax1.set_ylabel("Absorbance at 265 nm (AU)")
ax1.set_title("A. Synthetic UV-Vis Calibration Curve")
ax1.legend(frameon=False, fontsize=9)

# Panel B: Concentration-response residuals
ax2.axhline(0, color="gray", linestyle="--", lw=1)
ax2.scatter(x, residuals, color="#117864", s=55)
ax2.vlines(x, 0, residuals, color="#117864", alpha=0.5)
ax2.set_xlabel("Concentration (mg/L)")
ax2.set_ylabel("Absorbance Residual (AU)")
ax2.set_title("B. Calibration Residual Plot")

fig.savefig(out_dir / "fig_calibration_and_residuals.png", dpi=300)
plt.show()

print(f"Slope (S): {reg.slope:.4f} AU/(mg/L) | R^2: {reg.rvalue**2:.5f}")
print(f"Estimated Synthetic LOD: {lod:.2f} mg/L | LOQ: {loq:.2f} mg/L")
"""),
        md("""
## 2. UV-Visible Spectra & Square-Wave Stripping Voltammogram (SWSV)
Below we plot multi-analyte UV-Vis spectra (annotated with $\\lambda_{\\max}$) alongside simulated Square-Wave Stripping Voltammograms demonstrating progressive stripping peak growth near $-0.22\\text{ V}$.
"""),
        code("""
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.3), constrained_layout=True)

# Panel A: UV-Vis Spectra
for col, label, color in [
    ("analyte_A_uv_abs", "Analyte A (UV)", "#1f618d"),
    ("analyte_B_vis_abs", "Analyte B (Vis)", "#b9770e"),
    ("analyte_C_dye_abs", "Analyte C (Dye)", "#196f3d"),
]:
    ax1.plot(uv_df["wavelength_nm"], uv_df[col], label=label, color=color, lw=1.8)
    idx_max = uv_df[col].idxmax()
    lam_max = uv_df.loc[idx_max, "wavelength_nm"]
    abs_max = uv_df.loc[idx_max, col]
    ax1.annotate(f"{lam_max} nm", xy=(lam_max, abs_max), xytext=(lam_max + 15, abs_max + 0.04),
                 arrowprops=dict(arrowstyle="->", color=color, lw=0.9), fontsize=8, color=color)

ax1.set_xlabel("Wavelength (nm)")
ax1.set_ylabel("Absorbance (AU)")
ax1.set_title("A. Synthetic UV-Visible Absorption Spectra")
ax1.set_ylim(0, 1.25)
ax1.legend(frameon=False, fontsize=8.5)

# Panel B: Simulated SWSV Voltammograms
concs = [0, 5, 10, 20, 35, 50]
palette = sns.color_palette("viridis", len(concs))
for c, col_c in zip(concs, palette):
    ax2.plot(swv_df["potential_V"], swv_df[f"current_uA_{c}ppb"], label=f"{c} ppb", color=col_c, lw=1.7)

ax2.axvline(-0.22, color="gray", linestyle=":", lw=1)
ax2.set_xlabel("Potential vs. Ag/AgCl (V)")
ax2.set_ylabel("Stripping Current (uA)")
ax2.set_title("B. Simulated SWSV Voltammograms (As(III) Demo)")
ax2.legend(title="Spike (Synthetic)", frameon=False, fontsize=8, title_fontsize=8)

fig.savefig(out_dir / "fig_uvvis_and_swsv.png", dpi=300)
plt.show()
"""),
        md("""
## 3. Histograms, Correlation Matrix, and Comparative Analytical Performance
Using the synthetic water-quality dataset (excluding the single extreme spike `98.5 ug/L` for clear visual scaling), we generate a distribution histogram, a Pearson correlation heatmap, and a comparative boxplot across sampling zones.
"""),
        code("""
wq_vis = wq_df[wq_df["simulated_arsenic_ug_L"] < 50].copy()

fig, axes = plt.subplots(1, 3, figsize=(14, 4.2), constrained_layout=True)

# 1. Histogram
sns.histplot(data=wq_vis, x="simulated_arsenic_ug_L", hue="sampling_zone", kde=True, ax=axes[0], bins=12)
axes[0].set_title("A. Synthetic As(III) Distribution")
axes[0].set_xlabel("Simulated As (ug/L)")

# 2. Correlation heatmap
corr_cols = ["pH", "conductivity_uS_cm", "tds_mg_L", "dissolved_oxygen_mg_L", "turbidity_NTU", "simulated_arsenic_ug_L"]
corr = wq_vis[corr_cols].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=axes[1], cbar=False, annot_kws={"size": 8})
axes[1].set_title("B. Parameter Correlation Heatmap")
axes[1].tick_params(axis="x", rotation=40)

# 3. Comparative boxplot
sns.boxplot(data=wq_vis, x="sampling_zone", y="dissolved_oxygen_mg_L", hue="sampling_zone", legend=False, ax=axes[2], palette="Set2")
axes[2].set_title("C. Dissolved Oxygen by Zone")
axes[2].set_xlabel("")
axes[2].set_ylabel("Dissolved Oxygen (mg/L)")
axes[2].tick_params(axis="x", rotation=20)

fig.savefig(out_dir / "fig_distribution_corr_box.png", dpi=300)
plt.show()
"""),
        md("""
## 4. Practice Exercises
1. Extract the peak current near $-0.22\\text{ V}$ from `swv_df` for each concentration (`0` to `50` ppb) and plot a peak-current calibration curve.
2. Save the resulting plot at `300` DPI inside `outputs/`.
"""),
        code("""
peak_window = swv_df[(swv_df["potential_V"] >= -0.26) & (swv_df["potential_V"] <= -0.18)]
concs = [0, 5, 10, 20, 35, 50]
peak_currents = [peak_window[f"current_uA_{c}ppb"].max() for c in concs]
swv_reg = stats.linregress(concs, peak_currents)
print(f"Simulated SWSV peak current slope: {swv_reg.slope:.3f} uA/ppb, R^2 = {swv_reg.rvalue**2:.4f}")
"""),
        md("""
## 5. References
1. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
2. Waskom, M. L. (2021). seaborn: statistical data visualization. *Journal of Open Source Software*, 6(60), 3021. https://doi.org/10.21105/joss.03021
"""),
    ]
    save_nb(cells, "04_Scientific_Visualisation.ipynb")


# ---------------------------------------------------------------------------
# MODULE 5: Introduction to Machine Learning in Chemistry
# ---------------------------------------------------------------------------
def build_nb5() -> None:
    cells = [
        md("""
# Module 5: Introduction to Machine Learning in Chemistry

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)  
**Dataset Provenance:** Authentic experimental aqueous solubility benchmark (**ESOL**; Delaney, 2004, *J. Chem. Inf. Comput. Sci.*, 44(3), 1000–1005, DOI: `10.1021/ci034243x`), containing $N = 1,128$ organic compounds with measured $\\log S$ (mol/L).

## Learning Objectives
1. Frame a supervised regression task in chemistry: predicting aqueous solubility ($\\log S$) from 2D molecular structure.
2. Featurise SMILES strings into nine physically meaningful **RDKit descriptors**.
3. Prevent data leakage using a reproducible **80/20 train–test split** (`random_state=42`) and `scikit-learn` `Pipeline` scaling.
4. Train and compare **Linear Regression** and **Random Forest Regression**.
5. Evaluate models using **MAE**, **RMSE**, and **$R^2$**, and diagnose **underfitting vs. overfitting** across tree depth hyperparameters.
"""),
        code("""
import importlib.util
import subprocess
import sys
from pathlib import Path

if importlib.util.find_spec("rdkit") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "rdkit"])

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score

plt.rcParams.update({"figure.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False})

CANDIDATES = [
    Path("../datasets/delaney_esol_solubility.csv"),
    Path("datasets/delaney_esol_solubility.csv"),
]
DATA_PATH = next((p for p in CANDIDATES if p.exists()), None)
if DATA_PATH is None:
    url = "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/delaney-processed.csv"
    df_raw = pd.read_csv(url)
else:
    df_raw = pd.read_csv(DATA_PATH)

print(f"Loaded Delaney ESOL dataset: {len(df_raw)} compounds")
display(df_raw[["Compound ID", "smiles", "measured log solubility in mols per litre"]].head())
"""),
        md("""
## 1. Molecular Featurisation with RDKit
We compute nine 2D physicochemical descriptors directly from each SMILES string—never leaking the target column `measured log solubility in mols per litre`.
"""),
        code("""
def featurise_smiles(smiles: str):
    mol = Chem.MolFromSmiles(str(smiles))
    if mol is None:
        return None
    return {
        "MolWt": Descriptors.MolWt(mol),
        "MolLogP": Descriptors.MolLogP(mol),
        "TPSA": rdMolDescriptors.CalcTPSA(mol),
        "NumHDonors": Lipinski.NumHDonors(mol),
        "NumHAcceptors": Lipinski.NumHAcceptors(mol),
        "NumRotatableBonds": Lipinski.NumRotatableBonds(mol),
        "RingCount": rdMolDescriptors.CalcNumRings(mol),
        "FractionCSP3": rdMolDescriptors.CalcFractionCSP3(mol),
        "HeavyAtomCount": mol.GetNumHeavyAtoms(),
    }

feat_rows = []
valid_targets = []
for _, row in df_raw.iterrows():
    feats = featurise_smiles(row["smiles"])
    if feats is not None:
        feat_rows.append(feats)
        valid_targets.append(row["measured log solubility in mols per litre"])

X = pd.DataFrame(feat_rows)
y = np.array(valid_targets, dtype=float)
print(f"Feature matrix X shape: {X.shape}, Target vector y shape: {y.shape}")
display(X.describe().round(2))
"""),
        md("""
## 2. Train–Test Split, Model Training, and Evaluation
We split the dataset 80% training ($N=902$) / 20% held-out test ($N=226$) with `random_state=42`. Note that `LinearRegression` uses `StandardScaler` inside a `Pipeline` fit strictly on the training split.
"""),
        code("""
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
print(f"Training samples: {len(X_train)} | Held-out test samples: {len(X_test)}")

models = {
    "Linear Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("reg", LinearRegression()),
    ]),
    "Random Forest (n=200)": RandomForestRegressor(
        n_estimators=200, random_state=42, n_jobs=-1
    ),
}

results = []
predictions = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred_tr = model.predict(X_train)
    pred_te = model.predict(X_test)
    predictions[name] = pred_te
    results.append({
        "Model": name,
        "Train MAE": round(mean_absolute_error(y_train, pred_tr), 3),
        "Train RMSE": round(root_mean_squared_error(y_train, pred_tr), 3),
        "Train R^2": round(r2_score(y_train, pred_tr), 3),
        "Test MAE": round(mean_absolute_error(y_test, pred_te), 3),
        "Test RMSE": round(root_mean_squared_error(y_test, pred_te), 3),
        "Test R^2": round(r2_score(y_test, pred_te), 3),
    })

metrics_df = pd.DataFrame(results)
display(metrics_df)
"""),
        md("""
## 3. Parity Plot, Feature Importance, and Overfitting vs. Underfitting
- **Underfitting** occurs when a model is too constrained (e.g., `DecisionTreeRegressor(max_depth=1)`) and achieves high error on both training and test sets.
- **Overfitting** occurs when an unconstrained model (`max_depth=None`) memorises training noise (`Train RMSE ~ 0`) while test error worsens relative to an appropriately regularised depth.
"""),
        code("""
out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)

# Sweep DecisionTree max_depth to demonstrate underfitting vs overfitting
depths = [1, 2, 4, 6, 8, 12, 20, None]
depth_labels = [str(d) if d is not None else "None" for d in depths]
tr_rmse_list, te_rmse_list = [], []
for d in depths:
    dt = DecisionTreeRegressor(max_depth=d, random_state=42)
    dt.fit(X_train, y_train)
    tr_rmse_list.append(root_mean_squared_error(y_train, dt.predict(X_train)))
    te_rmse_list.append(root_mean_squared_error(y_test, dt.predict(X_test)))

fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.2), constrained_layout=True)

# Panel A: Parity plot
rf_preds = predictions["Random Forest (n=200)"]
lr_preds = predictions["Linear Regression"]
axes[0].scatter(y_test, lr_preds, alpha=0.45, s=22, color="#7f8c8d", label="Linear Regression")
axes[0].scatter(y_test, rf_preds, alpha=0.55, s=24, color="#1b4f72", label="Random Forest")
lims = [min(y_test.min(), rf_preds.min()) - 0.5, max(y_test.max(), rf_preds.max()) + 0.5]
axes[0].plot(lims, lims, "k--", lw=1.2, label="Ideal (y = x)")
axes[0].set_xlabel("Experimental logS (mol/L)")
axes[0].set_ylabel("Predicted logS (mol/L)")
axes[0].set_title("A. Held-Out Test Parity Plot")
axes[0].legend(frameon=False, fontsize=8)

# Panel B: Random Forest feature importance
rf_model = models["Random Forest (n=200)"]
imp = pd.Series(rf_model.feature_importances_, index=X.columns).sort_values()
imp.plot(kind="barh", ax=axes[1], color="#117864")
axes[1].set_xlabel("Relative Importance (Gini)")
axes[1].set_title("B. Descriptor Importance (RF)")

# Panel C: Bias-variance (underfitting vs overfitting)
x_idx = np.arange(len(depths))
axes[2].plot(x_idx, tr_rmse_list, marker="o", color="#2471a3", label="Train RMSE")
axes[2].plot(x_idx, te_rmse_list, marker="s", color="#c0392b", label="Test RMSE")
axes[2].set_xticks(x_idx)
axes[2].set_xticklabels(depth_labels)
axes[2].set_xlabel("Decision Tree max_depth")
axes[2].set_ylabel("RMSE (logS units)")
axes[2].set_title("C. Underfitting vs. Overfitting")
axes[2].legend(frameon=False, fontsize=8.5)

fig.savefig(out_dir / "fig_ml_solubility_evaluation.png", dpi=300)
plt.show()
"""),
        md("""
## 4. Practice Exercises
1. Predict the aqueous solubility ($\\log S$) of **Aspirin** (`CC(=O)Oc1ccccc1C(=O)O`) and **Ibuprofen** (`CC(C)Cc1ccc(C(C)C(=O)O)cc1`) using the trained Random Forest model.
2. Why does `MolLogP` dominate feature importance for aqueous solubility prediction?
"""),
        code("""
test_mols = ["CC(=O)Oc1ccccc1C(=O)O", "CC(C)Cc1ccc(C(C)C(=O)O)cc1"]
test_names = ["Aspirin", "Ibuprofen"]
test_X = pd.DataFrame([featurise_smiles(s) for s in test_mols])
preds = rf_model.predict(test_X)
for n, p in zip(test_names, preds):
    print(f"Predicted logS for {n:10s}: {p:.2f} log(mol/L)")
"""),
        md("""
## 5. References
1. Delaney, J. S. (2004). ESOL: Estimating Aqueous Solubility Directly from Molecular Structure. *J. Chem. Inf. Comput. Sci.*, 44(3), 1000–1005. https://doi.org/10.1021/ci034243x
2. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *J. Mach. Learn. Res.*, 12, 2825–2830. https://doi.org/10.48550/arXiv.1201.0490
3. Butler, K. T., et al. (2018). Machine learning for molecular and materials science. *Nature*, 559, 547–555. https://doi.org/10.1038/s41586-018-0337-2
4. Lafuente, D., et al. (2021). A Gentle Introduction to Machine Learning for Chemists. *J. Chem. Educ.*, 98(9), 2892–2898. https://doi.org/10.1021/acs.jchemed.1c00142
"""),
    ]
    save_nb(cells, "05_Machine_Learning_in_Chemistry.ipynb")


# ---------------------------------------------------------------------------
# MODULE 6: Reproducible Chemical Research
# ---------------------------------------------------------------------------
def build_nb6() -> None:
    cells = [
        md("""
# Module 6: Reproducible Chemical Research and FAIR Workflows

**Repository:** `Open-Digital-Chemistry-Africa`  
**Author:** Evalasting Michael Chukwuemeka (Department of Industrial Chemistry, University of Lagos, Nigeria)

## Learning Objectives
1. Apply the **FAIR** principles (**Findable, Accessible, Interoperable, Reusable**; Wilkinson et al., 2016) and **FAIR4RS** principles for research software (Barker et al., 2022) to a computational chemistry notebook.
2. Record exact software, Python, and hardware provenance automatically at runtime.
3. Verify dataset integrity using **SHA-256 cryptographic checksums**.
4. Enforce deterministic random number generation (`np.random.default_rng(42)`).
5. Package notebooks, `requirements.txt`, `CITATION.cff`, and `LICENSE` for public sharing on **GitHub** and archival DOI minting on **Zenodo**.
"""),
        md("""
## 1. Automated Environment and Dependency Provenance
Because RDKit, NumPy, and Scikit-learn evolve across releases, every reproducible research notebook should log exact package versions at the start or end of execution.
"""),
        code("""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
import seaborn as sns
import sklearn

try:
    import rdkit
    rdkit_ver = rdkit.__version__
except ImportError:
    rdkit_ver = "not installed"

env_manifest = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "python_version": sys.version.split()[0],
    "platform": platform.platform(),
    "packages": {
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "matplotlib": matplotlib.__version__,
        "seaborn": sns.__version__,
        "scikit-learn": sklearn.__version__,
        "rdkit": rdkit_ver,
    },
}

print(json.dumps(env_manifest, indent=2))
"""),
        md("""
## 2. Dataset Provenance and SHA-256 Checksum Verification
Computing a SHA-256 hash guarantees that collaborators or reviewers run their analysis on the exact byte-for-byte dataset you documented.
"""),
        code("""
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

ds_dir = Path("../datasets") if Path("../datasets").exists() else Path("datasets")
checksums = {}
if ds_dir.exists():
    for csv_path in sorted(ds_dir.glob("*.csv")):
        checksums[csv_path.name] = {
            "bytes": csv_path.stat().st_size,
            "sha256": sha256_file(csv_path),
        }
    print(f"Verified {len(checksums)} dataset files:")
    for k, v in checksums.items():
        print(f"  {k:40s} | {v['bytes']:6d} bytes | {v['sha256'][:16]}...")
else:
    print("Note: datasets/ folder not found locally; skipping local checksum scan.")
"""),
        md("""
## 3. Deterministic Random Seeds & Reproducibility Verification
Whenever a workflow involves data shuffling, train–test splitting, or Monte Carlo simulation, fix a seed explicitly and verify that two independent runs return bit-identical arrays.
"""),
        code("""
def run_bootstrap_mean(values: np.ndarray, n_boot: int = 500, seed: int = 42) -> tuple[float, float]:
    \"\"\"Compute deterministic bootstrap 95% confidence interval for a mean.\"\"\"
    rng = np.random.default_rng(seed)
    means = [rng.choice(values, size=len(values), replace=True).mean() for _ in range(n_boot)]
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))

sample_measurements = np.array([18.2, 19.1, 17.8, 18.6, 19.4, 18.0])
ci_run1 = run_bootstrap_mean(sample_measurements, seed=42)
ci_run2 = run_bootstrap_mean(sample_measurements, seed=42)

assert ci_run1 == ci_run2, "Reproducibility check failed!"
print(f"Run 1 95% CI: {ci_run1[0]:.4f} to {ci_run1[1]:.4f}")
print(f"Run 2 95% CI: {ci_run2[0]:.4f} to {ci_run2[1]:.4f} (bit-identical)")

# Export full provenance manifest
out_dir = Path("outputs")
out_dir.mkdir(exist_ok=True)
full_manifest = {
    "environment": env_manifest,
    "dataset_checksums": checksums,
    "random_seed": 42,
    "bootstrap_ci_demo": {"lower_95": round(ci_run1[0], 4), "upper_95": round(ci_run1[1], 4)},
}
manifest_path = out_dir / "reproducibility_manifest.json"
manifest_path.write_text(json.dumps(full_manifest, indent=2), encoding="utf-8")
print(f"Exported provenance manifest to: {manifest_path.resolve()}")
"""),
        md("""
## 4. Operationalising FAIR Principles & Sharing via GitHub
| FAIR Pillar | Concrete Practice in This Toolkit |
|---|---|
| **Findable** | Descriptive repository metadata, `CITATION.cff`, and Zenodo DOI archiving upon GitHub release. |
| **Accessible** | Zero-cost public GitHub hosting + browser execution in Google Colab without local installation or paid licences. |
| **Interoperable** | Standard open formats (`CSV`, `SMILES`, `JSON`, `ipynb`) compatible with RDKit, Pandas, and Scikit-learn. |
| **Reusable** | Explicit `MIT` code / `CC BY 4.0` documentation licensing, `requirements.txt`, SHA-256 dataset checksums, and fixed random seeds. |

### Checklist Before Pushing a Research Notebook to GitHub
1. Restart kernel and run all cells top-to-bottom (`Kernel -> Restart & Run All`).
2. Confirm no secrets, API keys, or local absolute paths (e.g., `C:\\Users\\...`) appear in code cells.
3. Commit `requirements.txt`, `environment.yml`, `LICENSE`, `CITATION.cff`, and `README.md`.

## References
1. Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018. https://doi.org/10.1038/sdata.2016.18
2. Barker, M., et al. (2022). Introducing the FAIR Principles for research software. *Scientific Data*, 9, 622. https://doi.org/10.1038/s41597-022-01710-x
3. Sandve, G. K., et al. (2013). Ten Simple Rules for Reproducible Computational Research. *PLoS Comput. Biol.*, 9(10), e1003285. https://doi.org/10.1371/journal.pcbi.1003285
4. Wilson, G., et al. (2017). Good enough practices in scientific computing. *PLoS Comput. Biol.*, 13(6), e1005510. https://doi.org/10.1371/journal.pcbi.1005510
5. Kluyver, T., et al. (2016). Jupyter Notebooks – a publishing format for reproducible computational workflows. *Positioning and Power in Academic Publishing*, IOS Press, 87–90. https://doi.org/10.3233/978-1-61499-649-1-87
"""),
    ]
    save_nb(cells, "06_Reproducible_Chemical_Research.ipynb")


if __name__ == "__main__":
    build_nb1()
    build_nb2()
    build_nb3()
    build_nb4()
    build_nb5()
    build_nb6()
    print("All 6 notebooks generated.")
