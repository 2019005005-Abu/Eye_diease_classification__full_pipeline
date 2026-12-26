# Reference check (fact-check mode, 20 December 2026)

Each DOI was resolved on Crossref and each arXiv ID on the arXiv API; title, first author, venue, volume and pages were compared with the manuscript. Numbering follows the JIIM manuscript (order of first citation).

| # | Key | Identifier | Status | Tier | Claim it supports |
|---|---|---|---|---|---|
| 1 | sharmin2024 | 10.1016/j.dib.2024.110979 | VERIFIED | journal (data paper) | dataset origin, 5,335 images, 10 classes |
| 2 | rieck2025 | 10.1371/journal.pone.0335419 | VERIFIED | journal | 0.773 accuracy, balanced 0.825, 10 classes, 5-fold CV (read in full earlier) |
| 3 | gu2025 | arXiv:2507.21922 | VERIFIED (preprint) | preprint | 0.883 on 9 classes |
| 4 | cheng2026 | 10.3389/fphys.2026.1837336 | VERIFIED | journal | 0.961 on 9 classes; augmentation before the 80/20 split |
| 5 | tampu2022 | 10.1038/s41597-022-01618-6 | VERIFIED | journal | 5 to 30 point inflation from improper splitting (OCT) |
| 6 | kapoor2023 | 10.1016/j.patter.2023.100804 | VERIFIED | journal | leakage across fields |
| 7 | northcutt2021 | arXiv:2103.14749 (NeurIPS 2021 Datasets and Benchmarks) | VERIFIED, claim from abstract | conference | test-set label errors change benchmark rankings |
| 8 | sourav2026 | arXiv:2611.29834 | VERIFIED (preprint) | preprint | 942 files / 464 cross-label groups; pterygium excluded |
| 9 | khan2026 | 10.1371/journal.pone.0360171 | VERIFIED | journal | six models similar; within-class SSIM search, 152 pairs |
| 10 | cen2021 | 10.1038/s41467-021-25138-w | VERIFIED | journal | JSIEC dataset |
| 11 | edc | Kaggle dataset page | VERIFIED (dataset page) | gray, dataset | Kaggle EDC source; accessed 14 Dec 2026 |
| 12 | pachade2021 | 10.3390/data6020014 | VERIFIED | journal (data paper) | RFMiD, expert labels |
| 13 | he2016 | 10.1109/CVPR.2016.90 | VERIFIED | conference | ResNet50 |
| 14 | dosovitskiy2021 | arXiv:2010.11929 | VERIFIED | preprint (ICLR 2021) | ViT-B/16 |
| 15 | loshchilov2019 | arXiv:1711.05101 | VERIFIED | preprint (ICLR 2019) | AdamW |
| 16 | liu2021 | 10.1109/ICCV48922.2021.00986 | VERIFIED | conference | Swin-T |
| 17 | simonyan2015 | arXiv:1409.1556 | VERIFIED | preprint (ICLR 2015) | VGG16 |
| 18 | mcnemar1947 | 10.1007/BF02295996 | VERIFIED | journal | McNemar test |
| 19 | holm1979 | Scand J Stat 6:65-70 (no DOI) | VERIFIED (standard citation) | journal | Holm correction |
| 20 | naeini2015 | 10.1609/aaai.v29i1.9602 | VERIFIED | conference | expected calibration error |
| 21 | chattopadhay2018 | 10.1109/WACV.2018.00097 | VERIFIED | conference | Grad-CAM++ |

Failed or unverifiable: none.

Coverage notes for reviewers: references 3 and 8 are preprints; if either is published before submission, update the entry. For three arXiv items the conference version exists (ICLR) and may be cited instead if the journal prefers.
