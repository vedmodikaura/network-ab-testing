# Network A/B Testing Under Interference

Reproduce results from "Bias-Variance Tradeoffs in Network A/B Testing Under Interference"

## Core Result

Under cluster randomization with network interference:

```
Bias(τ̂) = γ · s̄
```

where γ is spillover effect, s̄ is average same-cluster neighbors.

**Modularity clustering maximizes bias. Use individual randomization.**

## Installation

```bash
pip install git+https://github.com/vedmodikaura/network-ab-testing.git
```

## Quick Start

```python
from network_ab import SimulationStudy, ModularityClustering

study = SimulationStudy(n_sims=100)

# Run with modularity clustering (creates massive bias)
result = study.run_configuration(
    'erdos_renyi',
    {'n': 200, 'p': 0.05},
    ModularityClustering(),
    gamma=0.2
)

print(f"Bias: {result.bias:.3f}")  # ~0.8-1.0
print(f"Theory: {result.theoretical_bias:.3f}")
```

## Reproduce Paper Results

```bash
python scripts/run_full_study.py
```

Runs 60 configurations × 100 replications (~20 minutes).

## Key Findings

| Method | γ=0.1 | γ=0.2 | γ=0.3 | Optimal When |
|--------|-------|-------|-------|--------------|
| Individual | 0.00 | 0.00 | 0.00 | γ > 0.15 |
| Random | 0.10 | 0.20 | 0.30 | Never |
| Modularity | 0.54 | 1.08 | 1.63 | γ < 0.05 |

## Run Tests

```bash
python -m pytest tests/ -v
```

## License

MIT
