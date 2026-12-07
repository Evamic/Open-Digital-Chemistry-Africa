"""Statistical Analysis Template for Proposed Educational Validation Study.

IMPORTANT INTEGRITY NOTICE:
No empirical human participant study has been conducted in the present work.
When invoked with `--demo`, this script generates a clearly labelled SYNTHETIC
ILLUSTRATIVE COHORT (`seed=42`) strictly to verify that the statistical pipeline
(Shapiro-Wilk normality test, paired t-test, Wilcoxon signed-rank test, Cohen's d,
and Hake's normalised learning gain) executes cleanly. Synthetic output must
NEVER be reported as empirical student evaluation findings.
"""

import argparse
import numpy as np
import pandas as pd
from scipy import stats


def cohens_d_paired(pre: np.ndarray, post: np.ndarray) -> float:
    diff = post - pre
    sd = np.std(diff, ddof=1)
    return float(np.mean(diff) / sd) if sd > 0 else 0.0


def hake_normalized_gain(pre: np.ndarray, post: np.ndarray, max_score: float = 15.0) -> float:
    pre_pct = np.mean(pre) / max_score
    post_pct = np.mean(post) / max_score
    denom = 1.0 - pre_pct
    return float((post_pct - pre_pct) / denom) if denom > 0 else 0.0


def analyse_cohort(df: pd.DataFrame, max_score: float = 15.0) -> dict:
    pre = df["pre_score"].to_numpy(dtype=float)
    post = df["post_score"].to_numpy(dtype=float)
    diff = post - pre

    shapiro_stat, shapiro_p = stats.shapiro(diff)
    t_stat, t_p = stats.ttest_rel(post, pre)
    w_stat, w_p = stats.wilcoxon(post, pre)

    return {
        "n_students": len(df),
        "pre_mean": round(float(np.mean(pre)), 2),
        "pre_sd": round(float(np.std(pre, ddof=1)), 2),
        "post_mean": round(float(np.mean(post)), 2),
        "post_sd": round(float(np.std(post, ddof=1)), 2),
        "mean_gain": round(float(np.mean(diff)), 2),
        "hake_normalized_gain_g": round(hake_normalized_gain(pre, post, max_score), 3),
        "shapiro_diff_p": round(float(shapiro_p), 4),
        "paired_t_stat": round(float(t_stat), 3),
        "paired_t_p": float(t_p),
        "wilcoxon_stat": round(float(w_stat), 3),
        "wilcoxon_p": float(w_p),
        "cohens_d_paired": round(cohens_d_paired(pre, post), 3),
    }


def generate_synthetic_demo_cohort(n: int = 30, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    pre = np.clip(np.round(rng.normal(5.5, 2.0, size=n)), 0, 15)
    gain = np.round(rng.normal(5.8, 1.8, size=n))
    post = np.clip(pre + gain, 0, 15)
    return pd.DataFrame({
        "student_id": [f"SYN-STU-{i:03d}" for i in range(1, n + 1)],
        "pre_score": pre,
        "post_score": post,
        "data_origin": "SYNTHETIC_DEMO_ONLY",
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Educational evaluation statistical analysis template.")
    parser.add_argument("--csv", type=str, default=None, help="Path to real pre/post CSV with columns pre_score, post_score.")
    parser.add_argument("--demo", action="store_true", help="Run pipeline check on synthetic illustrative data only.")
    args = parser.parse_args()

    if args.csv:
        cohort = pd.read_csv(args.csv)
        print("Analysing empirical cohort:", args.csv)
        print(analyse_cohort(cohort))
    else:
        print("RUNNING TEMPLATE CHECK ON SYNTHETIC ILLUSTRATIVE DATA (NOT EMPIRICAL RESULTS):")
        demo_df = generate_synthetic_demo_cohort()
        print(analyse_cohort(demo_df))
