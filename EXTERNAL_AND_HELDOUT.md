# External and held-out testing

## External sets used during development
| Set | Source | Images scored | Classes mapped |
|---|---|---|---|
| JSIEC | Cen et al. 2021, Kaggle `linchundan/fundusimage1000` | 386 | 9 (no pterygium; maculopathy mapped to macular scar; "possible glaucoma" to glaucoma) |
| Kaggle EDC | Kaggle `gunavenkatdoddi/eye-diseases-classification` | 3,159 | healthy, DR, glaucoma (cataract unused) |

Images matching a development original by MD5 or perceptual hash (distance 4 or less, mirrors included) were removed: 1 from JSIEC, 20 from Kaggle EDC, plus 4 duplicate or conflicting files inside JSIEC. Predictions are restricted to the mapped classes.

Full single model: 0.632 on JSIEC and 0.395 on Kaggle EDC (always predicting DR would score 0.347). It labelled 2,338 of 3,159 Kaggle EDC images as glaucoma (1,000 truly glaucoma); R1 reduced this to 1,910.

## Held-out set: RFMiD
- Protocol fixed before any result: `RFMID_PROTOCOL.md` (with the recorded deviation).
- 3,200 images; single-label images mapping to our classes: 1,455; 21 removed by the overlap check (none byte-identical); scored: 1,434 (1,281 without glaucoma/ODC).
- Every checkpoint first reproduced its own internal predictions (agreement 0.998 to 1.000).

| Model | Seeds | Accuracy (mean ± SD) | Without glaucoma |
|---|---|---|---|
| Full single model (S6) | 0, 1, 2 | 0.579 ± 0.023 | 0.640 ± 0.033 |
| R1 normalisation | 1, 2 | 0.629 ± 0.027 | 0.680 ± 0.048 |
| R2 normalisation + strong augmentation | 0, 1, 2 | 0.569 ± 0.020 | 0.593 ± 0.030 |
| Three-fold ensemble | 0 | 0.569 | 0.606 |

Differences (mean over shared seeds, 95% CI): R1 - S6 +3.7 (1.9 to 5.5); R2 - S6 -1.0 (-2.7 to 0.6); R2 - R1 -4.9 (-6.4 to -3.5). Without glaucoma: +2.5, -4.7, -7.2.

Files: `rfmid_stats.txt` (all numbers), `rfmid_table.tex` (paper Table 4), `RFMID_SUMMARY.csv` (Kaggle output), `rfmid_label_index.csv` (which images were kept and why), `external_coverage_and_overlap.csv`.
