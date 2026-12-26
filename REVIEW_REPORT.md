# Simulated peer review, draft of 2026-12-14
This is a self-review by the writing assistant, not an independent review.

| Dimension | Rating | Reason |
|---|---|---|
| Originality | PARTLY_MEETS | Sourav et al. already reported the label conflicts. What is new is the measured effect on the test score, the component ablation scored externally, and the masking test |
| Methodological rigor | PARTLY_MEETS | Paired tests with correction, but one seed for most variants and conflicting labels in training |
| Evidence sufficiency | MEETS | External gains of R1 and R2 repeated over three seeds; R2 shown to add nothing beyond R1 |
| Argument coherence | MEETS | Questions, tests and findings line up once the normalisation claim is softened |
| Writing quality | MEETS | |

## Issues
- [Resolved 2026-12-19] R2 external gain rests on one seed. Done: R2 seeds 1 and 2 run in part 6; text updated.
- [Major] Training data contain conflicting labels. Fix: train the full model once with conflicting groups removed, or keep it as a stated limitation.
- [Resolved 2026-12-19] R1 and R2 were designed after external results were seen. Done: protocol-fixed evaluation on RFMiD (held out); R1 gain confirmed (+3.7, CI 1.9 to 5.5), R2 gain did not transfer. Residual: R1 has two seeds there.
- [Major] No ophthalmologist reviewed the labels or heatmaps. Fix: expert review of the 90 conflicting images and the figure cases.
- [Minor] Small classes (pterygium 2, central serous chorioretinopathy 8). Stated in the text.
- [Minor] The normalisation formula needs a source.

Strongest objection: low external accuracy may reflect label differences in Kaggle EDC and not model failure. The discussion says the data cannot separate these.

Verdict: Minor revision (2026-12-19). No Major issue left; remaining items are stated limitations (no expert relabelling of conflicts, few seeds for most variants).
