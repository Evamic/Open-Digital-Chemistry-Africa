# Open-Digital-Chemistry-Africa

**An Open-Source, Zero-Licence-Cost Python Starter Toolkit for Digital Chemistry, Cheminformatics, and Reproducible Chemical Data Analysis in Sub-Saharan Africa**

**Author:** Evalasting Michael Chukwuemeka  
**Affiliation:** Department of Industrial Chemistry, University of Lagos, Lagos, Nigeria  
**ORCID:** https://orcid.org/0009-0001-6793-2473  
**Contact:** evamic98@gmail.com  
**Code Licence:** MIT | **Educational Content Licence:** CC BY 4.0

---

## Overview

`Open-Digital-Chemistry-Africa` is an accessible, beginner-oriented educational toolkit and reproducible workflow template designed for undergraduate chemistry students, lecturers, and early-career researchers across Nigerian and Sub-Saharan African universities. Built entirely on freely accessible, open-source Python packages and browser-based **Google Colab** / **Jupyter Notebook** execution, the toolkit removes commercial software licensing barriers and minimises local hardware requirements.

The repository operationalises the **Open Digital Chemistry Readiness Framework (ODCRF)** across six progressive, chemistry-contextualised modules.

## Repository Structure

```text
Open-Digital-Chemistry-Africa/
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── environment.yml
├── notebooks/
│   ├── 01_Python_for_Chemists.ipynb
│   ├── 02_Introduction_to_RDKit.ipynb
│   ├── 03_Chemical_Data_Analysis.ipynb
│   ├── 04_Scientific_Visualisation.ipynb
│   ├── 05_Machine_Learning_in_Chemistry.ipynb
│   └── 06_Reproducible_Chemical_Research.ipynb
├── datasets/
│   ├── generate_datasets.py
│   ├── README.md
│   ├── delaney_esol_solubility.csv
│   ├── molecule_examples.csv
│   ├── sample_reagents_inventory.csv
│   ├── synthetic_analytical_water_quality.csv
│   ├── synthetic_calibration_uvvis.csv
│   ├── synthetic_uvvis_spectra.csv
│   └── synthetic_swv_voltammogram.csv
├── tutorials/
│   └── colab_quickstart_guide.md
├── assessment/
│   ├── pre_training_assessment.md
│   ├── post_training_assessment.md
│   ├── student_competency_rubric.md
│   ├── practical_evaluation_checklist.md
│   ├── feedback_questionnaire.md
│   └── statistical_analysis_template.py
├── documentation/
│   ├── build_notebooks.py
│   ├── github_publishing_guide.md
│   └── software_compatibility.md
└── examples/
    └── quick_descriptor_check.py
```

## Toolkit Modules

| Module | Notebook | Google Colab | Core Libraries | Chemistry Focus |
|---|---|---|---|---|
| 1 | `01_Python_for_Chemists.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/01_Python_for_Chemists.ipynb) | Python 3, NumPy, Pandas | Stoichiometry, molarity, dilution, Beer–Lambert law, CSV reagent logs |
| 2 | `02_Introduction_to_RDKit.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/02_Introduction_to_RDKit.ipynb) | RDKit, Pandas | SMILES parsing, 2D depictions, MW, HBD/HBA, cLogP, TPSA, Morgan fingerprints |
| 3 | `03_Chemical_Data_Analysis.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/03_Chemical_Data_Analysis.ipynb) | Pandas, NumPy | Cleaning analytical tables, `%RSD`, Z-score & Min–Max scaling, IQR/Z outliers |
| 4 | `04_Scientific_Visualisation.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/04_Scientific_Visualisation.ipynb) | Matplotlib, Seaborn, SciPy | Calibration curves, LOD/LOQ, UV-Vis spectra, simulated SWSV voltammograms |
| 5 | `05_Machine_Learning_in_Chemistry.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/05_Machine_Learning_in_Chemistry.ipynb) | RDKit, Scikit-learn | Aqueous solubility (`logS`) prediction via Linear Regression & Random Forest |
| 6 | `06_Reproducible_Chemical_Research.ipynb` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Evamic/Open-Digital-Chemistry-Africa/blob/main/notebooks/06_Reproducible_Chemical_Research.ipynb) | Python stdlib, JSON | FAIR & FAIR4RS principles, SHA-256 checksums, version manifests, random seeds |

## Quick Start

### Option 1: Zero-Install Cloud Execution (Google Colab)
Click any **Open In Colab** badge in the table above, or:
1. Open [https://colab.research.google.com/](https://colab.research.google.com/).
2. Choose **GitHub** and enter `https://github.com/Evamic/Open-Digital-Chemistry-Africa` (or upload a `.ipynb` file from `notebooks/`).
3. Run cells sequentially from top to bottom. Notebooks 2 and 5 automatically install `rdkit` if absent in Colab.
4. See `tutorials/colab_quickstart_guide.md` for low-bandwidth tips.

### Option 2: Local Execution (`pip` / `venv` or `conda`)
```bash
git clone https://github.com/Evamic/Open-Digital-Chemistry-Africa.git
cd Open-Digital-Chemistry-Africa
# Using Python venv + pip
python -m venv .venv
# On Windows PowerShell: .venv\Scripts\Activate.ps1
# On Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/
```
Or with Conda/Mamba:
```bash
conda env create -f environment.yml
conda activate open-digital-chem-africa
jupyter lab
```

## Dataset Provenance Summary
- **Authentic experimental benchmark:** `datasets/delaney_esol_solubility.csv` ($N = 1,128$ compounds; Delaney, 2004, *J. Chem. Inf. Comput. Sci.* 44(3), 1000–1005, DOI: `10.1021/ci034243x`).
- **Authentic reference structures:** `datasets/molecule_examples.csv` (Aspirin, Paracetamol, Caffeine, D-Glucose, Ibuprofen, L-Ascorbic Acid, Artemisinin).
- **Synthetic educational datasets:** All files prefixed `synthetic_*.csv` and `sample_reagents_inventory.csv` are deterministically simulated (`seed=42`) strictly for teaching workflows and do not represent field or clinical laboratory measurements.

## Citation
If you adapt this repository in teaching or research, please cite it using `CITATION.cff` and the accompanying manuscript.
