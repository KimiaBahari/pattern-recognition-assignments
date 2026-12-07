# -*- coding: utf-8 -*-
"""
Pattern Recognition - Homework 2
Topic: Conditional probability and sample statistics
Name: <Your Name>      Student ID: <Your ID>
"""

import statistics

# ======================================================
# Exercise 1: Fair six-sided die
# ======================================================
print("=== Exercise 1: Fair die ===")

outcomes = [1, 2, 3, 4, 5, 6]          # sample space (each outcome equally likely)
primes = [2, 3, 5]                     # note: 1 is NOT prime

A = [x for x in outcomes if x % 2 == 0]        # even numbers
B = [x for x in outcomes if x in primes]       # prime numbers
A_and_B = [x for x in A if x in B]             # intersection

n = len(outcomes)
P_A = len(A) / n
P_B = len(B) / n
P_A_and_B = len(A_and_B) / n

# conditional probability: P(A|B) = P(A and B) / P(B), valid only if P(B) > 0
if P_B > 0:
    P_A_given_B = P_A_and_B / P_B
else:
    P_A_given_B = None

print("A       =", A)
print("B       =", B)
print("A and B =", A_and_B)
print(f"P(A)     = {len(A)}/{n} = {P_A:.4f}")
print(f"P(B)     = {len(B)}/{n} = {P_B:.4f}")
print(f"P(A∩B)   = {len(A_and_B)}/{n} = {P_A_and_B:.4f}")
print(f"P(A|B)   = {P_A_and_B:.4f}/{P_B:.4f} = {P_A_given_B:.4f}")

# ======================================================
# Exercise 2: Sample mean, variance, standard deviation
# ======================================================
print("\n=== Exercise 2: Sample statistics ===")


def report(data, title):
    m = statistics.mean(data)
    v = statistics.variance(data)   # sample variance (divides by n-1)
    s = statistics.stdev(data)      # sample standard deviation
    print(title, data)
    print(f"  mean     = {m:.2f} cm")
    print(f"  variance = {v:.2f} cm^2")
    print(f"  stdev    = {s:.2f} cm")


x = [2, 4, 6]
x_new = [2, 4, 8]    # third value changed from 6 to 8

report(x, "Original data:")
report(x_new, "Modified data:")
