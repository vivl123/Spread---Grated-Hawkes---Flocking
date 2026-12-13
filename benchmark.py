import random

from time import perf_counter
from statistics import median

from hawkes import (
    simulate_hawkes,
    simulate_hawkes_slow
)


def measure_time(generator, mu, alpha, beta, T, runs):
    times = []

    for i in range(runs):

        random.seed(42 + i)

        start = perf_counter()

        generator(mu, alpha, beta, T)

        elapsed = perf_counter() - start

        times.append(elapsed)

    return median(times)


def run_benchmark(mu, alpha, beta, T_values, runs):
    results = []

    for T in T_values:

        slow_time = measure_time(
            simulate_hawkes_slow,
            mu, alpha, beta, T, runs
        )

        fast_time = measure_time(
            simulate_hawkes,
            mu, alpha, beta, T, runs
        )

        speedup = slow_time / fast_time

        results.append({
            "T": T,
            "slow_time": slow_time,
            "fast_time": fast_time,
            "speedup": speedup
        })

        print(
            f"T = {T} | "
            f"Ускорение: {speedup:.2f} раза",
            flush=True
        )

    return results