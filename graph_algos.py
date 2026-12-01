"""Phase 3a - Shortest paths (Lab 3: Graphs). Dijkstra with a binary heap."""
import heapq
from typing import Dict, List, Tuple
from models import Graph


def dijkstra(graph: Graph, src: int) -> Tuple[Dict[int, float], Dict[int, int]]:
    """O((V+E) log V). Returns (distance map, predecessor map)."""
    dist = {v: float("inf") for v in graph}
    prev: Dict[int, int] = {}
    dist[src] = 0.0
    heap = [(0.0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v], prev[v] = nd, u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def path_to(prev: Dict[int, int], src: int, dst: int) -> List[int]:
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return path[::-1]


if __name__ == "__main__":
    from models import random_graph
    g = random_graph(10, seed=7)
    d, prev = dijkstra(g, 0)
    for v in g:
        print(f"0 -> {v}: {d[v]:5.1f} km  via {path_to(prev, 0, v)}")
