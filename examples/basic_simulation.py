from network_ab import SimulationStudy, RandomClustering, ModularityClustering

study = SimulationStudy(n_sims=100)

gamma = 0.2

print(f"Network: Erdős-Rényi, n=200, p=0.05, γ={gamma}\n")

# Random clustering
result = study.run_configuration(
    'erdos_renyi', 
    {'n': 200, 'p': 0.05},
    RandomClustering(),
    gamma
)
print(f"Random Clustering:")
print(f"  Bias: {result.bias:.3f}")
print(f"  MSE: {result.mse:.4f}")

# Modularity clustering
result = study.run_configuration(
    'erdos_renyi',
    {'n': 200, 'p': 0.05},
    ModularityClustering(),
    gamma
)
print(f"\nModularity Clustering:")
print(f"  Bias: {result.bias:.3f}")
print(f"  MSE: {result.mse:.4f}")

# Individual randomization
result = study.run_configuration(
    'erdos_renyi',
    {'n': 200, 'p': 0.05},
    None,
    gamma
)
print(f"\nIndividual Randomization:")
print(f"  Bias: {result.bias:.3f}")
print(f"  MSE: {result.mse:.4f}")
