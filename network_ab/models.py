import numpy as np
import networkx as nx

class LinearInterference:
    """
    Outcome model: Y_i = μ + τZ_i + γΣ_j Z_j + ε_i
    
    Parameters match dissertation: τ=1.0, varying γ
    """
    
    def __init__(self, tau: float = 1.0, gamma: float = 0.2, 
                 mu: float = 0.0, sigma: float = 1.0):
        self.tau = tau
        self.gamma = gamma
        self.mu = mu
        self.sigma = sigma
    
    def generate(self, G: nx.Graph, treatment: np.ndarray) -> np.ndarray:
        """Generate outcomes under linear interference"""
        
        n = len(G.nodes())
        
        # Direct effect
        outcomes = self.mu + self.tau * treatment
        
        # Spillover effect
        A = nx.adjacency_matrix(G).todense()
        spillovers = np.array(A @ treatment).flatten()
        outcomes += self.gamma * spillovers
        
        # Noise
        outcomes += np.random.normal(0, self.sigma, n)
        
        return outcomes
