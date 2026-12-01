"""Phase 2a - Sorting (Lab 2: Divide & Conquer). Merge sort, O(n log n), stable."""
from typing import List
from models import Parcel


def merge_sort(items: list, key) -> list:
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def prioritize(parcels: List[Parcel]) -> List[Parcel]:
    """Earliest deadline first; ties broken by higher priority."""
    return merge_sort(parcels, key=lambda p: (p.deadline, -p.priority))


if __name__ == "__main__":
    from models import random_parcels
    ps = random_parcels(8, 10, seed=3)
    print("Before:", [(p.pid, p.deadline) for p in ps])
    print("After :", [(p.pid, p.deadline, f"pr{p.priority}") for p in prioritize(ps)])
