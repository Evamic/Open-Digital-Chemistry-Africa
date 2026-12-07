"""Standalone verification script for core RDKit and Pandas functionality."""

from pathlib import Path
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors


def main() -> None:
    ds_path = Path(__file__).resolve().parent.parent / "datasets" / "molecule_examples.csv"
    df = pd.read_csv(ds_path)
    rows = []
    for _, r in df.iterrows():
        mol = Chem.MolFromSmiles(r["smiles"])
        if mol is None:
            raise ValueError(f"Invalid SMILES: {r['name']}")
        rows.append(
            {
                "name": r["name"],
                "formula": rdMolDescriptors.CalcMolFormula(mol),
                "MW": round(Descriptors.MolWt(mol), 2),
                "HBD": Lipinski.NumHDonors(mol),
                "HBA": Lipinski.NumHAcceptors(mol),
                "cLogP": round(Descriptors.MolLogP(mol), 2),
                "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),
            }
        )
    out = pd.DataFrame(rows)
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
