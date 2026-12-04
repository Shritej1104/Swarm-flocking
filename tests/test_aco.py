"""Checks that the ACO finds the optimal closed tour of the 5-node example graph (verified by brute force: length 87)."""
import importlib
import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def brute_force(G):
    n, best = len(G), float("inf")
    for p in itertools.permutations(range(1, n)):
        t = (0,) + p
        legs = list(zip(t, t[1:] + (0,)))
        if all(G[a][b] is not None for a, b in legs):
            best = min(best, sum(G[a][b] for a, b in legs))
    return best


def test_aco_finds_optimum_on_example_graph():
    for seed in range(5):
        random.seed(seed)
        aco = importlib.reload(importlib.import_module("aco"))
        aco.ACO()
        assert aco.best_tour_length == brute_force(aco.G) == 87
        assert sorted(aco.best_tour) == list(range(aco.n))
