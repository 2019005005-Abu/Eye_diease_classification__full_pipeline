# Research journey: from "beat 93%" to "why 93% cannot be trusted"

The full day-by-day lab notebook is `original_lab_notebook.md` in this folder. This file is the short version, with the reasons behind each change of plan.

## 1. Starting point (12 to 13 October 2026)

**Initial plan.** Train strong ImageNet models on the ten-class Eye Disease Image Dataset (Mendeley, Sharmin et al. 2024; 5,335 originals plus an "Augmented Dataset") and reach or beat the roughly 0.93 accuracy reported in earlier papers.

**First audit.** Before training, a split audit (`ClassWorkOne/audit_splits_and_augmentation.py`) found:
- 5,335 original files but only 4,851 unique images (MD5);
- the augmented files had no record of their parent image, so we matched them by file name (5,335) or perceptual hash (6,951) and dropped 3,956 weak or ambiguous matches;
- split: per class 70/15/15 on originals, augmented copies follow their parent, validation and test are originals only.

## 2. Baselines (October)
Six ImageNet models, fully fine-tuned, two regimes (with and without the offline augmented copies). Best results on 799 original test images: VGG16 0.8123 accuracy (with augmented copies) and Swin-T 0.8160 (without). Details: `../02_baselines_and_early_models/`.

## 3. Chasing the published number (24 October to 4 November)
We tried, in order:
| Date | Model | Result | What we learned |
|---|---|---|---|
| 24-29 Oct | Whole-network fusion of Swin-T, ResNet50, EfficientNet-B0 | best pair 0.8173 | fusion added about half a point |
| 31 Oct | ResNet50 + ViT-B/16, 4-head attention fusion, new 70/20/10 split | 0.8504 paper-style, 0.8136 originals | best single model; glaucoma, myopia and healthy are confused with each other (155 of 261 errors) |
| 4 Nov | same at 320 px | 0.8499 | no gain from resolution |
| 4 Nov | "paper balance" (2,000 train images per class) plus extra heads, mixup, EMA | 0.8495 | glaucoma collapsed (F1 0.671) |
| 4 Nov | plain ViT-B/16 on the same data | 0.8455 | still about 85% |

**Compromise 1.** We stopped stacking tricks on the same architecture. Every model stalled at about 0.85 on our split, eight points below the literature.

## 4. The 9-class detour (4 to 27 November)
Dropping glaucoma lifted a three-fold GroupKFold ensemble to 0.9411 (paper-style) and 0.9345 (originals). **We rejected this** for the paper: removing the hardest class makes the result incomparable with ten-class work. A dual-view model with an optic-disc crop for glaucoma also failed (glaucoma F1 0.670 against 0.748 before).

## 5. Final ten-class model (28 November to 1 December)
ResNet50 + ViT-B/16 attention fusion, three-fold GroupKFold, soft voting with flip averaging (`ClassWorkOne/custom_10class_groupkfold.ipynb`, Kaggle `mavis-eye`): 0.8875 on the paper-style test (n = 2,000, includes augmented copies) and 0.8173 on originals (n = 531). Fold validation accuracies 0.929, 0.927, 0.929.

**Compromise 2.** We stopped pushing accuracy. The gap to 0.93 was about 4 points and every extra trick had failed.

## 6. The turn (6 December)
Looking at why we could not reach 0.93, we found the real story in the data:
- 464 groups of byte-identical images carry different disease labels (942 files), most often glaucoma with healthy (163 groups) and glaucoma with myopia (143);
- a model that gives identical pixels one answer can be right on at most 91.0% of the originals;
- earlier papers split after augmentation, so near-copies of training images sat in their test sets.

**New research questions.** (1) Which components of the fusion model actually help once related images are kept apart? (2) Do internal gains carry over to images from elsewhere?
**New plan.** Step-wise and leave-one-out ablation (18 variants), a naive-split control, two external datasets (JSIEC and Kaggle EDC), Grad-CAM++ explanations, all with paired statistics.

## 7. Running it (7 to 19 December)
- The ablation ran as one notebook in six chained Kaggle sessions (`eye-ablation`, then `-p2` to `-p6b`), each picking up the previous output and stopping itself before Kaggle's 12-hour limit.
- Part 3 was cancelled several times with no log; small diagnostic kernels showed the GPU and inputs were fine, and the fourth attempt finished.
- An important correction came from the data, not the plan: our own split grouped duplicates **within** each class, so 90 test images still had an identical copy under another label in training. We report those 90 separately and use the 441 clean images for every internal comparison.
- Two new variants were added after the external results: R1 (fundus crop + Ben Graham normalisation) and R2 (R1 + strong augmentation).
- Five variants were repeated with three seeds. The last runs (third S4 seed, R2 seeds 1 and 2) waited for the weekly Kaggle GPU quota to reset on 19 December and ran that morning.
- The first draft was written from an evidence ledger, not from memory. A Holm-corrected claim about removing the ViT branch (p = 0.091) was corrected when all comparisons were included.

## 8. Making it Q1-ready (19 to 20 December)
- **Held-out test.** R1 and R2 had been designed after seeing the external results, a weakness any reviewer would raise. We wrote down a protocol (`../05_external_and_heldout/RFMID_PROTOCOL.md`) before touching a third, expert-labelled dataset (RFMiD), then ran it once. Result: R1 +3.7 points over the full model (95% CI 1.9 to 5.5); R2's extra augmentation did not transfer.
- **Deviation, reported openly.** The R1 seed-0 checkpoint had been deleted to save disk space before this test was planned, so R1 rests on two seeds there.
- **Open code and data.** Code, splits and the list of conflicting groups are public under MIT: https://github.com/mdimamhosen/eye-disease-conflicting-duplicates
- **Journal.** Journal of Imaging Informatics in Medicine (JIIM, Springer, double-blind), manuscript in `../08_paper_JIIM/`.

## What we would do differently
- Group images by content across classes from day one.
- Keep every checkpoint that the paper might need later.
- Fix the external test protocol before looking at external results.
