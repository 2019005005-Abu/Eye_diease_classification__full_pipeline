# Tables and figures for the paper

All numbers come from saved predictions; rerun the scripts to regenerate them.
Arguments for every script: `../ClassWorkOne/splits/original_split.csv <eye_ablation folder>`.

| Item | File | What it shows | Made by | Status |
|---|---|---|---|---|
| Figure 1 | figures/method.pdf | Study design: duplicate grouping, split, 441 clean / 90 conflicting test images, evaluation | make_figures.py | Final |
| Table 1 | in main.tex | Images used from each external dataset (JSIEC 386, Kaggle EDC 3,159) | Kaggle external_coverage_and_overlap.csv | Final |
| Table 2 | tables/main_table.tex | All 18 variants, seed 0: clean accuracy, 95% CI, macro F1, ECE, conflicting, JSIEC, Kaggle EDC | make_tables.py | Final |
| Table 3 | tables/per_class.tex | Per-class precision, recall and F1 (internal); recall on JSIEC and Kaggle EDC for the full model and R1 | per_class.py | Final |
| Figure 2 | figures/seeds.pdf | Accuracy per seed for S3, S4, S6, R1 and R2 | make_figures.py | Needs part 6 (S4 seed 2, R2 seeds 1 and 2) |
| Table 4 | in main.tex | Grad-CAM++ and ViT-attention masking test | Kaggle eye-xai-clean → figures/XAI_CLEAN.json | Final |
| Figure 3 | figures/xai_correct.jpg | Explanation maps, one correct clean image per class, full model and R2 | xai_clean_kaggle.py | Final |
| Figure 4 | figures/xai_errors.jpg | Five confident errors made by both models | xai_clean_kaggle.py | Final |
| Statistics | tables/stats.txt | Every paired test (McNemar, Holm, bootstrap CI) and the per-seed results | make_tables.py | Rerun after part 6 |

Numbering follows the order of appearance in the PDF.

- Table (Held-out RFMiD, tab:rfmid): `tables/rfmid_table.tex` from `rfmid_stats.py <eye_rfmid dir>`; accuracy per model and paired differences, all mapped classes and without glaucoma (ODC). Protocol: `RFMID_PROTOCOL.md`.
