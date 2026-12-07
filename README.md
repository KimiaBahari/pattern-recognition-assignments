# Pattern Recognition: Weekly Assignments

Hands-on solutions for the weekly assignments of my **Pattern Recognition** course. Every problem is solved **by hand first**, then re-implemented in **Python** so the two results can be checked against each other.

> All data in these exercises is hypothetical and used for teaching purposes only.

## What's inside

| Assignment | Topic | What it covers |
|---|---|---|
| **HW1** | Features & Classification | Comparing two fixed decision rules (fish length vs. brightness) on a small salmon / sea bass dataset, then visualizing the samples in a 2D feature space |
| **HW2** | Probability & Statistics | Conditional probability with a fair die, plus sample mean, variance and standard deviation |

### HW1: Features and Classification
- Applies a **length rule** and a **brightness rule** to six labeled fish and counts the errors of each.
- Finding: brightness makes 2 errors, length makes 4, so brightness is the better single feature on this sample.
- Plots the fish in a **(brightness, width)** scatter plot (circles = Salmon, triangles = Sea bass) to show how a second feature can separate samples that one feature confuses.

### HW2: Probability and Statistics
- Builds the events *even* and *prime* from a die roll using plain lists and `len`, and computes `P(A)`, `P(B)`, `P(A ∩ B)` and `P(A | B) = 1/3`.
- Computes **sample** mean, variance (divided by *n − 1*) and standard deviation with Python's built-in `statistics` module, then shows how changing one value increases the spread.

## Repository structure

```
.
├── hw1/
│   ├── hw1_solution.py
│   ├── fish_scatter.png
│   └── hw1_handwritten.pdf
├── hw2/
│   ├── hw2_solution.py
│   └── hw2_handwritten.pdf
└── README.md
```

## Getting started

**Requirements:** Python 3.8+

```bash
# HW1 needs matplotlib
pip install matplotlib

python hw1/hw1_solution.py
python hw2/hw2_solution.py
```

HW1 prints the predictions and error counts, and saves `fish_scatter.png`. HW2 uses only the standard library.

## Tools

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-HW1-11557c)

## Author: Kimia Bahari

**Email**: kimiabhr14@gmail.com
