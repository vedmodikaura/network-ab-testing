import numpy as np
import networkx as nx
from network_ab import theoretical_bias, LinearInterference, DifferenceInMeans
from network_ab.experiments import cluster_randomization

def test_bias_formula():
    """Verify Bias = γ * s̄"""
    
    # Simple network: two triangles
    G = nx.Graph()
    G.add_edges_from([
        (0, 1), (0, 2), (1, 2),
        (3, 4), (3, 5), (4, 5)
    ])
    
    clusters = {0: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1}
    
    gamma = 0.3
    expected_bias = gamma * 2.0  # s̄ = 2
    
    theory = theoretical_bias(G, clusters, gamma)
    
    assert abs(theory - expected_bias) < 1e-10
    
    # Empirical verification
    model = LinearInterference(tau=1.0, gamma=gamma)
    estimates = []
    
    for _ in range(1000):
        treatment = cluster_randomization(G, clusters, 0.5)
        outcomes = model.generate(G, treatment)
        estimate = DifferenceInMeans.estimate(outcomes, treatment)
        estimates.append(estimate)
    
    empirical_bias = np.mean(estimates) - 1.0
    
    assert abs(empirical_bias - expected_bias) < 0.1
    
    print(f"✓ Theory={theory:.3f}, Empirical={empirical_bias:.3f}")


def test_individual_unbiased():
    """Individual randomization has zero bias"""
    
    G = nx.erdos_renyi_graph(100, 0.1)
    clusters = {i: i for i in G.nodes()}
    
    bias = theoretical_bias(G, clusters, 0.3)
    
    assert abs(bias) < 1e-10
    print("✓ Individual randomization is unbiased")


if __name__ == '__main__':
    test_bias_formula()
    test_individual_unbiased()
    print("\nAll tests passed ✓")
