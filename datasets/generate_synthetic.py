#!/usr/bin/env python3
"""Generate synthetic benchmark datasets for VSDB quantum-verified benchmarks."""

import json
import random
import math
import os

def generate_temporal(n=10000, dim=16, seed=42):
    """Generate temporal vectors with entity-type clustering."""
    random.seed(seed)
    types = ["SensorReading", "MarketTick", "TrackedObject", "NeuralUnit", "NetworkFlow"]
    data = []
    for i in range(n):
        et = types[i % len(types)]
        # Each type has a different base pattern.
        base = [math.sin(j * (types.index(et) + 1) * 0.3) for j in range(dim)]
        noise = [random.gauss(0, 0.1) for _ in range(dim)]
        vector = [b + n for b, n in zip(base, noise)]
        data.append({
            "entity_id": f"bench::temporal::{et.lower()}::{i}",
            "entity_type": et,
            "vector": [round(v, 6) for v in vector],
            "source": "synthetic-benchmark",
        })
    return data

def generate_crossdomain(n=5000, dim=16, seed=123):
    """Generate cross-domain data with inter-cluster correlations."""
    random.seed(seed)
    # 3 clusters with cross-cluster correlations.
    clusters = [
        {"types": ["SensorReading", "DeviceState"], "center": [1, 0, 0, 0]},
        {"types": ["MarketTick", "OrderFlow"], "center": [0, 1, 0, 0]},
        {"types": ["NeuralUnit", "PopulationState"], "center": [0, 0, 1, 0]},
    ]
    data = []
    for i in range(n):
        c = clusters[i % len(clusters)]
        et = c["types"][i % len(c["types"])]
        center = c["center"] + [0] * (dim - len(c["center"]))
        # Cross-cluster correlation: slight overlap.
        cross = [0.1 * math.sin(i * 0.01 + j) for j in range(dim)]
        noise = [random.gauss(0, 0.15) for _ in range(dim)]
        vector = [c + x + n for c, x, n in zip(center, cross, noise)]
        data.append({
            "entity_id": f"bench::crossdomain::{et.lower()}::{i}",
            "entity_type": et,
            "vector": [round(v, 6) for v in vector],
            "source": "synthetic-benchmark",
        })
    return data

def generate_compression(n=5000, dim=16, seed=456):
    """Generate high-redundancy data for compression testing."""
    random.seed(seed)
    # Highly correlated dimensions = high compressibility.
    data = []
    for i in range(n):
        base = math.sin(i * 0.01)
        # First 8 dims are correlated, last 8 are noise.
        correlated = [base + random.gauss(0, 0.01) for _ in range(dim // 2)]
        independent = [random.gauss(0, 1) for _ in range(dim - dim // 2)]
        vector = correlated + independent
        data.append({
            "entity_id": f"bench::compression::{i}",
            "entity_type": "SensorReading",
            "vector": [round(v, 6) for v in vector],
            "source": "synthetic-benchmark",
        })
    return data

if __name__ == "__main__":
    os.makedirs("datasets", exist_ok=True)

    print("Generating synthetic_temporal.json (10K vectors)...")
    with open("datasets/synthetic_temporal.json", "w") as f:
        json.dump(generate_temporal(), f)

    print("Generating synthetic_crossdomain.json (5K vectors)...")
    with open("datasets/synthetic_crossdomain.json", "w") as f:
        json.dump(generate_crossdomain(), f)

    print("Generating synthetic_compression.json (5K vectors)...")
    with open("datasets/synthetic_compression.json", "w") as f:
        json.dump(generate_compression(), f)

    print("Done. Datasets ready in datasets/")
