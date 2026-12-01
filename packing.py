"""Phase 2b - Box filling (Lab 2: Dynamic Programming vs Greedy)."""
from typing import List, Tuple
from models import Parcel
from sorting import merge_sort


def knapsack(parcels: List[Parcel], capacity: int) -> Tuple[List[Parcel], int]:
    """0/1 knapsack DP, O(n*W) time and space; backtracks to recover the chosen set."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = parcels[i - 1].weight, parcels[i - 1].value
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c and dp[i - 1][c - w] + v > dp[i][c]:
                dp[i][c] = dp[i - 1][c - w] + v
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(parcels[i - 1])
            c -= parcels[i - 1].weight
    chosen.reverse()
    return chosen, dp[n][capacity]


def greedy_pack(parcels: List[Parcel], capacity: int) -> Tuple[List[Parcel], int]:
    """Value-density greedy baseline: fast, but not always optimal."""
    ranked = merge_sort(parcels, key=lambda p: -p.value / p.weight)
    chosen, load, val = [], 0, 0
    for p in ranked:
        if load + p.weight <= capacity:
            chosen.append(p); load += p.weight; val += p.value
    return chosen, val


if __name__ == "__main__":
    from models import random_parcels, VAN_CAPACITY_KG
    from sorting import prioritize
    ps = prioritize(random_parcels(12, 10, seed=3))
    for name, fn in (("DP", knapsack), ("Greedy", greedy_pack)):
        ch, v = fn(ps, VAN_CAPACITY_KG)
        print(f"{name:<7}: parcels {[p.pid for p in ch]}  value={v}  weight={sum(p.weight for p in ch)}/{VAN_CAPACITY_KG}")
