20 December 2026

Editor-in-Chief
Journal of Imaging Informatics in Medicine

Dear Editor,

I submit the manuscript "Conflicting duplicate labels and external validity in ten-class fundus image classification: an ablation study with a held-out test set" for consideration as an original research article.

The Eye Disease Image Dataset (Sharmin et al., Data in Brief, 2024) is used increasingly to benchmark fundus classifiers, with reported accuracies from 0.77 to 0.96. The study shows that 464 groups of byte-identical images in this dataset carry different disease labels, and that on our split the same model scores 0.905 on the 441 test images without such a copy, 0.300 on the 90 with one, and 0.802 on all 531 together.

The manuscript then asks which components of a CNN and transformer fusion model help once related images are kept apart, and whether internal gains carry over to other datasets. In an 18-variant ablation with Holm-corrected paired tests, only the use of augmented copies gave a significant internal gain, and fusion gave none. Internal accuracy also failed to identify the variant that worked best on external images. Fundus normalisation improved accuracy on two external datasets over three training seeds, and we confirmed this on a third, expert-labelled dataset (RFMiD) under a protocol fixed before evaluation (+3.7 points, 95% CI 1.9 to 5.5). A stronger augmentation tuned after earlier external results did not transfer, which the manuscript reports as a caution for the field.

The work suits JIIM readers because it concerns the data and evaluation practice behind medical image classifiers, not a new architecture. Code, the image split, the list of conflicting groups and the evaluation protocol are publicly available.

This manuscript has not been published and is not under consideration elsewhere. I am the sole author, I approve the submission, and I declare no competing interests.

Sincerely,
Md Imam Hosen
Department of Computer Science and Engineering, University of Barishal, Barishal, Bangladesh
mdimam.cse9.bu@gmail.com
