# Final model

Notebook: `../09_code/code/01_train_groupkfold.ipynb` (Kaggle `mavis-eye`). Summary files here: `metrics.json`, `fold_summary.csv`.

## Architecture
- ResNet50 (pooled 2,048-d) and ViT-B/16 (class token 768-d), both ImageNet-pretrained.
- Each projected to 512-d, treated as two tokens, mixed by 4-head self-attention with a residual connection and layer normalisation; the mean token goes to a linear classifier (10 classes).
- 111.8 million parameters.

## Training
- Split: originals 70/20/10 per class, same-class identical files kept together; augmented copies follow their parent; classes padded to 2,000 training and 400 validation images.
- Train + validation pooled, 3-fold GroupKFold. Fold 0: 17,894 training and 8,947 validation images.
- AdamW, learning rate 1e-4, weight decay 1e-4, cosine schedule, 15 epochs, batch 8, gradient clipping 1.0, mixed precision, early stopping (patience 4), class-balanced sampling, EMA of weights (decay 0.999).
- Kaggle, one NVIDIA T4, PyTorch 2.11.0, torchvision 0.26.0.

## Results (ensemble of three folds, flip averaging)
| Test set | n | Accuracy | Macro-F1 |
|---|---|---|---|
| Paper-style (includes augmented copies) | 2,000 | 0.8875 | 0.8885 |
| Original images | 531 | 0.8173 | 0.8337 |
| Clean originals (no identical copy under another label) | 441 | 0.918 | 0.931 |
| Conflicting originals | 90 | 0.322 | |

Fold validation accuracy: 0.9291 (epoch 13), 0.9273 (epoch 10), 0.9294 (epoch 15).

The single first-fold model (S6, "full single model" in the paper) scores 0.905 on the 441 clean images. All ablation variants are compared with it.
