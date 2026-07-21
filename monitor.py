import numpy as np
import pandas as pd
from scipy.stats import ks_2samp


def psi(expected, actual, buckets=10):
    breakpoints = np.linspace(0, 100, buckets + 1)
    e_perc = np.percentile(expected, breakpoints)
    e_counts = np.histogram(expected, bins=e_perc)[0] / len(expected) + 1e-6
    a_counts = np.histogram(actual, bins=e_perc)[0] / len(actual) + 1e-6
    return np.sum((a_counts - e_counts) * np.log(a_counts / e_counts))


reference = pd.read_csv("reference_data.csv")
live = pd.read_csv("live_traffic_drifted.csv")

print(f"{'FEATURE':<20}{'KS p-value':<15}{'PSI':<10}{'DRIFT?'}")
for col in reference.columns:
    _, p_value = ks_2samp(reference[col], live[col])
    psi_score = psi(reference[col], live[col])
    drift = "YES ⚠️" if (p_value < 0.05 or psi_score > 0.2) else "no"
    print(f"{col:<20}{p_value:<15.4f}{psi_score:<10.3f}{drift}")
