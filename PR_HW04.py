# Pattern Recognition HW04 - Kimia Bahari - 405080864
import math
import numpy as np
import matplotlib.pyplot as plt

# ---------- Question 1: Information Gain ----------
print("===== Question 1 =====")
labels = ["S", "S", "S", "S", "D", "D", "D", "D"]
x1 = [0, 0, 0, 1, 0, 1, 1, 1]
x2 = [0, 0, 1, 1, 0, 0, 1, 1]

def entropy(counts):
    # counts = [number of S, number of D]
    total = sum(counts)
    h = 0.0
    for c in counts:
        if c > 0:                      # skip zero counts
            p = c / total
            h -= p * math.log2(p)
    return h

def class_counts(labs):
    return [labs.count("S"), labs.count("D")]

N = len(labels)
H_C = entropy(class_counts(labels))
print(f"Total counts [S, D] = {class_counts(labels)}, H(C) = {H_C:.4f}")

ig = []
for name, x in [("X1", x1), ("X2", x2)]:
    H_cond = 0.0
    for v in [0, 1]:
        sub = [labels[i] for i in range(N) if x[i] == v]
        h = entropy(class_counts(sub))
        H_cond += len(sub) / N * h
        print(f"{name}={v}: N(v)={len(sub)}, [S, D]={class_counts(sub)}, H={h:.4f}")
    ig.append(H_C - H_cond)
    print(f"H(C|{name}) = {H_cond:.4f}, IG({name}) = {H_C - H_cond:.4f}")

plt.figure()
plt.bar(["X1 (temperature)", "X2 (vibration)"], ig)
plt.title("Information Gain per feature")
plt.xlabel("Feature"); plt.ylabel("IG (bits)")
plt.tight_layout()
plt.savefig("PR_HW04_Q01_IG.png", dpi=200); plt.show()

# ---------- Question 2: Welch t-test and redundancy ----------
print("\n===== Question 2 =====")
x1_S = np.array([1, 2, 3]); x1_D = np.array([3, 4, 5])
x2_S = np.array([2, 3, 4]); x2_D = np.array([6, 7, 8])
x2 = np.array([2, 3, 4, 6, 7, 8]); x3 = 2 * x2

def univariate_t_test(a, b, feature_name):
    n1, n2 = len(a), len(b)
    m1, m2 = np.mean(a), np.mean(b)
    v1, v2 = np.var(a, ddof=1), np.var(b, ddof=1)
    print(f"{feature_name}: means(S,D) = {m1:.4f}, {m2:.4f} | variances(S,D) = {v1:.4f}, {v2:.4f}")
    a_, b_ = v1 / n1, v2 / n2
    t = (m1 - m2) / np.sqrt(a_ + b_)
    df = (a_ + b_) ** 2 / (a_ ** 2 / (n1 - 1) + b_ ** 2 / (n2 - 1))
    return t, df

t1, df1 = univariate_t_test(x1_S, x1_D, "X1")
t2, df2 = univariate_t_test(x2_S, x2_D, "X2")
r23 = np.corrcoef(x2, x3)[0, 1]
print(f"t1 = {t1:.4f}, df1 = {df1:.4f} | t2 = {t2:.4f}, df2 = {df2:.4f}")
print(f"Pearson(X2, X3) = {r23:.4f}")

plt.figure(); plt.bar(["X1", "X2"], [abs(t1), abs(t2)])
plt.axhline(2.776, linestyle="--", color="red", label="critical value = 2.776")
plt.title("Absolute t statistic"); plt.xlabel("Feature"); plt.ylabel("|t|")
plt.legend(); plt.tight_layout()
plt.savefig("PR_HW04_Q02_Ttest.png", dpi=200); plt.show()

plt.figure(); plt.scatter(x2[:3], x3[:3], marker="o", label="S")
plt.scatter(x2[3:], x3[3:], marker="s", label="D")
plt.title("X2 versus X3"); plt.xlabel("X2"); plt.ylabel("X3")
plt.legend(); plt.tight_layout()
plt.savefig("PR_HW04_Q02_Pearson.png", dpi=200); plt.show()

# ---------- Question 3 (optional): XOR ----------
print("\n===== Question 3 =====")
X1 = [0, 1, 1, 0]; X2 = [0, 1, 0, 1]; labs = ["B", "B", "A", "A"]

def info_gain(feature):
    def H(ls):
        return entropy([ls.count("A"), ls.count("B")])
    cond = 0.0
    for v in set(feature):
        sub = [labs[i] for i in range(len(labs)) if feature[i] == v]
        cond += len(sub) / len(labs) * H(sub)
    return H(labs) - cond

print(f"IG(X1) = {info_gain(X1):.4f}")
print(f"IG(X2) = {info_gain(X2):.4f}")
print(f"IG(X1,X2) = {info_gain(list(zip(X1, X2))):.4f}")

for name, f in [("X1", X1), ("X2", X2), ("X1,X2", list(zip(X1, X2)))]:
    bad = [(i + 1, j + 1) for i in range(4) for j in range(i + 1, 4)
           if f[i] == f[j] and labs[i] != labs[j]]
    print(f"Subset {{{name}}}: consistent={not bad}, conflicting pairs={bad}")

predictions = [None] * len(labs)
for i in range(len(labs)):
    if X1[i] != X2[i]:
        predictions[i] = "A"
    else:
        predictions[i] = "B"
errors = 0
for i in range(len(labs)):
    if predictions[i] != labs[i]:
        errors += 1
print("Predictions:", predictions, "Errors:", errors)

plt.figure()
for cls, m in [("A", "o"), ("B", "^")]:
    idx = [i for i in range(4) if labs[i] == cls]
    plt.scatter([X1[i] for i in idx], [X2[i] for i in idx], marker=m, s=100, label=f"Class {cls}")
plt.title("XOR pattern")
plt.xlabel("X1"); plt.ylabel("X2")
plt.legend(loc="center"); plt.tight_layout()
plt.savefig("PR_HW04_Q03_XOR.png", dpi=200); plt.show()
