import numpy as np
import networkx as nx
from typing import Dict

def theoretical_bias(G: nx.Graph, clusters: Dict[int, int], 
                    gamma: float) -> float:
    """
    Calculate theoretical bias under cluster randomization.
    
    Theorem 3.1: Bias = γ * s̄
    where s̄ is average same-cluster neighbors
    """
    
    same_cluster_neighbors = []
    
    for node in G.nodes():
        node_cluster = clusters[node]
        s_i = sum(1 for neighbor in G.neighbors(node) 
                 if clusters[neighbor] == node_cluster)
        same_cluster_neighbors.append(s_i)
    
    s_bar = np.mean(same_cluster_neighbors)
    
    return gamma * s_bar
