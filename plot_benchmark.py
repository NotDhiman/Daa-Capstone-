import csv
import matplotlib.pyplot as plt

parcels, sort_ms, knap_ms, dij_ms, nn_ms, full_ms = [], [], [], [], [], []

with open("benchmark_results.csv") as f:
    for row in csv.DictReader(f):
        parcels.append(int(row["parcels"]))
        sort_ms.append(float(row["sort_ms"]))
        knap_ms.append(float(row["knapsack_ms"]))
        dij_ms.append(float(row["dijkstra_ms"]))
        nn_ms.append(float(row["nn_route_ms"]))
        full_ms.append(float(row["full_plan_ms"]))

plt.figure(figsize=(8, 5))
plt.plot(parcels, sort_ms, marker="o", label="Merge Sort")
plt.plot(parcels, knap_ms, marker="o", label="Knapsack DP")
plt.plot(parcels, dij_ms, marker="o", label="Dijkstra")
plt.plot(parcels, nn_ms, marker="o", label="NN Route")
plt.plot(parcels, full_ms, marker="o", label="Full Plan (all steps)")

plt.xlabel("Number of parcels")
plt.ylabel("Runtime (ms, best of 3)")
plt.title("Mini-Courier Planner - Runtime vs Input Size")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("runtime_chart.png", dpi=150)
print("Saved runtime_chart.png")