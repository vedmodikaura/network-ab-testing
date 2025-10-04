import networkx as nx
import numpy as np

def generate_network(network_type: str, **params) -> nx.Graph:
    """Generate network. Types: erdos_renyi, barabasi_albert, sbm"""
    
    if network_type == 'erdos_renyi':
        return nx.erdos_renyi_graph(params['n'], params['p'])
    
    elif network_type == 'barabasi_albert':
        return nx.barabasi_albert_graph(params['n'], params['m'])
    
    elif network_type == 'sbm':
        n, k = params['n'], params['k']
        p_in, p_out = params['p_in'], params['p_out']
        
        sizes = [n // k] * k
        sizes[-1] += n % k
        
        p_matrix = np.full((k, k), p_out)
        np.fill_diagonal(p_matrix, p_in)
        
        return nx.stochastic_block_model(sizes, p_matrix)
    
    else:
        raise ValueError(f"Unknown network type: {network_type}")
