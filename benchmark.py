"""Phase 4 + Lab 1 - performance testing and empirical complexity."""
import csv, math, time
from models import DEPOT, VAN_CAPACITY_KG, random_graph, random_parcels
from sorting import prioritize
from packing import knapsack
from graph_algos import dijkstra
from routing import nearest_neighbor_route, exact_tsp_backtracking, plan_all_trips
from string_search import naive_search, kmp_search, rabin_karp


def timed(fn, *a, repeat=3):
    best, out = float("inf"), None
    for _ in range(repeat):
        t0 = time.perf_counter()
        out = fn(*a)
        best = min(best, time.perf_counter() - t0)
    return out, best * 1000


def run():
    sizes = [(10, 20), (50, 60), (200, 150), (1000, 300), (3000, 600)]
    rows = []
    print("PERFORMANCE TESTING (best of 3, milliseconds)")
    hdr = f"{'Parcels':>8} {'Nodes':>6} {'Sort':>9} {'Knapsack':>10} {'Dijkstra':>10} {'NN-Route':>10} {'FullPlan':>10} {'Trips':>6}"
    print(hdr, "\n" + "-" * len(hdr))
    for n_p, n_v in sizes:
        g, ps = random_graph(n_v, seed=11), random_parcels(n_p, n_v, seed=12)
        _, t_sort = timed(prioritize, ps)
        (chosen, _), t_knap = timed(knapsack, prioritize(ps), VAN_CAPACITY_KG)
        _, t_dij = timed(dijkstra, g, DEPOT)
        _, t_nn = timed(nearest_neighbor_route, g, sorted({p.dest for p in chosen}) or [1], repeat=2)
        (trips, _), t_all = timed(plan_all_trips, g, ps, repeat=1)
        rows.append([n_p, n_v, t_sort, t_knap, t_dij, t_nn, t_all, len(trips)])
        print(f"{n_p:>8} {n_v:>6} {t_sort:>9.3f} {t_knap:>10.3f} {t_dij:>10.3f} {t_nn:>10.3f} {t_all:>10.1f} {len(trips):>6}")
    with open("benchmark_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["parcels", "nodes", "sort_ms", "knapsack_ms", "dijkstra_ms", "nn_route_ms", "full_plan_ms", "trips"])
        w.writerows(rows)
    print("\nSaved benchmark_results.csv")

    print("\nEMPIRICAL GROWTH EXPONENT k  (time ~ n^k between consecutive sizes)")
    print(f"  {'n1->n2':>12} {'Sort':>7} {'Knapsack':>9} {'FullPlan':>9}")
    for a, b in zip(rows, rows[1:]):
        r = math.log(b[0] / a[0])
        k = lambda i: math.log(b[i] / a[i]) / r
        print(f"  {a[0]:>5}->{b[0]:<5} {k(2):>7.2f} {k(3):>9.2f} {k(6):>9.2f}")

    print("\nSTRING MATCHING (ms)")
    print(f"  {'Case':<26} {'Naive':>9} {'KMP':>9} {'RabinKarp':>10}")
    text = " | ".join(p.address.lower() for p in random_parcels(2000, 300, seed=12))
    for label, t, pat in [("Addresses (typical)", text, "sector 28"),
                          ("Worst case a^n / a^(m-1)b", "a" * 20000, "a" * 99 + "b")]:
        ts = [timed(fn, t, pat, repeat=2)[1] for fn in (naive_search, kmp_search, rabin_karp)]
        print(f"  {label:<26} {ts[0]:>9.2f} {ts[1]:>9.2f} {ts[2]:>10.2f}   (n={len(t)}, m={len(pat)})")

    print("\nEXACT TSP BACKTRACKING vs NEAREST-NEIGHBOR")
    print(f"  {'Stops':>6} {'Exact ms':>10} {'NN ms':>9} {'NN/Exact km':>12}")
    g = random_graph(40, seed=5)
    for k in (4, 6, 8, 9):
        stops = list(range(1, k + 1))
        (_, ekm), te = timed(exact_tsp_backtracking, g, stops, repeat=1)
        (_, nkm, _), tn = timed(nearest_neighbor_route, g, stops, repeat=1)
        print(f"  {k:>6} {te:>10.2f} {tn:>9.3f} {nkm / ekm:>12.3f}")

    print("""
OPTIMIZATION IDEAS
  * Knapsack: 1-D rolling array when only the value is needed (O(W) space).
  * Multi-trip loop re-runs knapsack on a shrinking pool; pre-filter to top-K urgent parcels.
  * NN runs one Dijkstra per stop; cache distances across trips or use Floyd-Warshall once.
  * Improve the NN tour with 2-opt local search.
  * Use built-in Timsort in production (merge sort is hand-written here to show the algorithm).""")


if __name__ == "__main__":
    run()
