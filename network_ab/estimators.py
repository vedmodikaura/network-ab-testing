import numpy as np

class DifferenceInMeans:
    """Simple difference in means estimator"""
    
    @staticmethod
    def estimate(outcomes: np.ndarray, treatment: np.ndarray) -> float:
        treated = treatment == 1
        control = treatment == 0
        
        if not np.any(treated) or not np.any(control):
            return np.nan
        
        return np.mean(outcomes[treated]) - np.mean(outcomes[control])
