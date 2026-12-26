# Integrity report, draft of 2026-12-14 (before seed 2)

| # | Mode | Outcome | Evidence or gap |
|---|---|---|---|
| 1 | Implementation bug | CLEAR for seed 0 | Saved labels match the rebuilt split in every run; identical images give identical predictions; the Grad-CAM run reproduced more than 99.5% of saved predictions |
| 2 | Invented citation | CLEAR, one gap | Metadata checked for every reference. Gu et al. was read as an abstract only. The 4I-4G(I)+128 normalisation has no source cited yet |
| 3 | Invented result | CLEAR | Tables and all repeat-seed numbers come from saved predictions via make_tables.py (tables/stats.txt, 2026-12-19, all 28 runs incl. part 6). Each new number in the text was checked against stats.txt |
| 4 | Shortcut reliance | CLEAR with disclosure | Cross-label duplicates separated; patient overlap unknown, repeated test use, and external sets that informed R1 and R2 are in Limitations |
| 5 | Bug presented as insight | CLEAR | No result is described as surprising. Low scores on conflicting images were traced to the labels |
| 6 | Invented method | CLEAR after a fix | The test-time resize was described wrongly and is corrected. T4 comes from the run setting, not the log |
| 7 | Frame lock | CLEAR | The abstract leads with the three-seed R1 result. The text states that R2 was no better than R1 over three seeds and that the S4 gain shrank with seed 2 |

Verdict: PASS (2026-12-19, after part 6). Remaining open items are author details and declarations only.
