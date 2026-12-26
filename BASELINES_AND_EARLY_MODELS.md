# Baselines and early models (October to November 2026)

Source: `progress_table_before_ablation.md` (this folder) and `../01_story/original_lab_notebook.md`.

## Baselines
Notebook: `ClassWorkOne/baselines_10class_two_approaches.ipynb`. Six ImageNet models (AlexNet, VGG16, ResNet50, MobileNetV3-Large, EfficientNet-B0, Swin-T), all layers trained, per-class 70/15/15 split on originals, test = 799 original images.
- Approach A: offline augmented training images plus online augmentation (8,837 training images).
- Approach B: original training images plus the same online augmentation (3,735).

| Model | Approach | Accuracy | Macro-F1 |
|---|---|---|---|
| VGG16 | A (with augmented copies) | 0.8123 | 0.8319 |
| Swin-T | B (originals only) | 0.8160 | 0.8215 |

Only the best result per approach was kept in the project notes. The full six-model table was written to the Kaggle run output (`results/FINAL_RESULTS.txt`), which is no longer available, so the scores of the other four models are not reported here. For the paper, Swin-T and VGG16 were retrained under the final protocol (rows "Swin-T" and "VGG16" in `../04_all_runs/`), so the paper does not depend on this early table.

## Custom models before the final one
| Notebook | Model | Test | Accuracy | Macro-F1 | Note |
|---|---|---|---|---|---|
| `custom_fusion_ablation.ipynb` | ResNet50 + EfficientNet-B0 whole-network fusion | 799 originals | 0.8173 | 0.8415 | best of the three-network fusion study |
| `custom_augmented_efficient.ipynb` | ResNet50 + ViT-B/16, 4-head attention fusion | paper-style n = 1,745 / originals n = 531 | 0.8504 / 0.8136 | 0.8683 / 0.8250 | glaucoma F1 0.748 |
| `custom_attn_320.ipynb` | same, 320 px | 1,745 / 531 | 0.8499 / 0.8060 | 0.8749 / 0.8251 | no gain |
| `custom_paper_balance.ipynb` | fusion + cross-attention, SE gate, refine head, mixup, EMA | 2,000 / 531 | 0.8495 / 0.7947 | 0.8514 / 0.8010 | glaucoma F1 0.671 |
| `custom_vit_paper.ipynb` | ViT-B/16 alone | 2,000 / 531 | 0.8455 / 0.7589 | 0.8469 / 0.7863 | |
| `custom_9class_groupkfold.ipynb` | fusion, 9 classes (no glaucoma), 3-fold ensemble | 1,800 / 397 | 0.9411 / 0.9345 | 0.9414 / 0.9066 | not comparable with 10-class work |
| `custom_glaucoma_disc.ipynb` | dual view, optic-disc crop to ViT | paper / originals | 0.8660 / 0.8023 | 0.8678 / 0.8154 | glaucoma F1 0.670 |

"Paper-style" test sets include augmented copies of test originals, as earlier papers did. "Originals" contain camera images only. The two are different test sets and should not be compared directly.
