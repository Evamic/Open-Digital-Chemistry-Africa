# Dataset Provenance and Documentation

Every dataset in this directory is explicitly classified as either **authentic published reference data** or **synthetic educational demonstration data**.

| Filename | Origin Classification | Rows | Description | Citation / Generator |
|---|---|---|---|---|
| `delaney_esol_solubility.csv` | Authentic experimental benchmark | 1,128 | Measured aqueous solubility (`logS` in mol/L) and SMILES strings | Delaney (2004), *J. Chem. Inf. Comput. Sci.* 44(3), 1000–1005. DOI: `10.1021/ci034243x` |
| `molecule_examples.csv` | Authentic reference structures | 7 | Canonical SMILES validated with RDKit (`Aspirin`, `Paracetamol`, `Caffeine`, `D-Glucose`, `Ibuprofen`, `L-Ascorbic Acid`, `Artemisinin`) | `generate_datasets.py` |
| `sample_reagents_inventory.csv` | Synthetic illustrative table | 10 | Simulated undergraduate reagent masses, purities, and target volumes | `generate_datasets.py` (`seed=42`) |
| `synthetic_analytical_water_quality.csv` | Synthetic illustrative data | 47 | Simulated water-quality and SWSV As(III) table with intentional missing values, 2 duplicates, 1 negative artifact, and 1 extreme spike (`98.5 ug/L`) for cleaning practice | `generate_datasets.py` (`seed=42`) |
| `synthetic_calibration_uvvis.csv` | Synthetic illustrative data | 8 | Simulated triplicate UV-Vis calibration standards (0–20 mg/L at 265 nm) | `generate_datasets.py` (`seed=42`) |
| `synthetic_uvvis_spectra.csv` | Synthetic illustrative data | 241 | Simulated UV-Vis spectra (220–700 nm, 2 nm step) for 3 model chromophores | `generate_datasets.py` (`seed=42`) |
| `synthetic_swv_voltammogram.csv` | Synthetic illustrative data | 161 | Simulated Square-Wave Stripping Voltammetry curves (-0.60 to +0.20 V) for 0–50 ppb As(III) | `generate_datasets.py` (`seed=42`) |

To regenerate all synthetic datasets deterministically:
```bash
python datasets/generate_datasets.py
```
