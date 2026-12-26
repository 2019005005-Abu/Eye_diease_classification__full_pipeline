# Eye Disease Classification — Research Progress

| Stage / run | Classes | Test images | Accuracy | Macro-F1 | Glaucoma F1 | What this shows |
|---|---:|---|---:|---:|---:|---|
| Dataset: Mendeley Eye Disease Image Dataset (MaxGRNet DS2) | 10 | 5,335 original images | — | — | — | An augmented version of the dataset also exists. |
| Published DS2 papers | 10 | Original + saved augmented images | About 0.93 | — | — | Reference result; exact comparison depends on matching the split and test setup. |
| Baseline: VGG16 | 10 | Original camera images only, n=799 | 0.8123 | 0.8319 | — | Best baseline trained with offline and online augmentation. |
| Baseline: Swin-T | 10 | Original camera images only, n=799 | 0.8160 | 0.8215 | — | Best baseline trained with online augmentation only. |
| Early fusion: ResNet50 + EfficientNet-B0 | 10 | Test set | 0.8173 | 0.8415 | — | Whole-network fusion gave little accuracy gain. |
| ResNet50 + ViT-B16 attention fusion (single model) | 10 | Original + saved augmented images, n=1,745 | 0.8504 | 0.8683 | 0.748 | Best single fused model before cross-validation. |
| **3-fold GroupKFold ensemble (final model)** | 10 | Original + saved augmented images, n=2,000 | **0.8875** | **0.8885** | 0.707 | Best fair 10-class result; about 4 points under the published ~0.93. |
| **3-fold GroupKFold ensemble (final model)** | 10 | Original camera images only, n=531 | **0.8173** | **0.8337** | — | Same model on real images only. |
| 3-fold GroupKFold ensemble | 9 | Original + saved augmented images, n=1,800 | 0.9411 | 0.9414 | Excluded | Glaucoma was removed, so this does not beat the 10-class published result. |
| 3-fold GroupKFold ensemble | 9 | Original camera images only, n=397 | 0.9345 | 0.9066 | Excluded | Result for the nine remaining classes. |

Original camera images only means the test set contains photos from the dataset without added copies. Original + saved augmented images means the test set also contains altered copies made in advance. These are different test sets, so their scores should not be treated as directly equivalent.

Next steps (2026-12-06): test the final 10-class model on two outside datasets (JSIEC and Kaggle Eye Diseases Classification); run a step-by-step ablation of every model component; train the same model on a naive random split to measure how much the published protocol inflates accuracy.
