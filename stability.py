from statistics import mean
from math import expm1

from experiments import run_experiments
from analysis import calculate_fano
from analysis import calculate_fano, bootstrap_fano

def calculate_parameters(eta, beta, target_rate):
    if not 0 <= eta < 1:
        raise ValueError("Требуется 0 <= eta < 1")

    if beta <= 0 or target_rate <= 0:
        raise ValueError("beta и target_rate должны быть больше 0")

    alpha = eta * beta
    mu = target_rate * (1 - eta)

    return mu, alpha


def theoretical_fano(eta):
    if not 0 <= eta < 1:
        raise ValueError("Требуется 0 <= eta < 1")

    return 1 / (1 - eta) ** 2


def theoretical_fano_finite(eta, beta, T):
    if beta <= 0 or T <= 0:
        raise ValueError("beta и T должны быть больше 0")

    fano_inf = theoretical_fano(eta)

    x = beta * (1 - eta) * T

    return fano_inf + (fano_inf - 1) * expm1(-x) / x


def run_stability_experiment(
        eta_values, beta, target_rate, T, runs
):
    results = []

    for eta in eta_values:

        mu, alpha = calculate_parameters(
            eta, beta, target_rate
        )

        burn_in = 10 / (beta - alpha)

        counts = run_experiments(
            mu, alpha, beta, T, runs,
            burn_in=burn_in
        )

        fano_exp = calculate_fano(counts)

        fano_theory = theoretical_fano(eta)

        fano_finite = theoretical_fano_finite(
            eta, beta, T
        )

        # Расчёт доверительного интервала
        lower, upper = bootstrap_fano(counts)

        # Проверяем попадание теории в интервал
        theory_inside = lower <= fano_finite <= upper

        deviation = (
                abs(fano_exp - fano_finite)
                / fano_finite * 100
        )

        results.append({
            "eta": eta,
            "mu": mu,
            "alpha": alpha,
            "mean_rate": mean(counts) / T,
            "fano_exp": fano_exp,
            "fano_theory": fano_theory,
            "fano_finite": fano_finite,
            "deviation": deviation,
            "lower": lower,
            "upper": upper,
            "theory_inside": theory_inside
        })

    return results