import numpy as np
import networkx as nx
from typing import Dict
import community as community_louvain

class Clustering:
    """Base class for clustering strategies"""
    
    def cluster(self, G: nx.Graph) -> Dict[int, int]:
        raise NotImplementedError


class RandomClustering(Clustering):
    def __init__(self, n_clusters: int = None):
        self.n_clusters = n_clusters
    
    def cluster(self, G: nx.Graph) -> Dict[int, int]:
        n = len(G.nodes())
        k = self.n_clusters or int(np.sqrt(n))
        
        nodes = list(G.nodes())
        np.random.shuffle(nodes)
        
        clusters = {}
        cluster_size = n // k
        
        for i, node in enumerate(nodes):
            cluster_id = min(i // cluster_size, k - 1)
            clusters[node] = cluster_id
        
        return clusters


class ModularityClustering(Clustering):
    def cluster(self, G: nx.Graph) -> Dict[int, int]:
        return community_louvain.best_partition(G)


class IndividualClustering(Clustering):
    def cluster(self, G: nx.Graph) -> Dict[int, int]:
        return {node: node for node in G.nodes()}
