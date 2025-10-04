import numpy as np
import pandas as pd
from dataclasses import dataclass
from typing import Dict, Optional

from .networks import generate_network
from .clustering import Clustering, IndividualClustering
from .models import LinearInterference
from .experiments import cluster_randomization, individual_randomization
from .estimators import DifferenceInMeans
from .theory import theoretical_bias


@dataclass
class SimulationResult:
    """Results from one configuration"""
    graph_type: str
    n_nodes: int
    n_edges: int
    clustering_method: str
    n_clusters: int
    tau: float
    gamma: float
    bias: float
    theoretical_bias: float
    variance: float
    mse: float


class SimulationStudy:
    """Run complete simulation study"""
    
    def __init__(self, n_sims: int = 100, seed: int = 42):
        self.n_sims = n_sims
        self.seed = seed
        np.random.seed(seed)
    
    def run_configuration(self, graph_type: str, graph_params: Dict,
                         clustering: Optional[Clustering], 
                         gamma: float) -> SimulationResult:
        """Run simulations for one configuration"""
        
        # Generate network ONCE (critical fix)
        G = generate_network(graph_type, **graph_params)
        
        # Get clustering ONCE
        if clustering is None:
            clusters = IndividualClustering().cluster(G)
            method_name = "individual"
        else:
            clusters = clustering.cluster(G)
            method_name = clustering.__class__.__name__.replace("Clustering", "").lower()
        
        # Model
        model = LinearInterference(tau=1.0, gamma=gamma)
        
        # Run simulations on SAME network
        estimates = []
        for _ in range(self.n_sims):
            # Assign treatment
            if isinstance(clustering, IndividualClustering) or clustering is None:
                treatment = individual_randomization(G, 0.5)
            else:
                treatment = cluster_randomization(G, clusters, 0.5)
            
            # Generate outcomes
            outcomes = model.generate(G, treatment)
            
            # Estimate
            estimate = DifferenceInMeans.estimate(outcomes, treatment)
            estimates.append(estimate)
        
        # Metrics
        estimates = np.array([e for e in estimates if not np.isnan(e)])
        
        bias = np.mean(estimates) - model.tau
        variance = np.var(estimates)
        mse = bias**2 + variance
        
        # Theory
        if method_name != "individual":
            theory_bias = theoretical_bias(G, clusters, gamma)
        else:
            theory_bias = 0.0
        
        return SimulationResult(
            graph_type=graph_type,
            n_nodes=len(G.nodes()),
            n_edges=len(G.edges()),
            clustering_method=method_name,
            n_clusters=len(set(clusters.values())),
            tau=model.tau,
            gamma=gamma,
            bias=bias,
            theoretical_bias=theory_bias,
            variance=variance,
            mse=mse
        )
    
    def run_full_study(self) -> pd.DataFrame:
        """Reproduce paper results"""
        
        from .clustering import RandomClustering, ModularityClustering
        
        configs = []
        
        networks = [
            ('erdos_renyi', {'n': 200, 'p': 0.05}),
            ('erdos_renyi', {'n': 200, 'p': 0.1}),
            ('barabasi_albert', {'n': 200, 'm': 3}),
            ('barabasi_albert', {'n': 200, 'm': 5}),
            ('sbm', {'n': 200, 'k': 4, 'p_in': 0.3, 'p_out': 0.02}),
        ]
        
        clusterings = [
            ('random', RandomClustering()),
            ('modularity', ModularityClustering()),
            ('individual', None)
        ]
        
        gammas = [0.0, 0.1, 0.2, 0.3]
        
        total = len(networks) * len(clusterings) * len(gammas)
        count = 0
        
        for graph_type, graph_params in networks:
            for method_name, clustering in clusterings:
                for gamma in gammas:
                    count += 1
                    print(f"[{count}/{total}] {graph_type}, {method_name}, γ={gamma}")
                    
                    result = self.run_configuration(
                        graph_type, graph_params, clustering, gamma
                    )
                    
                    configs.append(result)
        
        return pd.DataFrame([vars(r) for r in configs])
