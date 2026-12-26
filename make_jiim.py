"""Builds the JIIM submission files from Paper/main.tex (single source of truth).
usage: python3 make_jiim.py   (run inside 08_paper_JIIM)
writes manuscript_blinded.tex, manuscript_full.tex, title_page.tex
JIIM rules applied: double-blind, abstract 150-250 words, 4-6 keywords, <= 3 heading levels,
references numbered in order of first citation (JIIM style), no subfolders, single column, page numbers."""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "..", "12_paper_source")
if not os.path.isfile(os.path.join(PAPER, "main.tex")):
    PAPER = os.path.join(HERE, "..", "..", "Paper")
src = open(os.path.join(PAPER, "main.tex")).read()
body = src[src.index("\\section{Introduction}"):src.index("\\section*{Ethics}")]
tab = lambda n: open(os.path.join(PAPER, "tables", n + ".tex")).read()

REPO = "https://github.com/mdimamhosen/eye-disease-conflicting-duplicates"
AUTHOR = "Md Imam Hosen"
AFFIL = "Department of Computer Science and Engineering, University of Barishal, Barishal, Bangladesh"
EMAIL = "mdimam.cse9.bu@gmail.com"
ORCID = "https://orcid.org/0009-0009-4855-0750"
DOI = "10.5281/zenodo.25441453"   # Zenodo DOI of release v1.0 (concept DOI 10.5281/zenodo.25441452)
orcid_line = ("\\\\ ORCID: \\url{" + ORCID + "}") if ORCID else ""
TITLE = ("Conflicting duplicate labels and external validity in ten-class fundus image classification: "
         "an ablation study with a held-out test set")
ABSTRACT = r"""Published accuracies on the ten-class Eye Disease Image Dataset are hard to compare, because studies differ in classes, splits and use of augmented copies. We trained a fusion of a residual network (ResNet50) and a Vision Transformer (ViT-B/16), and its variants on one fixed split, and scored each on an internal test set and two external datasets ($n=386$ and $n=3{,}159$). The dataset holds 464 groups of identical images filed under different classes, and 90 of our 531 internal test images had such a copy in the training pool. The full model scored 0.905 on the 441 unaffected images and 0.300 on the other 90. Adding augmented copies was the only component with a significant internal gain (7.0 percentage points, Holm-corrected $p=0.002$; mean 4.8 points over three training seeds), and fusion gave no detectable benefit over either backbone. Fundus cropping with illumination normalisation left internal accuracy unchanged but raised accuracy on the larger external set in each of three seeds (mean 0.403 to 0.436). Under a protocol fixed before evaluation, we confirmed this on the Retinal Fundus Multi-disease Image Dataset ($n=1{,}434$), which is expert-labelled and played no part in development. Normalisation raised accuracy from 0.580 to 0.629 (3.7 points, 95\% confidence interval 1.9 to 5.5), whereas a stronger augmentation chosen after earlier external results did not transfer. On this dataset, the handling of conflicting duplicates changed measured accuracy more than the architecture did, and internal accuracy did not identify the variant that worked best elsewhere."""
KEYWORDS = "Fundus photography; Label noise; Data leakage; External validation; Deep learning; Ablation study"

REFS = {
 "sharmin2024": "Sharmin S, Rashid MR, Khatun T, Hasan MZ, Uddin MS, Marzia: A dataset of color fundus images for the detection and classification of eye diseases. Data Brief 57:110979, 2024. https://doi.org/10.1016/j.dib.2024.110979",
 "rieck2025": "Rieck C, Eisentraut L, Buettner R: Broad-spectrum eye disease classification using a deep learning-based tailored software lens. PLoS One 20:e0335419, 2025. https://doi.org/10.1371/journal.pone.0335419",
 "gu2025": "Gu P, Yao T, He M, Duan F, Liu F, Peng R, Ge B: SwinECAT: a transformer-based fundus disease classification model with shifted window attention and efficient channel attention. arXiv:2507.21922, 2025",
 "cheng2026": "Cheng Y, Pan Y, Zhang G, Wu W, Ge Y, Wang J: Advanced retinal disease detection using RHT-Net: a hybrid deep learning approach with augmented fundus imaging. Front Physiol 17:1837336, 2026. https://doi.org/10.3389/fphys.2026.1837336",
 "tampu2022": "Tampu IE, Eklund A, Haj-Hosseini N: Inflation of test accuracy due to data leakage in deep learning-based classification of OCT images. Sci Data 9:580, 2022. https://doi.org/10.1038/s41597-022-01618-6",
 "kapoor2023": "Kapoor S, Narayanan A: Leakage and the reproducibility crisis in machine-learning-based science. Patterns 4:100804, 2023. https://doi.org/10.1016/j.patter.2023.100804",
 "northcutt2021": "Northcutt CG, Athalye A, Mueller J: Pervasive label errors in test sets destabilize machine learning benchmarks. In: Proceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks, 2021. arXiv:2103.14749",
 "sourav2026": "Sourav IH, Miti MJ, Mony MJI: Data-quality-aware fundus classification with anatomy-guided glaucoma assessment and cross-dataset evaluation. arXiv:2611.29834, 2026",
 "khan2026": "Khan MAA, Biswas S: Comparative analysis of CNN, Transformer, and Mamba-based models for automated eye disease classification from fundus images. PLoS One 21:e0360171, 2026. https://doi.org/10.1371/journal.pone.0360171",
 "cen2021": "Cen LP, Ji J, Lin JW, et al.: Automatic detection of 39 fundus diseases and conditions in retinal photographs using deep neural networks. Nat Commun 12:4828, 2021. https://doi.org/10.1038/s41467-021-25138-w",
 "edc": "gunavenkatdoddi: Eye diseases classification (Kaggle dataset). Available at https://www.kaggle.com/datasets/gunavenkatdoddi/eye-diseases-classification. Accessed 14 December 2026",
 "pachade2021": "Pachade S, Porwal P, Thulkar D, Kokare M, Deshmukh G, Sahasrabuddhe V, Giancardo L, Quellec G, M\\'eriaudeau F: Retinal Fundus Multi-Disease Image Dataset (RFMiD): a dataset for multi-disease detection research. Data 6:14, 2021. https://doi.org/10.3390/data6020014",
 "he2016": "He K, Zhang X, Ren S, Sun J: Deep residual learning for image recognition. In: Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, 2016, pp 770--778. https://doi.org/10.1109/CVPR.2016.90",
 "dosovitskiy2021": "Dosovitskiy A, Beyer L, Kolesnikov A, Weissenborn D, et al.: An image is worth 16x16 words: transformers for image recognition at scale. arXiv:2010.11929, 2020",
 "loshchilov2019": "Loshchilov I, Hutter F: Decoupled weight decay regularization. arXiv:1711.05101, 2017",
 "liu2021": "Liu Z, Lin Y, Cao Y, Hu H, et al.: Swin Transformer: hierarchical vision transformer using shifted windows. In: Proceedings of the IEEE/CVF International Conference on Computer Vision, 2021, pp 9992--10002. https://doi.org/10.1109/ICCV48922.2021.00986",
 "simonyan2015": "Simonyan K, Zisserman A: Very deep convolutional networks for large-scale image recognition. arXiv:1409.1556, 2014",
 "mcnemar1947": "McNemar Q: Note on the sampling error of the difference between correlated proportions or percentages. Psychometrika 12:153--157, 1947. https://doi.org/10.1007/BF02295996",
 "holm1979": "Holm S: A simple sequentially rejective multiple test procedure. Scand J Stat 6:65--70, 1979",
 "naeini2015": "Pakdaman Naeini M, Cooper G, Hauskrecht M: Obtaining well calibrated probabilities using Bayesian binning. In: Proceedings of the AAAI Conference on Artificial Intelligence 29, 2015. https://doi.org/10.1609/aaai.v29i1.9602",
 "chattopadhay2018": "Chattopadhay A, Sarkar A, Howlader P, Balasubramanian VN: Grad-CAM++: generalized gradient-based visual explanations for deep convolutional networks. In: Proceedings of the IEEE Winter Conference on Applications of Computer Vision, 2018, pp 839--847. https://doi.org/10.1109/WACV.2018.00097",
}

def rep(t, a, b):
    assert t.count(a) == 1, ("not unique/missing", a[:70], t.count(a))
    return t.replace(a, b)

b = body
# related work becomes part of the introduction (JIIM order: Introduction, Materials and Methods, Results, Discussion, Conclusions)
b = rep(b, "\\section{Related work}", "\\subsection{Related work}")
b = rep(b, "\\section{Introduction}", "\\section{Introduction}\n\\subsection{Background}")
b = rep(b, "\\section{Conclusion}", "\\section{Conclusions}")
b = rep(b, "\\section{Materials and methods}", "\\section{Materials and Methods}")
# label errors in test sets (Northcutt et al., verified 2026-12-20)
b = rep(b, "and leakage has been documented across many fields that use machine learning \\cite{kapoor2023}.",
        "and leakage has been documented across many fields that use machine learning \\cite{kapoor2023}. Label errors in test sets can also change which model appears best on a benchmark \\cite{northcutt2021}.")
# AI-use statement required by JIIM in Methods
b = rep(b, "\\subsection{Visual explanations}\nWe compared",
        "\\subsection{Use of artificial intelligence tools}\nAn AI assistant (Claude, Anthropic) was used to write and debug the training and analysis code, to run the statistical analyses on saved model outputs, and to draft and edit the manuscript text. The author designed the study, checked every reported number against the saved outputs, and takes responsibility for the content.\n\n\\subsection{Visual explanations}\nWe compared")
# single column: no starred floats; tables inlined (no subfolders); flat figure names
b = b.replace("figure*", "figure").replace("table*", "table")
b = rep(b, "\\input{tables/main_table}", tab("main_table"))
b = rep(b, "\\input{tables/per_class}", tab("per_class"))
b = rep(b, "\\input{tables/rfmid_table}", tab("rfmid_table"))
for a, c in (("figures/method.pdf", "Fig1.pdf"), ("figures/seeds.pdf", "Fig2.pdf"),
             ("figures/xai_correct.jpg", "Fig3.jpg"), ("figures/xai_errors.jpg", "Fig4.jpg")):
    b = rep(b, a, c)
b = b.replace("[height=0.86\\textheight]", "[width=\\textwidth,height=0.8\\textheight,keepaspectratio]")
b = b.replace("\\begin{figure}[p]", "\\begin{figure}[t]")
assert "\\pending" not in b

# references in order of first citation
order = []
for grp in re.findall(r"\\cite\{([^}]*)\}", b):
    for k in grp.split(","):
        k = k.strip()
        if k not in order:
            order.append(k)
DATA_CITES = ["sharmin2024", "cen2021", "edc", "pachade2021"]
for k in DATA_CITES:
    assert k in order
missing = [k for k in order if k not in REFS]
assert not missing, missing
urlify = lambda s: re.sub(r"(https?://\S+?)(\.?)$", lambda m: "\\url{" + m.group(1) + "}" + m.group(2), re.sub(r"Available at (\S+?)\. ", lambda m: "Available at \\url{" + m.group(1) + "}. ", s))
bib = "\\begin{thebibliography}{99}\n" + "\n".join(f"\\bibitem{{{k}}} {urlify(REFS[k])}" for k in order) + "\n\\end{thebibliography}\n"

PRE = r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{mathptmx,amsmath,booktabs,graphicx,xcolor,lineno,setspace,placeins}
\usepackage[a4paper,margin=2.5cm]{geometry}
\usepackage[hidelinks]{hyperref}
\usepackage{url}
\urlstyle{same}
\setstretch{1.5}
\begin{document}
"""

def manuscript(full):
    avail = (f"Code, the image split, the list of 464 conflicting duplicate groups, the held-out evaluation protocol and the analysis scripts are available at \\url{{{REPO}}} (MIT licence) and archived at \\url{{https://doi.org/{DOI}}}."
             if full else "Code, the image split, the list of 464 conflicting duplicate groups, the held-out evaluation protocol and the analysis scripts are available in a public repository (link withheld for double-blind review).")
    head = (f"\\begin{{center}}{{\\Large\\bfseries {TITLE}\\par}}\\end{{center}}\n"
            + (f"\\begin{{center}}{AUTHOR}\\\\ {AFFIL}\\\\ \\texttt{{{EMAIL}}}\\end{{center}}\n" if full else "")
            + "\\linenumbers\n\\section*{Abstract}\n" + ABSTRACT + "\n\n\\noindent\\textbf{Keywords:} " + KEYWORDS + "\n\n")
    tail = ("\\FloatBarrier\n\\section*{Data availability}\nAll four image datasets are public \\cite{sharmin2024,cen2021,edc,pachade2021} and are not redistributed. "
            + avail + "\n\n" + bib)
    return PRE + head + b + tail + "\\end{document}\n"

open(os.path.join(HERE, "manuscript_blinded.tex"), "w").write(manuscript(False))
open(os.path.join(HERE, "manuscript_full.tex"), "w").write(manuscript(True))

TITLE_PAGE = PRE + f"""\\begin{{center}}{{\\Large\\bfseries {TITLE}\\par}}\\end{{center}}

\\section*{{Author}}
{AUTHOR}

{AFFIL}

\\noindent Corresponding author: {AUTHOR}, \\texttt{{{EMAIL}}}{orcid_line}

\\section*{{Acknowledgements}}
None.

\\section*{{Statements and Declarations}}
\\paragraph{{Funding}} The author declares that no funds, grants, or other support were received during the preparation of this manuscript.

\\paragraph{{Competing Interests}} The author has no relevant financial or non-financial interests to disclose.

\\paragraph{{Author Contributions}} {AUTHOR} conceived and designed the study, prepared the data, ran the experiments and analyses, wrote the manuscript, and approved the final version.

\\paragraph{{Ethics approval}} Ethics approval was not required for this study, which used only publicly available, de-identified image datasets and involved no new data collection from human participants.

\\paragraph{{Consent to participate}} Not applicable (public de-identified datasets).

\\paragraph{{Consent to publish}} Not applicable.

\\paragraph{{Data availability}} All image datasets used are public. Code, the image split, the list of conflicting duplicate groups, the held-out evaluation protocol and the analysis scripts are available at \\url{{{REPO}}} (MIT licence) and archived at \\url{{https://doi.org/{DOI}}}.

\\paragraph{{Use of AI tools}} Described in the Methods section of the manuscript.
\\end{{document}}
"""
open(os.path.join(HERE, "title_page.tex"), "w").write(TITLE_PAGE)
words = len(re.sub(r"\$[^$]*\$", "x", ABSTRACT).split())
print("abstract words:", words, "| refs:", len(order), "| order:", " ".join(order))
