# Post-Training Assessment Instrument (Proposed Validation Study)

**Purpose:** Measure learning gains and applied digital chemistry competency immediately after completing Modules 1–6 of `Open-Digital-Chemistry-Africa`.  
**Administration:** 30 minutes (Part I: 15 conceptual/analytical items aligned with Pre-Training taxonomy; Part II: 1 applied notebook verification task).  
**Note:** Proposed evaluation instrument; no empirical participant scores have been collected yet.

---

## Part I: Conceptual and Applied Items (Questions 1–15)
1. **A student writes `conc = (mass / mw) / vol`. If `mass` is stored as `"1.76"` (`str`) instead of `1.76` (`float`), what happens in Python?**  
   a) Returns `0.0`  b) Raises a `TypeError`  c) Automatically converts `"1.76"` to `float`  d) Prints `"1.76"`
2. **Which Pandas expression correctly computes zone-wise mean and standard deviation for `pH` in `df`?**  
   a) `df.sort_values("sampling_zone")["pH"].mean()`  b) `df.groupby("sampling_zone")["pH"].agg(["mean", "std"])`  c) `df["pH"].dropna()`  d) `df.merge("sampling_zone")`
3. **Which Python expression computes sample standard deviation matching Pandas `.std()` in NumPy?**  
   a) `np.std(arr)`  b) `np.std(arr, ddof=1)`  c) `np.var(arr)`  d) `np.mean(arr)`
4. **In RDKit, what does `Chem.MolFromSmiles("C(C)(C)(C)(C)C")` return?**  
   a) A neopentane molecule object  b) `None` (invalid pentavalent carbon valence)  c) `0.0`  d) An empty DataFrame
5. **Comparing Aspirin (`C9H8O4`) and D-Glucose (`C6H12O6`), why does D-Glucose have a strongly negative `cLogP` while Aspirin has a positive `cLogP`?**  
   a) D-Glucose has five `-OH` groups and high TPSA favouring aqueous solvation, whereas Aspirin contains an aromatic benzene ring  b) D-Glucose has higher molecular weight  c) Aspirin has no oxygen atoms  d) `cLogP` only depends on carbon count
6. **Which RDKit module/function generates circular Morgan fingerprints in modern RDKit (2023.9+) without deprecation warnings?**  
   a) `Chem.CalcMolFormula`  b) `rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)`  c) `Descriptors.MolWt`  d) `Draw.MolsToGridImage`
7. **A Tanimoto similarity of `0.12` between Caffeine and D-Glucose indicates:**  
   a) 12% molecular weight difference  b) Low shared circular structural fragment overlap  c) Identical boiling points  d) An invalid SMILES string
8. **If an analytical dataset contains two exact duplicate rows and three missing `pH` values, what is the recommended cleaning order?**  
   a) Impute missing values first, then ignore duplicates  b) Deduplicate first, apply physical-bound checks, then perform scoped imputation  c) Delete every column with a missing value  d) Z-score normalise before removing negative sensor artifacts
9. **Which diagnostic plot verifies whether a Beer–Lambert calibration curve exhibits systematic curvature or heteroscedasticity?**  
   a) Histogram of wavelengths  b) Residual plot (predicted minus observed absorbance vs. concentration)  c) Tanimoto similarity matrix  d) Boxplot of sample IDs
10. **When extracting peak current from a Square-Wave Stripping Voltammogram (SWSV) CSV, what two columns are plotted on the $x$- and $y$-axes?**  
    a) Wavelength and absorbance  b) Applied potential ($V$) and stripping current ($\mu\\text{A}$)  c) Molecular weight and TPSA  d) Sample ID and pH
11. **In Module 5, why is `StandardScaler()` placed inside a Scikit-learn `Pipeline` fitted on `X_train` only?**  
    a) To prevent test-set mean and variance from leaking into model training  b) To increase `n_estimators` automatically  c) Because Random Forests require normalised inputs  d) To convert SMILES into CSV
12. **On a held-out test set for $\\log S$ prediction, Model A yields $\\text{RMSE} = 1.05, R^2 = 0.77$ and Model B yields $\\text{RMSE} = 0.78, R^2 = 0.87$. Which model generalises better?**  
    a) Model A  b) Model B  c) Both perform identically  d) Cannot be determined without training RMSE alone
13. **In a `DecisionTreeRegressor` depth sweep (`max_depth` from `1` to `None`), `max_depth=1` produces high training RMSE and high test RMSE. This is an example of:**  
    a) Overfitting  b) Underfitting (high bias)  c) Data leakage  d) Hyperparameter convergence
14. **Why do we compute SHA-256 checksums for input `.csv` datasets in Module 6?**  
    a) To compress large CSV files  b) To verify byte-level dataset integrity and provenance across independent runs  c) To replace `CITATION.cff`  d) To accelerate `RandomForestRegressor`
15. **Which combination of files in a GitHub repository directly satisfies core FAIR4RS reusability and citation expectations?**  
    a) Screenshots only  b) `LICENSE`, `requirements.txt`, `CITATION.cff`, and documented `.ipynb` files  c) Password-protected `.docx` files  d) Proprietary `.exe` installers

---

## Part II: Applied Practical Verification Prompt (Optional 15-Minute Extension)
Given the SMILES string for **salicylic acid** (`O=C(O)c1ccccc1O`):
1. Parse it in RDKit and report its molecular formula, `MW`, `HBD`, `HBA`, `cLogP`, and `TPSA`.
2. State whether it violates any criterion of Lipinski's Rule of Five.

---

## Answer Key (Part I: 1 point each, Max = 15)
1. b | 2. b | 3. b | 4. b | 5. a | 6. b | 7. b | 8. b | 9. b | 10. b | 11. a | 12. b | 13. b | 14. b | 15. b
