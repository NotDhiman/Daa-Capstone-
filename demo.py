"""Phase 5 - readable demo output (use for report screenshots)."""
from models import DEPOT, VAN_CAPACITY_KG, VAN_SPEED_KMH, random_graph, random_parcels
from sorting import prioritize
from packing import knapsack, greedy_pack
from routing import plan_all_trips, check_deadlines, exact_tsp_backtracking
from string_search import naive_search, kmp_search, rabin_karp, find_parcels


def run():
    g = random_graph(10, seed=7)
    parcels = random_parcels(12, 10, seed=3)
    print("=" * 66, "\nMINI-COURIER PLANNER - DEMO\n", "=" * 66, sep="")
    print(f"Depot: node {DEPOT} | Van capacity: {VAN_CAPACITY_KG} kg | Speed: {VAN_SPEED_KMH} km/h\n")
    print("Graph (adjacency list):")
    for u in g:
        print(f"  {u}: {g[u]}")

    print("\nINPUT PARCELS")
    print(f"  {'ID':>3} {'Dest':>4} {'Kg':>3} {'Prio':>4} {'Deadline(h)':>11} {'Value':>5}")
    for p in parcels:
        print(f"  {p.pid:>3} {p.dest:>4} {p.weight:>3} {p.priority:>4} {p.deadline:>11} {p.value:>5}")

    print("\nAFTER MERGE SORT (deadline asc, priority desc)")
    print("  " + ", ".join(f"P{p.pid}({p.deadline}h,pr{p.priority})" for p in prioritize(parcels)))

    trips, oversized = plan_all_trips(g, parcels)
    for i, t in enumerate(trips, 1):
        load = sum(p.weight for p in t["parcels"])
        print(f"\n--- TRIP {i} ---")
        print(f"  Parcels loaded : {[p.pid for p in t['parcels']]}")
        print(f"  Load / value   : {load}/{VAN_CAPACITY_KG} kg, DP value = {t['value']}")
        print(f"  Stop order     : {' -> '.join(map(str, t['order']))}")
        print(f"  Full road path : {' -> '.join(map(str, t['path']))}")
        print(f"  Distance       : {t['km']:.1f} km ({t['km']/VAN_SPEED_KMH:.2f} h)")
        for p, arr, ok in check_deadlines(g, t):
            print(f"    P{p.pid:<3} to node {p.dest:<2} arrive {arr:5.2f}h / due {p.deadline:>4}h  {'OK' if ok else 'LATE'}")
    if oversized:
        print("\nOversized (cannot fit any trip):", [p.pid for p in oversized])

    print("\n" + "=" * 66 + "\nLAB 2 - GREEDY vs DP (full pool)\n" + "=" * 66)
    pool = prioritize(parcels)
    gch, gval = greedy_pack(pool, VAN_CAPACITY_KG)
    dch, dval = knapsack(pool, VAN_CAPACITY_KG)
    print(f"  Greedy : parcels {[p.pid for p in gch]}  value = {gval}")
    print(f"  DP     : parcels {[p.pid for p in dch]}  value = {dval}")

    print("\n" + "=" * 66 + "\nLAB 3 - NEAREST-NEIGHBOR vs EXACT BACKTRACKING (trip 1)\n" + "=" * 66)
    ex_order, ex_km = exact_tsp_backtracking(g, trips[0]["order"][1:-1])
    print(f"  NN    : {' -> '.join(map(str, trips[0]['order']))}  = {trips[0]['km']:.1f} km")
    print(f"  Exact : {' -> '.join(map(str, ex_order))}  = {ex_km:.1f} km")
    print(f"  Approximation ratio NN/Exact = {trips[0]['km'] / ex_km:.3f}")

    print("\n" + "=" * 66 + "\nLAB 4 - ADDRESS SEARCH\n" + "=" * 66)
    kw = parcels[0].address.split(",")[1].strip().lower()
    for name, fn in [("Naive", naive_search), ("KMP", kmp_search), ("Rabin-Karp", rabin_karp)]:
        print(f"  {name:<10}: '{kw}' -> parcels {[p.pid for p in find_parcels(parcels, kw, fn)]}")


if __name__ == "__main__":
    run()
