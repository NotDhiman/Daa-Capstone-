"""Lab 4 - String matching on parcel addresses: naive, KMP, Rabin-Karp."""
from typing import List
from models import Parcel


def naive_search(text: str, pat: str) -> List[int]:          # O(n*m)
    n, m = len(text), len(pat)
    res = []
    for i in range(n - m + 1 if m else 0):
        j = 0
        while j < m and text[i + j] == pat[j]:
            j += 1
        if j == m:
            res.append(i)
    return res


def kmp_search(text: str, pat: str) -> List[int]:            # O(n + m)
    if not pat:
        return []
    lps, k = [0] * len(pat), 0
    for i in range(1, len(pat)):
        while k and pat[i] != pat[k]:
            k = lps[k - 1]
        if pat[i] == pat[k]:
            k += 1
        lps[i] = k
    res, k = [], 0
    for i, ch in enumerate(text):
        while k and ch != pat[k]:
            k = lps[k - 1]
        if ch == pat[k]:
            k += 1
        if k == len(pat):
            res.append(i - k + 1)
            k = lps[k - 1]
    return res


def rabin_karp(text: str, pat: str, base=256, mod=1_000_003) -> List[int]:   # O(n+m) avg
    n, m = len(text), len(pat)
    if m == 0 or m > n:
        return []
    h = pow(base, m - 1, mod)
    hp = ht = 0
    for i in range(m):
        hp = (hp * base + ord(pat[i])) % mod
        ht = (ht * base + ord(text[i])) % mod
    res = []
    for i in range(n - m + 1):
        if hp == ht and text[i:i + m] == pat:
            res.append(i)
        if i < n - m:
            ht = ((ht - ord(text[i]) * h) * base + ord(text[i + m])) % mod
    return res


def find_parcels(parcels: List[Parcel], keyword: str, algo=kmp_search) -> List[Parcel]:
    kw = keyword.lower()
    return [p for p in parcels if algo(p.address.lower(), kw)]


if __name__ == "__main__":
    from models import random_parcels
    ps = random_parcels(12, 10, seed=3)
    kw = ps[0].address.split(",")[1].strip()
    print(f"Searching addresses for '{kw}'")
    for name, fn in (("Naive", naive_search), ("KMP", kmp_search), ("Rabin-Karp", rabin_karp)):
        print(f"  {name:<10}: parcels {[p.pid for p in find_parcels(ps, kw, fn)]}")
