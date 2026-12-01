"""Correctness self-checks."""
from models import random_graph, random_parcels
from sorting import prioritize
from packing import knapsack, greedy_pack
from graph_algos import dijkstra
from routing import exact_tsp_backtracking, nearest_neighbor_route, plan_all_trips
from string_search import naive_search, kmp_search, rabin_karp


def run():
    g, ps = random_graph(30, seed=21), random_parcels(40, 30, seed=22)
    assert [p.deadline for p in prioritize(ps)] == sorted(p.deadline for p in ps)
    for cap in (10, 20, 35):
        ch, v = knapsack(ps, cap)
        assert sum(p.weight for p in ch) <= cap and sum(p.value for p in ch) == v
        assert v >= greedy_pack(ps, cap)[1]
    d, _ = dijkstra(g, 0)
    for u in g:
        for v, w in g[u]:
            assert d[v] <= d[u] + w + 1e-9
    stops = [3, 7, 12, 18, 25]
    assert exact_tsp_backtracking(g, stops)[1] <= nearest_neighbor_route(g, stops)[1] + 1e-9
    for text, pat in [("aaaaa", "aa"), ("abcabcabc", "abc"), ("hello", "xyz"), ("sector 21, sector 21", "sector 21")]:
        assert naive_search(text, pat) == kmp_search(text, pat) == rabin_karp(text, pat)
    trips, over = plan_all_trips(g, ps)
    ids = sorted([p.pid for t in trips for p in t["parcels"]] + [p.pid for p in over])
    assert ids == sorted(p.pid for p in ps)
    print("All self-tests passed.")


if __name__ == "__main__":
    run()
