# Evidence ledger (2026-12-12)
K-p2 = Kaggle output of biswadev/eye-ablation-p2 (eye_ablation/).

| id | fact | source | status |
|---|---|---|---|
| D1 | 5335 files, 4851 unique MD5, 470 multi-file groups, 464 cross-class, 942 files | ClassWorkOne/splits/original_split.csv, audit_report.txt | VERIFIED |
| D2 | Conflict pairs (exact two-class groups): Glaucoma/Healthy 163, Glaucoma/Myopia 143; 91.0% ceiling | recomputed from original_split.csv | DERIVED |
| D3 | Augmented: 5335 by name, 6951 by pHash, 3956 excluded (2965 + 991) | audit_report.txt | VERIFIED |
| D4 | Test originals 531; 90 have identical pixels in train/val under another label | reran assign_70_20_10 (custom_10class_groupkfold.ipynb, seed 42); class counts match K-p2 dataset_counts.csv | DERIVED |
| D5 | Fold 0: 17894 train, 8947 val | K-p2 dataset_counts.csv | VERIFIED |
| D6 | External: JSIEC 386, EDC 3159; overlap removed 1 and 20; JSIEC duplicates 4 | K-p2 external_coverage_and_overlap.csv | VERIFIED |
| M1 | Model and training settings | eye-ablation-p3 notebook; custom_10class_groupkfold.ipynb | VERIFIED |
| R1 | External accuracies, CIs, Holm p values | K-p2 ABLATION.txt; Holm values change as runs are added | VERIFIED, one seed |
| R2 | Ensemble EDC glaucoma recall 0.883, precision 0.375 | Results/eye_external_2ds/.../EXTERNAL_SUMMARY.txt | VERIFIED |
| I1 | Internal results on 441 clean and 90 conflicting originals, CIs, Holm p values | rescore_clean.py on K-p2 probs.npz; labels match, identical images give identical predictions | DERIVED, one seed |
| X1 | Scores on all 531 originals and on the 2000-image set (S6 0.872, R2 0.888, S8 0.8875) | K-p2 ABLATION.txt | 2000-image set HELD: contaminated by D4 |
| X2 | Naive split 0.911; seen parent 0.905, unseen parent 0.938 | K-p2 ABLATION.txt | HELD: different test images from the group split, and seen < unseen, so no inflation claim |

## Before submission
- Rieck (77.26% accuracy, 82.52% balanced), Cheng (96.12%, augmentation before the 80/20 split) and Khan (within-class SSIM search, 152 pairs) were checked in the full papers on 2026-12-13. Gu (88.29%): abstract only.
- Missing references: source for the 4I-4G(I)+128 normalisation (Ben Graham's Kaggle entry, not yet verified). MaxGRNet (10.1371/journal.pone.0346329) is not cited: its abstract does not name the dataset.
- Environment: PyTorch 2.11.0+cu130, torchvision 0.26.0 (eye-ablation-p2 log); T4 from the kernel's machine_shape setting, not from the log.
- The 2000-image test set was dropped from the paper because it inherits D4.
- XAI: numbers from figures/XAI_CLEAN.json (Kaggle eye-xai-clean, code in xai_clean_kaggle.py; saved predictions reproduced for >99.5% of images). The older eye-xai-all-classes run is not used.
- All results in tables/ come from make_tables.py (replaces the p2 values in R1 and I1; source is eye-ablation-p3). stats.txt holds every paired test.
- Parameter counts: ABLATION.txt of eye-ablation-p3.
- Repeat seeds: seed 1 from eye-ablation-p4 (S3, S4, S6, R1) and LOO_no_sampler seed 0; seed 2 pending in eye-ablation-p5. S6 seed 0 is the reused mavis-eye fold-0 checkpoint; S6 seeds 1 and 2 were trained by the ablation notebook.
- R2 vs S6 external gain is seed 0 only. NOT confirmed: do not headline it until R2 has seeds 1 and 2.
- Per-class results and the Kaggle EDC confusion counts: per_class.py on eye-ablation-p4 (seed 0). Glaucoma predictions 2338 (full) and 1910 (R1).
- Kaggle EDC citation: checked against the dataset's Kaggle metadata on 2026-12-14; the owner's real name is not given there.
- 2026-12-14: seed 2 for S3, S6 and R1 from eye-ablation-p5 (tables/stats.txt). S4 seed 2 stopped after epoch 12 of 15. kaggle_p6 finishes it, then runs R2 seeds 1 and 2.
- 2026-12-19: part 6 done (eye-ablation-p6a: S4 seed 2 resumed at epoch 12 and finished, then R2 seed 1; eye-ablation-p6b: R2 seed 2). All 15 epochs logged. tables/stats.txt rebuilt from all 28 runs.
  - S4-S3 clean, three seeds: +7.03 +4.54 +2.72, mean +4.76 [+2.49, +7.11]; EDC mean +2.05 [+1.30, +2.86]; JSIEC mean +0.78 [-1.81, +3.37].
  - R2-S6: EDC mean +3.13 [+2.12, +4.18]; JSIEC mean +3.89 [+1.21, +6.74]; clean +0.53 [-0.98, +2.12].
  - R2-R1: EDC -0.15 [-0.97, +0.72]; JSIEC -0.69 [-3.45, +1.82]; clean +0.08 [-1.06, +1.21]. Strong augmentation adds nothing detectable beyond normalisation.
  - The R2 vs S6 row above that says NOT confirmed is now superseded: confirmed over three seeds.
- 2026-12-19 RFMiD held-out (protocol RFMID_PROTOCOL.md; kernels biswadev/eye-rfmid-eval and eye-rfmid-r1s0; tables/rfmid_stats.txt via rfmid_stats.py).
  - 3,200 images; 1,455 single-label mapped; 21 removed by the overlap check (0 md5-exact) -> n = 1,434 (without ODC/glaucoma n = 1,281).
  - Counts: Healthy 659, DR 392, Glaucoma(ODC) 153, Disc edema 81, Myopia 75, CSCR 54, Macular scar 12, RP 8.
  - Accuracy mean/SD: S6 0.5795/0.0234 (3 seeds), R1 0.6290/0.0266 (seeds 1,2), R2 0.5690/0.0203 (3 seeds). S8 ensemble 0.5690.
  - R1-S6 (seeds 1,2): +4.60 +2.86, mean +3.73 [+1.92, +5.47], McNemar seed1 p=6.2e-5. Without glaucoma +2.50 [+0.62, +4.53].
  - R2-S6: -1.05 [-2.70, +0.60]; without glaucoma -4.68 [-6.56, -2.84]. R2-R1: -4.88 [-6.42, -3.45]; without glaucoma -7.18 [-8.86, -5.62].
  - Checkpoint agreement with saved internal predictions: 0.998-1.000. R1 seed 0 checkpoint missing (deviation recorded).
  - pachade2021 verified on Crossref (doi:10.3390/data6020014).
- 2026-12-20 JIIM version (RESEARCH_PACKAGE/08_paper_JIIM, built by make_jiim.py from Paper/main.tex): added northcutt2021 (arXiv:2103.14749, NeurIPS 2021 Datasets and Benchmarks; claim from abstract). All 21 references re-verified on Crossref/arXiv (10_quality_reports/REFERENCES_VERIFIED.md). Abstract 244 words. Build: 17 pages, no LaTeX errors, overfull boxes or undefined references.
- all_runs.csv (RESEARCH_PACKAGE/04_all_runs) is recomputed from probs.npz by make_tables.py's loader; RFMiD column from eye_rfmid metrics.json (plain view, restricted accuracy).
