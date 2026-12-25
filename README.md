# Pattern Recognition: Weekly Assignments

Hands-on solutions for the weekly assignments of my **Pattern Recognition** course. Every problem is solved **by hand first**, then re-implemented in **Python** so the two results can be checked against each other.

> All data in these exercises is hypothetical and used for teaching purposes only.

## What's inside

| Assignment | Topic | What it covers |
|---|---|---|
| **HW1** | Features & Classification | Comparing two fixed decision rules (fish length vs. brightness) on a small salmon / sea bass dataset, then visualizing the samples in a 2D feature space |
| **HW2** | Probability & Statistics | Conditional probability with a fair die, plus sample mean, variance and standard deviation |
| **HW3** | Bayes, Covariance & Distance Metrics | `PMF`/`CDF` of a sensor output and a Bayes-rule defect diagnosis, sample covariance / Pearson correlation of two sensors, and an optional comparison of `L1`, `L2` and `L∞` distance metrics |
| **HW4** | Feature Selection | Information gain of two binary sensor features, Welch's independent `t`-test with the Satterthwaite degrees of freedom, feature redundancy via Pearson correlation, and the `XOR` challenge |

### HW1: Features and Classification

- Applies a **length rule** and a **brightness rule** to six labeled fish and counts the errors of each.
- Finding: brightness makes 2 errors, length makes 4, so brightness is the better single feature on this sample.
- Plots the fish in a **(brightness, width)** scatter plot (circles = Salmon, triangles = Sea bass) to show how a second feature can separate samples that one feature confuses.

### HW2: Probability and Statistics

- Builds the events *even* and *prime* from a die roll using plain lists and `len`, and computes `P(A)`, `P(B)`, `P(A ∩ B)` and `P(A | B) = 1/3`.
- Computes **sample** mean, variance (divided by *n − 1*) and standard deviation with Python's built-in `statistics` module, then shows how changing one value increases the spread.

### HW3: Bayes, Covariance and Distance Metrics

- **Q1 — `PMF`/`CDF` + Bayes' rule:** sensor counts `[4, 8, 8]` over `N = 20` give `PMF = (0.20, 0.40, 0.40)` and `CDF = (0.20, 0.60, 1.00)`. Observing `X = 2` raises the defect probability from the prior `P(D) = 0.6000` to the posterior **`P(D | X = 2) = 0.8750`** (`7/8`).
- **Q2 — Two sensors, four parts:** sample means `2.5 / 3.5`, sample variances `5/3 ≈ 1.6667`, covariance `s_XY = 4/3 ≈ 1.3333` and **`r = 0.8000`**; covariance matrix `[[1.6667, 1.3333], [1.3333, 1.6667]]`. The required `Y = X²` check returns covariance `0` and `r = 0` — zero *linear* correlation with a perfect nonlinear dependence.
- **Q3 (optional) — distance metrics:** the nearest neighbor of `Q = (0,0)` between `A = (3,3)` and `B = (0,5)` is **`B` under `L1`** (`5 < 6`) but **`A` under `L2`** (`4.2426 < 5`) **and `L∞`** (`3 < 5`) — the metric choice changes the label.
- Saves the required scatter plot `PR_HW03_Q02_scatter.png`.

### HW4: Feature Selection

- **Q1 — information gain:** balanced classes give `H(C) = 1.0000` bit; temperature `X1` reaches branches `(3,1)`/`(1,3)` with `H(C|X1) = 0.8113` → **`IG(X1) = 0.1887` bits**, while vibration `X2` keeps a `2–2` mix in both branches → `IG(X2) = 0.0000`. `X1` is the informative feature.
- **Q2 — Welch's `t`-test + redundancy:** with `df = 4` and critical `|t| = 2.776`: `X1` → `t = −2.4495` (fail to reject), `X2` → `t = −4.8990` (**reject**). `Pearson(X2, X3) = 1.0000` because `X3 = 2·X2` — a perfectly redundant feature, and `t`/`df` stay identical under rescaling, so the test cannot see the duplication.
- **Q3 (optional) — `XOR`:** each single feature has `IG = 0.0000` but the pair `(X1, X2)` has **`IG = 1.0000` bit** (information lives in the interaction, not in either feature alone). The two-feature rule `X1 ≠ X2 → A, else B` classifies all four samples as `[B, B, A, A]` with **0 errors**.
- Saves the required figures `PR_HW04_Q01_IG.png`, `PR_HW04_Q02_Ttest.png`, `PR_HW04_Q02_Pearson.png` and the optional `PR_HW04_Q03_XOR.png`.

## Repository structure

```
.
├── hw1_solution.py
├── hw2_solution.py
├── PR_HW03.py
├── PR_HW04.py
└── README.md
```

Running a script re-creates its figures next to it (HW1: `fish_scatter.png`, HW3: 1 PNG, HW4: 4 PNGs); every printed number matches the hand solutions.

## Getting started

**Requirements:** Python 3.8+ · NumPy · Matplotlib (HW2 uses only the standard library)

```bash
pip install numpy matplotlib

python hw1_solution.py   # prints rule errors, saves fish_scatter.png
python hw2_solution.py   # standard library only
python PR_HW03.py        # prints PMF/CDF, Bayes, covariance, distances; saves 1 PNG
python PR_HW04.py        # prints IG, Welch tests, Pearson, XOR; saves 4 PNGs
```

## Tools

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-HW3%20%7C%20HW4-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-HW1%20%7C%20HW3%20%7C%20HW4-11557c)

## Author: Kimia Bahari

**Email**: [kimiabhr14@gmail.com](mailto:kimiabhr14@gmail.com)
