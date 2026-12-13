from time import perf_counter
from stability import run_stability_experiment


def run_convergence_experiment(
        eta, beta, target_rate, T_values, runs
):
    results = []

    for T in T_values:

        print(f"\nНачинаем эксперимент: T = {T}", flush=True)

        start = perf_counter()

        result = run_stability_experiment(
            eta_values=[eta],
            beta=beta,
            target_rate=target_rate,
            T=T,
            runs=runs
        )[0]

        result["T"] = T
        result["runs"] = runs

        elapsed = perf_counter() - start

        results.append(result)

        print(f"Эксперимент завершён")
        print(f"Время выполнения: {elapsed:.2f} сек.")
        print(f"Фано: {result['fano_exp']:.2f}")

    return results