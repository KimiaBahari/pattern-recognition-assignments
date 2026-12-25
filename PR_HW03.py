import math
import numpy as np
import matplotlib.pyplot as plt

# ---------- Question 1: PMF, CDF, Bayes ----------
print("===== Question 1 =====")
healthy = [4, 3, 1]      # X = 0, 1, 2
defective = [0, 5, 7]    # X = 0, 1, 2
counts = []
for i in range(3):
    counts.append(healthy[i] + defective[i])
N = sum(counts)

# PMF and CDF
pmf = []
cdf = []
total = 0                      # cumulative count (integer)
for i in range(3):
    total += counts[i]
    pmf.append(counts[i] / N)
    cdf.append(total / N)

print("counts =", counts, " N =", N)
for i in range(3):
    print(f"x={i}: PMF={pmf[i]:.4f}  CDF={cdf[i]:.4f}")

# Bayes rule
p_d = sum(defective) / N                    # prior
p_x2_d = defective[2] / sum(defective)      # likelihood
p_x2 = counts[2] / N                        # evidence
p_d_x2 = p_x2_d * p_d / p_x2                # posterior
print(f"P(D)       = {p_d:.4f}")
print(f"P(X=2 | D) = {p_x2_d:.4f}")
print(f"P(X=2)     = {p_x2:.4f}")
print(f"P(D | X=2) = {p_d_x2:.4f}")

# ---------- Question 2: covariance and correlation ----------
print("\n===== Question 2 =====")
x = np.array([1, 2, 3, 4])
y = np.array([2, 4, 3, 5])

print(f"mean X = {x.mean():.4f}, mean Y = {y.mean():.4f}")
print(f"var X  = {x.var(ddof=1):.4f}, var Y  = {y.var(ddof=1):.4f}")
S = np.cov(x, y, ddof=1)
r = np.corrcoef(x, y)[0, 1]
print("Covariance matrix:\n", np.round(S, 4))
print(f"cov(X,Y)  = {S[0, 1]:.4f}")
print(f"Pearson r = {r:.4f}")

plt.figure()
plt.scatter(x, y)
plt.title("Scatter plot of X and Y")
plt.xlabel("X")
plt.ylabel("Y")
plt.tight_layout()
plt.savefig("PR_HW03_Q02_scatter.png", dpi=200)
plt.show()

# Extra analysis: Y = X^2 (nonlinear dependence)
u = np.array([-2, -1, 0, 1, 2])
v = u ** 2
print("\n--- Y = X^2 ---")
print(f"cov = {np.cov(u, v, ddof=1)[0, 1]:.4f}")
print(f"r   = {np.corrcoef(u, v)[0, 1]:.4f}")

# ---------- Question 3 (optional): distance metrics ----------
print("\n===== Question 3 =====")
Q = (0, 0)
A = (3, 3)
B = (0, 5)

def l1(p, q):
    return sum(abs(a - b) for a, b in zip(p, q))

def l2(p, q):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))

def linf(p, q):
    return max(abs(a - b) for a, b in zip(p, q))

for name, d in [("L1", l1), ("L2", l2), ("Linf", linf)]:
    da, db = d(Q, A), d(Q, B)
    nearest = "A" if da < db else "B"
    print(f"{name:5s} d(Q,A)={da:.4f}  d(Q,B)={db:.4f}  nearest={nearest}")
