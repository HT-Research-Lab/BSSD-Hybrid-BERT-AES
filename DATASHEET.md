# Datasheet for the Bangladeshi Secondary Student Essay Dataset (BSSD)

> Structured following the *Datasheets for Datasets* documentation framework (Gebru et al., 2021).

---

## 1. Motivation & Purpose

- **Why was the dataset created?**  
  Automated Essay Scoring (AES) systems trained on standardized Western corpora (such as ASAP-AES) suffer severe performance degradation when applied zero-shot to non-native, handwritten student compositions from developing educational contexts. The **Bangladeshi Secondary Student Essay Dataset (BSSD)** was curated to:
  1. Provide a benchmark corpus of authentic, curriculum-aligned English essays written by secondary school students in Bangladesh.
  2. Enable cross-domain transfer learning and domain-adaptation research in low-resource English as a Second Language (ESL) settings.
  3. Support Explainable AI (XAI) audits of human and machine grading biases—specifically the length-dependent "Halo Effect," where graders disproportionately reward essay length over linguistic quality.

- **Who created and funded the dataset?**  
  Collected, curated, and digitized by **Tareq Rahaman** and **Helal Uddin**, under the academic supervision of **MD. Ishtiaq Iqbal** (Department of Computer Science & Engineering, Cox's Bazar International University, Bangladesh), as an independent, non-commercially funded academic open-science initiative.

---

## 2. Dataset Composition & Data Dictionary

- **What do the instances represent?**  
  Each instance represents a single handwritten English examination essay written by a Bangladeshi secondary school student (Classes 8–10), digitized into UTF-8 plain text, paired with the original teacher-assigned grade and school-calibrated target score.

- **How many instances are there in total?**  
  The released corpus contains **$N = 308$ essays** across **5 curriculum-aligned topics** (weighted global mean length: **416.0 tokens** per essay; total corpus size: **128,126 tokens**). *(Note: 312 scripts were initially collected and digitized; 4 scripts belonging to a topic with insufficient sample representation were excluded prior to dataset finalization.)*

### Curriculum Topic Distribution

| Curriculum Topic (`prompt_name`) | Essay Count ($N$) | Share (%) | Mean Length (Tokens) |
| :--- | :---: | :---: | :---: |
| The Importance of Reading Newspaper | 120 | 38.96% | 329.3 |
| The Season You Like the Most | 66 | 21.43% | 456.8 |
| Your Favourite Game | 62 | 20.13% | 504.5 |
| Your Favourite Poet | 32 | 10.39% | 288.3 |
| Students and Social Service | 28 | 9.09% | 641.1 |
| **Total / Weighted Global Mean** | **308** | **100.00%** | **416.0** |

### Repository Data Files & Column Definitions

1. **`data/bssd_anonymized_corpus.csv` ($N = 308$ rows)** — Primary anonymized essay corpus:
   - `essay_id`: Unique anonymized identifier assigned to each script.
   - `prompt_name`: The National Curriculum and Textbook Board (NCTB) essay topic title (see table above).
   - `essay_text`: The Human-in-the-Loop (HITL) verified essay text. Authentic student spelling errors, non-native syntax, punctuation, and capitalization patterns are deliberately preserved without auto-correction.
   - `raw_score`: The unedited holistic numerical score assigned by the original secondary school teacher.
   - `scale_max`: The maximum possible marks boundary for that school's examination rubric.
   - `school_id`: Anonymized institutional code identifying which of the four participating schools the script originated from, used for Intra-School Z-Score Standardization to control for inter-school rater severity differences.

2. **`data/final_preprocessed_data.csv` ($N = 308$ rows)** — Modeling-ready dataset containing all columns from `bssd_anonymized_corpus.csv` plus:
   - `final_target_score` / `normalized_score`: Continuous target score standardized within each `school_id` cohort via Z-score normalization and globally Min-Max scaled to $[0, 1]$ to align heterogeneous grading scales across institutions.
   - **5-Dimensional Handcrafted Pseudo-Trait Features** *(extracted after ASCII sanitization and whitespace collapsing)*:
     - `trait_1_mechanical_density`: Token-normalized count of all non-casing rule matches (e.g., grammar, spelling, and punctuation errors) detected via `language_tool_python` (`en-US`, LanguageTool backend `6.4`).
     - `trait_2_casing_density`: Token-normalized count of capitalization/casing errors detected via `language_tool_python` (matches with `CASING` in `ruleId` or `category`, or `UPPERCASE` in `ruleId`, case-insensitive).
     - `trait_3_lexical_richness`: Type-Token Ratio ($|V|/N$) computed over lowercase regex word tokens (`\b\w+\b`), measuring vocabulary breadth independently of essay length.
     - `trait_4_prompt_relevance`: Cosine similarity (`util.cos_sim`) between Sentence-BERT (`all-MiniLM-L6-v2`) embeddings of the cleaned essay text and the essay topic title (`prompt_name`).
     - `trait_5_word_count`: Total regex word token volume (`\b\w+\b`) serving as an explicit proxy for length bias.

3. **`data/ocr_audit_logs.csv` ($N = 301$ rows)** — Retrospective HITL transcription audit log:
   - `essay_id`: Anonymized script identifier matching `bssd_anonymized_corpus.csv`.
   - `initial_ocr`: Raw text output from the first-pass Vision-Language OCR transcription prior to human review.
   - `hitl_corrected`: Final verified text after discrepancy review and human proofreading.

4. **`data/audit_30_sample_selection.xlsx` ($N = 30$ rows)** — Blind double-transcription reliability subset:
   - `essay_id`: Anonymized script identifier for the length-stratified random sample.
   - `length_tertile`: Essay length stratum (`Short`, `Medium`, `Long`) used for stratified random sampling.
   - `essay_text`: The primary dataset text from `bssd_anonymized_corpus.csv`.
   - `typed_essay_text`: Independent manual transcription of the 30 sampled scripts typed directly from the original script images by co-author **Helal Uddin**.

- **Are there any missing values or recommended splits?**  
  There are no missing values in `bssd_anonymized_corpus.csv` or `final_preprocessed_data.csv`. Because $N = 308$, we recommend **5-fold cross-validation** rather than a single static train/test split.

---

## 3. Collection & Digitization Process

- **How and when were the essays collected?**  
  Handwritten examination scripts were collected over a two-month period in **March–April 2026** directly from **four secondary schools in southeastern Bangladesh** (Cox's Bazar / Chattogram region) during routine academic assessments for Classes 8–10. All essay prompts follow the official English curriculum guidelines of the **National Curriculum and Textbook Board (NCTB)** of Bangladesh.

- **How was handwritten text digitized and verified?**  
  A three-stage **Human-in-the-Loop (HITL)** digitization pipeline was executed to prevent OCR hallucinations while preserving genuine L2 learner errors:
  1. **Stage 1 (Initial Vision-Language OCR):** Individual high-resolution photographs of each handwritten script were transcribed into raw digital text using a structured Vision-Language prompt.
  2. **Stage 2 (Automated Discrepancy Detection):** A separate verification pass compared the Stage 1 transcription against the original script image to flag uncertain handwriting, skipped lines, or word-level discrepancies.
  3. **Stage 3 (Manual Line-by-Line Verification):** Both student researchers manually inspected every flagged discrepancy and reviewed the transcriptions against the physical scripts in Excel, correcting genuine OCR recognition errors while retaining authentic student spelling and grammatical mistakes.

---

## 4. Ethics, Consent & Anonymization Statement

- **Institutional Permissions & Scope of Consent:**  
  Data collection was conducted after presenting official, university-authenticated data acquisition request letters from the Department of Computer Science & Engineering, Cox's Bazar International University, to the participating schools. Based on these letters, **verbal institutional permission** (without signed written consent forms or individual parental consent) was obtained from each school's Headmaster/Head Teacher, English subject teacher, and school representatives.
  - **Scope of agreement:** Permission covered photographing the physical examination scripts, returning all original physical papers to the schools, retaining the digitized images privately, and **publicly releasing the fully anonymized text corpus and derived features** without disclosing any sensitive or identifying information.
  - **Institutional Privacy:** To protect the four participating schools and their student cohorts from external reputational benchmarking, schools are represented in the public release solely via anonymized identifiers (`school_id`).

- **Retention & Non-Release of Raw Handwriting Images:**  
  **Original handwritten script images are strictly withheld and are not released publicly**, as handwriting can act as a biometric identifier for minor students. Because deletion was not required under the institutional agreement, the raw images are retained privately by the research team strictly for internal verification purposes if future checks are needed.

- **Anonymization & Full-Text PII Audit Protocol:**  
  1. **Cover-Sheet Exclusion:** Student names, examination roll numbers, section identifiers, teacher signatures, and school header blocks recorded on examination cover sheets were excluded prior to digitization.
  2. **100% Full-Text Manual Audit:** Both student researchers independently performed a complete, line-by-line read-through of the full body text of all **308 essays** (in addition to all spreadsheet metadata columns) specifically inspecting for embedded student names, roll numbers, school names, village/upazila/area names, or teacher names. Zero instances of personally identifiable information (PII) were found in the body texts, and all auxiliary audit files (`ocr_audit_logs.csv`, `audit_30_sample_selection.xlsx`) were verified free of identifying metadata.

---

## 5. Transcription & OCR Reliability Metrics

To verify digitization fidelity, two independent token-level audits were conducted using `jiwer` Word Error Rate (WER) evaluation:

1. **OCR Correction Rate (`data/ocr_audit_logs.csv`):**  
   - **Overall Token Correction Rate:** **2.59%** (2,679 tokens corrected across 103,572 initial OCR tokens evaluated in $N = 301$ aligned workflow logs, covering 97.7% of the finalized corpus).
   - **Supplementary Error Distribution:** Mean essay-level WER between initial OCR and final HITL text was **0.0278**, with a worst-case essay-level WER of **0.7734** on severely degraded handwriting where HITL proofreading recovered skipped or misread passages.

2. **Blind Double-Transcription Reliability (`data/audit_30_sample_selection.xlsx`):**  
   - **Scope & Annotator:** **$N = 30$ essays** selected via length-stratified random sampling across short, medium, and long tertiles (9,749 reference tokens). Co-author **Helal Uddin** independently manually transcribed all 30 scripts directly from the original script images, blinded from the automated pipeline outputs.
   - **Token-Level Agreement:** 219 / 9,749 tokens disagreed (**2.25% disagreement**; **97.75% consensus**).
   - **Average (Mean) Essay-Level WER:** **0.0302**
   - **Worst-Case (Maximum) Essay-Level WER:** **0.3313**

---

## 6. Intended Uses, Limitations & Prohibited Uses

- **Permitted / Intended Uses:**
  - Non-commercial academic research in Automated Essay Scoring (AES), cross-domain transfer learning, and low-resource ESL/EFL natural language processing.
  - Explainable AI (XAI) and algorithmic fairness research examining length bias ("Halo Effect") and rubric calibration in educational assessment.
  - Reproducing the experiments and benchmarks published in the accompanying study.

- **Prohibited Uses:**
  - Any **commercial use**, including training proprietary commercial grading engines, paid ed-tech products, or commercial LLM fine-tuning (prohibited under the **CC BY-NC 4.0** license).
  - High-stakes automated grading or student placement decisions in real classrooms without qualified human teacher oversight.
  - Any attempt to re-identify participating students, teachers, or secondary schools.

- **Known Limitations:**
  - **Sample Size ($N = 308$):** Designed as a focused cross-domain benchmark; fine-tuning high-capacity neural architectures requires regularization, cross-validation, or source-domain warm-starting to prevent overfitting.
  - **Single-Rater Labels:** Each script reflects the authentic classroom grade assigned by one local teacher rather than multi-rater consensus scores, making intra-school Z-score normalization essential when modeling across schools.

---

## 7. Distribution, Licensing & Maintenance

- **Distribution & Persistent Identifier:**  
  Archived permanently on Zenodo under Concept DOI (all versions) [`10.5281/zenodo.23924760`](https://doi.org/10.5281/zenodo.23924760) — latest release **v1.2.0**: [`10.5281/zenodo.25588179`](https://doi.org/10.5281/zenodo.25588179) — and hosted via the `HT-Research-Lab` GitHub organization.

- **Licensing:**  
  - **Dataset & Model Artifacts (`data/`, `artifacts/`):** Licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)** (`LICENSE`).
  - **Code & Notebooks (`notebooks/`, `scripts/`):** Licensed under the **MIT License** (`LICENSE-CODE`).

- **Maintainers & Contact:**  
  Maintained by **Tareq Rahaman** and **Helal Uddin** (`HT-Research-Lab`), with **MD. Ishtiaq Iqbal** serving as faculty supervisor. Issues, errata reports, or academic inquiries may be submitted via the GitHub repository issue tracker or by emailing **tareq.rahaman.cs@gmail.com**.