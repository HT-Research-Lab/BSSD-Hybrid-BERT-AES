# Automated Essay Scoring for English Essays of Bangladeshi Secondary Students

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23924760.svg)](https://doi.org/10.5281/zenodo.23924760)
[![Data License: CC BY-NC 4.0](https://img.shields.io/badge/Data%20License-CC%20BY--NC%204.0-lightgrey.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE-CODE)

## Project Overview
State-of-the-art Automated Essay Scoring (AES) systems trained on standardized Western corpora exhibit significant performance degradation when deployed zero-shot on non-native, handwritten student scripts from developing educational contexts. This repository contains the open-science artifacts, dataset, and reproducible execution pipeline for addressing this domain shift in Bangladeshi secondary schools. 

Rather than chasing global benchmark optimization, this study curates the **Bangladeshi Secondary Student Essay Dataset (BSSD)** and engineers a **Warm-Start Hybrid BERT** framework. Through post-hoc Explainable AI (XAI) audits via SHAP, the architecture deconstructs and marginalizes the human grading "Halo Effect"—a local heuristic bias where teachers disproportionately reward text volume over semantic quality.

## Repository Structure
The repository is strictly organized to separate raw data, extraction pipelines, neural architectures, and statistical evaluations. 

- **`data/`**
  - `bssd_anonymized_corpus.csv`: The primary dataset containing $N=308$ digitized essays.
  - `final_preprocessed_data.csv`: Contains the fully processed BSSD corpus, including normalized ground-truth target scores and the extracted 5-dimensional pseudo-trait tensor required for downstream architectural fusion and statistical evaluation.
  - `ocr_audit_logs.csv`: Contains the dataset-wide workflow logs (initial Gemini OCR outputs vs. final Human-in-the-Loop corrected text) used for the OCR degradation and token correction audit.
  - `audit_30_sample_selection.xlsx`: Contains the 30-essay length-stratified random sample utilized for the blind double-transcription Inter-Annotator Agreement (IAA) audit.
- **`scripts/`**
  - `get_asap_data.py`: Helper utility to filter and validate Prompt 1 (`essay_set == 1`, $N=1,783$) from a locally supplied Kaggle ASAP-AES file (`training_set_rel3.tsv`).
- **`artifacts/`**
  - `02_traditional_ml_baselines/`: Serialized TF-IDF vectorizer and tuned Random Forest models (`.joblib`) establishing the traditional machine-learning ceiling.
  - `03_Experiment_A_Western_Baseline/`: Contains the decapitated `western_asap_teacher.pth` backbone and the zero-shot cross-domain predictions.
  - `03_Experiment_B_Hybrid_Local/`: Houses the locked `champion_warm_start_072.pth` PyTorch weights, `trait_scaler.pkl`, and the master `all_predictions.csv` file. These explicitly power the hardware safety lock to guarantee exact reproduction of the published 0.7274 QWK.
  - `03_Experiment_C_Recent_Architectures`: Contains the `xgboost_predictions.csv` artifact, supplying the locked Out-Of-Fold (OOF) predictions for the intermediate Frozen BERT + XGBoost and PCA-reduced tree architectures.
- **`notebooks/`**
  - `01_Data_Preprocessing.ipynb`: BSSD dataset curation, text sanitization, OCR degradation audits, and 5-dimensional pseudo-trait extraction (Mechanics, Casing, Lexical Richness, Prompt Relevance, Word Volume).
  - `02_Traditional_ML_Baselines.ipynb`: TF-IDF baseline evaluations (Random Forest, SVR, XGBoost) establishing the empirical ceiling of shallow architectures.
  - `03_Experiment_A_Western_Baseline.ipynb`: Zero-shot deployment of an ASAP-trained BERT model on the BSSD, empirically quantifying the covariate shift penalty.
  - `03_Experiment_B_Hybrid_Local.ipynb`: The champion **Warm-Start Hybrid BERT** fusing deep semantic token representations with handcrafted linguistic traits.
  - `03_Experiment_C_Recent_Architecture.ipynb`: Evaluation of recent tree-based architectures (XGBoost, PCA) against the BSSD corpus.
  - `04_XAI_Interpretability_and_Feedback.ipynb`: Kernel-SHAP feature ablation and LLM-distilled pedagogical diagnostic feedback generation.
  - `05_Statistical_Significance.ipynb`: Pooled out-of-fold benchmark evaluation, 10,000-iteration paired bootstrap significance testing, and counterfactual length-bias audits.
- **`requirements.txt`**: Core environment dependencies.
- **`LICENSE`**: Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) governing the BSSD dataset and serialized model artifacts.
- **`LICENSE-CODE`**: MIT License governing all source code, helper scripts, and Jupyter notebooks.
- **`DATASHEET.md`**: Standardized dataset documentation detailing corpus composition, data dictionary, school permissions, full-text anonymization verification, and OCR/IAA reliability metrics.

## Dataset Characteristics & Ethical Statement
The BSSD comprises handwritten English essays collected from secondary institutions in Bangladesh. Student and school identifiers on examination cover sheets were excluded prior to digitization via Human-in-the-Loop OCR, and a manual word-by-word read-through of all 308 essay body texts confirmed zero embedded PII. 
The provided `bssd_anonymized_corpus.csv` contains the following foundational columns:
- `essay_id`: Unique anonymized identifier.
- `prompt_name`: The curriculum-aligned essay topic.
- `essay_text`: The HITL-verified transcribed text retaining authentic student spelling, structural, and syntactical noise.
- `raw_score`: The unedited human teacher evaluation.
- `scale_max`: The maximum possible score boundary.
- `school_id`: Anonymized regional identifier used strictly for Intra-School Z-Score Standardization to mitigate strict/lenient rater bias.
- **Privacy & Non-Release of Images:** Original handwritten script images are strictly withheld to protect minor students. All 308 essay body texts and metadata columns underwent a 100% manual line-by-line PII audit (0 embedded identifiers found).
- **Transcription Reliability:** Dataset-wide HITL OCR verification achieved a **2.59%** token correction rate ($N=301$ logs), while a blind 30-script double-transcription audit yielded **2.25%** token disagreement (mean WER: **0.0302**, worst-case WER: **0.3313**).
- **Full Documentation:** See [`DATASHEET.md`](DATASHEET.md) for the complete dataset datasheet, data dictionary, and institutional ethics statement.

## External Benchmark Data (Kaggle ASAP)
To comply with the William and Flora Hewlett Foundation Terms of Use, `data/asap_dataset_prompt_1.csv` is **not redistributed** in this repository and is excluded from our CC BY-NC 4.0 dataset license.

- **Reproducing BSSD Experiments (No ASAP File Required):** Notebooks `03_Experiment_B_Hybrid_Local.ipynb`, `04_XAI_Interpretability_and_Feedback.ipynb`, and `05_Statistical_Significance.ipynb` run directly on the released BSSD corpus using the pre-trained teacher weights and zero-shot baseline predictions archived in `artifacts/`.
- **Reproducing Upstream Pre-Training (`03_Experiment_A_Western_Baseline.ipynb`):** Obtain `training_set_rel3.tsv` from the canonical [Kaggle ASAP-AES competition](https://www.kaggle.com/competitions/asap-aes) (via an authorized Kaggle account or institutional NLP benchmark archive, as Kaggle has archived new rule-acceptance on this 2012 competition), place it in the repository root, and run:
  ```bash
  python scripts/get_asap_data.py
  ```
  This filters `essay_set == 1` ($N = 1,783$ essays, score range `2–12`) into `data/asap_dataset_prompt_1.csv`.

## Key Empirical Findings
1. **The Domain Penalty:** Standard Western models (ASAP-trained) fail when deployed zero-shot on the BSSD, collapsing to a Quadratic Weighted Kappa (QWK) of **0.6189**.
2. **The Machine-Learned Halo Effect:** Traditional ML baselines (Random Forest Global OOF QWK: **0.6972**\*) deceptively perform well by mimicking human grader fatigue, assigning substantial predictive weight to raw word count rather than linguistic quality.
3. **The Champion Architecture:** The Warm-Start Hybrid BERT architecture achieves a QWK of **0.7274** (statistically comparable to Random Forest via paired bootstrap, $p = 0.0895$, 95% CI $[-0.0146, +0.0753]$), while substantially reducing residual correlation with essay length ($r = -0.0657$ vs. $r = -0.1778$).

*\*Note on Random Forest metrics: In `02_Traditional_ML_Baselines.ipynb`, the untuned 5-fold baseline achieves `0.6850` and `GridSearchCV` logs a fold-averaged tuning score of `0.6987`. All final reported benchmarks reflect the Global Out-Of-Fold (OOF) QWK across all $N=308$ pooled essays computed in `05_Statistical_Significance.ipynb` (`0.6972`).*

## Reproduction Instructions
The codebase uses dynamic relative pathing (e.g., `../data/`) to ensure out-of-the-box execution across any local or cloud environment. The notebooks are designed for sequential execution.

**1. Environment Setup**
To guarantee cross-platform compatibility and isolate dependencies, we highly recommend utilizing Conda:
```bash
conda create -n aes python=3.8 -y
conda activate aes
pip install -r requirements.txt
```
*(Note for Cloud Users: If executing directly in ephemeral environments like Google Colab, you may bypass Conda and uncomment the inline `!pip install` blocks at the top of each notebook.)*

**2. Artifact-Safe Execution (Notebook 03_B)**
Training a 110-million parameter transformer on a highly constrained localized dataset ($N=308$) introduces inherent Vapnik-Chervonenkis (VC) data starvation, making live retraining susceptible to weight-initialization variance. 
To guarantee strict mathematical reproducibility of the exact metrics published in the study, `03_Experiment_B_Hybrid_Local.ipynb` defaults to an **Artifact-First** paradigm, safely loading the locked historical Out-Of-Fold (OOF) predictions (and does not require downloading the external ASAP dataset). To execute live stochastic retraining, users must manually flip the execution boolean to `FORCE_RETRAIN = True`.

**3. API Configuration (Optional for Notebook 4)**
Notebook 04 executes a generative feedback Proof-of-Concept requiring the Gemini API. 
To run this specific cell locally, export your free API key to your environment before launching Jupyter/VS Code:
`export GEMINI_API_KEY="your_api_key_here"`
If running in Google Colab, simply add `GEMINI_API_KEY` to your Colab Secrets.

## License
This repository uses a split licensing model to protect student-authored writing while keeping all research code openly reusable:

- **Dataset & Model Artifacts (`data/`, `artifacts/`):** Licensed under the **Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0)** — see [`LICENSE`](LICENSE). Commercial use or redistribution of the Bangladeshi Secondary Student Essay Dataset (BSSD) is prohibited.
- **Source Code, Scripts & Notebooks (`notebooks/`, `scripts/`):** Licensed under the **MIT License** — see [`LICENSE-CODE`](LICENSE-CODE).
- **Third-Party Benchmark Data:** The external Kaggle ASAP-AES dataset referenced in `scripts/get_asap_data.py` remains the intellectual property of the William and Flora Hewlett Foundation and is governed by the [Kaggle ASAP-AES Competition Terms](https://www.kaggle.com/competitions/asap-aes).

## Citation
If you utilize the BSSD dataset or this Hybrid BERT methodology in your research, please cite our repository via Zenodo:

```bibtex
@dataset{rahaman_uddin_iqbal_bssd_2026,
  author       = {Rahaman, Tareq and Uddin, Helal and Iqbal, {MD. Ishtiaq}},
  title        = {{BSSD: Bangladeshi Secondary Student Essay Dataset and Warm-Start Hybrid BERT for Automated Essay Scoring}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {1.2.0},
  doi          = {10.5281/zenodo.25588179},
  url          = {https://doi.org/10.5281/zenodo.25588179}
}
```