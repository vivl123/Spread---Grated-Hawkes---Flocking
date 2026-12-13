
from poisson import simulate_poisson
from hawkes import simulate_hawkes
from math import expm1
def run_poisson_experiments(rate,T,runs):
    if runs <= 0:
        raise ValueError("Количетсов запусков должно быть положительным ")
    counts = []
    for i in range(runs):
        events = simulate_poisson(rate,T)
        counts.append(len(events))
    return counts


def run_experiments(mu, alpha, beta, T, runs, burn_in=0):
    counts = []
    for _ in range(runs):
        events = simulate_hawkes(
            mu=mu,
            alpha=alpha,
            beta=beta,
            T=T + burn_in
        )
        count = sum(
            burn_in <= t < burn_in + T
            for t in events
        )
        counts.append(count)
    return counts
