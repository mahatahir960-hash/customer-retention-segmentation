"""Small reproducible portfolio project using synthetic, non-sensitive data."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def segment(seed=42):
    rng = np.random.default_rng(seed)
    frame = pd.DataFrame({"visits": rng.poisson(4, 250), "spend": rng.gamma(3, 60, 250), "engagement": rng.uniform(0, 1, 250)})
    frame["segment"] = KMeans(n_clusters=3, n_init=10, random_state=seed).fit_predict(StandardScaler().fit_transform(frame))
    return frame

def run():
    print(segment().groupby("segment").agg(["mean", "count"]).round(2).to_string())

if __name__ == "__main__":
    run()
