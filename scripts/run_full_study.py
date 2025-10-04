#!/usr/bin/env python3

from network_ab import SimulationStudy
import pandas as pd

print("="*60)
print("NETWORK A/B TESTING SIMULATION STUDY")
print("="*60)

study = SimulationStudy(n_sims=100, seed=42)
results = study.run_full_study()

results.to_csv('results.csv', index=False)
print(f"\nResults saved to results.csv")

# Summary
summary = results.groupby(['clustering_method', 'gamma']).agg({
    'bias': 'mean',
    'variance': 'mean',
    'mse': 'mean'
}).round(4)

print("\nSUMMARY:")
print(summary)

# Best method by gamma
print("\nBEST METHOD BY INTERFERENCE LEVEL:")
for gamma in [0.0, 0.1, 0.2, 0.3]:
    subset = results[results['gamma'] == gamma]
    best = subset.loc[subset['mse'].idxmin()]
    print(f"γ={gamma}: {best['clustering_method']}")

# Theory vs empirical
clustered = results[results['clustering_method'] != 'individual']
mae = (clustered['bias'] - clustered['theoretical_bias']).abs().mean()
print(f"\nTheory-Empirical MAE: {mae:.4f}")
