"""Phase 3b - Route maker: nearest-neighbor TSP, exact backtracking TSP (Lab 3),
and the multi-trip planner that ties all phases together."""
from typing import List, Tuple
from models import DEPOT, Graph, Parcel, VAN_CAPACITY_KG, VAN_SPEED_KMH
from sorting import prioritize
from packing import knapsack
from graph_algos import dijkstra, path_to


def nearest_neighbor_route(graph: Graph, stops: List[int]):
    """Approximate TSP, O(k^2) on k stops. Returns (order, total km, full node path)."""
    targets = set(stops) - {DEPOT}
    sp = {s: dijkstra(graph, s) for s in {DEPOT, *targets}}
    order, cur, total, full_path = [DEPOT], DEPOT, 0.0, [DEPOT]
    while targets:
        nxt = min(targets, key=lambda t: sp[cur][0][t])
        total += sp[cur][0][nxt]
        full_path += path_to(sp[cur][1], cur, nxt)[1:]
        order.append(nxt); targets.remove(nxt); cur = nxt
    total += sp[cur][0][DEPOT]
    full_path += path_to(sp[cur][1], cur, DEPOT)[1:]
    order.append(DEPOT)
    return order, total, full_path


def exact_tsp_backtracking(graph: Graph, stops: List[int]):
    """Exact tour via backtracking + pruning. Exponential: use only for few stops."""
    targets = sorted(set(stops) - {DEPOT})
    sp = {s: dijkstra(graph, s)[0] for s in [DEPOT] + targets}
    best = [float("inf"), []]

    def bt(cur, visited, cost, order):
        if cost >= best[0]:                    # prune
            return
        if len(order) == len(targets):
            total = cost + sp[cur][DEPOT]
            if total < best[0]:
                best[0], best[1] = total, order[:]
            return
        for t in targets:
            if t not in visited:
                visited.add(t); order.append(t)
                bt(t, visited, cost + sp[cur][t], order)
                order.pop(); visited.remove(t)

    bt(DEPOT, set(), 0.0, [])
    return [DEPOT] + best[1] + [DEPOT], best[0]


def plan_all_trips(graph: Graph, parcels: List[Parcel], capacity=VAN_CAPACITY_KG):
    """Sort -> (knapsack -> route) repeated until every parcel is assigned."""
    remaining = prioritize(parcels)
    oversized = [p for p in remaining if p.weight > capacity]
    remaining = [p for p in remaining if p.weight <= capacity]
    trips = []
    while remaining:
        chosen, val = knapsack(remaining, capacity)
        if not chosen:
            break
        ids = {p.pid for p in chosen}
        remaining = [p for p in remaining if p.pid not in ids]
        order, km, path = nearest_neighbor_route(graph, sorted({p.dest for p in chosen}))
        trips.append(dict(parcels=chosen, value=val, order=order, km=km, path=path))
    return trips, oversized


def check_deadlines(graph: Graph, trip) -> List[Tuple[Parcel, float, bool]]:
    """Simulate arrival time at each stop; flag late parcels."""
    cache, t, cur, arrivals = {}, 0.0, DEPOT, {}
    for stop in trip["order"][1:-1]:
        if cur not in cache:
            cache[cur] = dijkstra(graph, cur)[0]
        t += cache[cur][stop] / VAN_SPEED_KMH
        arrivals[stop] = t
        cur = stop
    return [(p, arrivals[p.dest], arrivals[p.dest] <= p.deadline) for p in trip["parcels"]]


if __name__ == "__main__":
    from models import random_graph, random_parcels
    g, ps = random_graph(10, seed=7), random_parcels(12, 10, seed=3)
    trips, _ = plan_all_trips(g, ps)
    for i, t in enumerate(trips, 1):
        print(f"Trip {i}: parcels {[p.pid for p in t['parcels']]}  route {t['order']}  {t['km']:.1f} km")
    ex_order, ex_km = exact_tsp_backtracking(g, trips[0]["order"][1:-1])
    print(f"Trip 1 exact route {ex_order} = {ex_km:.1f} km (NN = {trips[0]['km']:.1f} km)")
