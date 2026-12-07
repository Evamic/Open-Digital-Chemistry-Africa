# Software Compatibility, Version Matrix, and Limitations

## Tested Execution Environment (Verified)
All six notebooks in `notebooks/` were executed end-to-end on Windows 11 using Python `3.12.16` with the following verified package versions:

| Package | Tested Version | Licence | Role in Toolkit |
|---|---|---|---|
| Python | 3.12.16 | PSF Licence | Core programming runtime |
| RDKit | 2026.9.3 | BSD 3-Clause | SMILES parsing, 2D depictions, descriptors, Morgan fingerprints |
| NumPy | 2.5.5 | BSD 3-Clause | Array arithmetic, numerical scaling, deterministic RNG |
| Pandas | 3.1.2 | BSD 3-Clause | Tabular chemical data ingestion, cleaning, grouping, CSV export |
| Matplotlib | 3.11.2 | PSF-based | Calibration curves, UV-Vis spectra, voltammograms, ML diagnostics |
| Seaborn | 0.13.2 | BSD 3-Clause | Histograms, correlation heatmaps, comparative box plots |
| Scikit-learn | 1.9.1 | BSD 3-Clause | Train–test splits, StandardScaler pipelines, LinearRegression, RandomForestRegressor |
| SciPy | 1.18.1 | BSD 3-Clause | Ordinary least-squares regression (`linregress`) |
| Jupyter / nbconvert | 1.1.1 / 7.17.2 | BSD 3-Clause | Interactive notebook execution and automation |

## Google Colab Compatibility Notes
- **Pre-installed libraries:** `numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, and `scipy` are pre-installed in standard Google Colab runtimes.
- **On-demand install:** `rdkit` is not pre-installed in default Colab images; Notebooks 2 and 5 include an automated `importlib.util.find_spec("rdkit")` check that runs `pip install -q rdkit` (~15–30 seconds).
- **RDKit API compatibility:** Notebook 2 uses `rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)`, compatible with RDKit 2023.9+ and 2024–2026 releases without deprecation warnings.
- **Scikit-learn RMSE metric:** Notebook 5 uses `root_mean_squared_error` (introduced in `scikit-learn >= 1.4`); `requirements.txt` pins `scikit-learn>=1.4.0`.

## Known Limitations
1. **Internet dependence for Colab:** Browser-based Colab requires active internet connectivity; campuses with severe bandwidth instability can deploy the local `requirements.txt` wheelhouse offline.
2. **CPU/RAM ceilings on free Colab tiers:** Suitable for undergraduate cheminformatics, tabular data analysis, and small-to-medium QSPR datasets ($N \le 10^4$ molecules), but not large-scale DFT quantum chemistry or deep generative graph training.
3. **2D descriptors only:** Module 2 and Module 5 use 2D topological descriptors rather than 3D conformer energetics or quantum descriptors to keep runtime under seconds on modest hardware.
