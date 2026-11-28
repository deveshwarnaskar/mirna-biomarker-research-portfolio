"""Illustrative Fisher combined-probability calculation, synthetic inputs.

The closed-form survival probability below applies to the chi-square
distribution with 2*k degrees of freedom under the independence assumption.
This is not the original research pipeline.
"""
import math

def combine(pvalues):
    if not pvalues or any(not 0 < p <= 1 for p in pvalues):
        raise ValueError("Provide p-values in (0, 1].")
    t = -sum(math.log(p) for p in pvalues)
    statistic = 2 * t
    survival = math.exp(-t) * sum(t**j / math.factorial(j)
                                  for j in range(len(pvalues)))
    return statistic, survival

if __name__ == "__main__":
    print(combine([0.02, 0.05, 0.03]))

# Portfolio provenance: DN-2026-MR-39C8
