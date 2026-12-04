# ACO Path Planning Study (ACO vs MAACO)

[![tests](https://github.com/Shritej1104/Swarm-flocking/actions/workflows/tests.yml/badge.svg)](https://github.com/Shritej1104/Swarm-flocking/actions/workflows/tests.yml)

*(Repository: `Swarm-flocking` — swarm-robotics path-planning work.)*

A small study of Ant Colony Optimisation for path planning, done during my M.Tech (May 2025), with a working ACO implementation and notes on the Modified Adaptive ACO (MAACO) heuristic.

## What is here

| File | Content |
|---|---|
| [`aco.py`](aco.py) | Classic ACO on a weighted graph with missing edges: roulette-wheel transition rule `p ∝ τ^α · (1/d)^β`, evaporation `ρ`, best-tour pheromone deposit `Q / L` |
| [`tests/test_aco.py`](tests/test_aco.py) | Checks that ACO reaches the brute-force optimum |

Parameters: α = 1, β = 2, ρ = 0.5, Q = 1, 10 ants, 50 iterations, τ₀ = 0.1.

## Result

On the 5-node example graph (two edges missing), ACO finds the optimal closed tour of length **87** on every tested seed (5 / 5), matching an exhaustive search over all 24 tours.

```bash
python aco.py               # prints the best tour and its length
pip install pytest && python -m pytest -q
```

## MAACO heuristic (studied, not yet implemented here)

MAACO replaces the distance-only heuristic `η = 1/d_ij` with one that also looks ahead to the goal and penalises turns:

```
η(i, j) = 1 / (N · d_sj + h · d_jt + a · c(i)),   N + h = 1
h = h_max − (h_max − h_min) · exp(−k · d_jt / d_st)
```

where `d_sj` is the distance from the start to candidate node j, `d_jt` from j to the target, and `c(i)` the number of turns so far. My MAACO notebook from May 2025 is corrupted (indentation lost), so MAACO needs to be re-implemented.

## Limitations and next steps

- The example is a 5-node tour problem, not yet robot path planning on a map.
- Next: a 2-D occupancy grid with obstacles, start and goal cells; compare ACO, MAACO, A* and Dijkstra on path length, number of turns, runtime and convergence over 20+ random maps.
- Bug fixed in December 2026: the ant loop reused the global name `m` (`for m in range(m)`), which raised `UnboundLocalError`.

## Licence

MIT — see [LICENSE](LICENSE).
