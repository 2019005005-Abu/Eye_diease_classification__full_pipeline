# Eye Disease — AI Track

## 2026-10-12 — New 10-class local datasets

Old 4-class Kaggle notebooks, fusion notebook, and GitHub-resume notes were removed.

Datasets:

- `Original Dataset/` (flat 10 classes, not pre-split)
- `Augmented Dataset/` (same 10 classes; shared names are modified copies, plus extra files)

Protocol:

- Per-class 70/15/15 on original image IDs (`seed=42`)
- Augmented files inherit the parent original’s split (filename match, else perceptual hash)
- Weak or cross-split hash ties are excluded
- Val/test = original images only
- Approach A: offline augmented train + online aug
- Approach B: original train + online aug
- Six baselines, ImageNet DEFAULT, full fine-tune, no freeze/unfreeze
- Do not git push unless asked

### Audit run (2026-10-13)

- Original files 5335, unique MD5 4851. Shared filenames are all modified (0 byte-identical).
- Per-class 70/15/15 on original content groups. Pterygium 12/3/2. Others match round(n*0.70)/round(n*0.15)/rest.
- Augmented assigned 12286 (filename 5335, phash 6951). Excluded 3956 (weak match 2965, split tie 991).
- Approach A train 8837. Approach B train 3735. Val 801. Test 799.
- MD5 leakage check passed.
- Notebook: `ClassWorkOne/baselines_10class_two_approaches.ipynb`

### 2026-10-13 — Kaggle zip name

Kaggle rejects `[` in paths. Renamed class folder in both datasets to `Central Serous Chorioretinopathy Color Fundus` and updated `splits/` CSVs to match. Re-zip after this rename.

### 2026-10-13 — Kaggle input paths

Notebook looked only under `/kaggle/working` and the Mac path, so `splits/` was missing. It now searches `/kaggle/input` for `splits/` (`val.csv` + `test.csv` + `approach_a_train.csv`) and for `Original Dataset` / `Augmented Dataset`. Results go to `/kaggle/working/eye_10class_results`.

### 2026-10-24 — Custom fusion notebook

Notebook: `ClassWorkOne/custom_fusion_ablation.ipynb`.

Three whole ImageNet networks (Swin-T, ResNet50, EfficientNet-B0). No internal layer is copied across networks. Fusion uses only the pooled vector before each original classifier: 768, 2048, and 1280. Full head is Linear(4096, 512) → ReLU → Dropout(0.3) → Linear(512, 10).

Ablation on both regimes (offline augmented + online, and original + online): each network alone, each pair, then all three. Contribution is full-model test macro-F1 minus the pair that leaves that network out.

Recipe: full fine-tune, class-weighted cross-entropy, AdamW 3e-5, 40 epochs, patience 10, flip TTA on the reported test metric. Checkpoints under `results/custom/<regime>/<run>/` (Kaggle: `/kaggle/working/eye_custom_results`). Finished runs are skipped.

Each run also saves per-class precision/recall/F1/support, confusion matrices (counts and row-normalized), training curves, image-level test predictions and errors, and a config. The study folder keeps `PAPER_SUMMARY.txt`, `FILE_INDEX.txt`, `leaderboard.csv`, `per_class_metrics.csv`, `contributions.csv`, `dataset_counts.csv`, `class_weights.csv`, `progress.csv`, and `published_vs_this_split.csv`. Those study files are rewritten after every finished run. Do not git push unless asked.

### 2026-10-29 — Augmented data only

The custom model now trains only on the augmented train set plus online augmentation (`approach_a_train.csv`). Validation and test stay the original images. The original-only regime is no longer trained. Finished augmented runs are still skipped. The best finished augmented pair so far is ResNet50 + EfficientNet-B0 at 0.8173 accuracy and 0.8415 macro-F1, above the augmented VGG16 baseline (0.8123 / 0.8319) and the original-only Swin-T baseline (0.8160 / 0.8215).

### 2026-10-29 — Efficient paper-style model

Notebook: `ClassWorkOne/custom_augmented_efficient.ipynb`. One fusion on a fresh per-class 70/20/10 split. Augmented images stay with their parent split. The paper-style test includes those same-split augmentations. A second score uses original test images only. Plain cross-entropy, class-balanced batches, AdamW 1e-4, 30 epochs, early stop on validation accuracy. Published bar on this dataset (DS2) is about 0.930, not the 0.9675 DS1 number.

Attention: ResNet50 pooled 2048-d plus ViT-B16 class token 768-d. Both project to 512 and a 4-head attention block mixes them. Results folder is `eye_attn_fusion`. ViT-B16 is the highest published single model on this dataset (0.9300).

### 2026-10-31 — Kaggle upload zips

`KaggleUpload/Dataset.zip` (3.7G) holds `Original Dataset` and `Augmented Dataset`. `KaggleUpload/SplitsFile.zip` holds `ClassWorkOne/splits` (`original_split.csv` and `augmented_split.csv`). Do not attach `eye_custom_results` to the attention notebook.

### 2026-10-31 — Attention fusion result

ResNet50 + ViT-B16, best epoch 23, 12347 train images. Paper-style test 0.8504 accuracy / 0.8683 macro-F1 (n=1745). Original-only test 0.8136 / 0.8250 (n=531). About 0.06–0.08 under published DS2 scores near 0.93. Weak large classes: Glaucoma F1 0.748 (n=338), Myopia 0.770 (n=244), Healthy 0.848 (n=307). CSC recall 0.623 (n=53).

Paper-style confusion: 261 errors. 155 are Glaucoma ↔ Myopia ↔ Healthy (Glaucoma→Healthy 38, Glaucoma→Myopia 28, Healthy→Glaucoma 31, Healthy→Myopia 10, Myopia→Glaucoma 48). Fixing that triangle on this test would be about 0.939. Follow-up notebook `ClassWorkOne/custom_attn_320.ipynb`: same fusion, 320 px, AdamW 3e-5, label smoothing 0.1, 16 epochs, batch 4, results `eye_attn_320`. Do not attach `eye_attn_fusion`.

### 2026-11-03 — ViT 320 image_size fix

Kaggle crashed with `Wrong image height! Expected 224 but got 320!` because torchvision ViT checks `self.image_size` after the position grid was resized. `resize_vit_pos_embed` now also sets `net.image_size = img_size`. Re-upload `custom_attn_320.ipynb` and Run All. Frozen-module debugger warnings are harmless.

### 2026-11-04 — 320 run finished, no gain

`eye_attn_320`: paper-style 0.8499 / 0.8749 macro-F1 (n=1745), original-only 0.8060 / 0.8251 (n=531), best epoch 15. Slightly worse than 224 (`eye_attn_fusion` 0.8504 / 0.8136). Glaucoma↔Healthy↔Myopia still ~169 of the paper-style errors. Stop another same-architecture resize.

### 2026-11-04 — Paper-balance notebook

`ClassWorkOne/custom_paper_balance.ipynb` → `/kaggle/working/eye_paper_balance`. Same-split offline pad to train 2000 / val 400 / test 200 per class (reuse existing augs; subsample test majors to 200). Same data recipe as DS2 papers (original + same-split augs). Extra mechanisms: 2-layer cross-attn+FFN fusion, SE gate on fused 512-d, triangle 3-class refine head + 2× sampling, mixup, label smoothing 0.05, warmup+cosine, EMA, flip+multi-scale TTA. Architecture ResNet50+ViT-B16 @224. Attach Dataset + SplitsFile only.

### 2026-11-04 — Paper-balance result: still ~85%

`eye_paper_balance`: paper-style 0.8495 / 0.8514 macro-F1 (n=2000, 200/class), original-only 0.7947 / 0.8010 (n=531). Best epoch 8, 21792 train images. No beat of published DS2 (~0.93). Glaucoma collapsed (F1 0.671, precision 0.586) — triangle refine/2× sampling likely over-calls Glaucoma. Pterygium F1 1.0 on padded test is easy synth. Best overall custom remains `eye_attn_fusion` 0.8504 paper / 0.8136 original. Stop stacking the same fusion; next would be a clean paper-balance single ViT-B16 (no triangle head) or write up honestly.

### 2026-11-04 — Keep 10 classes + clean ViT-B16

Decision: do **not** drop Glaucoma (9-class would not be comparable to DS2 papers). Notebook: `ClassWorkOne/custom_vit_paper.ipynb` → `/kaggle/working/eye_vit_paper`. Paper-balance data (train 2000 / val 400 / test 200 per class). Single `vit_b_16` ImageNet DEFAULT, Linear(768,10), plain CE, AdamW 1e-4, cosine, 30 epochs, flip TTA, light EMA. No fusion, SE, or triangle head. Attach Dataset + SplitsFile only.

### 2026-11-04 — Clean ViT result + switch to 9-class

`eye_vit_paper`: paper-style 0.8455 / 0.8469 (n=2000), original-only 0.7589 / 0.7863 (n=531), best epoch 4. Still ~85% and under DS2. User wants higher accuracy and accepts dropping Glaucoma. Notebook: `ClassWorkOne/custom_9class_no_glaucoma.ipynb` → `/kaggle/working/eye_9class_noglaucoma`. ResNet50+ViT-B16 attention, paper-balance, 9 classes, no triangle head. **Not** comparable to DS2 10-class ~93%.

### 2026-11-21 — GroupKFold ensemble (9-class)

Notebook: `ClassWorkOne/custom_9class_groupkfold.ipynb` → `/kaggle/working/eye_9class_gkf`. Same 9-class paper-balance data; GroupKFold (5) on train+val by `content_md5`/`parent_name`; soft-vote ensemble + flip TTA on held-out paper/original tests. 20 epochs/fold, patience 5. Not comparable to DS2 10-class papers.

### 2026-11-22 — Kaggle 12h timeout

5-fold run hit Kaggle max (~12h), exit 137. Notebook patched: `N_SPLITS=3`, `EPOCHS=15`, `FOLD_START`/`FOLD_END` for multi-session. Resume: reattach zipped `eye_9class_gkf` output (16GB includes synth_augs; skips padding + done folds).

### 2026-11-27 — 9-class GKF finished + switch back to 10-class Q1/Q2 track

`eye_9class_gkf` ensemble finished (Kaggle output; copy locally later): paper-style **0.9411 / 0.9414** (n=1800), original-only **0.9345 / 0.9066** (n=397). Weakest: Macular Scar F1 0.834, CSC 0.867. **Not** a fair beat of DS2 10-class ~93% (Glaucoma dropped).

Decision for journal path: return to **10-class**, fix Glaucoma with a clear method, then external validation + clinician error review.

**Method:** optic-disc dual-view fusion — ResNet50 on full fundus, ViT-B16 on heuristic optic-disc crop, 4-head attention. No SE / mixup / triangle refine head (triangle head previously hurt Glaucoma). Ablations via `VIEW_MODE`: `dual` | `full_full` | `disc_disc`.

- Notebook: `ClassWorkOne/custom_glaucoma_disc.ipynb` → `/kaggle/working/eye_glaucoma_disc`
- Success bar: paper-style near ~93% **and** Glaucoma F1 clearly above prior ~0.748 (`eye_attn_fusion`)

**External validation must cover all classes (not Glaucoma-only).**  
No public set copies the exact Mendeley DS2 10-class taxonomy. Best multi-class external: **JSIEC 1000 images / 39 categories** (Kaggle `linchundan/fundusimage1000`, Zenodo 10.5281/zenodo.3477552). Map every DS2 class that exists; report per-class on the mapped subset; state unmapped classes explicitly.

Class map (DS2 → JSIEC folders):
| DS2 class | JSIEC source | Notes |
|-----------|--------------|-------|
| Healthy | `0.0.Normal` | direct |
| Diabetic Retinopathy | `0.3.DR1` + `1.0.DR2` + `1.1.DR3` | merge grades |
| Glaucoma | `10.0.Possible glaucoma` | small n |
| Disc Edema | `12.Disc swelling and elevation` | direct |
| Myopia | `9.Pathological myopia` | direct |
| Retinitis Pigmentosa | `15.0.Retinitis pigmentosa` | direct |
| Retinal Detachment | `4.Rhegmatogenous RD` | direct |
| Central Serous Chorioretinopathy | `5.0.CSCR` | direct |
| Macular Scar | `6.Maculopathy` (optional/weak) | related, not identical |
| Pterygium | — | **no JSIEC match** (anterior segment); report as no external support |

- Primary notebook: `ClassWorkOne/external_validation_jsiec.ipynb` → `/kaggle/working/eye_external_val`
- Optional add-on (Glaucoma-only stress test): ACRIMA — not a substitute for full-class external
- Old ACRIMA/DS1-only notebook kept as optional helper only

Q1/Q2 note: claim = disc-aware dual-view + ablation + **multi-class JSIEC external** + clinician-reviewed errors.

### 2026-11-28 — Disc dual-view failed; run real 10-class 3-fold next

`eye_glaucoma_disc` (dual): paper 0.8660 / 0.8678, original 0.8023 / 0.8154, Glaucoma F1 **0.6696** (worse than attn_fusion ~0.748). Not the requested experiment.

User clarification: wanted **10-class GroupKFold (3 folds)**, same as 9-class GKF but **Glaucoma kept** (fair vs DS2 ~93%).

Notebook: `ClassWorkOne/custom_10class_groupkfold.ipynb` → `/kaggle/working/eye_10class_gkf`
- Attach Dataset + SplitsFile only (do **not** attach eye_9class_gkf / eye_glaucoma_disc)
- Resume: zip output and reattach; or `FOLD_END=0` then `1` then `2`

### 2026-12-01 — 10-class GKF finished; stop pushing accuracy

`eye_10class_gkf` ensemble: paper **0.8875 / 0.8885** (n=2000), original **0.8173 / 0.8337** (n=531), Glaucoma F1 **0.7073**. Best fair 10-class so far; still ~4.3 pts under DS2 ~0.93. Decision: do not push accuracy further; add XAI then JSIEC external (test-only).

### 2026-12-02 — XAI Grad-CAM++ heatmaps (9-class and 10-class separately)

Notebook: `ClassWorkOne/xai_gradcam_plus.ipynb`
- Runs **two separate** galleries for supervisor comparison:
  - `eye_xai_gradcam_10class` ← best fold EMA from `eye_10class_gkf` (focus Glaucoma/Healthy/Myopia)
  - `eye_xai_gradcam_9class` ← best fold EMA from `eye_9class_gkf` (focus Macular Scar/CSC/Myopia/Healthy)
- ResNet Grad-CAM++ + ViT CLS→patch attention
- Attach: Dataset + SplitsFile + `eye_10class_gkf` + `eye_9class_gkf`
- Also writes `XAI_COMPARE_9_vs_10.txt` under `/kaggle/working`
- After this: JSIEC external test-only on the **10-class** model
### 2026-12-06 — Paper framing + two-dataset external + step-wise ablation

**Research gaps in prior DS2 work** (MaxGRNet, ViT-B16 / Swin / ResNet50 reports):
- G1: image-level random splits. DS2 has 5,335 files but only 4,851 unique images, and 942 files whose identical pixels appear under a different class label. Augmented siblings of one parent end up in both train and test.
- G2: augmented copies are inside the test split, so the ~93% is measured partly on near-copies of training images.
- G3: no external or cross-dataset testing.
- G4: no step-by-step evidence for which component helps.
- G5: little explanation of the Glaucoma / Healthy / Myopia confusions.

**Objectives**
- O1: measure leakage inflation.
- O2: a leakage-aware, group-based protocol.
- O3: CNN-ViT attention fusion with a full component ablation.
- O4: two-dataset external test.
- O5: Grad-CAM++ error analysis.

**Novelty claim:** the first leakage-quantified DS2 benchmark (same model on a naive split vs a group split), a hybrid CNN-ViT attention fusion justified by step-wise and leave-one-out ablation, and multi-class external validation on two public sets with a published class map and a DS2-overlap filter.

**Notebook 1:** `ClassWorkOne/external_validation_two_datasets.ipynb` → `/kaggle/working/eye_external_2ds`. Test only.
- Model: `eye_10class_gkf` 3-fold soft-vote + flip TTA.
- JSIEC (`linchundan/fundusimage1000`): 9 DS2 classes. Pterygium has no match; Macular Scar is weak via Maculopathy.
- Kaggle EDC (`gunavenkatdoddi/eye-diseases-classification`): Healthy, DR, Glaucoma. Cataract is out of scope.
- External images matching a DS2 original (MD5, or pHash ≤ 4 incl. mirror) are removed, as are in-set duplicates.
- Scored two ways: open 10-way and restricted to the mapped classes. Reports bootstrap CIs, AUC and per-fold spread.
- Attach: `eye_10class_gkf`, SplitsFile, Dataset, both external sets.

**Notebook 2:** `ClassWorkOne/ablation_stepwise.ipynb` → `/kaggle/working/eye_ablation`.
- Fixed split = fold 0 of the GKF pool, rebuilt from the saved GKF CSVs.
- Steps: S0 ResNet → S1 ViT → S2 concat → S3 attention → S4 + aug siblings → S5 + padding/sampler → S6 + EMA → S7 + TTA → S8 3-fold ensemble.
- Leave-one-out: −attention, −ViT, −ResNet, −sampler.
- `L_naive`: the same recipe on a naive random 70/20/10 split of the Augmented Dataset. Its test accuracy is reported separately for seen-parent and unseen-parent images, plus external.
- S6 seed 0 reuses the GKF fold-0 checkpoint. S8 must reproduce 0.8875 / 0.8173; this is checked automatically.
- `PHASE="A"` runs seed 0 for everything. `PHASE="B"` runs seeds 1 and 2 for S0/S2/S3/S5/S6/L_naive, giving mean ± std.
- Stops itself at 11 h. Resume by zipping `eye_ablation` and reattaching it.
- Attach: Dataset, SplitsFile, `eye_10class_gkf` (with `synth_augs/`), both external sets.

**Run order:**
1. External notebook (minutes).
2. Ablation Phase A. `L_naive` runs right after the S6/S8 sanity checks.
3. Ablation Phase B.
4. Write the results up.

Do not git push unless asked.
