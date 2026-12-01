"""Phase 1 - Design: data model, constants, and test-data generators."""
import random
from dataclasses import dataclass
from typing import Dict, List, Tuple

DEPOT = 0                  # node 0 is the depot
VAN_CAPACITY_KG = 20
VAN_SPEED_KMH = 30.0

# Graph format: weighted undirected adjacency list {node: [(neighbor, km), ...]}
Graph = Dict[int, List[Tuple[int, float]]]

LOCALITIES = ["Depot Hub", "Sector 15", "Sector 21", "NIT Market", "Old Faridabad",
              "Ballabgarh", "Sector 37", "Greater Faridabad", "Surajkund Road",
              "Sector 28", "Neelam Chowk", "Sector 16"]


@dataclass
class Parcel:
    pid: int
    dest: int          # delivery node
    weight: int        # kg
    priority: int      # 1 normal, 2 high, 3 express
    deadline: float    # hours from dispatch
    address: str = ""  # searched with string matching (Lab 4)

    @property
    def value(self) -> int:
        """Knapsack value: priority * 10 + urgency bonus (sooner deadline => bigger)."""
        return self.priority * 10 + max(0, int(12 - self.deadline))


def random_graph(n_nodes: int, extra_edges_per_node: int = 2, seed=1) -> Graph:
    rng = random.Random(seed)
    g: Graph = {i: [] for i in range(n_nodes)}
    seen = set()

    def add(u, v):
        if u == v or (min(u, v), max(u, v)) in seen:
            return
        seen.add((min(u, v), max(u, v)))
        w = round(rng.uniform(1, 15), 1)
        g[u].append((v, w)); g[v].append((u, w))

    for v in range(1, n_nodes):                       # spanning tree => connected
        add(v, rng.randrange(v))
    for _ in range(n_nodes * extra_edges_per_node):
        add(rng.randrange(n_nodes), rng.randrange(n_nodes))
    return g


def random_parcels(n: int, n_nodes: int, seed=2) -> List[Parcel]:
    rng = random.Random(seed)
    out = []
    for i in range(n):
        dest = rng.randrange(1, n_nodes)
        addr = f"H-{rng.randint(1, 200)}, {LOCALITIES[dest % len(LOCALITIES)]}, Faridabad"
        out.append(Parcel(i + 1, dest, rng.randint(1, 9), rng.randint(1, 3),
                          round(rng.uniform(2, 12), 1), addr))
    return out


if __name__ == "__main__":
    g, ps = random_graph(6, seed=7), random_parcels(6, 6, seed=3)
    print("Graph:")
    for u in g:
        print(f"  {u}: {g[u]}")
    print("Parcels:")
    for p in ps:
        print(f"  {p}")
