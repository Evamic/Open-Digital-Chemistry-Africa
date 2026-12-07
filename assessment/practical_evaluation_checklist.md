# Practical Evaluation Checklist (Facilitator & Technical Audit)

**Context:** Proposed checklist for evaluating both technical deployment readiness (pre-workshop) and student workflow quality (post-workshop) across Nigerian and Sub-Saharan African university settings.

## Part A: Infrastructure & Accessibility Audit (ODCRF Pillar 1)
- [ ] All 6 notebooks open cleanly in Google Colab without paid subscriptions or commercial software licences.
- [ ] `pip install -q rdkit` completes within acceptable campus bandwidth limits (or local offline wheelhouse is pre-staged).
- [ ] All datasets load via relative path (`../datasets/`) or verified Colab fallback without manual path edits.
- [ ] Notebooks execute on entry-level student laptops (4–8 GB RAM) or institutional browser terminals.

## Part B: Technical Reproducibility & Execution Audit (ODCRF Pillar 3)
- [ ] `Kernel -> Restart & Run All` executes 100% of code cells across Modules 1–6 with zero uncaught exceptions.
- [ ] Random seeds (`random_state=42`, `np.random.default_rng(42)`) produce bit-identical results across two independent runs.
- [ ] Software versions (`Python`, `RDKit`, `NumPy`, `Pandas`, `Matplotlib`, `Seaborn`, `Scikit-learn`) are recorded in Module 6 output manifest.
- [ ] Synthetic demonstration datasets (`synthetic_*.csv`) are explicitly labelled to distinguish them from experimental measurements.

## Part C: Student Submission Verification (ODCRF Pillar 2)
- [ ] Module 1: `reagent_molarity_summary.csv` generated with purity-corrected molarities.
- [ ] Module 2: Descriptor table verified for Aspirin, Paracetamol, Caffeine, D-Glucose, and Ibuprofen; Tanimoto matrix computed.
- [ ] Module 3: Duplicate rows (2) and negative conductivity artifact (`-45.0 uS/cm`) handled prior to zone statistics.
- [ ] Module 4: Calibration curve displays regression equation, $R^2$, LOD/LOQ, and residual panel.
- [ ] Module 5: `train_test_split` performed prior to `StandardScaler` fitting; test `MAE`, `RMSE`, and `R^2` reported without data leakage.
- [ ] Module 6: `reproducibility_manifest.json` exported with SHA-256 dataset checksums.
