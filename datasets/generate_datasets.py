"""Generate deterministic illustrative and synthetic datasets for the
Open-Digital-Chemistry-Africa Python Starter Toolkit.

Note on Provenance:
- `delaney_esol_solubility.csv` is the authentic, publicly available ESOL aqueous
  solubility benchmark dataset derived from Delaney (2004), J. Chem. Inf. Comput.
  Sci. 44(3), 1000-1005 (DOI: 10.1021/ci034243x), retrieved from the DeepChem
  MoleculeNet repository.
- `molecule_examples.csv` contains authentic reference molecules and verified
  canonical SMILES validated with RDKit.
- `sample_reagents_inventory.csv`, `synthetic_analytical_water_quality.csv`,
  `synthetic_calibration_uvvis.csv`, `synthetic_uvvis_spectra.csv`, and
  `synthetic_swv_voltammogram.csv` are SYNTHETIC illustrative datasets generated
  with fixed random seed 42 strictly for educational demonstrations. They do not
  represent field or clinical laboratory measurements.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from rdkit import Chem

OUT_DIR = Path(__file__).resolve().parent
RNG = np.random.default_rng(42)


def generate_reagents_inventory() -> None:
    rows = [
        ("Sodium chloride", "NaCl", 58.44, 29.22, 99.5, "Non-hazardous", 0.50),
        ("Potassium hydroxide", "KOH", 56.11, 11.22, 85.0, "Corrosive", 0.25),
        ("Copper(II) sulfate pentahydrate", "CuSO4.5H2O", 249.68, 12.48, 98.5, "Irritant/Env", 0.50),
        ("L-Ascorbic acid", "C6H8O6", 176.12, 1.76, 99.0, "Non-hazardous", 0.10),
        ("Potassium permanganate", "KMnO4", 158.03, 1.58, 99.0, "Oxidizer", 1.00),
        ("Sodium carbonate", "Na2CO3", 105.99, 5.30, 99.5, "Irritant", 0.50),
        ("Citric acid", "C6H8O7", 192.12, 9.61, 99.5, "Irritant", 0.50),
        ("Potassium iodide", "KI", 166.00, 8.30, 99.0, "Non-hazardous", 0.50),
        ("Ethylenediaminetetraacetic acid", "C10H16N2O8", 292.24, 2.92, 99.0, "Irritant", 0.25),
        ("Salicylic acid", "C7H6O3", 138.12, 1.38, 99.0, "Irritant", 0.10),
    ]
    df = pd.DataFrame(
        rows,
        columns=[
            "reagent_name",
            "formula",
            "molar_mass_g_mol",
            "weighed_mass_g",
            "purity_pct",
            "hazard_class",
            "target_volume_L",
        ],
    )
    df.to_csv(OUT_DIR / "sample_reagents_inventory.csv", index=False)


def generate_molecule_examples() -> None:
    candidates = [
        ("Aspirin", "Analgesic / Anti-inflammatory", "CC(=O)Oc1ccccc1C(=O)O"),
        ("Paracetamol", "Analgesic / Antipyretic", "CC(=O)Nc1ccc(O)cc1"),
        ("Caffeine", "CNS Stimulant / Alkaloid", "Cn1cnc2c1c(=O)n(C)c(=O)n2C"),
        ("D-Glucose", "Monosaccharide / Carbohydrate", "OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O"),
        ("Ibuprofen", "NSAID / Analgesic", "CC(C)Cc1ccc(C(C)C(=O)O)cc1"),
        ("L-Ascorbic Acid", "Antioxidant / Vitamin C", "O[C@@H]([C@H]1OC(=O)C(O)=C1O)CO"),
        ("Artemisinin", "Antimalarial Sesquiterpene Lactone", "C[C@@H]1CC[C@H]2[C@@H](C)C(=O)O[C@@H]3O[C@@]4(C)CC[C@@H]1[C@@]23OO4"),
    ]
    records = []
    for name, role, smi in candidates:
        mol = Chem.MolFromSmiles(smi)
        assert mol is not None, f"Invalid SMILES for {name}: {smi}"
        can_smi = Chem.MolToSmiles(mol, isomericSmiles=True)
        records.append({"name": name, "therapeutic_or_chemical_role": role, "smiles": can_smi})
    pd.DataFrame(records).to_csv(OUT_DIR / "molecule_examples.csv", index=False)


def generate_synthetic_water_quality() -> None:
    zones = ["Zone_A_Industrial", "Zone_B_Periurban", "Zone_C_Reference"]
    n_per_zone = 15
    rows = []
    sample_idx = 1
    for zone in zones:
        for _ in range(n_per_zone):
            if zone == "Zone_A_Industrial":
                ph = RNG.normal(6.35, 0.45)
                cond = RNG.normal(780, 110)
                do = RNG.normal(4.6, 0.7)
                turb = RNG.normal(14.5, 3.2)
                as_ug_l = RNG.normal(18.5, 4.2)
            elif zone == "Zone_B_Periurban":
                ph = RNG.normal(6.95, 0.30)
                cond = RNG.normal(420, 65)
                do = RNG.normal(6.1, 0.6)
                turb = RNG.normal(7.8, 2.0)
                as_ug_l = RNG.normal(7.2, 2.1)
            else:
                ph = RNG.normal(7.20, 0.20)
                cond = RNG.normal(210, 35)
                do = RNG.normal(7.6, 0.4)
                turb = RNG.normal(2.9, 0.8)
                as_ug_l = RNG.normal(2.1, 0.8)

            tds = cond * RNG.uniform(0.62, 0.67)
            rows.append(
                {
                    "sample_id": f"SYN-WQ-{sample_idx:03d}",
                    "sampling_zone": zone,
                    "pH": round(float(ph), 2),
                    "conductivity_uS_cm": round(float(max(cond, 50.0)), 1),
                    "tds_mg_L": round(float(max(tds, 30.0)), 1),
                    "dissolved_oxygen_mg_L": round(float(np.clip(do, 1.5, 10.5)), 2),
                    "turbidity_NTU": round(float(max(turb, 0.4)), 2),
                    "simulated_arsenic_ug_L": round(float(max(as_ug_l, 0.2)), 2),
                    "data_origin": "SYNTHETIC_DEMO",
                }
            )
            sample_idx += 1

    df = pd.DataFrame(rows)
    # Introduce realistic data-cleaning issues (missing values, outliers, duplicates)
    df.loc[3, "pH"] = np.nan
    df.loc[18, "dissolved_oxygen_mg_L"] = np.nan
    df.loc[31, "turbidity_NTU"] = np.nan
    df.loc[7, "simulated_arsenic_ug_L"] = 98.5   # Intentional high outlier spike
    df.loc[24, "conductivity_uS_cm"] = -45.0     # Intentional invalid negative sensor artifact
    df = pd.concat([df, df.iloc[[5, 22]]], ignore_index=True)  # 2 intentional duplicate rows
    df.to_csv(OUT_DIR / "synthetic_analytical_water_quality.csv", index=False)


def generate_synthetic_calibration_uvvis() -> None:
    concs = np.array([0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 15.0, 20.0])
    slope = 0.0485
    intercept = 0.012
    records = []
    for c in concs:
        reps = slope * c + intercept + RNG.normal(0.0, 0.006, size=3)
        reps = np.clip(reps, 0.0, None)
        records.append(
            {
                "concentration_mg_L": float(c),
                "abs_rep1": round(float(reps[0]), 4),
                "abs_rep2": round(float(reps[1]), 4),
                "abs_rep3": round(float(reps[2]), 4),
                "wavelength_nm": 265,
                "data_origin": "SYNTHETIC_DEMO",
            }
        )
    pd.DataFrame(records).to_csv(OUT_DIR / "synthetic_calibration_uvvis.csv", index=False)


def generate_synthetic_uvvis_spectra() -> None:
    wl = np.arange(220, 701, 2)
    # Three simulated Gaussian-band chromophores
    spec_a = 0.92 * np.exp(-0.5 * ((wl - 265) / 18) ** 2) + 0.08 * np.exp(-0.5 * ((wl - 320) / 25) ** 2)
    spec_b = 0.78 * np.exp(-0.5 * ((wl - 415) / 26) ** 2) + 0.25 * np.exp(-0.5 * ((wl - 280) / 20) ** 2)
    spec_c = 1.05 * np.exp(-0.5 * ((wl - 664) / 22) ** 2) + 0.35 * np.exp(-0.5 * ((wl - 612) / 24) ** 2) + 0.22 * np.exp(-0.5 * ((wl - 292) / 18) ** 2)
    noise = RNG.normal(0, 0.004, size=(3, len(wl)))
    df = pd.DataFrame(
        {
            "wavelength_nm": wl,
            "analyte_A_uv_abs": np.round(np.clip(spec_a + noise[0], 0, None), 4),
            "analyte_B_vis_abs": np.round(np.clip(spec_b + noise[1], 0, None), 4),
            "analyte_C_dye_abs": np.round(np.clip(spec_c + noise[2], 0, None), 4),
            "data_origin": "SYNTHETIC_DEMO",
        }
    )
    df.to_csv(OUT_DIR / "synthetic_uvvis_spectra.csv", index=False)


def generate_synthetic_swv_voltammogram() -> None:
    potential_v = np.round(np.linspace(-0.60, 0.20, 161), 4)
    e_peak = -0.22
    sigma = 0.042
    baseline = 1.2 + 0.8 * (potential_v + 0.60) + 0.4 * np.exp((potential_v - 0.15) * 4)
    df_dict = {"potential_V": potential_v}
    for conc in [0, 5, 10, 20, 35, 50]:
        peak = conc * 0.46 * np.exp(-0.5 * ((potential_v - e_peak) / sigma) ** 2)
        noise = RNG.normal(0.0, 0.08, size=len(potential_v))
        df_dict[f"current_uA_{conc}ppb"] = np.round(baseline + peak + noise, 3)
    df = pd.DataFrame(df_dict)
    df["data_origin"] = "SYNTHETIC_DEMO"
    df.to_csv(OUT_DIR / "synthetic_swv_voltammogram.csv", index=False)


if __name__ == "__main__":
    generate_reagents_inventory()
    generate_molecule_examples()
    generate_synthetic_water_quality()
    generate_synthetic_calibration_uvvis()
    generate_synthetic_uvvis_spectra()
    generate_synthetic_swv_voltammogram()
    print("All datasets generated and validated successfully.")
