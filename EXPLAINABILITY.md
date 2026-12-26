# Explainability

Code: `../09_code/code/04_xai.py` (Kaggle `eye-xai-clean`). Numbers: `XAI_CLEAN.json`. Figures: `../07_figures/xai_correct.jpg`, `xai_errors.jpg`.

- Maps: Grad-CAM++ on the last ResNet50 block; ViT class-token attention from the last encoder layer, averaged over heads.
- Test: blur the 20% most salient pixels and measure the drop in predicted-class probability; control: the same mask moved to a random position (four shifts); Wilcoxon signed-rank test; 441 clean images, seed 0.

| Model | Map | Salient drop | Moved drop | Difference (95% CI) |
|---|---|---|---|---|
| Full single model | Grad-CAM++ | 0.343 | 0.040 | 0.303 (0.265 to 0.341) |
| Full single model | ViT attention | 0.080 | 0.100 | -0.020 (-0.043 to 0.003) |
| R2 | Grad-CAM++ | 0.448 | 0.068 | 0.380 (0.342 to 0.420) |
| R2 | ViT attention | 0.418 | 0.176 | 0.242 (0.211 to 0.274) |

Reading: Grad-CAM++ regions matter to both models. The full model's ViT attention covers almost the whole fundus and fails the test. No ophthalmologist has reviewed the maps, so "matters to the model" does not mean "clinically correct".
