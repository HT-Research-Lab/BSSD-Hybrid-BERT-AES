"""
Prepare Prompt 1 from the Hewlett Foundation Automated Student Assessment Prize (ASAP) dataset.

Provenance & Licensing:
- Official Source: https://www.kaggle.com/competitions/asap-aes
- The ASAP corpus belongs to the William and Flora Hewlett Foundation and is excluded
  from this repository's CC BY-NC 4.0 license.
- Note: Because Kaggle archived rule-acceptance on this 2012 competition for new accounts,
  researchers reproducing the upstream Warm-Start pre-training should obtain
  'training_set_rel3.tsv' via an existing Kaggle account or institutional NLP benchmark
  archive, place it in the repository root, and run this script.
"""

import os
import sys
import pandas as pd

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(REPO_ROOT, "data")
RAW_PATH = os.path.join(REPO_ROOT, "training_set_rel3.tsv")
OUTPUT_PATH = os.path.join(DATA_DIR, "asap_dataset_prompt_1.csv")
EXPECTED_PROMPT_1_COUNT = 1783


def main():
    if os.path.isfile(OUTPUT_PATH):
        existing = pd.read_csv(OUTPUT_PATH)
        print(f"Found {OUTPUT_PATH} ({len(existing)} rows). Ready to use.")
        return

    if not os.path.isfile(RAW_PATH):
        print("=== External Benchmark Required: ASAP-AES (Prompt 1) ===")
        print("1. Canonical source: https://www.kaggle.com/competitions/asap-aes")
        print("2. Obtain 'training_set_rel3.tsv' via an authorized Kaggle account or academic archive.")
        print(f"3. Place 'training_set_rel3.tsv' inside: {REPO_ROOT}")
        print("   and re-run: python scripts/get_asap_data.py\n")
        print("Note: 'asap_dataset_prompt_1.csv' is ONLY needed to re-run upstream pre-training")
        print("(03_Experiment_A_Western_Baseline.ipynb).")
        print("All BSSD experiments (03_Experiment_B, 04_XAI, 05_Statistical_Significance)")
        print("run out-of-the-box using the pre-computed artifacts in 'artifacts/'.")
        sys.exit(1)

    print(f"Reading {RAW_PATH}...")
    df = pd.read_csv(RAW_PATH, sep="\t", encoding="ISO-8859-1")

    required_cols = {"essay_id", "essay_set", "essay", "domain1_score"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"Input file is missing expected ASAP columns: {missing}")

    prompt_1 = df[df["essay_set"] == 1].copy()
    if len(prompt_1) != EXPECTED_PROMPT_1_COUNT:
        print(f"Warning: Expected {EXPECTED_PROMPT_1_COUNT} Prompt 1 essays, found {len(prompt_1)}.")

    os.makedirs(DATA_DIR, exist_ok=True)
    prompt_1.to_csv(OUTPUT_PATH, index=False)
    print(f"Success: Extracted {len(prompt_1)} Prompt 1 essays to {OUTPUT_PATH}.")


if __name__ == "__main__":
    main()