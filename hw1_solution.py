# -*- coding: utf-8 -*-
"""
Pattern Recognition - Homework 1
Topic: Feature selection and classification
Name: <Your Name>      Student ID: <Your ID>
"""

import matplotlib
matplotlib.use("Agg")          # lets the script save the figure without a display window
import matplotlib.pyplot as plt

# ======================================================
# Data (hypothetical)
# ======================================================
names      = ["F1", "F2", "F3", "F4", "F5", "F6"]
labels     = ["S",  "S",  "S",  "B",  "B",  "B"]     # reference labels
lengths    = [18,   24,   22,   20,   24,   18]       # cm
brightness = [2,    4,    6,    7,    8,    5]        # scale 0..10
widths     = [4,    6,    4,    6,    5,    7]        # cm

# ======================================================
# Exercise 1: Compare two fixed rules
# ======================================================
print("=== Exercise 1: Length rule vs Brightness rule ===")

length_errors = 0
brightness_errors = 0

print(f"{'Fish':<5}{'True':<6}{'Length':<8}{'Pred(L)':<9}{'Bright':<8}{'Pred(B)':<9}")
for i in range(len(names)):
    # Length rule: < 21 -> S, otherwise B
    if lengths[i] < 21:
        pred_len = "S"
    else:
        pred_len = "B"

    # Brightness rule: < 6 -> S, otherwise B
    if brightness[i] < 6:
        pred_br = "S"
    else:
        pred_br = "B"

    if pred_len != labels[i]:
        length_errors += 1
    if pred_br != labels[i]:
        brightness_errors += 1

    print(f"{names[i]:<5}{labels[i]:<6}{lengths[i]:<8}{pred_len:<9}{brightness[i]:<8}{pred_br:<9}")

print("\nLength rule errors     =", length_errors)
print("Brightness rule errors =", brightness_errors)

if brightness_errors < length_errors:
    print("Better feature on these 6 samples: Brightness")
elif length_errors < brightness_errors:
    print("Better feature on these 6 samples: Length")
else:
    print("Both features have the same number of errors")

# ======================================================
# Exercise 2: 2D feature space (brightness, width)
# ======================================================
print("\n=== Exercise 2: Points (brightness, width) ===")
for i in range(len(names)):
    print(f"{names[i]} ({labels[i]}): ({brightness[i]}, {widths[i]})")

plt.figure(figsize=(6, 4.5))

# Class S -> circles
xs_S = [brightness[i] for i in range(6) if labels[i] == "S"]
ys_S = [widths[i]     for i in range(6) if labels[i] == "S"]
plt.scatter(xs_S, ys_S, marker="o", s=80, label="Salmon (S)")

# Class B -> triangles
xs_B = [brightness[i] for i in range(6) if labels[i] == "B"]
ys_B = [widths[i]     for i in range(6) if labels[i] == "B"]
plt.scatter(xs_B, ys_B, marker="^", s=80, label="Sea bass (B)")

# annotate each point with the fish name
for i in range(6):
    plt.annotate(names[i], (brightness[i], widths[i]),
                 textcoords="offset points", xytext=(6, 6))

plt.xlabel("Brightness (scale 0-10)")
plt.ylabel("Width (cm)")
plt.title("Fish in the (brightness, width) feature space")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("fish_scatter.png", dpi=150)
print("\nPlot saved as fish_scatter.png")
