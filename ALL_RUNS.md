# Every run

`all_runs.csv` lists every run and seed (30 rows) with accuracy on the four internal and external test sets and, where scored, on RFMiD. `paired_tests_and_seeds.txt` has every paired test. `main_table.tex` and `per_class.tex` are the paper tables (Tables 2 and 3). Predictions behind every number: `../11_raw_results/eye_ablation/<run>/seed<k>/probs.npz`.

## Run codes
| Code | What changes | Seeds |
|---|---|---|
| S0_resnet | ResNet50 alone, originals only | 0 |
| S1_vit | ViT-B/16 alone, originals only | 0 |
| S2_concat | both branches, concatenation | 0 |
| S3_attn | both branches, 4-head attention fusion | 0, 1, 2 |
| S4_aug | + augmented copies (same split) | 0, 1, 2 |
| S5a_padding | + class padding to 2,000 / 400 | 0 |
| S5_balance | + class-balanced sampler | 0 |
| S6_ema | + EMA weights = **full single model** (seed 0 is GKF fold 0) | 0, 1, 2 |
| S7_tta | + horizontal-flip averaging (same weights as S6) | 0, 1, 2 |
| S8_gkf_ensemble | three-fold ensemble (final model) | 0 |
| LOO_no_attn / no_vit / no_resnet / no_sampler | full model minus one part | 0 |
| B_swin_t, B_vgg16 | baselines with the full recipe | 0 |
| R1_fundus_prep | S6 + fundus crop + Ben Graham normalisation | 0, 1, 2 |
| R2_robust | R1 + strong photometric/blur augmentation | 0, 1, 2 |
| L_naive | full recipe on a naive random split (published protocol) | 0 |

## Results that matter (seed 0, 441 clean internal images; Holm-corrected within each test set)
- Augmented copies: +7.0 points (95% CI 3.6 to 10.7), Holm p = 0.002. Three seeds: +7.0, +4.5, +2.7 (mean +4.8, CI 2.5 to 7.1).
- VGG16 vs full model: -5.4 points, Holm p = 0.036. Nothing else is significant internally.
- Fusion: no leave-one-out change exceeded one point.
- Kaggle EDC: R1 +3.5 and R2 +3.7 over the full model (both Holm p < 0.001); removing ResNet50 -4.6 (p < 0.001).
- JSIEC: R2 +7.3 (Holm p = 0.019); R1 +5.4 (Holm p = 0.50).
- Three seeds, R1 vs full model: Kaggle EDC +3.5, +0.9, +5.4 (mean +3.3, CI 2.3 to 4.3); JSIEC +5.4, -1.0, +9.3 (mean +4.6, CI 1.6 to 7.5).
- Three seeds, R2 vs R1: no difference on any set (all CIs include zero).

## Kaggle runs (account biswadev)
`eye-ablation` (7 Dec), `eye-ablation-p2` (8 Dec), `-p3` (12 Dec, after diagnostic kernels `eye-p3-diag-*`), `-p4` and `-p5` (13 Dec), `-p6a` and `-p6b` (19 Dec), `eye-xai-clean`, `eye-rfmid-eval` and `eye-rfmid-r1s0` (19 Dec).
