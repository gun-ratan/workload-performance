"""
Does workload affect performance?
Computing Systems - Mission 3, Option 1

The task: create a list of N random whole numbers and sort it.
The program runs this task at several workload sizes, repeats each size
a few times, and records:
  - execution time (seconds) for every run
  - peak memory used by the task (megabytes), measured in a separate run

Results are printed as a table and saved to results.csv.

Usage (from Command Prompt or PowerShell, inside this folder):
    python workload_test.py                 # default sizes
    python workload_test.py 100000 1000000  # your own sizes
"""

import csv
import platform
import random
import statistics
import sys
import time
import tracemalloc
from datetime import datetime

DEFAULT_SIZES = [100_000, 500_000, 1_000_000, 2_000_000]
REPEATS = 5          # timed runs per size
SEED = 42            # fixed seed so every run uses the same numbers


def task(n):
    """The workload: build a list of n random integers, then sort it."""
    rng = random.Random(SEED)
    numbers = [rng.randint(0, 1_000_000) for _ in range(n)]
    numbers.sort()
    return numbers[0]  # return something so the work cannot be skipped


def time_task(n):
    start = time.perf_counter()
    task(n)
    return time.perf_counter() - start


def peak_memory_mb(n):
    """Run the task once while tracking memory; return the peak in MB."""
    tracemalloc.start()
    task(n)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / (1024 * 1024)


def main():
    sizes = [int(s) for s in sys.argv[1:]] or DEFAULT_SIZES

    print("=" * 66)
    print("Workload vs performance test")
    print(f"Date/time      : {datetime.now():%Y-%m-%d %H:%M:%S}")
    print(f"Operating sys. : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Processor      : {platform.processor() or 'not exposed'}")
    print(f"Python version : {platform.python_version()}")
    print(f"Sizes          : {sizes}   Repeats per size: {REPEATS}")
    print("=" * 66)

    task(10_000)  # small warm-up run, not recorded

    rows = []
    for n in sizes:
        times = []
        for r in range(1, REPEATS + 1):
            t = time_task(n)
            times.append(t)
            print(f"  size {n:>10,}  run {r}: {t:.4f} s")
        mem = peak_memory_mb(n)
        rows.append({
            "size": n,
            "runs": REPEATS,
            "min_s": min(times),
            "mean_s": statistics.mean(times),
            "max_s": max(times),
            "stdev_s": statistics.stdev(times) if len(times) > 1 else 0.0,
            "peak_memory_mb": mem,
            "all_times_s": " ".join(f"{t:.4f}" for t in times),
        })

    base = rows[0]
    print()
    print(f"{'Size':>12} | {'Mean (s)':>9} | {'Min':>7} | {'Max':>7} | {'Peak MB':>8} | {'Size x':>6} | {'Time x':>6}")
    print("-" * 74)
    for row in rows:
        size_x = row["size"] / base["size"]
        time_x = row["mean_s"] / base["mean_s"]
        row["size_ratio"] = round(size_x, 2)
        row["time_ratio"] = round(time_x, 2)
        print(f"{row['size']:>12,} | {row['mean_s']:>9.4f} | {row['min_s']:>7.4f} | "
              f"{row['max_s']:>7.4f} | {row['peak_memory_mb']:>8.1f} | {size_x:>6.1f} | {time_x:>6.1f}")

    with open("results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        for row in rows:
            writer.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})

    print("\nSaved results to results.csv")
    print("'Size x' = how many times bigger than the smallest size;")
    print("'Time x' = how many times longer it took than the smallest size.")


if __name__ == "__main__":
    main()
