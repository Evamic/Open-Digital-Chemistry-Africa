# Pre-Training Assessment Instrument (Proposed Validation Study)

**Purpose:** Establish baseline student proficiency prior to delivering the 6-module `Open-Digital-Chemistry-Africa` toolkit.  
**Administration:** Closed-book, 25 minutes; no prior programming experience assumed.  
**Note:** This instrument is part of a proposed educational validation study. No empirical student scores have been collected yet.

---

## Section A: Computational & Python Literacy (Questions 1–5)
1. **In Python, what data type is returned by `volume_L = 0.250`?**  
   a) `int`  b) `float`  c) `str`  d) `bool`
2. **Which Python data structure maps element symbols (e.g., `"C"`) directly to atomic weights (e.g., `12.011`)?**  
   a) `list`  b) `tuple`  c) `dict`  d) `set`
3. **If `masses_g = [1.20, 1.25, 1.18]`, what does `sum(masses_g) / len(masses_g)` compute?**  
   a) Standard deviation  b) Median  c) Arithmetic mean  d) Relative standard deviation
4. **Why are scientific calculations wrapped inside Python functions (`def ...`) rather than repeated by copy-pasting formulas?**  
   a) Functions bypass floating-point rounding  b) Functions enforce reuse, reduce manual error, and enable input validation  c) Functions automatically plot graphs  d) Functions convert CSV files to PDF
5. **What does the CSV file format stand for?**  
   a) Chemical Structure Verification  b) Comma-Separated Values  c) Cloud Scientific Variable  d) Compiled Script Vector

## Section B: Cheminformatics & Molecular Representation (Questions 6–8)
6. **What is SMILES in cheminformatics?**  
   a) A paid commercial drawing program  b) A linear ASCII text notation encoding 2D molecular graphs  c) A spectroscopy file format  d) A crystal lattice symmetry group
7. **Which molecular descriptor estimates octanol–water partitioning (lipophilicity)?**  
   a) `TPSA`  b) `MolWt`  c) `LogP`  d) `HBD`
8. **Under Lipinski's Rule of Five for oral drug-likeness, which threshold corresponds to molecular weight?**  
   a) $\le 180$ Da  b) $\le 300$ Da  c) $\le 500$ Da  d) $\le 1000$ Da

## Section C: Data Analysis & Visualisation (Questions 9–11)
9. **In analytical chemistry, what does `%RSD` measure?**  
   a) Accuracy relative to a certified reference  b) Relative precision (standard deviation as a percentage of the mean)  c) Limit of detection  d) Correlation coefficient
10. **Why is replacing a physically impossible negative conductivity reading (`-45 uS/cm`) with `NaN` preferable to deleting the entire sample row immediately?**  
    a) It preserves valid measurements recorded in other columns of that sample  b) It increases the sample mean artificially  c) Pandas cannot delete rows  d) `NaN` converts strings to integers
11. **In a UV-Vis calibration curve of absorbance ($y$) vs. concentration ($x$), what does the slope $S$ represent in $\\text{LOD} = 3.3 \\sigma_{\\text{blank}} / S$?**  
    a) Blank noise  b) Calibration sensitivity  c) Wavelength maximum  d) Path length

## Section D: Machine Learning & Reproducibility (Questions 12–15)
12. **Why must a dataset be split into training and held-out test subsets before fitting and scaling a predictive model?**  
    a) To make plots render faster  b) To prevent data leakage and measure generalisation on unseen molecules  c) To double the dataset size  d) To remove all outliers automatically
13. **Which pattern indicates overfitting in a supervised regression model?**  
    a) High error on both training and test sets  b) Near-zero error on the training set paired with substantially higher error on the test set  c) Identical $R^2$ of 0.85 on both sets  d) Low variance across tree depths
14. **In the FAIR guiding principles, what does the acronym FAIR stand for?**  
    a) Fast, Automated, Integrated, Reliable  b) Findable, Accessible, Interoperable, Reusable  c) Free, Academic, Institutional, Reviewed  d) Formatted, Archived, Indexed, Referenced
15. **What is the purpose of setting `random_state=42` in `train_test_split` or `RandomForestRegressor`?**  
    a) To maximise $R^2$  b) To ensure deterministic, reproducible data splits and model outputs across runs  c) To encrypt the CSV file  d) To install RDKit automatically

---

## Answer Key (1 point per item; Maximum Score = 15)
1. b (`float`) | 2. c (`dict`) | 3. c (Arithmetic mean) | 4. b | 5. b | 6. b | 7. c (`LogP`) | 8. c ($\le 500$ Da) | 9. b | 10. a | 11. b | 12. b | 13. b | 14. b | 15. b
