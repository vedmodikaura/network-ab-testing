import numpy as np
import networkx as nx
from typing import Dict

def cluster_randomization(G: nx.Graph, clusters: Dict[int, int], 
                         p_treat: float = 0.5) -> np.ndarray:
    """Assign treatment at cluster level"""
    
    unique_clusters = list(set(clusters.values()))
    n_treat = int(len(unique_clusters) * p_treat)
    
    treated_clusters = set(np.random.choice(unique_clusters, n_treat, replace=False))
    
    treatment = np.zeros(len(G.nodes()))
    for node, cluster in clusters.items():
        if cluster in treated_clusters:
            treatment[node] = 1
    
    return treatment


def individual_randomization(G: nx.Graph, p_treat: float = 0.5) -> np.ndarray:
    """Bernoulli randomization"""
    n = len(G.nodes())
    return np.random.binomial(1, p_treat, n)
