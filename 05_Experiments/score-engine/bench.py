"""Latency benchmark. Validates the p95 < 150ms claim on slide 6."""

from __future__ import annotations

import random
import statistics
import time

import presets
from router import PolicyState, route
from scorecard import score

N = 5000


def jitter(ev: dict) -> dict:
    e = dict(ev)
    e["amount"] = max(1.0, e["amount"] * random.uniform(0.5, 1.8))
    e["amount_zscore"] = (e.get("amount_zscore") or 0) + random.uniform(-1, 1)
    e["balance_drain_ratio"] = min(1.0, random.uniform(0.05, 0.95))
    e["velocity_1h"] = random.randint(0, 6)
    return e


if __name__ == "__main__":
    pool = [jitter(presets.ALL[k]) for k in "ABC" for _ in range(N // 3)]
    random.shuffle(pool)
    state = PolicyState()

    lat = []
    for ev in pool:
        t0 = time.perf_counter()
        route(score(ev), ev, state)
        lat.append((time.perf_counter() - t0) * 1000)

    lat.sort()
    p50 = lat[len(lat) // 2]
    p95 = lat[int(len(lat) * 0.95)]
    p99 = lat[int(len(lat) * 0.99)]

    print(f"n          {len(lat)}")
    print(f"mean       {statistics.mean(lat):.4f} ms")
    print(f"p50        {p50:.4f} ms")
    print(f"p95        {p95:.4f} ms")
    print(f"p99        {p99:.4f} ms")
    print(f"max        {lat[-1]:.4f} ms")
    print()
    print(f"target p95 < 150 ms  ->  {'MET' if p95 < 150 else 'MISSED'}"
          f"  ({150 / p95:.0f}x headroom)")
    print()
    print("Note: this is compute only. Network, serialization and the")
    print("feature store add to the end-to-end budget. The 250ms fail-open")
    print("timeout covers the whole path, not this function.")
